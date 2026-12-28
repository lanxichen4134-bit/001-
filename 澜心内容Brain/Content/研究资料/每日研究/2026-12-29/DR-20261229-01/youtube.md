# 2026-12-29 YouTube 后台研究

- 运行 DR-20261229-01。规则所在提交 `284df2b4a8ed5b4e7309e64979504733e97c0def`。当前 Work Chrome 的 YouTube 首页与站内检索可用并显示 Sign in，进入公开作品页触发 “Sign in to confirm you’re not a bot”。已在阻断页面登记，随后读取公开发布者同集正文。 [出现验证的作品页](https://www.youtube.com/watch?v=R4co4dyTrj0)
- 题域来自 Brain。包括身体活动与女性力量、压力睡眠与生殖健康基础、关系对话与成年友谊、女性成长和职业边界。既有来源中核对 TED、TED-Ed、TEDx Talks。用于识别原作品的公开索引不是正文或当次播放数据。核对讲者、标题、节目及发布标识后才读同集稿。观察时段 约 02:58–03:07（北京时间，原生页及发布者核读，与小红书交错进行）。
- 发现以显式登记的 64 个原生 ID 为分母（站内首批 6、第一轮发布者与 YouTube 配对首条索引 32、运动睡眠短课补充 13、成长与对话补充 13）。64 个本次 ID 各异。对 19 个历史清单中的 685 条记录去重，去除 12 个历史 ID，剩 52 个当日发现 ID。实际打开 35 个作品或发布者正文页（34 个发布者页及 1 个原生作品页）。
- 完整核读并有效 20 条（普通短视频 A 13、专题演讲或访谈 B 7、Shorts 0）。原生指标 0 条，基线 0 条，分级 0/20，距 20 条差 0。对能够核读的项目记录全部正文句段。时间戳止于页面的最后一个可定位段落，片长是 TED 页面字段。没有独立收看音画。未设本轮优先目标。

| 批次 | 检索词或对应题域 | 做法 |
| --- | --- | --- |
| 原生接入 | women midlife strength balance exercise | 浏览普通视频结果，实开一条记录验证限制 |
| 发布者首轮 | working mothers、adult friendship、constructive conversations、midlife strength、burnout、body image | 检索 TED/TEDx 作品页，匹配公开 YouTube ID，与历史清单去重 |
| 运动睡眠补充 | muscle fatigue、posture、practice effectively、yoga、naps、sleep schedule、insomnia、procrastination、hormones | 核对 TED-Ed 普通视频，读全英文同集稿 |
| 职业与沟通补充 | collaboration overload、remote work burnout、habit change、navigating change、caregiving、disagreement | 补读 TED、TED-Ed、The Way We Work 的同集稿 |

## 排除记录

- 历史重复 12 个，沿用原编号。-k0p-DYYZKU → YTR-20261213-01/B09；fD27hWT4ix0 → YTR-20261215-01/U11；kOVdiDUlNsg → YTR-20261215-01/U10；Pba4OZjn3cY → YTR-20261216-01/B11；QijH4UAqGD8 → YTR-20261212-01/19；awhOrqGb-TU → YTR-20261228-01/A03；I2s4msDXNgw → YTR-20261214-01/A17；g1pb2aK2we4 → YTR-20261228-01/A05；idrbwnWLJ7w → YTR-20261228-01/A11；ngjMB3Cq8tk → YTR-20261228-01/A10；WknzP23-y_Y → YTR-20261228-01/A02；RcGyVTAoXEU → YTR-20261211-01/B16。
- 其余 32 个未入池，其中 14 个打开发布者页后未取得完整正式逐字稿，1 个原生页受验证，3 个首条检索返回其他作品或讲者，14 个停在发现或未完成正文匹配或核读。
- 发布者页未取得完整稿的讲者或节目。Dana Sumpter、Andrea Bircher、Andrea Jansen、Will Young 与 Christopher Sweeney。Bonnie Tsui、Cynthia Thurlow、Stacy London。Saundra Dalton-Smith、Christina Guthier、Michelle Elman、Bethany Meyers、Lizzie Braicks-Rinker、Catherine Walker。Irene Mora。
- 三个匹配失败的索引 ID 为 `RbNyu-SKIqk`、`hg3umXU_qWc`、`rcco8hHixYw`。未拿搜索的相对发布日期、播放数或 TED 网站播放量代填 YouTube 当期值。

## 候选总表

| 编号 | 题名释义 | 讲者或出品方 | 题域 | 路线 |
| --- | --- | --- | --- | --- |
| [YTR-20261229-01/A01](#a01) | 肌肉为什么会疲劳 | Christian Moro | 身体｜运动疲劳 | A |
| [YTR-20261229-01/A02](#a02) | 良好体态有哪些作用 | Murat Dalkilinç | 身体｜体态与久坐 | A |
| [YTR-20261229-01/A03](#a03) | 怎样更有效地练习一项技能 | Annie Bosler、Don Greene | 身体｜动作学习 | A |
| [YTR-20261229-01/A04](#a04) | 瑜伽对身体和大脑有什么影响 | Krishna Sudhir | 身体｜瑜伽与科学表达 | A |
| [YTR-20261229-01/A05](#a05) | 午睡多久比较合适 | Sara C. Mednick | 身心｜午睡与恢复 | A |
| [YTR-20261229-01/A06](#a06) | 能改变自己的睡眠作息吗 | TED-Ed | 身心｜睡眠作息 | A |
| [YTR-20261229-01/A07](#a07) | 能同时清醒和睡着吗 | Masako Tamaki | 身心｜睡眠陌生环境 | A |
| [YTR-20261229-01/A08](#a08) | 失眠为什么会反复 | Dan Kwartler | 身心｜睡眠困扰 | A |
| [YTR-20261229-01/A09](#a09) | 明知不好受，为什么仍会拖延 | TED-Ed | 成长｜压力与行动 | A |
| [YTR-20261229-01/A10](#a10) | 激素在身体里怎样起作用 | Emma Bryce | 女性健康｜内分泌基础 | A |
| [YTR-20261229-01/A11](#a11) | 为什么习惯很难改 | TED-Ed | 成长｜行为与训练坚持 | A |
| [YTR-20261229-01/A12](#a12) | 如何团队协作又不让自己耗竭 | Rob Cross | 成长｜工作边界 | A |
| [YTR-20261229-01/A13](#a13) | 远程工作精力边界的三个做法 | Morra Aarons-Mele | 成长｜远程工作与恢复 | A |
| [YTR-20261229-01/B01](#b01) | 成年后如何交到并维持朋友 | Sheridan Voysey | 关系｜成年友谊 | B |
| [YTR-20261229-01/B02](#b02) | 亲密友谊的三个要素 | Shasta Nelson | 关系｜被看见与表达需要 | B |
| [YTR-20261229-01/B03](#b03) | 如何开展有建设性的对话 | Julia Dhar | 关系｜有分歧时的对话 | B |
| [YTR-20261229-01/B04](#b04) | 敢于提出有建设性的异议 | Margaret Heffernan | 关系｜异议与共同判断 | B |
| [YTR-20261229-01/B05](#b05) | 女性力量训练的价值和常见顾虑 | Jaime Seeman | 女性健康｜力量与身体形象 | B |
| [YTR-20261229-01/B06](#b06) | 谈耗竭时为什么要看见相互支持 | Emily Nagoski、Amelia Nagoski | 身心｜压力源与支持 | B |
| [YTR-20261229-01/B07](#b07) | 在变化中怎样找到行动的抓手 | Kristy Ellmer | 成长｜职业转变与承载能力 | B |

## 候选研究详情

<a id="a01"></a>

### YTR-20261229-01/A01｜肌肉为什么会疲劳

- 原题 **The surprising reason our muscles get tired**。讲者 Christian Moro。发布标识 TED-Ed。原生 ID `rLsimrBoYXc`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=rLsimrBoYXc)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:06 起至最后时间段 03:34 的结尾。发布者页面标注片长 4:12。 [发布者正式逐字稿](https://www.ted.com/talks/christian_moro_the_surprising_reason_our_muscles_get_tired?view=transcript)
- 正文结构。以同样重量越举越难开场，拆解神经信号到肌肉收缩，最后回到休息和训练后的差别。
- IP 观察。适合运动入门者理解同一负荷何时变得吃力。可学从熟悉动作进入身体机制的讲法。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。稿件提供简化的生理模型。不能把单一机制讲成解释所有疲劳的诊断，也不推导补剂或训练处方。

<a id="a02"></a>

### YTR-20261229-01/A02｜良好体态有哪些作用

- 原题 **The benefits of good posture**。讲者 Murat Dalkilinç。发布标识 TED-Ed。原生 ID `OyK0oE5rwFY`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=OyK0oE5rwFY)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:07 起至说话结尾（页面仅显示起点时间戳）。发布者页面标注片长 4:11。 [发布者正式逐字稿](https://www.ted.com/talks/murat_dalkilinc_the_benefits_of_good_posture?view=transcript)
- 正文结构。由长辈提醒站直切入，通过坐姿、脊柱和负重逐层解释，结尾把重点放回环境与定时变化姿势。
- IP 观察。适合久坐女性。可学把手机、工位和提重物放进同一个生活场景。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。体态与疼痛的关联不宜说成简单因果。旧稿里的理想排列示意不可当作诊断标准。

<a id="a03"></a>

### YTR-20261229-01/A03｜怎样更有效地练习一项技能

- 原题 **How to practice effectively...for just about anything**。讲者 Annie Bosler、Don Greene。发布标识 TED-Ed。原生 ID `f2O6mQkFiiw`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=f2O6mQkFiiw)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:07 起至说话结尾（页面仅显示起点时间戳）。发布者页面标注片长 4:35。 [发布者正式逐字稿](https://www.ted.com/talks/annie_bosler_and_don_greene_how_to_practice_effectively_for_just_about_anything?view=transcript)
- 正文结构。以舞蹈、音乐和投球举例，提出反复练习的神经机制假设，接着拆成慢练、减少干扰、分段和动作想象。
- IP 观察。适合动作带练的课程节奏研究。可学把练习质量拆成容易观察的几个要素。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。髓鞘机制含动物实验线索，篮球样本也不等于盆底训练证据。练习时长或动作剂量需要另核。

<a id="a04"></a>

### YTR-20261229-01/A04｜瑜伽对身体和大脑有什么影响

- 原题 **What yoga does to your body and brain**。讲者 Krishna Sudhir。发布标识 TED-Ed。原生 ID `_8kV4FHSdNA`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=_8kV4FHSdNA)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:06 起至最后时间段 05:12 的结尾。发布者页面标注片长 5:36。 [发布者正式逐字稿](https://www.ted.com/talks/krishna_sudhir_what_yoga_does_to_your_body_and_brain?view=transcript)
- 正文结构。由历史和体式、呼吸、专注三部分过渡到研究设计，再分别讨论体能、身体状况和心理效果的证据边界。
- IP 观察。适合身体训练与放松内容。可学先交代干预由哪些部分构成，再讲证据强弱。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。样本和对照存在限制。课程应用需按目标人群复核，不能把旧研究概述当作治疗承诺。

<a id="a05"></a>

### YTR-20261229-01/A05｜午睡多久比较合适

- 原题 **How long should your naps be?**。讲者 Sara C. Mednick。发布标识 TED-Ed。原生 ID `BN9yqF6Um98`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=BN9yqF6Um98)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:07 起至最后时间段 04:05 的结尾。发布者页面标注片长 4:43。 [发布者正式逐字稿](https://www.ted.com/talks/sara_c_mednick_how_long_should_your_naps_be?view=transcript)
- 正文结构。从午后困意开场，先解释睡眠阶段，再比较不同长度和时段，最后给出习惯性午睡者与不常午睡者的差异。
- IP 观察。适合工作与照护交叠的女性。可学先问期待恢复什么，再写不同情境。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。文稿中的时长是结构示例。不能由此确定某个个体的最佳午睡时长或失眠干预。

<a id="a06"></a>

### YTR-20261229-01/A06｜能改变自己的睡眠作息吗

- 原题 **Can you change your sleep schedule?**。讲者 TED-Ed。发布标识 TED-Ed。原生 ID `Amkg1cdDCpM`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=Amkg1cdDCpM)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:07 起至最后时间段 03:51 的结尾。发布者页面标注片长 4:17。 [发布者正式逐字稿](https://www.ted.com/talks/ted_ed_can_you_change_your_sleep_schedule?view=transcript)
- 正文结构。用早起者和夜猫子的并列日常引出昼夜节律，随后解释光照、习惯与偏好的互动，结尾回到休息是否充足。
- IP 观察。适合拆解晨练时间与睡眠偏好的冲突。可学先让对立的两种生活场景都被看见。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。动画为一般节律科普。轮班、慢性睡眠困扰及围绝经阶段的具体建议需另核专业证据。

<a id="a07"></a>

### YTR-20261229-01/A07｜能同时清醒和睡着吗

- 原题 **Can you be awake and asleep at the same time?**。讲者 Masako Tamaki。发布标识 TED-Ed。原生 ID `9-Ds0gA7pMs`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=9-Ds0gA7pMs)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:07 起至最后时间段 04:47 的结尾。发布者页面标注片长 5:02。 [发布者正式逐字稿](https://www.ted.com/talks/masako_tamaki_can_you_be_awake_and_asleep_at_the_same_time?view=transcript)
- 正文结构。先用海豚、海豹和鸟类建立非对称睡眠概念，再在后段转入人初次在实验室睡眠时的观测，回到出差体验。
- IP 观察。适配较间接。只学从跨物种例子回到普通生活的结构，关联出差或换环境缺休息。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。动物段与人的首夜效应不是同一强度的现象。不能把讲稿当作在家检测或解决失眠的方法。

<a id="a08"></a>

### YTR-20261229-01/A08｜失眠为什么会反复

- 原题 **What causes insomnia?**。讲者 Dan Kwartler。发布标识 TED-Ed。原生 ID `j5Sl8LyI7k8`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=j5Sl8LyI7k8)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:06 起至最后时间段 04:30 的结尾。发布者页面标注片长 4:48。 [发布者正式逐字稿](https://www.ted.com/talks/dan_kwartler_what_causes_insomnia?view=transcript)
- 正文结构。由偶发难眠的场景转入怕睡不着的循环，再区分压力、身体因素和作息偏移，结尾提醒维持节律。
- IP 观察。可学习用循环图示讲清担忧和睡眠体验的相互影响。适配持续负荷下的睡眠主题。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。老科普不作诊断。慢性失眠、作息障碍、用药及临床干预另按现行指南核实。

<a id="a09"></a>

### YTR-20261229-01/A09｜明知不好受，为什么仍会拖延

- 原题 **Why you procrastinate even when it feels bad**。讲者 TED-Ed。发布标识 TED-Ed。原生 ID `FWTNMzK9vG4`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=FWTNMzK9vG4)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:07 起至最后时间段 04:23 的结尾。发布者页面标注片长 5:26。 [发布者正式逐字稿](https://www.ted.com/talks/ted_ed_why_you_procrastinate_even_when_it_feels_bad?view=transcript)
- 正文结构。用临近交付却刷手机串起故事，区分重新排序和回避，解释短暂缓解如何形成循环，最后回到小步骤和自我体察。
- IP 观察。适合一人多职的创业女性。可学先辨行为目的，再讨论具体的启动阻力。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。动画中的脑区解释是简化模型。不能用一个行为标签判断个体的心理状态或病因。

<a id="a10"></a>

### YTR-20261229-01/A10｜激素在身体里怎样起作用

- 原题 **How do your hormones work?**。讲者 Emma Bryce。发布标识 TED-Ed。原生 ID `-SPRPkLoKp8`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=-SPRPkLoKp8)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:06 起至最后时间段 04:33 的结尾。发布者页面标注片长 4:45。 [发布者正式逐字稿](https://www.ted.com/talks/emma_bryce_how_do_your_hormones_work?view=transcript)
- 正文结构。用人体成长变化引出腺体、激素、受体三个层次，依次举甲状腺与青春期例子，结尾说明行为还受多种因素影响。
- IP 观察。可学习一张图把机制讲清，也适合为女性生命周期讨论准备概念。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。普通内分泌入门，没有围绝经治疗适应证或用药结论。临床问题需转现行指南和专业审核。

<a id="a11"></a>

### YTR-20261229-01/A11｜为什么习惯很难改

- 原题 **Why is it so hard to break a bad habit?**。讲者 TED-Ed。发布标识 TED-Ed。原生 ID `wr6fQ4KpbRM`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=wr6fQ4KpbRM)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:07 起至最后时间段 04:26 的结尾。发布者页面标注片长 4:43。 [发布者正式逐字稿](https://www.ted.com/talks/ted_ed_why_is_it_so_hard_to_break_a_bad_habit?view=transcript)
- 正文结构。从咬指甲例子进入情境、行为及回报，并用环境变化解释习惯何时松动，最后展示替代行为的例子。
- IP 观察。适配训练坚持与家庭日常。可学先观察开始动作的情境，再讨论怎样改变提示。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。习惯逆转训练涉及临床语境。练习坚持机制只用于研究讨论，不替个体制定干预。

<a id="a12"></a>

### YTR-20261229-01/A12｜如何团队协作又不让自己耗竭

- 原题 **How to be a team player — without burning out**。讲者 Rob Cross。发布标识 TED · The Way We Work。原生 ID `8goi3AD4RWo`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=8goi3AD4RWo)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:00 起至最后时间段 05:21 的结尾。发布者页面标注片长 5:36。 [发布者正式逐字稿](https://www.ted.com/talks/rob_cross_how_to_be_a_team_player_without_burning_out?view=transcript)
- 正文结构。先说明协作为何有价值，再拆解乐于帮忙、追求完成感和担心错过三个触发点，最后给出说清优先级、委派和按目标协作。
- IP 观察。适合带团队的女性创业者。可学先列现有承诺来讨论取舍，降低讨论变成性格评判的风险。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。作者研究的岗位与时期有限，不能把讲稿统计套给中国团队或家务照护。

<a id="a13"></a>

### YTR-20261229-01/A13｜远程工作精力边界的三个做法

- 原题 **3 steps to stop remote work burnout**。讲者 Morra Aarons-Mele。发布标识 TED · The Way We Work。原生 ID `PZr142ka96k`。A｜普通短视频。发布时间留空。 [原作品](https://www.youtube.com/watch?v=PZr142ka96k)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:00 起至最后时间段 03:50 的结尾。发布者页面标注片长 4:09。 [发布者正式逐字稿](https://www.ted.com/talks/morra_aarons_mele_3_steps_to_stop_remote_work_burnout?view=transcript)
- 正文结构。由视频会议负荷进入，先谈一天中的过渡仪式，再讲节奏、空间和独处，最后转向管理者如何调整会议。
- IP 观察。适合同时承担线上工作和家庭事务的人。可学把个人做法与团队制度放进一条解释线。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。疫情初期远程语境和赞助标识已见。会议习惯的影响不能当作职业耗竭临床结论。

<a id="b01"></a>

### YTR-20261229-01/B01｜成年后如何交到并维持朋友

- 原题 **How to make friends (and keep them)**。讲者 Sheridan Voysey。发布标识 TED。原生 ID `1YlG1FeOqoQ`。B｜专题演讲或访谈。发布时间留空。 [原作品](https://www.youtube.com/watch?v=1YlG1FeOqoQ)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:00 起至最后时间段 12:54 的结尾。发布者页面标注片长 12:59。 [发布者正式逐字稿](https://www.ted.com/talks/sheridan_voysey_how_to_make_friends_and_keep_them?view=transcript)
- 正文结构。用深夜谁能接电话的设问组织全文，谈迁移、繁忙和忽略三个障碍，最后用持续照护转为双向友谊的例子回扣。
- IP 观察。适合工作与照护挤压社交时间的受众。可学用明确的互相支持行为区分人脉与关系。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。友谊投入时间和健康数据是讲者援引的研究，不能当作个人社交指标或临床因果。

<a id="b02"></a>

### YTR-20261229-01/B02｜亲密友谊的三个要素

- 原题 **Frientimacy: the 3 requirements of all healthy friendships**。讲者 Shasta Nelson。发布标识 TEDx Talks · TEDxLaSierraUniversity。原生 ID `hmJyWreER7A`。B｜专题演讲或访谈。发布时间留空。 [原作品](https://www.youtube.com/watch?v=hmJyWreER7A)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:00 起至说话结尾（页面仅显示起点时间戳）。发布者页面标注片长 16:24。 [发布者正式逐字稿](https://www.ted.com/talks/shasta_nelson_frientimacy_the_3_requirements_of_all_healthy_friendships?view=transcript)
- 正文结构。从朋友聚会中未轮到自己发言的经历切入，拆解正向互动、持续联系与自我表达，再回到聚会重审自己的需要。
- IP 观察。适合研究熟人很多仍感觉疏离的表达。可学用事件开场，用同一事件的另一种理解收尾。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。三要素属于讲者模型。未经本轮核验的互动比例及跨健康风险类比不作为结论。

<a id="b03"></a>

### YTR-20261229-01/B03｜如何开展有建设性的对话

- 原题 **How to have constructive conversations**。讲者 Julia Dhar。发布标识 TED。原生 ID `BFZtNN6eNvQ`。B｜专题演讲或访谈。发布时间留空。 [原作品](https://www.youtube.com/watch?v=BFZtNN6eNvQ)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:04 起至最后时间段 10:28 的结尾。发布者页面标注片长 10:30。 [发布者正式逐字稿](https://www.ted.com/talks/julia_dhar_how_to_have_constructive_conversations?view=transcript)
- 正文结构。从父亲访问不同立场的人开始，讨论以好奇心理解、让观点随交流发展、寻找共同目的三个环节，最后回扣原场景。
- IP 观察。可作为伴侣与团队谈话结构参考。可学区分理解对方和决定接下来怎么做。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。示例来自辩论、谈判和公共议题。高冲突或关系安全受威胁时不照搬。

<a id="b04"></a>

### YTR-20261229-01/B04｜敢于提出有建设性的异议

- 原题 **Dare to disagree**。讲者 Margaret Heffernan。发布标识 TED。原生 ID `PY_kd46RfVE`。B｜专题演讲或访谈。发布时间留空。 [原作品](https://www.youtube.com/watch?v=PY_kd46RfVE)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:03 起至最后时间段 12:25 的结尾。发布者页面标注片长 12:39。 [发布者正式逐字稿](https://www.ted.com/talks/margaret_heffernan_dare_to_disagree?view=transcript)
- 正文结构。先讲流行病学研究者和统计伙伴怎样主动找反证，再接企业内员工提出安全疑虑，最后谈团队如何练习发言。
- IP 观察。适合团队复盘与合作决策。可学把检验观点与评判当事人分开。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。讲座中的医疗案例是历史叙事，只借鉴协作结构。公共风险或护理决策须另核专业依据。

<a id="b05"></a>

### YTR-20261229-01/B05｜女性力量训练的价值和常见顾虑

- 原题 **The wonder of weightlifting**。讲者 Jaime Seeman。发布标识 TED。原生 ID `dJIw-hljICY`。B｜专题演讲或访谈。发布时间留空。 [原作品](https://www.youtube.com/watch?v=dJIw-hljICY)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:04 起至最后时间段 10:17 的结尾。发布者页面标注片长 10:23。 [发布者正式逐字稿](https://www.ted.com/talks/jaime_seeman_the_wonder_of_weightlifting?view=transcript)
- 正文结构。用运动员经历及被外貌评价的反差起头，依次回应体型、入门难度与性别刻板印象，最后带到非器械入门例子。
- IP 观察。与中年女性谈力量和身体功能贴近。可学从生活顾虑切入，再分清结构证据和经验。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。讲者举例与统计仍须单独核验，不能据此保证疗效或对盆底情况给通用负重剂量。

<a id="b06"></a>

### YTR-20261229-01/B06｜谈耗竭时为什么要看见相互支持

- 原题 **The cure for burnout (hint: it isn't self-care)**。讲者 Emily Nagoski、Amelia Nagoski。发布标识 TED。原生 ID `PrJAX-iQ-O4`。B｜专题演讲或访谈。发布时间留空。 [原作品](https://www.youtube.com/watch?v=PrJAX-iQ-O4)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:05 起至最后时间段 18:11 的结尾。发布者页面标注片长 18:14。 [发布者正式逐字稿](https://www.ted.com/talks/emily_nagoski_and_amelia_nagoski_the_cure_for_burnout_hint_it_isn_t_self_care?view=transcript)
- 正文结构。访谈从个人经历转入几个耗竭维度，借通勤讲压力源与身体体验的差异，再讨论如何向职场与家人要支持。
- IP 观察。适合女性照护者与创业者。可学把自我觉察、外部负担与他人帮助放在同一叙事中。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。是教育访谈。躯体症状、显著情绪和用力练习不能根据讲者故事自行判断或处置。

<a id="b07"></a>

### YTR-20261229-01/B07｜在变化中怎样找到行动的抓手

- 原题 **The key to navigating change with confidence**。讲者 Kristy Ellmer。发布标识 TED。原生 ID `Jc97OeIpaEY`。B｜专题演讲或访谈。发布时间留空。 [原作品](https://www.youtube.com/watch?v=Jc97OeIpaEY)
- 同集证据和已读范围。发布者 TED 英文同集逐字稿，自 00:04 起至最后时间段 12:42 的结尾。发布者页面标注片长 12:47。 [发布者正式逐字稿](https://www.ted.com/talks/kristy_ellmer_the_key_to_navigating_change_with_confidence?view=transcript)
- 正文结构。先从组织裁员引出变化体验，提出用个人动机解释转变，后半段把承担变化的信心和实际时间、精力分开讨论。
- IP 观察。适合管理者或经历调整的女性。可学用资源与信心两条线拆解行动停滞。
- 平台表现。待判断。无当次原生指标、同类可比值或相对播放。 发布日期、播放、点赞、评论及分级留空。IP 观察与当期目标分开。
- 五项门槛。来源与方向通过用于研究。可靠回答、权利及制作待补。伦理通过限研究用途。原片音画、受众构成、评论及来源文献未独立核验。案例有组织支持和资源前提。不能把裁员说成一定有利，也不适合作为心理测评。
