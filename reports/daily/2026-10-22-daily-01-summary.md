# 全球玄学与精神支持产品每日研究

日期：2026-10-22（北京时间）。本轮新增 8 个有官方发布依据的产品或文化资源、1 个发布候选和 5 个文化实体；复核 3 个旧网站。找到两份中文排盘 API 文档，均未调用，尚不能视为聚合站内能力。

## 本轮新增

| 产品或资源 | 已读官方资料中的功能 | 当前边界 |
|---|---|---|
| [14 Main Stars API](https://www.14mainstars.com/api-docs) | 紫微与八字结构化排盘；[OpenAPI](https://www.14mainstars.com/api/public/openapi.json) 可读 | 文档列示免密钥、免费、每 IP 每分钟 20 次；商业许可待审，无 SLA，未测试 |
| [缘份居紫微 API](https://doc.yuanfenju.com/bazi/zwpan.html) | 宫盘及八字字段；历法、子时流派、真太阳时和时区参数 | 需要密钥；[主站](https://yuanfenju.com/) 限制服务港澳台等非大陆地区用户；地域与用途限制保留，未测试 |
| [Dechen Study](https://www.dechen.study/) | 每日经文、按注疏结构阅读、分级测验、猜章节 | [商店](https://apps.apple.com/us/app/dechen-study/id6760129062) 列示免费；实际阅读和测验未测试 |
| [My First Gutka](https://khalisfoundation.org/portfolio/my-first-gutka/) | Nitnem 跟唱、段落选择、英文转写和翻译、连写模式 | 独立识别的 Khalis 产品；未播放或复制经文、音乐 |
| [Te Ara Whānui](https://www.tauranga.govt.nz/culture-and-community/tangata-whenua/te-ara-wh%C4%81nui-app) | 地方地图、pepeha 构建、点词发音与录音 | Tauranga Moana 地方文化资源；[商店](https://apps.apple.com/us/app/te-ara-wh%C4%81nui/id6463694314) 列示免费，复用与社群审核待处理 |
| [正一经书](https://play.google.com/store/apps/details?hl=zh&id=gz.aas.zybooks) | 经书与道教文化问答阅读，适配多种屏幕 | Windsails 独立开发者应用，含广告；不代表宗教机构授权 |
| [AstroPrompt](https://timecasters.com/) | 出生图计算及供外部 AI 使用的提示 | 官网列示已发布免费网页工具；实际运行页零行正文，未验证内置聊天或计算 |
| [Qosqo App](https://play.google.com/store/apps/details?hl=es&id=com.qosqo_app_cultural_municipalidad_cusco.app) | Cusco 遗址、传统、节庆和 Quechua 词典 | Saywa media 发布；市政设计关系仅是开发者自述，未取得政府交叉证明 |

另存 [Bi Kahve](https://bikahveapp.com/tr/) 为发布候选：有 AI 杯照解读和历史记录的官网说明及[隐私政策](https://bikahveapp.com/tr/privacy.html)，但两个下载按钮都返回本站。没有找到实际商店条目，因此保持 unverified 并排除应用导出。厂商 AI 自述没有升级为独立验证。

## 接入结论

14 主星状态为 needs_permission：免认证来自文档，商业聚合用途及输出权利仍需核实。缘份居状态为 restricted：此处具体指主站地域限制，不能扩写为所有商业使用都被禁止。未获取密钥，也未执行计算请求。

两套文档的历法、时辰、出生地和真太阳时约定有差别，未来适配时需要逐项映射。尤其缘份居不直接处理闰月，而 14 主星列示农历选项，不能据此推断两者的农历边界等价。

**待验证假设**：向用户解释排盘所用的历法、时间和地点约定，可能有助于理解跨服务差异。下一步问题是：固定合成输入后，哪些差异由时区、闰月或子时规则产生？这一点尚未通过调用或用户研究验证。[依据一](https://www.14mainstars.com/api-docs)、[依据二](https://doc.yuanfenju.com/bazi/zwpan.html)。本轮没有重复添加既有价值假设。

## 交互观察

[Dechen 商店](https://apps.apple.com/us/app/dechen-study/id6760129062) 展示“每日少量内容—自测—识别章节”的学习流程；[Te Ara Whānui 商店](https://apps.apple.com/us/app/te-ara-wh%C4%81nui/id6463694314) 展示地图、触读和个人录音。这些是厂商列示的具体动作，尚无留存率、娱乐性或情绪支持效果证据。

[Dechen 政策](https://www.dechen.study/privacy) 将本地提醒与账户、分析服务分别说明。因此“提醒保存在本机”不能概括为整个应用不处理个人数据。其他商店的“不收集数据”也仅按开发者声明保存。

## 文化实体与语境

- [Chahk](https://www.metmuseum.org/art/collection/search/309404)：玛雅雨、风暴与雷电神祇；依据限定为馆藏雕像与相关历史语境。
- [Brigit 女神](https://www.ucc.ie/en/smg/newsevents/brigit-saint-or-goddess.html)：保留女神和圣人关系的学术争论，不合并圣人或 Brigantia。
- [Allah](https://islamiccenter.org/the-all-beautiful-names-of-god)：按伊斯兰独一神概念记录；至美尊名不拆为多位神。
- [God and Goddess](https://churchofwicca.org/faq.htm)：限定为 NC Piedmont Church of Wicca 自治社群的解释，不视为所有威卡分支统一教义。
- [Ehécatl Quetzalcóatl](https://lugares.inah.gob.mx/es/node/5908)：限定墨西加风神及考古项目语境；该页列示 CC BY-NC-ND，商业内容再用和改编需另行授权。

没有下载图像、整篇经典、仪式内容或训练材料。

## 复核与缺口

OpenIfá 本轮仍零行正文，保留候选。Labyrinthos 官网的免费应用与学习介绍仍可读，应用入口为空。NanYi 仍列示易学产品与 AI 自述，另有独立六爻产品线索，本轮没有跨产品合并。

道教和安第斯类别各新增一个已读开发者资料的文化阅读或导览应用；这不表示宗教权威、精神支持功能或内部文化分支已覆盖。39 个宽泛研究类别中，38 个现有已读官方资料的产品／资源，仍不能称为全球覆盖。

古代两河 AMGG 首页仍超时。UNESCO Ifá 页仍需人机验证；Diyanet 读取报错，Islamic Relief 返回 403，MNA 指定页面返回 468。均保留访问失败事实，没有将搜索摘要冒充已读正文，也没有绕过验证。Orunmila 本轮未新增。

数据库最近一次本轮之前的完成记录为 10 月 19 日；未见 10 月 20、21 日的执行记录，原因未确认。本轮只记录今天实际完成的工作，不回填未执行日期。

## 数据与校验

| 项目 | 本轮前 | 本轮后 |
|---|---:|---:|
| 网站条目 | 78 | 87 |
| 产品身份 | 77 | 86 |
| 神祇与文化实体 | 43 | 48 |
| 来源观察 | 183 | 214 |
| 查询执行记录 | 139 | 162 |
| 训练样本 | 0 | 0 |

实际执行 12 个计划查询及 13 次补充查询；其中两个补充查询各重复一次，数据库按“运行＋查询”唯一约束保留 23 条不同查询执行。没有把计划生成当作搜索完成。

SQLite 完整性与外键检查通过；运行已完成，无悬挂 running 记录。3 处 patch 的产品 key、未修改字段和原证据均核对保留，导入回执哈希匹配。应用导出包含 79 个探索产品，排除候选网站、概念与退役条目；所有 available_inside_aggregator 仍为 false。本轮 Bi Kahve 已排除。既有 Sefaria、Prokerala 的网站已读官方资料，但产品身份的 availability 仍为 unverified；现有脚本保留这两项作为站外探索，发布状态需后续复核，不能当作已可接入。

前备份：backups/20261022-102307-19ce55e3.sqlite3。后备份：backups/20261022-103328-0113444c.sqlite3。备份和最终文件一致性检查结果见审计记录。

- [不可变入库批次](C:/Users/ac_marko_test/fortune-db/catalog/runs/2026-10-22-daily-01.json)
- [访问记录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-22-daily-01-access-checks.json)
- [审计记录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-10-22-daily-01-audit.json)
- [完整目录报告](C:/Users/ac_marko_test/fortune-db/reports/latest.md)
- [研究目录导出](C:/Users/ac_marko_test/fortune-db/exports/catalog.json)
- [应用目录导出](C:/Users/ac_marko_test/fortune-db/exports/app_catalog.json)

没有购买、开户、登录第三方产品、申请合作、提交个人资料或执行模型训练。

