#!/usr/bin/env python3
"""Validate a daily study manifest and its local readback. No network or writes."""

import argparse
import json
import math
import re
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

PLATFORMS = {
    "xiaohongshu": {"www.xiaohongshu.com", "xiaohongshu.com", "xhslink.com"},
    "youtube": {"www.youtube.com", "youtube.com", "m.youtube.com", "youtu.be"},
}
STATES = {"complete", "partial", "not_completed", "failed"}
TARGET = 20
ARCHIVE_ROOT = Path("澜心内容Brain/Content/研究资料/每日研究")
CANDIDATE_TEXT = (
    "id", "source_id", "title", "author", "format", "topic", "reading_scope",
    "performance", "ip_fit", "evidence_limit",
)
RESTRICTED_LINK_FIELDS = {"xsec_token", "access_token", "auth", "signature"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def timestamp(value):
    return nonempty(value) and datetime.fromisoformat(value).utcoffset() is not None


def artifact(root, value, label):
    require(nonempty(value), f"{label}: missing repository path")
    path = Path(value.partition("#")[0])
    require(not path.is_absolute() and ".." not in path.parts,
            f"{label}: expected a repository-relative path")
    resolved = (root / path).resolve()
    require(resolved.is_relative_to(root) and resolved.is_file(),
            f"{label}: missing or out-of-repository artifact")


def validate_candidate(row, root):
    require(isinstance(row, dict), "candidate must be an object")
    require(all(nonempty(row.get(field)) for field in CANDIDATE_TEXT),
            f"candidate {row.get('id')}: missing id, evidence or assessment")
    label = row["id"]
    platform = row.get("platform")
    require(platform in PLATFORMS, f"{label}: invalid platform")
    origin_url = row.get("source_url")
    require(nonempty(origin_url), f"{label}: missing original link")
    original = urlsplit(origin_url)
    require(original.scheme == "https" and original.hostname in PLATFORMS[platform]
            and not original.username and not original.password
            and RESTRICTED_LINK_FIELDS.isdisjoint(k.lower() for k, _ in parse_qsl(original.query)),
            f"{label}: invalid or restricted original link")
    require(timestamp(row.get("observed_at")), f"{label}: observation needs a timezone")
    require("published_at" in row, f"{label}: include the publication field, even if null")
    artifact(root, row.get("detail"), label)
    metrics = row.get("metrics")
    require(isinstance(metrics, dict) and bool(metrics), f"{label}: missing metric observations")
    for name, metric in metrics.items():
        require(isinstance(metric, dict) and "value" in metric, f"{label}/{name}: missing value")
        value = metric["value"]
        if value is None:
            require(nonempty(metric.get("reason")), f"{label}/{name}: explain the missing value")
        else:
            require(type(value) in {int, float} and value >= 0
                    and (type(value) is int or math.isfinite(value))
                    and nonempty(metric.get("source")) and timestamp(metric.get("observed_at")),
                    f"{label}/{name}: invalid value, source or observation time")


def overall_status(platforms, effective):
    statuses = {record["status"] for record in platforms.values()}
    if statuses == {"complete"}:
        return "complete"
    if effective:
        return "partial"
    if statuses == {"failed"}:
        return "failed"
    return "not_completed"


def validate(data, root, expected_date=None):
    require(isinstance(data, dict) and type(data.get("schema_version")) is int
            and data["schema_version"] == 1, "unsupported schema version")
    day = date.fromisoformat(data["date"])
    require(data["date"] == day.isoformat() and (not expected_date or day == expected_date),
            "manifest date does not match the requested day")
    require(re.fullmatch(fr"DR-{day:%Y%m%d}-[0-9]{{2,}}", data.get("run_id") or ""),
            "run ID does not match the manifest date")
    require(timestamp(data.get("observed_at")), "manifest observation needs a timezone")
    require(re.fullmatch(r"[0-9a-f]{40}", data.get("rule_ref") or ""),
            "rule_ref must be a fixed Git commit")
    require(nonempty(data.get("environment")) and nonempty(data.get("limits")),
            "record actual environment and limits")
    artifact(root, data.get("receipt"), "receipt")

    platforms = data.get("platforms")
    rows = data.get("candidates")
    require(isinstance(platforms, dict) and platforms.keys() == PLATFORMS.keys(),
            "provide both platform records")
    require(isinstance(rows, list), "provide the effective candidate list")
    for row in rows:
        validate_candidate(row, root)
    require(len({row["id"] for row in rows}) == len(rows), "duplicate stable candidate ID")
    require(len({(row["platform"], row["source_id"]) for row in rows}) == len(rows),
            "duplicate native item")
    counts = Counter(row["platform"] for row in rows)
    for name, record in platforms.items():
        require(isinstance(record, dict) and record.get("status") in STATES,
                f"{name}: unknown execution status")
        require(type(record.get("effective")) is int and record["effective"] == counts[name],
                f"{name}: effective count does not match candidate rows")
        collected = record.get("collected")
        require((collected is None and not counts[name]) or
                (type(collected) is int and collected >= counts[name]),
                f"{name}: collected count is missing or invalid")
        if record.get("report") is not None:
            artifact(root, record["report"], f"{name} report")
        if record["status"] == "complete":
            require(counts[name] >= TARGET and record.get("report"),
                    f"{name}: complete requires 20 effective candidates and a report")
        else:
            require(nonempty(record.get("reason")), f"{name}: explain the remaining gap")
            if record["status"] == "partial":
                require(counts[name] > 0 and record.get("report"),
                        f"{name}: partial requires evidence and a report")
            else:
                require(not counts[name], f"{name}: blank/failed status has effective candidates")
    require(data.get("status") == overall_status(platforms, len(rows)),
            "overall status does not match the platform results")
    return counts


def archive_files(index_path, root):
    """Check a dated archive and return only the files registered by its manifests."""
    day_dir = index_path.parent
    require(not index_path.is_symlink() and not day_dir.is_symlink(),
            "daily index and directory must belong to the archive")
    date_text = day_dir.name
    day = date.fromisoformat(date_text)
    require(day.isoformat() == date_text, "invalid dated archive directory")
    index = json.loads(index_path.read_text(encoding="utf-8"))
    require(isinstance(index, dict) and index.get("date") == date_text,
            "daily index date does not match its directory")
    verified = {index_path.relative_to(root).as_posix()}
    manifests = {}
    for manifest_path in sorted(day_dir.glob("DR-*/manifest.json")):
        run_dir = manifest_path.parent
        require(not manifest_path.is_symlink() and run_dir.resolve() == run_dir,
                "run directory and manifest must belong to the daily archive")
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        validate(data, root, day)
        require(run_dir.name == data["run_id"], "run folder does not match manifest run ID")
        manifests[manifest_path.relative_to(day_dir).as_posix()] = data["status"]
        registered = [data["receipt"], *(p.get("report") for p in data["platforms"].values()),
                      *(row["detail"] for row in data["candidates"])]
        # A run may also register separate public snapshots or evidence files.
        extras = data.get("artifacts", [])
        require(isinstance(extras, list), "artifacts must be a list of repository paths")
        for value in extras:
            artifact(root, value, "registered supporting artifact")
        verified.add(manifest_path.relative_to(root).as_posix())
        for value in (path for path in registered + extras if path is not None):
            file_path = (root / value.partition("#")[0]).resolve()
            if file_path.is_relative_to(run_dir):
                verified.add(file_path.relative_to(root).as_posix())

    primary = index.get("latest_run")
    usable = index.get("latest_usable_run")
    require(isinstance(primary, str) and primary in manifests,
            "latest_run must point to a checked manifest for the same day")
    require(usable is None or (isinstance(usable, str) and manifests.get(usable) in {"partial", "complete"}),
            "latest_usable_run must point to a checked manifest with usable results")
    return verified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--date", type=date.fromisoformat, help="requested Shanghai civil date")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        counts = validate(data, args.root.resolve(), args.date)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(1, f"FAIL: {error}\n")
    print(f"PASS: {data['status']}; 小红书 {counts['xiaohongshu']}, YouTube {counts['youtube']}")
    print("Local structure only. Verify live sources, evidence and the remote commit separately.")


if __name__ == "__main__":
    main()
