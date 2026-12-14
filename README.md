# 全球玄学 AI 与精神支持产品数据库

目标：逐步搜索全球文化相关的玄学、信仰实践和精神支持应用，建立可追溯的 SQLite 目录，为以后的网站聚合、功能接入和价值研究提供依据。

数据库：`data/fortune.sqlite3`。可阅读的目录和覆盖进度：`reports/latest.md`。机器可用的导出：`exports/catalog.json`。

从 GitHub 克隆或迁移到 Mac 后，先执行 `python3 setup_workspace.py` 从一致性快照恢复本地数据库；详见 [README_MAC.md](README_MAC.md)。Windows 使用 `python`。已有本地数据库不会被覆盖。

当前已建立产品、文化传统、功能、神祇与精神象征、来源、接入方式、查询执行、历史观察、价值假设和训练样本等表。初始数据保存在 `catalog/initial_research.json`，研究分类和多语言查询保存在 `catalog/taxonomy.json`。分类可以继续细分；39 个研究分类是起点，并未穷尽世界文化。

## 使用

只需 Python 3.10 或以上及其标准库，不需要安装依赖。

```powershell
python fortune_db.py init
python fortune_db.py stats
python fortune_db.py search "易经"
python fortune_db.py search "天照"
python fortune_db.py plan --limit 12 --out reports/next_plan.json
python fortune_db.py import catalog/initial_research.json
python fortune_db.py report
python fortune_db.py export
python fortune_db.py backup
python fortune_db.py check
python fortune_db.py health
python fortune_db.py export-app
python -m unittest discover -s tests -v
```

路径按脚本目录定位，换一个终端工作目录也不会创建另一个数据库。使用 `--db 路径` 可操作独立的测试数据库。备份使用 SQLite backup API，适用于 WAL 模式，不能仅复制正在使用的主文件代替完整备份。

## 每日搜索

每日北京时间 09:00 由当前聊天的 Codex 定时任务唤醒，读取 `DAILY_RESEARCH.md`，调用联网搜索工具核实来源，再通过 JSON 批次导入本地数据库。CLI 负责计划、存储、去重、导出和校验；脚本本身不内置搜索引擎或网页爬虫。电脑需开机、应用运行、目录可访问且可联网。

计划按区域轮换，每次选择不同文化的查询，同时提供最久未复核的网站。未找到可靠产品会记录 `no_verified_result`，以后仍可再次搜索；不会虚构产品补足覆盖。官方页面不可读或只有搜索摘要的条目保存为候选。

实际配置记录在 `schedule.json`；每日保留 `catalog/runs/` 导入批次以及 `reports/daily/` 报告，主要目录更新到 `reports/latest.md`。

## 数据含义

- `sites`：产品 URL、功能概括、AI 状态、平台、语言、价格与个人数据说明。`official_page_checked` 仅指查看了官方资料，不代表登录、付费或实测。
- `traditions` / `site_traditions`：可细分的文化研究分类，允许一款产品关联多个分类。
- `entities` / `entity_traditions`：本地神名、别名、类型、语境与证据，区分神、kami、菩萨、祖先、象征与独一神概念，不根据功能相似性合并。
- `features` / `site_features`：产品功能及其来源，支持后续按客户需求整理。
- `sources`：原始链接、读取状态、检索时间和自主编写的短摘要。摘要哈希只针对摘要，不是完整网页指纹。
- `integrations`：API、SDK、嵌入、跳转或合作的文档与状态。发现接口文档并不表示已经获得接入授权。
- `research_runs` / `search_queries` / `search_executions`：计划和实际执行情况；仅制定计划不会记作已搜索。
- `site_observations`：每次批次的完整产品观察，供比较历史变化。相同批次重复导入不会重复添加条目；多语言页面暂保留独立 URL，跨域同产品的人工合并留待复核。
- `insights`：有来源的产品价值假设以及下一步验证问题。
- `training_examples` / `training_ready`：预留训练样本。来源许可和样本许可都确认、具有授权证据并完成质量审核后，才可导出训练集。

未知字段用空数组、`unknown` 或“未核实”表达。AI 多为厂商自述；传统解释和厂商宣传都不作为科学预测或医疗治疗的已验证结论。

## 后续学习与价值提炼

第一阶段积累目录并进行来源审核；第二阶段根据客户需求比较功能、接入成本、文化覆盖与用户体验，优先采用检索和研究总结；第三阶段在有经过审核且授权明确的样本后，再决定是否训练模型。当前没有调用训练服务或产生已训练的模型。

初始报告已保存四个待验证假设：按当下需求组织入口、计算与解释分层、持续记录与复盘、保留文化语境。它们是可继续研究的方向，不能当作已经证明的商业价值。

## 版本 3 架构

详细模型与操作见 `ARCHITECTURE.md`。新增产品身份、发布状态、字段级证据、神祇历史、导入回执、接入就绪状态和六类用户需求。`exports/app_catalog.json` 可供后续网站原型读取；其中概念项目、退役产品和未核实的网站被排除，所有第三方能力目前均为站外探索与接入研究。

已导入的批次按运行编号和内容哈希冻结，原批次可重试；修订使用新编号。旧条目复核优先使用 `update_mode: patch`，避免页面信息缺失时覆盖已有数据。`snapshot` 命令可读出带来源的当前条目。迁移保留现有条目，并记录在 `schema_migrations`。
