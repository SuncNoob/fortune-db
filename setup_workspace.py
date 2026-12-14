"""Restore a fresh checkout without overwriting an existing local database."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def setup(root: Path = ROOT) -> dict:
    if sys.version_info < (3, 10):
        raise RuntimeError('Python 3.10 or newer is required.')
    target = root / 'data' / 'fortune.sqlite3'
    restored = not target.exists()
    if restored:
        snapshot = target.with_name('fortune.snapshot.sqlite3')
        manifest = json.loads(target.with_name('snapshot_manifest.json').read_text(encoding='utf-8'))
        if hashlib.sha256(snapshot.read_bytes()).hexdigest() != manifest['sha256']:
            raise RuntimeError('Snapshot checksum mismatch; do not restore this checkout.')
        with closing(sqlite3.connect(snapshot.resolve().as_uri() + '?mode=ro', uri=True)) as src:
            if src.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
                raise RuntimeError('Snapshot integrity check failed.')
            with closing(sqlite3.connect(target)) as dst:
                src.backup(dst)
    with closing(sqlite3.connect(target.resolve().as_uri() + '?mode=ro', uri=True)) as db:
        integrity = db.execute('PRAGMA integrity_check').fetchone()[0]
        if integrity != 'ok' or db.execute('PRAGMA foreign_key_check').fetchall():
            raise RuntimeError('Local database integrity or foreign key check failed.')
        counts = {t: db.execute('SELECT COUNT(*) FROM ' + t).fetchone()[0]
                  for t in ('sites', 'entities', 'sources', 'research_runs')}
    config = root / 'local_schedule.json'
    if not config.exists():
        config.write_text(json.dumps({
            'automation_id': None, 'status': 'NEEDS_CONFIGURATION',
            'timezone': 'Asia/Shanghai', 'schedule_description': '每天北京时间上午09:00',
            'workspace': root.resolve().as_posix(),
            'database': target.resolve().as_posix(), 'workflow': 'DAILY_RESEARCH.md',
            'note': 'Local handoff metadata only; this file does not create a scheduled task.',
        }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (root / 'LOCAL_WORKSPACE.md').write_text(
        '# 本机项目路径\n\n'
        f'工作目录：`{root.resolve().as_posix()}`。\n\n'
        f'SQLite：`{target.resolve().as_posix()}`。\n\n'
        '每日研究先读取 DAILY_RESEARCH.md 和 README.md，使用本机路径。\n'
        'local_schedule.json 仅记录配置需求，不会创建或迁移应用中的定时任务。\n',
        encoding='utf-8')
    return {'restored_from_snapshot': restored, 'existing_database_preserved': not restored,
            'integrity': integrity, 'counts': counts, 'workspace': root.resolve().as_posix()}


if __name__ == '__main__':
    print(json.dumps(setup(), ensure_ascii=False, indent=2))
