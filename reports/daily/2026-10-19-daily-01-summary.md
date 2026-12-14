# 2026-10-19 全球文化与精神支持产品研究增量

运行：`2026-10-19-daily-01`。北京时间约 10:01 开始本轮运行，10:10 完成入库与检查。实际执行 **26 次搜索**（12 个轮换查询、14 个补充查询），新增 **7 个有官方正文依据的产品或资源、1 个候选、5 个文化实体、25 条来源**，复核 **3 个旧网站**。

## 重点发现

**VedAstro 从候选补为已读官方资料，并获得一条有文档的 REST 接入线索。** 前端依然没有可提取的功能正文，但官方项目仓库明确链接同一域名并列示星盘、合盘、AI Astrologer 与日志；独立示例仓库说明 REST、MCP 的认证、输入格式和输出结构。没有因为前端正文为空就认定产品不存在，也没有将代码中的成功示例计为本轮调用结果。[官方项目](https://github.com/VedAstro/VedAstro)、[接口指南](https://github.com/VedAstro/vedastro-api-examples)。

文档有三个与未来聚合有关的细节：

- 免费 REST 层称无需密钥、每分钟 5 次；Premium 列示 $1/月并需密钥。MCP 另有 OAuth 或手动认证入口，不能将免费 REST 的条件扩写到所有服务。
- 返回值有 `Status` 和 `Payload`，不同端点的 Payload 嵌套不同。时间为其自定格式，另有时区、坐标和 Ayanamsa 参数要求。
- 文档区分原始 REST 的计算结果与 hosted MCP 的 LLM 摘要层，不能把后者的回答结构当作前者输出。以上都是已读的厂商接口说明，尚未独立测试。[依据](https://github.com/VedAstro/vedastro-api-examples)。

接入检查保存为 **`needs_permission`**：虽然项目与示例显示 MIT 标签，托管服务商业使用、输出再利用及依赖许可仍未单独核实。未注册、购买、获取密钥、安装 SDK 或提交调用。当前可以进入试验的接入项仍为此前的 The Met 基础馆藏接口，数量 **1**。

**Co–Star 也从候选补为已读官方页面。** 当前主页可读到 iOS、Android 下载入口、出生图、朋友关系及行运阅读。NASA 数据和自然语言引擎是厂商技术说明，不能验证占星预测准确度；原有 AI 厂商声称状态没有升级为独立验证。[官网](https://www.costarastrology.com/)。

## 新增目录

| 产品或资源 | 已核实的官方列示 | 边界与来源 |
|---|---|---|
| Runic Divination - Runes Tarot | 符文自由摆放、自建布局、可编辑含义、知识测验和每日符文 | Android，含广告与内购；Well of Wisdom 虽称个性化阅读，但未明确 AI，保持 `unknown`。[商店](https://play.google.com/store/apps/details?id=com.evansir.odinrunedivination) |
| Dhamma.org Mobile App | 课程查询、音视频、参考资源；旧学员另有坐禅日志、团坐和自修内容 | Goenka／U Ba Khin 具体传承，旧学员区有完成十日课程条件；没有进入受限区。[应用介绍](https://www.dhamma.org/en/about/mobile-app) |
| Jain Pathshala（Saurabh Kale） | 学习、签到、月度进度、积分奖励、社区活动及教师笔记 | iOS／iPadOS，印度商店列示免费；更新中的 Play & Learn 具体玩法未测试，不与其他同名产品合并。[商店](https://apps.apple.com/in/app/jain-pathshala/id1643842686) |
| 测天机 Tianji | 八字、紫微、奇门、西方占星的交叉分析、合盘和 AI 追问 | 官网声称使用 DeepSeek，网页版及 iOS 入口已列示；准确性、覆盖地区和完整价格未验证。[官网](https://www.cetianji.com/) |
| 很讚天機／MyFate.AI | 本地排盘、AI 命书追问、灵签、任务点数及历史同步 | Wislinker GmbH，与测天机身份不同；免费含内购，部分古典文字在外语界面仍为中文。[商店](https://apps.apple.com/tw/app/%E5%BE%88%E8%AE%9A%E5%A4%A9%E6%A9%9F-%E5%85%AB%E5%AD%97%E6%8E%92%E7%9B%A4%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B8ai%E7%AE%97%E5%91%BD/id1439752810) |
| Abide | 基督宗教引导冥想、每日灵修、圣经音频与睡前故事 | 官网当前列示七天试用、年付 $39.99 或月付 $9.99；健康营销和用户见证未作为功效证据。[官网](https://abide.com/) |
| Canadian Museum of History：Vodou 网上展览资料 | 对海地 Vodou 玩偶、附身与支持实践的判断题式解释 | 实际读到三个解释页面，但未验证答案揭示动画或计分机制；历史展览网页可读不等于实体展览仍在展。[入口](https://www.historymuseum.ca/vodou/) |
| Ancient Mesopotamian Gods and Goddesses | 搜索发现神祇知识项目 | **候选**：原站 web 返回 502，直接请求证书链验证失败，两个镜像也未取得正文；不进入应用导出。[线索](https://oracc.museum.upenn.edu/amgg/) |

官方列示不代表已经安装、登录或体验。AI 能力只有明确声称时记为 `vendor_claimed`；名称、个性化宣传或问答标签不能自动证明模型实现。

## 交互与数据处理观察

符文应用列示让用户自由放置符石、修改含义并做测验；MyFate.AI 列示任务、点数、阅读后追问及渐进查看时间层级；Jain Pathshala 列示签到和进度奖励。这些有具体动作依据，但尚无本轮实测记录，不能由此认定娱乐性、长期留存或精神支持效果。[符文商店](https://play.google.com/store/apps/details?id=com.evansir.odinrunedivination)、[MyFate.AI](https://apps.apple.com/tw/app/%E5%BE%88%E8%AE%9A%E5%A4%A9%E6%A9%9F-%E5%85%AB%E5%AD%97%E6%8E%92%E7%9B%A4%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B8ai%E7%AE%97%E5%91%BD/id1439752810)、[Jain Pathshala](https://apps.apple.com/in/app/jain-pathshala/id1643842686)。

aiching.app 当前页面自称 **I Ching Online Guide**，有逐一揭示六爻、主题阅读、完整卦义和变爻深入链接；主流程称免费且无需账户。本轮只确认公开界面标签，没有实际起卦。原目录的 Life’s GPS 命名关系及所链接商店身份尚未重新核实，仍保留历史记录而不自动跨域归并。[当前网页](https://aiching.app/)。

Dhamma.org 说明旧学员的**坐禅日志仅保存在设备本地**；这不等于课程申请、账户及团坐计数器全都不收集数据。[说明](https://www.dhamma.org/en/about/mobile-app)。MyFate.AI 政策则明确区分本地与登录后同步，并列示 AI 服务商会接收排盘数据和问题原文，姓名分析与取名有姓名输入例外；是否实际按声明处理、删除与撤回同意仍待测试。[政策](https://myfate.ai/zh-TW/privacy/)。Jain Pathshala 的商店与链接政策列示联系信息、使用数据及获许可后的设备权限，本轮没有访问学生或教师数据。[政策](https://jainpathshala.in/privacy-policy)。

## 文化知识

- **阿胡拉·马兹达／Ahura Mazda：** Yale 收录的具名信仰声明介绍其与 Asha、自然创造物及伦理责任的关系；Zarathushtrian Assembly 提供其 Gathas 中心的解释。保留机构立场，不把火符号或其他宗教实体合并为同一身份。[Yale](https://fore.yale.edu/World-Religions/Zoroastrianism/Statements)、[Assembly](https://zoroastrian.org/faqs/)。
- **Ogum、Oxum：** 巴西 Ibram 策展文章在当地非洲裔宗教语境介绍战士属性的 Ogum，以及与 Ijexá、淡水相关的 Oxum。文章中的天主教意象关联是特定历史语境，不表示实体相同或所有社群共享一种对应关系。[来源](https://brasiliana3.museus.gov.br/curadorias/religiao-cotidiano/)。
- **Māui、Rongomātāne：** Te Ara 具名作者文章分别以英雄叙事及栽培食物相关 atua 说明毛利世界观。本轮按毛利语境记录，未合并其他太平洋文化或现代商业形象，也未复制故事、祈祷或仪式。[来源](https://teara.govt.nz/en/maori-creation-traditions/page-3)。

Met 的塔罗史文章说明十五世纪牌组及游戏结构，保存为来源；没有从牌名列表硬凑新的精神实体，亦未将后世占卜意义倒推为所有早期卡牌本意。[文章](https://www.metmuseum.org/perspectives/tarot-2)。加拿大博物馆的海地 Vodou 解释保留与海地机构合作的背景，所谓治疗和附身是文化说明，不是本项目验证的医疗机制。[馆方资料](https://www.historymuseum.ca/vodou/)、[支持实践语境](https://www.historymuseum.ca/vodou/therapeutic-vodou)。

## 缺口与访问情况

安第斯、道教、古代两河仍缺少已核实产品页面。两河 AMGG 只作为候选；道教查询没有产生足够可靠的产品正文，命理应用中的“道长”角色不计作道教机构依据。安第斯搜索出现的同名线下退修或生态社群也没有计入数字产品。咖啡 API 查询仍未取得新的官方文档，既有二手候选未升级。

UNESCO Ifá 原页遇到 JavaScript／人机验证，官方视频实际打开失败；本轮没有将搜索描述用于新增 Òrúnmìlà。Haitian Vodou 查询补入了可读文化资源，但 Erzulie、Damballah 等指定实体尚未取得本轮足够的直接依据。访问失败、前端空正文及 Met 重定向均保存在[访问记录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-19-daily-01-access-checks.json)。

累计 **78 个网站条目、77 个产品身份、73 个已读官方资料条目、43 个文化实体、183 条来源**；已核实网站关联 **36／39 个粗粒度研究分类**。这些数量不表示全球覆盖或社群内部的完整覆盖。

## 保存与校验

- [不可变批次](C:/Users/ac_marko_test/fortune-db/catalog/runs/2026-10-19-daily-01.json)、[轮换计划](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-19-daily-01-plan.json)、[审计记录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-19-daily-01-audit.json)已保存；批次哈希与回执一致。
- 本轮 26 条查询执行、11 条网站观察、5 条实体观察、1 条接入检查、1 条导入回执；三个旧网站未涉及字段、原证据和产品 key 保留检查通过。
- SQLite 完整性 `ok`，外键错误 0，未结束运行 0。应用导出 **71 个产品**，候选、概念及退役条目排除，全部 `available_inside_aggregator` 为 false。
- 已更新[累计报告](C:/Users/ac_marko_test/fortune-db/reports/latest.md)、[当日完整目录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-19-daily-01.md)、[目录导出](C:/Users/ac_marko_test/fortune-db/exports/catalog.json)、[应用导出](C:/Users/ac_marko_test/fortune-db/exports/app_catalog.json)和[健康记录](C:/Users/ac_marko_test/fortune-db/reports/health.json)。
- 运行前备份：`backups/20261019-100057-a15b3d3c.sqlite3`；运行后备份：`backups/20261019-101008-5d4ae6ee.sqlite3`，后者完整性及完成状态已验证。
- 训练样本仍为 **0**；没有购买、注册、申请合作、提交个人资料、绕过访问限制或调用训练。
