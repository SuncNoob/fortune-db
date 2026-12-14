# 全球文化产品目录与聚合网站架构

当前实现的是 SQLite 研究与应用目录层，版本为 3。联网采集由当前聊天的定时任务或人工触发完成。未来网站的用户账户、会话、计费及真实供应商调用在独立运行层实现；本项目已提供该运行层可消费的目录导出。

## 数据如何流动

联网搜索 → 打开来源 → JSON 批次 → 格式验证 → SQLite 原子导入 → 产品与证据目录 → 目录报告和应用数据导出。

导入使用 `BEGIN IMMEDIATE` 串行写入。来源、关联、观察、查询执行和导入回执在同一事务内提交。任何验证或外键错误都会回滚该批次。`import_receipts` 保存内容哈希，原批次重试返回已保存结果；同一运行编号导入不同内容会拒绝，修订使用新的编号。

`schema.sql` 保留最初模型；`schema_v3.sql` 添加产品、字段证据、运行回执、接入检查、用户需求和查询视图。初始化可以升级现有版本 1 或 2，升级前应备份。`schema_migrations` 记录版本及应用时间。导入格式版本独立于数据库版本，当前为 1。

## 核心模型

| 层 | 实现 | 用途 |
|---|---|---|
| 产品身份 | products 和 product_sites | 把官方网页、商店页与课程入口关联到同一产品。跨网站合并需要官方来源与 identity_notes。 |
| 网站观察 | sites 和 site_observations | 保存当前属性与每批次完整观察。 |
| 文化知识 | traditions entities entity_traditions entity_observations | 保留神名、实体类型、文化差异和历史。 |
| 字段证据 | sources field_claims | 将语言、价格、AI 声称、功能等分别关联到证据；记录厂商陈述、机构陈述或不确定状态。 |
| 用户需求 | user_needs 和 feature_needs | 把功能映射到六类需求；映射是待验证的设计假设。 |
| 对接研究 | integrations integration_checks integration_readiness | 分开跟踪文档、许可、凭证和接口试验。 |
| 应用投影 | capability_catalog 和 app_catalog.json | 输出已读官方资料的探索目录，并保留文化审核状态。 |
| 研究与学习 | research_runs search_executions insights training_ready | 记录实际搜索、缺口、研究假设和后续授权样本。 |

旧条目的字段证据不会凭空补造。只有重新观察或带有旧证据的 patch 才会写入字段记录，因此 health 中的字段覆盖率初期可能低于网站总数。

## 两种更新方式

完整快照使用 `update_mode: snapshot`，明确提供 traditions、features 和 integrations，适合新条目或完整复核。旧格式省略 integrations 时保留已有接入信息，避免意外清除。

局部复核使用 `update_mode: patch`，必须引用已有 URL。仅覆盖明确提交的字段；未提交的价格、语言、平台、功能和接入信息保留，且继续引用原来源。提交列表表示替换该列表，修改前可执行 snapshot 命令查看当前数据。

```powershell
python fortune_db.py snapshot https://labyrinthos.co/ --out reports/current-snapshot.json
python fortune_db.py import catalog/runs/new-run.json
python fortune_db.py health
python fortune_db.py export-app
```

局部复核的最小批次：

```json
{
  "format_version": 1,
  "run_id": "REPLACE_WITH_NEW_RUN_ID",
  "observed_at": "2026-10-14T09:00:00+08:00",
  "status": "completed",
  "sources": [{
    "key": "recheck",
    "url": "https://example.com/",
    "title": "本次复核",
    "source_kind": "official",
    "access_status": "opened",
    "summary": "实际打开页面后的自主概括"
  }],
  "sites": [{
    "url": "https://example.com/",
    "update_mode": "patch",
    "source_key": "recheck",
    "summary": "本次核实到的说明"
  }]
}
```

字段有单独证据时使用 `field_sources`，例如 `{"pricing_notes":"pricing-page"}`。同一来源的检索时间、摘要和权限元数据发生冲突时应产生新的来源观察，保留证据演变。

## 发布与对接状态

产品状态分为 unverified、vendor_listed、concept、retired。vendor_listed 表示官方说明有发布或使用入口，仍需实测。概念和退役产品保留在研究数据库，应用目录导出会排除。

接入状态依次判断文档、用途许可、凭证、功能试验，结果为 needs_documentation、needs_permission、needs_credentials、needs_test、ready_for_trial 或 restricted。ready_for_trial 表示可以进入接入试验，不是自动上线许可。

应用目录中的 `available_inside_aggregator` 当前统一为 false；未来运行层根据实际部署、供应商授权、文化内容审核和健康检查开启功能。不会因为找到某个 API 文档就把它展示成已可在本站使用。

## 未来网站运行层

| 模块 | 责任 | 对本目录的依赖 |
|---|---|---|
| 首页与探索页 | 按需求、文化、语言和体验类型导航 | export-app 的产品、需求、传统与来源 |
| 体验编排 | 选择内部练习、授权内容或供应商服务 | capability_catalog 与接入检查结果 |
| 供应商适配 | 统一输入、输出、失败处理和用量记录 | integrations 和经过核实的输入要求 |
| 文化知识检索 | 返回有语境与出处的介绍 | entities 与字段证据；具体内容需按许可使用 |
| 私人空间 | 保存用户主动授权的收藏与日记 | 独立用户数据库，不写入研究目录 |
| 运营审核 | 修订来源、文化术语、许可和发布状态 | 审核界面及现有证据数据 |

初期使用 SQLite 和批次导出即可支撑研究目录与原型。多用户运行层根据真实写入并发、备份和部署需求再选择存储；目前不预先增加分布式系统。

## 互动娱乐方向

当前产品方向以场景操作、小游戏、分支变化、收藏与渐进叙事组织体验。文化目录给章节提供可追溯的事实，玩法和故事配置决定用户如何接触这些内容。

`catalog/experience_blueprint.json` 是首章体验的配置草案，包含步骤、动作、即时反馈、分支、文字预算和文化引用。未来运行层按“动作事件 → 状态变化 → 场景反馈 → 可展示的文字层级”执行，记录玩家选择和解锁进度。

章节、故事节点、解锁规则、场景物件、玩家进度和收藏物将归于游戏与用户运行层。研究目录保持现有职责；prototype 中的选择和收藏当前只保存在可视化互动状态，不写入 SQLite 或调用生成模型。
