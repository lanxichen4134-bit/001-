---
title: 澜心内容 Brain 系统地图
date: 2026-10-21
status: active
---

# 一个入口，两条来源，一套内容资产

澜心用自然语言向Chat提出任务。Chat统筹理解、共创和复核；Work承担已授权的研究及多步骤执行；Codex维护文件与版本。这是工作分工，工具可用性和跨环境交接每次实际确认。规则见[一句话执行规范](ONE_SENTENCE_EXECUTION.md)。

~~~mermaid
flowchart TD
  A[澜心一句话] --> B[Chat理解任务与已有材料]
  B --> U[用户路径：授权研究与可核查评论]
  B --> P[自身路径：灵感 / 直播 / 课程 / 研究 / 经历]
  P --> I[Inbox原话或既有素材索引]
  U --> R[三层报告：结论 / 完整理由 / 证据]
  I --> C[共用Content：观点 / 选题 / 共创]
  R --> C
  B --> M[已有稿件修改或实际数据复盘]
  C --> W[按需文案 / 脚本 / 逐平台适配]
  M --> W
  W --> H[事实与专业审校 / 澜心确认]
  H --> F[另核授权和条件后实际发布]
  F --> V[Reviews：Publish记录与追加数据快照]
  M --> V
  V --> K[候选洞见与规则建议]
  K --> Q[澜心明确确认范围]
  Q --> L[原有Brain唯一主位置]
  L --> S[正式源生成Project与Work阅读快照]
~~~

箭头说明可衔接的环节，不要求每次走全程。已确认观点可直接写稿；现稿可直接修改；已有数据可直接复盘。外部研究不是个人表达的必经前置条件。没有评论证据不能伪装成已研究。

## 主位置与边界

| 模块 | 唯一职责与主位置 | 不自动发生的动作 |
|---|---|---|
| Brain | 已确认个人定位、价值、表达、方向、故事、观点与红线 | 候选和临时反馈不自动升级 |
| Inbox | 原始灵感及独立AI理解，处理后追加去向链接 | 不覆盖或删除原话 |
| Content | 共用选题库、共创记录、研究资料、内容档案与脚本；一份正文一个主位置 | 不因来源/平台/工具不同复制内容库 |
| Reviews | 每次实际发布的记录、追加Snapshot、复盘和下次实验 | 不覆盖历史值、不把相关当因果 |
| Docs | 系统规则、状态、决策、来源与资产索引 | 不承载原始敏感研究正文 |
| Prompts | Chat、Work、Codex的可直接使用入口 | 指令不等于权限、能力或实际执行 |
| Project资料同步包 | 从正式源生成的阅读快照和操作说明 | 不作为独立事实库，不代表已上传 |

内容状态唯一链为：raw_idea → discussing → idea_clear → structure_ready → drafting → approved → published → reviewed。阶段可按任务直接进入，但状态须反映实际成熟度，跳过讨论不等于自动approved。

研究层级S1—S6是证据评估字段；media_stage是媒体进度；二者不写入Content status。正式内容沿用一个Content ID，同题跨平台只关联variant和各次Publish ID。详见[视频系统](VIDEO_CONTENT_SYSTEM.md)。

## 任务与结果如何交接

交接与回执主规则见[一句话执行规范](ONE_SENTENCE_EXECUTION.md)，Work使用[执行入口](../Prompts/09_Work执行入口.md)。资料不可见时提供公开安全的必要摘录和索引；缺关键材料如实停依赖步骤。只有说明生成、实际发送、接收、结果返回和复核各自有证据，才可报告相应状态。

## 每日对标和共创入口

[每日后台规范](DAILY_RESEARCH_V1.0.md)承接小红书和 YouTube，当期目标为每日两端各 20 条有效候选。一个 Work 生产并直接提交和读回，Chat 按[独立日报规范](DAILY_CHAT_WORKFLOW_V1.0.md)给简表、详情和实际报告，第一轮分析、第二轮本人选题、第三轮选稿。Codex 负责按需维护。历史候选和本周待拍各自查询，对标学习及本人复盘仍用已有内容系统。规则验收见[初次验收](DAILY_RESEARCH_ACCEPTANCE_2026-12-10.md)。Work 实跑、实际日报入口和自动化状态见[部署回执](DAILY_RESEARCH_DEPLOYMENT_2026-12-10.md)。

## 外部资产

小红书研究专项当前为V2.1：[研究后台](XIAOHONGSHU_TOPIC_RESEARCH_REFERENCE_V1.0.md)负责范围、搜索、B1/B2/B3、去重和停止；[模板说明](XIAOHONGSHU_RESEARCH_TEMPLATES_V2.1.md)管理04矩阵及05空白工作簿；[报告标准](RESEARCH_REPORT_STANDARD.md)把证据转成中文完整理由与Chat候选卡；[专项验收](XIAOHONGSHU_V2.1_ACCEPTANCE_2026-10-21.md)记录版本和实际测试。复用当前Docs、Prompts与Content，不建立第二套选题库。账号B只是可选执行环境，原始研究工作簿留受控位置。

专项状态分列“已建立规则、已配置工具、已验证访问能力、已完成真实研究”。截至2026-10-21，规则和本地模板检查已实施；[两性亲密关系RUN](XIAOHONGSHU_RELATIONSHIP_RESEARCH_2026-10-21.md)已在本地Work执行真实评论链路、独立聊天复验及B2/B3取样，交回2个S3候选待审核。研究执行不等于已通过人工验收；本轮未新增工具配置，云端Work、长期登录和线上Project同步仍未验证。资料生成与Git同步不能代替实际能力或业务验收。

私有 Obsidian 是思想、原话、专业研究与 003 内部课程的主位置。001 是个人 IP 公开 Content 的主位置。依据 [D-016](DECISIONS.md)，从私库派生公开稿须独立 Content ID、来源编号、固定版本、用途和公开许可。日常默认按题只读，参见[既有资产地图](EXISTING_ASSET_MAP.md)。原始研究、聊天、健康资料、音视频、截图和未公开经营资料留在获准受控位置，不写入公开GitHub，也不默认跨账号传递。jingyingxitong仍是受控资料来源，本轮未读取或修改。

GitHub origin/main是本项目唯一正式版本源；Project/Work的阅读资料只从它派生。四支柱和比例来自Brain/04，事实不能因重复出现在同步包而获得更高确认等级。

## YouTube 国际研究模块

[规则与两条路线](YOUTUBE_RESEARCH_V1.0.md) → [来源、中文总览和逐条报告](../Content/研究资料/YouTube国际研究/README_YouTube国际优质内容研究总览.md) → [同一 Content 或已有课程入口](../Content/README_内容共创流程.md)。Chat/Work 读阅读包10；Codex 维护正式源。YouTube 不复用小红书采样或统计，两个来源可共同支持同一个 Content。

## 两个来源如何维护

每次正式任务先核相关 main、主件和版本。Brain、Content 或指令改动后，检查受影响的阅读包，运行现有生成器并核对每个来源的 SHA256。记录待上传；目标项目保存并读回对应版本后，才登记云端配置结果。私库更新时，原文仍在原位，只在公开稿确需采用时更新安全摘要或引用。Chat 主要负责判断与共创，Work 承接实际研究，Codex 管理正式版本。访问、来源和接收范围逐端核对。
