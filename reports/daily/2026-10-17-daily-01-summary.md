# 2026-10-17 全球文化与精神支持产品研究增量

运行：`2026-10-17-daily-01`。北京时间约 13:33 开始执行。完成 **20 次实际搜索**（12 个计划查询、8 个补充查询），新增 **7 个官方列示产品、2 个候选、27 条来源**，复核 **3 个旧网站**。文化知识新增 **佩蕾、白度母**，并为已有 **伊南娜／伊什塔尔** 补充泥板文献来源。

## 今日值得跟进的发现

**纳瓦历法产品已有三个可追溯入口。** Tonalama 公开其 Caso 相关方案、儒略历锚点和年度边界，并区分计算、历史资料与当代 AI 解释；Tonalli Calculator 声明使用 Frank Díaz 的另一套资料与外推方法；Metztli 将历法与设备日历、ICS、月相结合。三者是现代产品，尚未独立复算或取得相关社群审核，不能把某个实现当作全部纳瓦传统的唯一标准。[Tonalama 方法](https://tonalama.app/metodologia-y-fuentes/)、[Tonalli Calculator](https://tonalpohualli.org/)、[Metztli 商店](https://play.google.com/store/apps/details?id=org.poca.metztli)。

**AstrologyAPI 的技术资料齐全，但存在用途限制。** 已读本命盘请求文档、官方 Python SDK 和服务条款。所查接口需令牌，并接收出生日期时间、经纬度、时区及宫制。条款的 Use License 包含针对建立相似或竞争服务的限制；未来聚合用途的适用范围尚未澄清，因此本轮将 API 与 SDK 两项接入检查记为 `restricted`。未注册、取得密钥、安装 SDK 或提交请求。[请求文档](https://www.astrologyapi.com/developers/v1/western/western_chart_data)、[SDK](https://github.com/astrologyapi/astro-api-python-client)、[官方条款](https://www.astrologyapi.com/legal/terms-service)。

技术文档中的示例响应没有计作成功调用。当前可进入试验的接入项仍为此前的 The Met 基础馆藏接口；所有产品的 `available_inside_aggregator` 保持 false。

## 新增目录

| 产品 | 核实到的功能 | 状态与来源 |
|---|---|---|
| omikujiAI | 拍摄实体御神签，生成 AI 摘要，编辑并保存日记 | 日本商店标注测试发布；免费最新十条，Pro 扩展保存与照片编辑。[商店](https://apps.apple.com/jp/app/omikujiai-%E3%81%8A%E3%81%BF%E3%81%8F%E3%81%98ai-%E6%92%AE%E5%BD%B1-ai%E8%A6%81%E7%B4%84-%E4%BF%9D%E5%AD%98/id6756251016) |
| Vidhata | 出生图、panchang、muhurat、匹配、Ask Acharya 问答 | 厂商称核心免费；正文与事实表的语言数量不同，未逐一测试。[介绍](https://vidhata.app/about) |
| CoffeeTells | iPhone 杯照 AI 解读、塔罗聊天、星盘和关系比较 | 官方主页较简短，模型、价格和具体抽牌交互未确认。[官网](https://coffeetells.app/) |
| AstrologyAPI | 西方占星计算、解释接口与官方 Python SDK | 文档可读；用途限制已记录，未调用。[文档](https://www.astrologyapi.com/developers/v1/western) |
| Tonalama | 纳瓦历法计算、每日与周期阅读、Amoxtli 当代解释 | 官方声明计算不使用 AI；解释层使用计算结果，实际传输未验证。[官网](https://tonalama.app/) |
| Metztli | 纳瓦历法、月相、设备日历、ICS 导入导出和提醒 | Android 商店列示；需核查日历权限与换算实现。[商店](https://play.google.com/store/apps/details?id=org.poca.metztli) |
| Tonalli Calculator | 公历与 Tonalli 双向换算、按区间查询日期 | 明确其资料与周期外推方法，未执行结果比对。[工具](https://tonalpohualli.org/) |
| Teksage | 搜索发现语音 Jyotish 线索 | **候选**：web 无正文，直接 HTTP 200 仅有标题；不确认宣传功能。[入口](https://www.teksage.app/) |
| Anqay | 发现安第斯主题冥想线索 | **候选**：官网仅标题与图像；旧公开产品介绍不能证明当前服务与语言支持。[入口](https://anqay.com/) |

官方列示并不代表已经安装、登录或体验。AI 明确声称保存为 `vendor_claimed`，没有新增独立验证状态。两项候选不进入应用导出。

## 交互与研究观察

omikujiAI 的动作链是先在实体场所取得御神签，再拍照、获取摘要、编辑日记信息并回顾。它不等同应用内随机抽签，也没有证据表示获得神社背书。商店声明照片可能关联用户身份；本轮没有上传图像。

新增的唯一价值假设是：**保留原件与摘要的明确对应，可能帮助用户复查和回顾。** 下一步需使用获得许可的小样本检验竖排、异体字、模糊图像和翻译误读，并验证用户是否区分原签、AI 摘要与个人备注；还需核实图片处理、删除和内容权利。该假设已保存到 insights，未确定新的玩法方案。

## 文化知识

- **佩蕾／Pele：** NPS 资料将其置于夏威夷火山、土地生成和地方亲属关系语境，明确不同 moʻolelo 版本可能显著不同。[来源](https://www.nps.gov/articles/pele.htm)。
- **白度母／White Tārā：** 芬兰国家博物馆介绍蒙古绿、白度母塑像；结合 UMMA 对度母总体菩萨语境的说明记录。保留佛教观修语境，不将本尊表述转成医疗功效。[塑像资料](https://suomenkansallismuseo.fi/en/exhibit/vihrea-ja-valkoinen-tara-2/)、[UMMA](https://umma.umich.edu/objects/bodhisattva-tara-tibetan-jetsun-dolma-1972-2-40/)。
- **伊南娜／伊什塔尔：** 补充 Met 馆藏 86.11.286a，约前二至一世纪泥板保存城市与神庙毁坏的哀歌，含苏美尔文与阿卡德译文。搜索旧地址重定向至对象 321910，已保存实际来源。[馆藏记录](https://www.metmuseum.org/art/collection/search/321910)。

另读到 Nef Rifai 机构的 dhikr 说明，区分有声、静默与团体实践，并记录导师指导的语境。dhikr 是实践，未强行录为神祇。[机构资料](https://nefkrcenter.org/en/zikir/)。

## 复核结果与未补足的缺口

Plum Village、Ifa256 和 The Ifá Oracle 均完成公开资料复核。两款 Ifá 网站起初通过 web 工具访问失败，直接 HTTP 请求均返回 200 且取得可读内容，故未错误降为不可用。Plum Village 官网继续说明内容免费；The Ifá Oracle 列示三天试用及年付 €36（未含税）。未付款或测试传统咨询。

Perun 尚无足够可靠的机构原文；Nyame / Gye Nyame 的指定博物馆页面分别出现 404、520 或超时，本轮没有凭搜索摘要新增这些实体。咖啡占卜 API 查询仍主要出现既有二手目录，未新增已核实的咖啡接口。Anqay 也没有使安第斯产品缺口变为已补足。[访问记录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-17-daily-01-access-checks.json)。

累计 **61 个网站条目、60 个产品身份、55 个已核实官方资料的条目、33 个文化实体、127 条来源**。已有核实网站关联 **35／39 个粗粒度研究分类**；安第斯、道教、Diné、古代两河仍缺少已核实产品页面。这些数字不代表全球或社群内完整覆盖。

## 保存与校验

- [导入批次](C:/Users/ac_marko_test/fortune-db/catalog/runs/2026-10-17-daily-01.json)、[原始计划](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-17-daily-01-plan.json)、[审计记录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-17-daily-01-audit.json)已保存。
- 本轮有 20 条查询执行、12 条网站观察、3 条实体观察、2 条接入检查、1 条导入回执；复核未涉及的字段及证据保持一致。
- SQLite 完整性 `ok`，外键错误 0，未结束运行 0；应用导出 53 个产品，两项新候选已排除。
- 已更新 [累计报告](C:/Users/ac_marko_test/fortune-db/reports/latest.md)、[当日完整目录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-17-daily-01.md)、[目录导出](C:/Users/ac_marko_test/fortune-db/exports/catalog.json)、[应用导出](C:/Users/ac_marko_test/fortune-db/exports/app_catalog.json)及[健康记录](C:/Users/ac_marko_test/fortune-db/reports/health.json)。
- 运行前备份：`backups/20261017-133313-659b410a.sqlite3`；运行后备份：`backups/20261017-133954-7168ec16.sqlite3`，后者完整性已验证。
- 未购买、申请账户或合作，未调用训练。训练样本仍为 **0**。
