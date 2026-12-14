# 2026-10-16 全球文化与精神支持产品研究增量

运行编号：`2026-10-16-daily-01`。本轮完成 **26 次实际搜索**（12 个计划查询、14 个补充查询），新增 **9 个产品或资料服务、29 条来源、6 个神祇或神圣概念**，复核 **3 个旧网站**。新增产品均已读到厂商、商店或官方接口资料，发布与功能状态仍以官方列示为限。

## 今日最有行动价值的发现

**The Met 开放馆藏 API 已通过两项只读验证，可进入限定范围的接入试验。** 官方文档说明无需密钥；开放馆藏基础数据与公版作品图像适用 CC0。本轮取得《伊西斯与荷鲁斯》对象 552064，`isPublicDomain=true`；新的 `v1.1/search` 分页端点也返回 HTTP 200。官方文档已标记旧 `v1/search` 退役，后续实现应使用新端点。验证未下载图像或做批量调用。[官方接口文档](https://metmuseum.github.io/)、[开放政策](https://www.metmuseum.org/hubs/open-access)、[本地请求证据](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-16-daily-01-met-api-check.json)。

这项服务提供文化资料，不提供神谕。当前数据库有 **1 项 ready_for_trial**，表示许可、凭证与所测读取功能满足进入试验的条件；所有应用目录条目的 `available_inside_aggregator` 仍为 false。未验证图片传输、长期稳定性或整站集成。CC0 范围不自动扩大到现代文章、所有图片、馆方标识或文化权利。

**Ansari 是另一条可研究的开源实现路径。** 新仓库说明检索 Quran、Hadith、Mawsuah、Tafsir 后生成带来源答案；旧仓库已停止维护。当前软件为 MIT，但完整检索依赖需向供应方申请的 Kalemat / Usul 密钥，自托管还需模型凭证与数据库。旧 FAQ 与新仓库的模型说明不同，本轮不据此断言线上正在运行的具体版本。[当前 README](https://raw.githubusercontent.com/iaser-ai/ansari/develop/README.md)、[自托管说明](https://raw.githubusercontent.com/iaser-ai/ansari/develop/docs/self-hosting.md)、[软件许可](https://raw.githubusercontent.com/iaser-ai/ansari/develop/LICENSE)。商业数据许可、凭证和真实问答尚未核实。

## 新增目录

| 产品或资料服务 | 核实到的重点 | 当前边界与来源 |
|---|---|---|
| Druid Path | Ogham、月相节庆、自然日记 | Android 列示已发布，iOS 待发布；条款限定个人非商业使用。[官网](https://vixenstudios.co.uk/) |
| Celtic Whispers | 凯尔特主题冥想与故事、季节音频 | 混合当代灵性内容，不能代表统一古代传统；AI 未确认。[商店](https://apps.apple.com/us/app/celtic-mythology-norse-wicca/id1458930889) |
| Oracle - Consult the Angels | 多系统抽取、每小时反思、日记、历史模式 | 历史解释和实际交互未测试；Angelic 未直接归并为基督教。[商店](https://play.google.com/store/apps/details?id=com.discoveryscience.oracle) |
| Nahuales Mayas（ENImod） | 个人与每日 Nahual、日期与术语学习 | 具体社群、历法参数和内容许可待查；地区缓存信息不同。[西语商店](https://play.google.com/store/apps/details?hl=es&id=com.enimod.software.nahuales) |
| Indigital Storytelling | 扫码下载、放置三维文化故事与播放声音 | 查看器仍有商店列示；网页内容制作服务与具体项目可用性待查。[商店](https://apps.apple.com/gb/app/indigital-storytelling/id1498563357) |
| Mogura 斯拉夫符文 | 俄文十八符号体系、情境与爱情入口 | 历史连续性与预测效果未验证；不与 Elder Futhark 混同。[网页](https://mogura.ru/apps/slav_runi.php) |
| Falita | 杯照 AI、视觉符号说明、双人杯体验 | 页面同时出现“仅咖啡”定位和其他占卜入口，范围有待核实。[土语官网](https://falita.app/tr/) |
| Ansari | 开源知识问答与自托管说明 | 未配置或运行；移动端代码目标不作已发布商店证据。[当前仓库](https://github.com/iaser-ai/ansari) |
| The Met Collection API | 开放馆藏资料、公版标记、图片地址 | 两次公开 GET 通过；逐件检查开放条件和语境。[文档](https://metmuseum.github.io/) |

本轮 AI 明确声称记录为 `vendor_claimed`，未将任何产品升级为独立验证。其余产品保留 `unknown`。

## 交互证据

- **Indigital：** 扫描 QR 下载预制内容，识别平面后点击放置，再环绕观看并听声音；这是商店描述的明确动作链。文化协议另要求知情同意、参与审阅、署名与利益安排，协议本身不授予我们内容使用权。[文化协议](https://indigital.net.au/cultural-protocol)。
- **Falita：** 官网说明点选杯上的发光符号可阅读解释，并列出双人体验、历史和分享卡片。尚未上传杯照或验证识别质量。
- **ORACLE：** 开发者将每日主题与每小时的新反思角度分开，并列出重复符号和日记；未据此推断留存效果。

这些是可追溯的产品观察，暂不据此确定新的玩法方案。

## 新增文化知识与缺口

新增 **An／Anu、Enki／Ea、Inanna／Ishtar、伊西斯、关圣帝君、Ik Onkar**。前三项依据博物馆文章保留城市与时代语境；伊西斯说明仅限所查托勒密时期母子雕像；关圣帝君使用三重义天宫的具体称号资料。Ik Onkar 按 `divine_concept` 记录。[两河神祇文章](https://www.metmuseum.org/essays/mesopotamian-deities)、[伊西斯馆藏](https://www.metmuseum.org/art/collection/search/552064)、[义天宫](https://www.itien.org.tw/?act=menuinfo&cmd=detail&mi_id=20240304002&ml_id=20240221008)、[SikhNet 专题](https://play.sikhnet.com/playlist/ik-onkar)。

- Smithsonian 玛雅日历工具：web 超时，直接 HTTP 403；不计为本轮已核实产品。
- ORACC：超时、TLS 错误及备用链接 502；保留来源线索，改用已打开的 Met 文章核实有限神名。尚无可靠的专门两河灵性应用结果。
- 镇澜宫妈祖资料：实际打开 403；未用搜索摘要新增已核实实体。城隍资料仍待补。
- 上座部：已读 Abhayagiri 寺院说明。当前实体类型没有 `buddha`，本轮未把佛陀强行归为 deity。
- 西方占星计划查询未确认新条目；结果中的吠陀产品与已有产品不重复入库。

累计 **52 个网站条目、51 个产品身份、48 个已读官方页面的条目、31 个文化实体**。已有核实网站关联 **34／39 个研究分类**；这只是粗粒度目录关联，不能代表全球覆盖或社群内完整性。安第斯、道教、Diné、古代两河、纳瓦五类仍没有关联到已核实的产品页面；其中部分已有知识实体。

## 待验证假设

1. 逐件带上馆藏编号、年代、公版标记和来源，可能帮助用户理解神祇图像的出处。下一步用不同地区与时期的小样本，验证文化语境和用户理解；不能把历史藏品直接等同当代实践或原创艺术。
2. 知识助手在检索资料缺失时披露限制，可能帮助用户判断答案依据。下一步应以领域审核的问题集比较完整检索与降级状态的引用质量，并先核实资料许可。

两项均已保存到 insights，仍是待验证假设；没有进行模型训练，训练样本数保持 **0**。

## 保存与校验

- 本轮批次：[JSON](C:/Users/ac_marko_test/fortune-db/catalog/runs/2026-10-16-daily-01.json)；计划：[原始轮换计划](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-16-daily-01-plan.json)。
- 导入回执确认新增 9 个站点、6 个实体、29 条来源；26 条查询执行、12 条网站观察、6 条实体观察、2 条接入检查均已保存。
- Hallow、PRAY.COM、Muslim Pro 已复核；未重查字段和原证据保持一致。[审计结果](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-16-daily-01-audit.json)。
- SQLite 完整性 `ok`，外键错误 0，未结束运行 0；应用导出 46 个产品，候选、概念和退役条目按规则排除。
- 已更新 [累计报告](C:/Users/ac_marko_test/fortune-db/reports/latest.md)、[当日完整目录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-16-daily-01.md)、[目录导出](C:/Users/ac_marko_test/fortune-db/exports/catalog.json)、[应用导出](C:/Users/ac_marko_test/fortune-db/exports/app_catalog.json)、[健康记录](C:/Users/ac_marko_test/fortune-db/reports/health.json)。
- 运行前备份：`backups/20261016-090158-8d22b0d8.sqlite3`；运行后备份：`backups/20261016-091110-631e4d7d.sqlite3`。
