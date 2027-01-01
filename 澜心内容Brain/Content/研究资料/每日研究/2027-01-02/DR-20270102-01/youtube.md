# 2027-01-02 YouTube 后台研究

运行 DR-20270102-01。规则版本 `381ba3705c5d5460347628815c332426dcc918b6`。观察窗口约 03:03–03:11，北京时间。原生搜索路由、发布者网站核读交错进行，未独立计每个页面用时。

| 发现记录 | 采集 | 原生 ID 去重后 | 历史去重后 | 正文全读 | 历史去重后全读 | 有效 | 分级 | 缺口 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 89 | 32 | 84 | 63 | 28 | 21 | 20 | 0 | 0 |

原生搜索五批每批登记 10 个公开可见 ID，共 50 个发现记录。发布者路径补登 39 个可辨识的 YouTube 作品 ID。两路同 ID 5 个，历史正式编号复遇 21 个。详情尝试共 33 页，一次原生作品访问触发登录验证，32 页取得发布者页面。28 页完整核读正式正文，其中 7 页为历史作品重复、1 页证据用途不足，20 页有效。其余 4 页未取得逐字稿。未打开详情的去重结果只作发现。

原生作品页提示 “Sign in to confirm you’re not a bot”。验证未执行，未改动登录，未再试原生详情。保留 [原生访问样本](https://www.youtube.com/watch?v=rv4w-oFrs6c)。20 条有效均来自发布者 TED 或 TED-Ed 的正式同集英文逐字稿。普通短视频 8，专题长视频 12，Shorts 0。平台原生指标覆盖 0/20，无可比基线，分级覆盖 0/20，当期优先目标空。平台学习以已核读内容和 IP 适配为依据，不以搜索排序推断表现。

## 发现入口与排除

- 原生第 1 批检索 `menopause exercise balance bone health physical therapy Mayo Clinic`。作品 ID `ou_3wK_S-XE`、`Cy51MfGyGvU`、`zC6KtAtjd1Q`、`rv4w-oFrs6c`、`qraveMSLoxE`、`6bPzngQOkWI`、`OLet0oydNxg`、`u7bZRslW6KM`、`Q_7HvF56Ptg`、`lZJHaOoXdsk`。
- 原生第 2 批检索 `pelvic health bladder habits women bladder diary NHS short`。作品 ID `bI9poAPh8k8`、`C5XsiVNnHdQ`、`B_rN5_aG7G0`、`14OSCEA0Fgk`、`Zf-NDYX22Io`、`rrwCzScNyvY`、`1d1R1vSMn-M`、`eqquWN0Em_Q`、`R0USCvIsIE0`、`2Qm1sjYUNaQ`。
- 原生第 3 批检索 `relationship repair communication trust Gottman healthy relationships`。作品 ID `qKAJzYxR2pM`、`mlpV7mzGfIE`、`SqPvgDYmJnY`、`1xBCYkvoMAg`、`nQ5DYlbi9y8`、`_ci6R4kAvnE`、`rgWnadSi91s`、`JDh86zOJZig`、`DVXOts8A1bk`、`ZDGmibXRIZQ`。
- 原生第 4 批检索 `women stress exercise benefits mental health Ted Ed science`。作品 ID `BHY0FxzoKZE`、`hmFQqjMF_f0`、`WuyPuH9ojCE`、`_8kV4FHSdNA`、`v-t1Z5-oPtU`、`7c-OXc6H7us`、`Nz9eAaXRzGg`、`Gg6ct9N1vfQ`、`RcGyVTAoXEU`、`eEWa7cpiyD8`。
- 原生第 5 批检索 `women leaders self compassion saying no TED work boundaries`。作品 ID `rtsHUeKnkC8`、`F2Zm1yx0Doo`、`IvtZBUSplr4`、`OAwXbarhjqA`、`Ng1Idij5qq0`、`PyxxjaEDOIY`、`iI3W3OEkwu8`、`4SCrXqbhmCY`、`DYpmewVFACM`、`d_J7Zho0ZeM`。
- 发布者补充检索覆盖运动与骨骼、压力及情绪、亲密关系与修复、女性生殖健康与成长、管理协作与谈判。通过 TED 与 TED-Ed 的正式作品名和讲者复核。Mayo Clinic、NHS 及 Gottman 搜索结果先作发现。Gottman 的正式 TED 同集稿另行核读。未把未核对的视频频道列入正式对标。
- 发布者发现作品 ID `2tM1LFFxeKg`、`WuyPuH9ojCE`、`hmFQqjMF_f0`、`v-t1Z5-oPtU`、`kOVdiDUlNsg`、`q-ApAdEOm5s`、`ZTqYEqDbtyU`、`V_-DusYDf64`、`ON4iy8hq2hM`、`Vyn_xLrtZaY`、`w4OPtFCs_fw`、`NOaeKRft-gc`、`ayzN5f3qN8g`、`ysRvYxznrq4`、`DAh03-aOVLM`、`kXGuWtR5ulg`、`5SpaXqAQ4Wo`、`9-5SMpg7Q0k`、`0gks6ceq4eQ`、`oITW0XsZd3o`、`NDQ1Mi5I4rg`、`X7j8F16eSqs`、`DYpmewVFACM`、`BHY0FxzoKZE`、`1Zh045t0xcE`、`GASaqPv0t0g`、`hrISPUpa3sc`、`nBN9zG1JNPg`、`KO6bbZOc2B4`、`Fcm-mAwPkxg`、`mWr2KmHrt-0`、`wLF7ocNYpR8`、`U_8WDQhHT9A`、`M-F_k2B-qg8`、`UGdLvGbpehQ`、`kryWR7QNBkc`、`FVzHBWoIGEw`、`QijH4UAqGD8`、`qWNae7vYK6s`。
- 跨日复遇 21 项，沿用历史编号。`zC6KtAtjd1Q`（YTR-20261218-01/A18）、`rv4w-oFrs6c`（YTR-20261216-01/A18）、`6bPzngQOkWI`（YTR-20261214-01/B03）、`Q_7HvF56Ptg`（YTR-20261217-01/A14）、`BHY0FxzoKZE`（YTR-20261212-01/B13）、`hmFQqjMF_f0`（YTR-20261215-01/U09）、`WuyPuH9ojCE`（YTR-20261230-01/A14）、`_8kV4FHSdNA`（YTR-20261229-01/A04）、`v-t1Z5-oPtU`（YTR-20261212-01/A15）、`RcGyVTAoXEU`（YTR-20261211-01/B16）、`eEWa7cpiyD8`（YTR-20261216-01/A03）、`rtsHUeKnkC8`（YTR-20261230-01/B02）、`4SCrXqbhmCY`（YTR-20261230-01/A11）、`2tM1LFFxeKg`（YTR-20261215-01/U08）、`kOVdiDUlNsg`（YTR-20261215-01/U10）、`NOaeKRft-gc`（YTR-20261216-01/A01）、`ayzN5f3qN8g`（YTR-20261216-01/A02）、`ysRvYxznrq4`（YTR-20261211-01/B17）、`NDQ1Mi5I4rg`（YTR-20261211-01/B09）、`hrISPUpa3sc`（YTR-20261228-01/A04）、`QijH4UAqGD8`（YTR-20261212-01/19）。
- 完整核读后排除 1 项。Gretchen Carlson 的职场倡议为特定时期与法域材料，本轮未复核制度依据和适用范围，只保留发现入口。 [作品](https://www.youtube.com/watch?v=qWNae7vYK6s) · [同集稿](https://www.ted.com/talks/gretchen_carlson_how_we_can_end_sexual_harassment_at_work?view=transcript)
- 4 个已打开但未取得正文的发布者页面对应 `ZTqYEqDbtyU`、`U_8WDQhHT9A`、`FVzHBWoIGEw`、`mWr2KmHrt-0`。不计有效。搜索中只见题名、描述、剪辑或同集未证的条目亦不计有效。

## 有效候选索引

| 编号 | 发布者原题 | 中文释义 | 类型 | 题域 | 阅读详情 |
|---|---|---|---|---|---|
| A01 | The best way to apologize (according to science) | 怎样道歉更能修复关系 | A 普通短视频 | 关系修复 | [详情](#a01) |
| A02 | What is vaginal discharge, and what does it say about your health? | 阴道分泌物及其健康信号 | A 普通短视频 | 女性全生命周期健康 | [详情](#a02) |
| A03 | How to make smart decisions more easily | 怎样降低做明智决定的负担 | A 普通短视频 | 女性成长与日常决策 | [详情](#a03) |
| B01 | The difference between healthy and unhealthy love | 如何识别健康与不健康的关系 | B 专题长视频 | 亲密关系与边界 | [详情](#b01) |
| B02 | Forget the pecking order at work | 职场何以走出个人争先的排序 | B 专题长视频 | 女性创业与团队协作 | [详情](#b02) |
| B03 | The human skills we need in an unpredictable world | 不确定环境中需要的人类能力 | B 专题长视频 | 女性创业与组织韧性 | [详情](#b03) |
| A04 | A campaign for period positivity | 一场让月经得以被公开讨论的行动 | A 普通短视频 | 女性健康教育与污名 | [详情](#a04) |
| B04 | How to hack your brain when you're in pain | 影响疼痛体验的生理、恐惧和掌控感 | B 专题长视频 | 疼痛沟通与身体感受 | [详情](#b04) |
| B05 | 3 secrets of resilient people | 逆境中帮助自己继续生活的三个习惯 | B 专题长视频 | 女性成长与韧性 | [详情](#b05) |
| B06 | You aren't at the mercy of your emotions -- your brain creates them | 大脑怎样结合身体感觉和情境理解情绪 | B 专题长视频 | 身心感受与情绪辨识 | [详情](#b06) |
| B07 | 3 steps of anxiety overload — and how you can take back control | 焦虑过载的三个环节及应对思路 | B 专题长视频 | 身心感受与心理支持 | [详情](#b07) |
| B08 | 5 steps to remove yourself from drama at work | 缓解职场人际消耗的五步 | B 专题长视频 | 女性成长与职场边界 | [详情](#b08) |
| A05 | Why do our bodies age? | 身体为什么会衰老 | A 普通短视频 | 全生命周期健康 | [详情](#a05) |
| A06 | How to deal with rejection | 怎样理解被拒绝时的难受 | A 普通短视频 | 女性成长与关系觉察 | [详情](#a06) |
| B09 | Even healthy couples fight — the difference is how | 伴侣如何把争执变成理解对方的机会 | B 专题长视频 | 亲密关系与冲突修复 | [详情](#b09) |
| B10 | Say your truths and seek them in others | 说出自己的真实感受，也听见对方的真实 | B 专题长视频 | 女性成长与家庭关系 | [详情](#b10) |
| A07 | What successful negotiators do differently | 有效协商如何提出自己的请求 | A 普通短视频 | 女性成长与职场协商 | [详情](#a07) |
| B11 | How great leaders take on uncertainty | 领导者怎样带团队应对不确定 | B 专题长视频 | 女性创业与团队交付 | [详情](#b11) |
| A08 | Why healthy bones are about so much more than milk | 骨骼健康为何不只与牛奶有关 | A 普通短视频 | 骨骼健康与功能训练 | [详情](#a08) |
| B12 | The routines, rituals and boundaries we need in stressful times | 压力时期的日常安排、仪式与边界 | B 专题长视频 | 女性成长与角色边界 | [详情](#b12) |

## 逐条核读

<a id="a01"></a>

### A01｜The best way to apologize (according to science)

怎样道歉更能修复关系。讲者及发布者 TED-Ed。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:06–04:20 段末。发布者页面公示时长 04:45。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=q-ApAdEOm5s) · [发布者同集稿](https://www.ted.com/talks/ted_ed_the_best_way_to_apologize_according_to_science?view=transcript)
- 结构观察。用误拿共享冰淇淋和没有赴约区分无意失误与主动改变计划，再把承认责任、理解对方受损及后续补救放在同一条线上。
- IP 适配。适配成年女性沟通。真实发生、实际影响与可验证补救可各用一个提问。
- 证据边界。一般沟通教育。原谅与关系恢复取决于双方及情境。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="a02"></a>

### A02｜What is vaginal discharge, and what does it say about your health?

阴道分泌物及其健康信号。讲者及发布者 Elizabeth Micks · TED-Ed。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:07–04:40 段末。发布者页面公示时长 05:51。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=DAh03-aOVLM) · [发布者同集稿](https://www.ted.com/talks/elizabeth_micks_what_is_vaginal_discharge_and_what_does_it_say_about_your_health?view=transcript)
- 结构观察。先解释分泌物的保护作用，再按月经周期、妊娠、激素使用和绝经说明变化，结尾从个人平时状态的改变引出需要专业评估的情形。
- IP 适配。适配私密健康科普，先建立个体观察基线，再讨论变化。
- 证据边界。作者科普，禁用外观单点判断感染，临床依据须另核。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="a03"></a>

### A03｜How to make smart decisions more easily

怎样降低做明智决定的负担。讲者及发布者 TED-Ed。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:08–04:06 段末。发布者页面公示时长 04:57。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=X7j8F16eSqs) · [发布者同集稿](https://www.ted.com/talks/ted_ed_how_to_make_smart_decisions_more_easily?view=transcript)
- 结构观察。从假释决策的时段观察引出决策疲劳，以早餐和紧急换车对照复杂度、意外性和时间压力，最后回到如何把轻重不同的决定分配到不同时段。
- IP 适配。适配女性创业者一天的决策排布。可拆分制度性负荷与个人可调环节。
- 证据边界。假释观察和解释属作者所引研究，时间、机制与因果需另核。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b01"></a>

### B01｜The difference between healthy and unhealthy love

如何识别健康与不健康的关系。讲者及发布者 Katie Hood · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–11:59 段末。发布者页面公示时长 12:04。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=ON4iy8hq2hM) · [发布者同集稿](https://www.ted.com/talks/katie_hood_the_difference_between_healthy_and_unhealthy_love?view=transcript)
- 结构观察。用简短场景逐项区分关系推进压力、失去支持网络、过度监控、贬损和反复失控，最后用家庭对话展示怎样为感受和边界找到语言。
- IP 适配。适配关系觉察。可借鉴从具体行为到当事人感受与支持资源的次序。
- 证据边界。公众教育。涉及威胁及安全时避免把一般协商方法当处置建议，保留专业转介。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b02"></a>

### B02｜Forget the pecking order at work

职场何以走出个人争先的排序。讲者及发布者 Margaret Heffernan · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–15:29 段末。发布者页面公示时长 15:37。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=Vyn_xLrtZaY) · [发布者同集稿](https://www.ted.com/talks/margaret_heffernan_forget_the_pecking_order_at_work?view=transcript)
- 结构观察。先用群体生产案例制造反差，再交代团队研究中的发言机会和相互感知，连到企业求助文化、人际信任和主管为成员共同思考创造条件。
- IP 适配。适配女性管理者复盘团队配合。可观察发言机会与请教成本。
- 证据边界。演讲中的实验、公司引述和机制并非本轮独立复核，不作组织收益承诺。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b03"></a>

### B03｜The human skills we need in an unpredictable world

不确定环境中需要的人类能力。讲者及发布者 Margaret Heffernan · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–15:37 段末。发布者页面公示时长 15:43。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=w4OPtFCs_fw) · [发布者同集稿](https://www.ted.com/talks/margaret_heffernan_the_human_skills_we_need_in_an_unpredictable_world?view=transcript)
- 结构观察。由超市任务分配遇到例外起笔，转向为未知情况保留余量，用彼此不同的护理及消防试验说明情境差异，再以危机中同事关系收束。
- IP 适配。适配创业团队讨论流程效率、现场判断和小规模试验。
- 证据边界。跨行业案例仅用于理解结构。所述医疗改善及财务案例不作结论外推。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="a04"></a>

### A04｜A campaign for period positivity

一场让月经得以被公开讨论的行动。讲者及发布者 Ananya Grover · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–08:54 段末。发布者页面公示时长 08:59。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=kXGuWtR5ulg) · [发布者同集稿](https://www.ted.com/talks/ananya_grover_a_campaign_for_period_positivity?view=transcript)
- 结构观察。从月经用品在教室里必须隐藏的日常开场，展开卫生资源及知识匮乏，再用课堂活动、男性志愿者和物资支持呈现多入口干预。
- IP 适配。适配女性健康教育的开放提问和资源设计。
- 证据边界。倡议者案例，规模与卫生数据未独立核验。活动不能当作针对疼痛的临床建议。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b04"></a>

### B04｜How to hack your brain when you're in pain

影响疼痛体验的生理、恐惧和掌控感。讲者及发布者 Amy Baxter · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:03–16:12，含问答至结尾。发布者页面公示时长 16:15。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=5SpaXqAQ4Wo) · [发布者同集稿](https://www.ted.com/talks/amy_baxter_how_to_hack_your_brain_when_you_re_in_pain?view=transcript)
- 结构观察。从把零痛定为目标的历史切入，讲解作者提出的三个视角及其设备研究，再在问答区分疼痛强度和对生活的影响。
- IP 适配。适配把疼痛强度与日常受限分别询问的表达结构。
- 证据边界。作者有设备研发利益关系，操作、用药、急慢性痛和设备效果需独立核验。本轮仅保留表达观察。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b05"></a>

### B05｜3 secrets of resilient people

逆境中帮助自己继续生活的三个习惯。讲者及发布者 Lucy Hone · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–15:52 段末。发布者页面公示时长 15:56。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=9-5SMpg7Q0k) · [发布者同集稿](https://www.ted.com/talks/lucy_hone_3_secrets_of_resilient_people?view=transcript)
- 结构观察。简述自己从研究者转为需要支持的人，依次谈承认逆境、分配注意力、判断当前行动是否对自己有帮助，结尾说明哀伤和生活能够并存。
- IP 适配。适配基础倾听与自我觉察。保留由当事人决定节奏的空间。
- 证据边界。经验演讲结合研究转述。无哀伤时限，也不套临床方案。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b06"></a>

### B06｜You aren't at the mercy of your emotions -- your brain creates them

大脑怎样结合身体感觉和情境理解情绪。讲者及发布者 Lisa Feldman Barrett · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–18:14 段末。发布者页面公示时长 18:19。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=0gks6ceq4eQ) · [发布者同集稿](https://www.ted.com/talks/lisa_feldman_barrett_you_aren_t_at_the_mercy_of_your_emotions_your_brain_creates_them?view=transcript)
- 结构观察。用图像辨认解释过去经验如何塑造感知，再比较同一种胃部感受在店里和候诊场景中的意义，从而分开感受、情境及解释。
- IP 适配。适配身心觉察练习中的开放式辨认。
- 证据边界。属于讲者研究框架，避免声称一种理论能覆盖所有情绪，更不能替代心理或医疗评估。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b07"></a>

### B07｜3 steps of anxiety overload — and how you can take back control

焦虑过载的三个环节及应对思路。讲者及发布者 Lisa Damour · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–21:03，含问答至结尾。发布者页面公示时长 21:08。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=oITW0XsZd3o) · [发布者同集稿](https://www.ted.com/talks/lisa_damour_3_steps_of_anxiety_overload_and_how_you_can_take_back_control?view=transcript)
- 结构观察。将身体唤醒、给感觉命名和灾难化判断拆开。问答又说明回避为何自我强化，并区分暂时焦虑和应寻专业支持的情形。
- IP 适配。适配倾听服务中的感受澄清和转介边界。
- 证据边界。涉及青少年及临床情境，只作为研究观察。呼吸和暴露示例不作为训练或自助治疗建议。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b08"></a>

### B08｜5 steps to remove yourself from drama at work

缓解职场人际消耗的五步。讲者及发布者 Anastasia Penright · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–13:52 段末。发布者页面公示时长 13:56。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=DYpmewVFACM) · [发布者同集稿](https://www.ted.com/talks/anastasia_penright_5_steps_to_remove_yourself_from_drama_at_work?view=transcript)
- 结构观察。把一再出现的协作冲突分成回看自己的行为、回到事实、找可信的人梳理情绪、换一种沟通渠道，以及合适时结束消耗性的对话。
- IP 适配。适配女性创业者及职场人。可借鉴区分假设、事实和下一步动作。
- 证据边界。个人经验分享。严重冲突或权力失衡需要适当的组织与专业处理。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="a05"></a>

### A05｜Why do our bodies age?

身体为什么会衰老。讲者及发布者 Monica Menesini · TED-Ed。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:06 单一时间标记，核读至最终提问。发布者页面公示时长 04:54。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=GASaqPv0t0g) · [发布者同集稿](https://www.ted.com/talks/monica_menesini_why_do_our_bodies_age?view=transcript)
- 结构观察。从最长寿纪录引出定义难题，再分 DNA 损伤、细胞再生下降和细胞功能变化解释研究框架，最后把未知留成开放问题。
- IP 适配。适配长寿健康的分层解释，避免给年龄贴标签。
- 证据边界。材料采用当时的衰老框架。寿命上限、机制和潜在干预不可当作已证事实，专业内容另核。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="a06"></a>

### A06｜How to deal with rejection

怎样理解被拒绝时的难受。讲者及发布者 TED-Ed。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:07–04:26 段末。发布者页面公示时长 04:51。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=KO6bbZOc2B4) · [发布者同集稿](https://www.ted.com/talks/ted_ed_how_to_deal_with_rejection?view=transcript)
- 结构观察。区分社会联结遭拒和一般受挫，再问关系重要性、对方真实行为和自己的解读，最后回到既有的支持关系。
- IP 适配。适配女性成长和情绪陪伴。可借鉴由感受到事实的提问顺序。
- 证据边界。脑成像关联和演化解释有各自边界，不能据此判断个人心理状态。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b09"></a>

### B09｜Even healthy couples fight — the difference is how

伴侣如何把争执变成理解对方的机会。讲者及发布者 Julie and John Gottman · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–17:10 段末。发布者页面公示时长 17:15。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=nBN9zG1JNPg) · [发布者同集稿](https://www.ted.com/talks/julie_and_john_gottman_even_healthy_couples_fight_the_difference_is_how?view=transcript)
- 结构观察。从实验室如何观察伴侣互动说起，解释令对话恶化的反应、暂停与回谈安排，再经是否养宠物的例子追问表面分歧背后的生活期待。
- IP 适配。适配关系议题的倾听和正面需求表达。
- 证据边界。讲者引用部分未发表研究。现场百分比、预测和效果不作一般承诺，安全风险不套用常规沟通。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b10"></a>

### B10｜Say your truths and seek them in others

说出自己的真实感受，也听见对方的真实。讲者及发布者 Elizabeth Lesser · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–15:29 段末。发布者页面公示时长 15:35。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=Fcm-mAwPkxg) · [发布者同集稿](https://www.ted.com/talks/elizabeth_lesser_say_your_truths_and_seek_them_in_others?view=transcript)
- 结构观察。把早年助产经验作为引子，经家庭危机转入在支持下松动彼此的旧解释，最后把坦诚和寻求对方视角落到日常关系。
- IP 适配。适配家庭沟通、陪伴与自我表达的叙事研究。
- 证据边界。仅提炼表达结构。讲者的身体与临床叙述为个人故事，隐喻不作病理和疗效依据。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="a07"></a>

### A07｜What successful negotiators do differently

有效协商如何提出自己的请求。讲者及发布者 Kathryn Valentine · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–08:00 段末。发布者页面公示时长 08:02。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=kryWR7QNBkc) · [发布者同集稿](https://www.ted.com/talks/kathryn_valentine_what_successful_negotiators_do_differently?view=transcript)
- 结构观察。由求职协商受挫引入情境偏差，再把已有贡献、共同目标、具体诉求和协作提问依次展开，用晋升和时间安排两个例子说明。
- IP 适配。适配女性管理者谈资源、角色及支持。可借鉴把个人需求放入可讨论的场景。
- 证据边界。个案与研究转述不可据此保证升职、协商成功或免于偏见。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b11"></a>

### B11｜How great leaders take on uncertainty

领导者怎样带团队应对不确定。讲者及发布者 Anjali Sud and Stephanie Mehta · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–23:14 访谈结尾。发布者页面公示时长 23:15。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=UGdLvGbpehQ) · [发布者同集稿](https://www.ted.com/talks/anjali_sud_and_stephanie_mehta_how_great_leaders_take_on_uncertainty?view=transcript)
- 结构观察。从跨地域团队面对不确定的困难开始，谈沟通中补足语境、公开讨论暂未解决的问题、分群听取意见、交接经验和工作负荷的优先级。
- IP 适配。适配女性创业与教练梯队管理。值得比较即时反馈和团队问答的组织方式。
- 证据边界。管理访谈及企业内部经验，未独立核实结果，远程组织设想不能直接推广。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="a08"></a>

### A08｜Why healthy bones are about so much more than milk

骨骼健康为何不只与牛奶有关。讲者及发布者 Jen Gunter · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:00–02:57 段末。发布者页面公示时长 03:35。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=1Zh045t0xcE) · [发布者同集稿](https://www.ted.com/talks/jen_gunter_why_healthy_bones_are_about_so_much_more_than_milk?view=transcript)
- 结构观察。从常见饮食印象切入，介绍骨组织与重塑，再把营养、骨承受负荷和肌力平衡纳入同一张图，结尾回到跌倒风险。
- IP 适配。适配长寿健康和训练教育。借鉴从骨骼本身引出各类观察维度的顺序。
- 证据边界。不据此制定补充剂或运动处方。骨折风险、营养与训练适应需专业核验。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。

<a id="b12"></a>

### B12｜The routines, rituals and boundaries we need in stressful times

压力时期的日常安排、仪式与边界。讲者及发布者 Esther Perel · TED。观察时间 2027-01-02T03:14:05+08:00（本轮汇总时间）。

- 正文范围为 发布者正式英文逐字稿 00:04–15:21 访谈结尾。发布者页面公示时长 15:25。未核读 YouTube 影音或原生字幕。 同集依据为作品题名、讲者或节目身份及官方发布说明与稿件对应。片头或剪辑差异未核验。 [YouTube 作品](https://www.youtube.com/watch?v=wLF7ocNYpR8) · [发布者同集稿](https://www.ted.com/talks/esther_perel_the_routines_rituals_and_boundaries_we_need_in_stressful_times?view=transcript)
- 结构观察。拆开笼统的压力感，再以工作和照护落在同一空间的例子区分日常安排、角色切换和边界，最后谈团队如何互相了解处境。
- IP 适配。适配成年女性多角色场景和小团队沟通，可借鉴身体、空间和时间上的换场提示。
- 证据边界。疫情语境中的访谈。效果未由本轮验证，不作为心理治疗建议。
- 表现与当期目标。播放、点赞、评论数均空。原生发布日期空。可比基线空，分级未评。当期排序目标空。仅学习观察。
- 五门槛。来源通过研究用途，原生日期待补。方向通过，见 IP 场景。可靠回答待补证，见上述限制。原创制作待补证，未核制作授权。公开研究记录通过伦理筛查。
