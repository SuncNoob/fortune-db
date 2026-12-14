# 全球玄学与精神支持产品每日研究

2026 年 11 月 7 日，北京时间。本轮新增 7 个有官方资料及发布入口的产品／资源、1 个候选和 5 个文化实体，复核 3 个旧网站，新增 33 条来源观察。所有接口仍处于研究或试验准备阶段，没有在聚合站中启用。

## 新增产品与资源

| 产品／资源 | 已读官方功能说明 | 限制或待核实项 |
|---|---|---|
| [CDLI](https://cdli.earth/) | 楔形文献资料检索、书目与历史知识；[REST 文档](https://cdli.earth/docs/api) 列示 JSON、链接数据、铭文等输出 | 古代两河文化资料基础设施；接口未调用，图像和文字再用条件不同 |
| [AstroLogics Western API](https://developers.astrologics.in/reference/western) | 出生图、多种宫制、合盘和行运；未知出生时刻可留空角度、宫位并返回警告 | 需要账户与密钥；许可只覆盖条款允许的用途，未测试 |
| [MythologyNow](https://www.mythologynow.app/en) | 短音频、漫画、角色关系、完成故事解锁收藏卡、厂商自述 AI oracle | 希腊、北欧、埃及是当前列示范围；没有验证引用准确性、音频播放或解锁过程 |
| [易決](https://easyjue.com/) | 整理问题、选择起卦方式、局势和行动提示 | 免登录起卦、登录后首次完整解读免费是官网说明；隐私页读取失败 |
| [AI六爻](https://www.sixyao.cn/) | 六爻与大模型情境解释，列示 Android／鸿蒙入口 | iOS 标为即将上线；小米页超时；无幻觉、公正和准确性宣传未独立验证 |
| [曹洞宗経典](https://play.google.com/store/apps/details?hl=ja&id=jp.or.sotoshu) | 经书阅读、书签、滑动翻页、缩放与寺院查询链接 | [宗务庁目录](https://www.sotozen-net.or.jp/propagation/appli) 列免费；旧版系统兼容性需复核，不与心のノート等应用合并 |
| [Camino Medio](https://apps.apple.com/us/app/camino-medio/id6755344349) | 在线坐禅、带铃计时、活动日历、提醒与可选练习日记 | [社群介绍](https://caminomedio.org/en/prensa/la-comunidad-soto-zen-camino-medio-lanza-su-nueva-aplicacion-movil-para-acompanar-la-practica-meditativa/) 称免费无广告；未进入成员区或共修室 |

另存 [Ulukau](https://ulukau.org/) 为候选：[UH Hilo 图书馆](https://hilo.hawaii.edu/library/guides/hawaiian-collection/ulukau) 介绍其夏威夷语言、书籍、报纸和音乐资源，但原站本轮返回 403，不能以机构指南替代原站功能核实，已从应用导出排除。

MythologyNow 原站 HTML 返回 HTTP 200，并包含实际 Apple 与 Google 商店地址；Google 商店页在搜索工具中不可访问。因此仅保留“厂商列示发布”，没有认定安装、当前版本或使用成功。音频示例的六种语言也没有自动填作完整界面语种。

## 对接与再用边界

| 服务 | 本轮依据 | 当前接入状态 |
|---|---|---|
| CDLI | [条款](https://cdli.earth/terms-of-use) 区分图像商业再用与文字学术再用；不能扩写成整个商业产品或训练授权 | needs_permission |
| AstroLogics | [2026-10-29 版条款](https://developers.astrologics.in/legal/terms) 允许自有应用展示、缓存输出，禁止转售竞争性原始 API 等用途；付费地域和项目范围仍需匹配 | needs_credentials |
| Prokerala | [指南](https://api.prokerala.com/getting-started) 为 OAuth Client Credentials；[条款](https://api.prokerala.com/tos) 限制竞争性 API／数据库、相关提取复制训练与独立转售 | needs_permission |
| Sefaria | [文档](https://developers.sefaria.org/reference/getting-started) 说明当前已记录接口无需密钥；文本与翻译再用需按版本审核 | needs_permission |

没有开户、获取密钥、调用计算接口或下载语料。AstroLogics 的 permitted 只表示上述有限输出使用范围有条款依据，不代表已经签约或取得所有用途的授权；缓存文档本轮读取失败，不能推断供应商的数据保存行为。

Prokerala 首页列示免费层每月 5000 credits、每分钟 5 次请求；不能把 credits 数直接当成完整报告份数。现行指南作为当前接口入口，旧入口仍保留在历史观察中。

Prokerala、Sefaria 已由历史 unverified 发布状态更新为 vendor_listed，产品 key 保留。YaoWise 补充六次触控起卦与日历提醒细节；其语种段落枚举四种却称五种，未扩增已有语种。

## 文化实体与研究边界

新增：

- [Ra](https://egyptianmuseum.org/deities-ra)：太阳、王权和光的古埃及神祇；复合神形式不直接合并。
- [Osiris](https://egyptianmuseum.org/deities-osiris)：死者与来世领域的古埃及神祇，保持神话语境。
- [Frey 与 Njörd](https://www.sea.museum/en/learn/resource/vikings)：依据海事博物馆教育资料，区分 Frey、已收录 Freyja 与其父海神 Njörd。
- [三位一体](https://www.churchofengland.org/faith/what-we-believe)：保存圣公会机构对独一神、圣父圣子圣灵的表述，不拆成三神。

[Diné 政府声明](https://opvp.navajo-nsn.gov/260118-guardians-of-hozho-our-sacred-mountains/) 将圣山描述为生活中的亲属，强调保护土地和责任。本轮只保存短的语境说明，不把这类关系强套进现有神祇分类。Met 的[耆那艺术旧图录](https://www.metmuseum.org/exhibitions/listings/2009/jain-manuscript-painting/photo-gallery) 提供 jina／tirthankara 线索，但当前实体类型不足以准确区分解脱导师，因此没有强建为创造神或虚构角色。

Akan 查询命中[已收录的作者应用介绍](https://kwasikonadu.info/apps)，没有新增同名条目。土耳其语补查仍没有合格的新咖啡占卜官方 API 文档。Episcopal 信仰页、易決隐私页、部分商店及 AstroLogics 缓存页的访问失败均已记录，没有绕过访问限制。

本轮保存具体交互事实，没有新增未经验证的商业价值结论或训练样本。MythologyNow 的收藏反馈和禅修工具的持续记录是否有助于学习、回访或情绪支持，仍需后续体验与用户研究，不能从功能介绍直接认定。

## 覆盖与执行记录

CDLI 使现有 39 个宽泛研究类别各有至少一个已读官方资料的产品或资源入口；这只是目录分类的最低覆盖，不代表覆盖所有地区、语言、文化分支、神祇或信仰实践。文化审核仍待完成。

本轮之前最近完成记录为 2026-10-22；数据库未见 10 月 23 日至 11 月 6 日的研究运行记录，原因未确认。今天没有回填那些日期，也没有虚报连续执行。

实际完成 12 个计划查询与 10 个补充查询，包含中文、英语、日语和土耳其语；保留 22 条查询执行。

## 数据及校验

| 项目 | 本轮前 | 本轮后 |
|---|---:|---:|
| 网站条目 | 87 | 95 |
| 产品身份 | 86 | 94 |
| 神祇与文化实体 | 48 | 53 |
| 来源观察 | 214 | 247 |
| 查询执行 | 162 | 184 |
| 训练样本 | 0 | 0 |

SQLite 完整性、外键检查及前后备份校验通过，无悬挂运行。3 个旧网站未修改字段、原证据和产品 key 已核对保留。应用导出含 86 个产品，候选网站、概念及退役条目排除，所有 available_inside_aggregator 为 false。

字段证据复核发现 Sefaria 摘要中“无需密钥”的陈述应直接引用开发者指南，因此以独立证据更正批次修正；原批次没有改写，没有重复搜索或新增来源。两个批次的回执哈希匹配。

前备份：backups/20261107-155658-d319849e.sqlite3。后备份：backups/20261107-160742-ac9dcac9.sqlite3。

- [本轮不可变批次](C:/Users/ac_marko_test/fortune-db/catalog/runs/2026-11-07-daily-01.json)
- [字段证据更正批次](C:/Users/ac_marko_test/fortune-db/catalog/runs/2026-11-07-evidence-fix-01.json)
- [访问记录](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-11-07-daily-01-access-checks.json)
- [审计与备份检查](C:/Users/ac_marko_test/fortune-db/reports/daily/2026-11-07-daily-01-audit.json)
- [完整目录](C:/Users/ac_marko_test/fortune-db/reports/latest.md)
- [研究数据导出](C:/Users/ac_marko_test/fortune-db/exports/catalog.json)
- [应用探索目录](C:/Users/ac_marko_test/fortune-db/exports/app_catalog.json)

没有购买、申请账户或合作、发送消息给第三方、提交个人资料或执行模型训练。

