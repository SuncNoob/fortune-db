# 在 Mac 继续 fortune-db

本项目只依赖 Python 3.10+ 标准库。仓库保留研究批次、报告、来源记录、程序、原型和一致性数据库快照；本机正在使用的 SQLite 文件与 WAL/SHM 不通过 Git 同步。

首次克隆私有仓库时，先用自己的 GitHub 账号完成 Git 访问认证：

```sh
git clone https://github.com/SuncNoob/fortune-db.git
cd fortune-db
python3 --version
python3 setup_workspace.py
python3 fortune_db.py check
python3 fortune_db.py stats
```

setup_workspace.py 会校验快照哈希，在本地数据库不存在时恢复 data/fortune.sqlite3；已有数据库会保留。它还写入被 Git 忽略的 LOCAL_WORKSPACE.md 和 local_schedule.json，供后续研究使用本机绝对路径。初始化不是重新导入批次，也不会重建已积累的数据。

用 Mac 上的 Codex 打开此目录，先读 LOCAL_WORKSPACE.md、DAILY_RESEARCH.md、README.md，以及 reports/latest.md。原型位于 prototype/echo-islands-play.html。历史报告内部分绝对文件链接仍指向原 Windows 路径；原始批次保持不变，文件内容可从相应的仓库相对路径查阅。

## 定时研究迁移

schedule.json 是原机器的配置记录，复制文件不会创建实际任务。请在 Mac 的项目聊天中核对原任务 ai：将项目目录和任务提示中的 Windows 路径改为 LOCAL_WORKSPACE.md 中的路径，保持 Asia/Shanghai 每天09:00，先手动试运行。确认 Mac 成功执行后再停用 Windows 端重复研究，避免两个数据库各自发展。此仓库没有修改或停用原任务。

可交给 Mac 端 Codex 的接续说明：

> 请继续 fortune-db。先读 LOCAL_WORKSPACE.md、DAILY_RESEARCH.md、README.md、reports/latest.md；执行数据库检查与统计。数据库已从快照恢复，不要重新初始化空库或重复导入批次。后续按原流程进行多语言官方来源研究。请核对每日北京时间09:00的任务，将目录改为本机项目目录；没有购买、注册第三方账户、联系合作或训练模型的授权。产品创意尚待用户决定，先积累有出处的数据。Cantian临时研究已暂停。

需要访问本机文件的定时任务应在桌面应用和本机项目中执行，并保持电脑与应用可用。参见[官方定时任务说明](https://learn.chatgpt.com/docs/automations?surface=app)。

## 后续两台机器之间交接

以一台机器作为当前研究数据的写入端。每次交接前，在写入端执行：

```sh
python3 fortune_db.py check
python3 sync_snapshot.py
git add catalog reports exports data/fortune.snapshot.sqlite3 data/snapshot_manifest.json
git commit -m "Update research catalog snapshot"
git push
```

Windows 使用 python 替代 python3。sync_snapshot.py 使用 SQLite backup API 生成一致性快照，不直接复制运行中的主文件。

另一台机器先 git pull。若本地已有研究数据库，setup_workspace.py 不会覆盖它；先备份本地库，再由 Codex 核对两端 research_runs 与导入回执，决定切换快照或导入缺失批次。不要让 Git 自动合并二进制数据库，也不要在两端同时运行每日研究。

CLI 本身不执行联网搜索，仍需由能联网的聊天环境完成搜索与来源核实。REA 是先前单独研究工具，不是运行目录数据库的必需依赖；登录状态、插件和聊天历史不包含在本仓库中。
