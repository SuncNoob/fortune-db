# 2026年10月15日全球文化产品研究记录

本轮执行 12 个计划查询及 7 个补充查询，新增 9 个已读取官方资料的产品或软件组件、1 个未核实接口候选和 5 个神祇实体，复核 3 个原有网站。所有 AI 能力仍是厂商陈述；没有登录、购买、申请账户、安装新组件、调用第三方生成服务或训练模型。

值得继续研究的是参天公开的 Bazi MCP，以及 Avestan 的传统纸牌对战和 Vodou Lakay 的课程测验、徽章。这些是已有产品的公开功能线索；本轮没有据此制作新产品玩法方案。

## 本轮新增目录

| 条目 | 已读到的功能 | AI 记录与边界 |
|---|---|---|
| [Sikh App](https://play.google.com/store/apps/details?id=sikhi.guru.granth.sahib) | 经文阅读及音频、Hukamnama、连续练习记录、Pro 问答 | 厂商声称 AI 基于 Gurbani；正确性及社群审核未验证 |
| [Avestan](https://apps.apple.com/in/app/avestan/id6762494868) | 祈祷、三套历法、家庭纪念日、Aka Pur Char 纸牌及近场或在线对战 | AI 仅指厂商所述游戏电脑对手；不表示 AI 解经或神谕 |
| [ZenGPT](https://www.zengpt.com/) | 根据当下状态描述编排引导冥想，提供 iPhone 入口 | 按厂商 AI 表述记录；未验证内容质量，未确认禅宗组织关联 |
| [ZenOto](https://zenapp.jp/app_zenoto/index_en.html) | 入门引导、趣味任务、日记、计时器 | AI 状态未知；任务规则与反馈尚未实测 |
| [Hui Mauli Ola 月历](https://huimauliola.org/) | 展示交互月历并注明地方知识来源 | 独立控件正文不可读；第三方复用许可未知 |
| [Fa & Vodun Connect](https://www.fa-vodun-connect.com/) | Fâ 远程咨询、预约、资料与学习入口 | 未发现明确 AI 表述；服务履约与社群授权未验证 |
| [Vodou Lakay](https://play.google.com/store/apps/details?id=com.vodoulakay.app) | AI 知识聊天、引导课程、测验徽章、日常反思 | AI 和训练资料说明为厂商自述；Lwa 问卷不作为仪式身份认定 |
| [사주GPT](https://apps.apple.com/kr/app/%EC%82%AC%EC%A3%BCgpt/id1547399137) | 四柱、塔罗、西方占星、关系与日常 AI 咨询 | 尚未核实计算精度或抽牌操作 |
| [Cantian Bazi MCP](https://github.com/cantian-ai/bazi-mcp) | 八字计算软件接口、输入参数及传输方式文档 | 文档与代码可读，尚未安装和执行 |
| [Coffee Fortune API 线索](https://free-api.bilgisam.com/apis/coffee-fortune) | 目录列出照片解读与接口路径 | **候选**；市场正文为空，发布者身份和调用契约未确认 |

消费应用与同品牌软件组件具有不同输入和运行方式，Bazi MCP 单列为产品；没有仅因品牌相同合并产品身份。国家或地区服务范围没有从商店区域、开发者地址或语言推断。

## 接入研究

### 参天公开的 Bazi MCP

[参天官网](https://www.cantian.ai/en)直接链接[官方仓库](https://github.com/cantian-ai/bazi-mcp)。仓库提供 getBaziDetail 文档，涵盖公历或农历时间、性别和早晚子时设置，并介绍 Stdio 与 Streamable HTTP。这里确认的是公开软件组件，不是消费应用内部服务的接入授权。

[ISC 文件](https://raw.githubusercontent.com/cantian-ai/bazi-mcp/dev/LICENSE)授予附保留声明条件的软件使用、修改和分发权限，但版权人、年份仍为占位符。[依赖清单](https://raw.githubusercontent.com/cantian-ai/bazi-mcp/dev/package.json)含 MCP SDK、cantian-tymext 与 tyme4ts；[计算入口](https://raw.githubusercontent.com/cantian-ai/bazi-mcp/dev/src/index.ts)调用历法类型及 buildBazi。完整依赖、再分发条件、环境、凭证和运行行为仍待审核，不能据入口代码推断所有能力都离线运行。

数据库记录为 sdk / documented；商业用途审核与凭证状态为 unknown，功能试验为 not_tested。适合下一阶段先核查许可和版本，再用非个人样例对照历法边界。本轮未启动安装或试运行。

### 月历与咖啡接口

Hui Mauli Ola 首页确实嵌入了 [Kamehameha Schools 月历](https://apps.ksbe.edu/mooncalendar/)，但抽取正文为空。原网站有 iframe 不代表本聚合网站获得重用许可，embed 仍为 unknown。

Coffee Fortune 的目录列示 POST /analyzeCoffee，[关于页面](https://free-api.bilgisam.com/about)仍有 :publisher 占位符，[市场入口](https://rapidapi.com/bilgisamapi-api3/api/coffee-fortune-telling-api-cup-reading-future-insights/playground)没有可读正文。因此只存候选，api 保持 unknown，没有升级为 documented，也没有试调用。

## 文化实体与语境

新增元始天尊、灵宝天尊、道德天尊、雅典娜和 Dharanendra。

- 三清依据[新加坡三清宫大罗宝殿介绍](https://www.sqg.com.sg/hall-of-whorship-zh/hall-of-dalou-zh/?lang=zh-hans)，分别记录尊名、持物及该宫观说明。搜索工具打开超时后，直接 HTTP 请求返回 200 并核对正文。
- 雅典娜依据[雅典卫城博物馆具体馆藏](https://www.theacropolismuseum.gr/en/node/22246)记录造像。本轮未依据被阻挡的资料扩写神职，也未与罗马 Minerva 合并。
- Dharanendra 依据[大都会博物馆 Jain Sculpture](https://www.metmuseum.org/essays/jain-sculpture)中护持 Parshvanatha 的蛇王说明。耆那教的解脱导师 tīrthaṅkara 与护持神保持区分。
- [V&A 塔罗历史](https://www.vam.ac.uk/articles/tarot-cards)补充了纸牌与象征艺术背景，未把不同年代的占卜解释当作统一古老教义。
- 西非 Vodun、海地 Vodou 和 Yoruba Ifá 仍为不同研究分类。厂商的传统介绍、问卷或认证宣称，不等于社群认可。

## 待验证的研究假设

1. **传统游戏与文化测验有可追踪的互动线索。** Avestan 的对战与成就、Vodou Lakay 的课程测验与徽章值得分别检验：实际操作如何、何时出现说明、是否促成学习和回访。需要传承或社群意见，不能把游戏结果当作宗教身份或疗愈证明。
2. **历法聚合应保留版本和出处。** Avestan 区分三套历法，Hui Mauli Ola 注明月历知识来源。后续可验证保存历法版本、日界、位置和社群出处是否帮助理解；这些仍是待验证判断。

以上两项已作为有来源的假设入库，没有验证商业价值或疗效。

## 复核与缺口

I Ching AI、Cantian AI 和 AstroSage 公开入口均可读。局部复核保留原价格、隐私等未重新核对字段的历史证据；Cantian 增补本轮确认的 Web、iPhone、Android 入口及官方仓库链接。

British Museum 和 Morgan Library 目标页面返回 403，分别改用实际可读的 Acropolis Museum 与 V&A 来源。月历控件及咖啡 API 市场正文为空；它们的技术使用条件没有补猜。9 个新增正式条目只代表官方列示，均未在本聚合网站提供功能。

## 数据与校验

| 指标 | 本轮前 | 本轮后 |
|---|---:|---:|
| 网站与入口 | 33 | 43 |
| 产品身份 | 32 | 42 |
| 已读官方资料的网站 | 30 | 39 |
| 神祇与精神象征 | 20 | 25 |
| 实际查询执行记录 | 27 | 46 |
| 来源观察 | 45 | 71 |
| 有已核实产品的研究分类 | 21 | 27 |
| 可进入接入试验的集成 | 0 | 0 |
| 训练样本 | 0 | 0 |

39 个研究分类中仍有 12 个没有已核实产品记录；这不是全球文化覆盖完成度。应用导出有 37 个产品，候选、概念与退役内容按既有规则排除；available_inside_aggregator 全为 false。

SQLite integrity_check 为 ok，外键错误为 0。核对了 19 条本轮查询、13 条网站观察、唯一导入回执、候选排除及 patch 字段保留。没有代码修改，本轮验证集中于数据及导出。

- [不可变导入批次](C:/Users/ac_marko_test/fortune-db/catalog/runs/2026-10-15-daily-01.json)
- [本轮计划快照](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-15-daily-01-plan.json)
- [全目录日报](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-15-daily-01.md)
- [最新目录](C:/Users/ac_marko_test/fortune-db/reports/latest.md)
- [健康检查](C:/Users/ac_marko_test/fortune-db/reports/health.json)
- [完整目录导出](C:/Users/ac_marko_test/fortune-db/exports/catalog.json)
- [应用目录导出](C:/Users/ac_marko_test/fortune-db/exports/app_catalog.json)
- 入库前备份：backups/20261015-090216-9200734d.sqlite3
- 入库后备份：backups/20261015-090945-973be3ee.sqlite3

