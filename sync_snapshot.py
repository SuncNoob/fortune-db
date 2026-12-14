"""Publish a consistent SQLite snapshot for transfer through Git."""
from __future__ import annotations

import hashlib
import json
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parent
TABLES = ('sites', 'entities', 'sources', 'search_executions', 'research_runs', 'import_receipts')


def make_snapshot(root: Path = ROOT) -> dict:
    source = root / 'data' / 'fortune.sqlite3'
    if not source.is_file():
        raise FileNotFoundError('Local database missing; run setup_workspace.py first.')
    target = source.with_name('fortune.snapshot.sqlite3')
    temporary = source.with_name('.snapshot-' + uuid4().hex + '.sqlite3')
    with closing(sqlite3.connect(source.resolve().as_uri() + '?mode=ro', uri=True)) as src:
        with closing(sqlite3.connect(temporary)) as dst:
            src.backup(dst)
            dst.execute('PRAGMA journal_mode=DELETE')
            if dst.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
                raise RuntimeError('Snapshot integrity check failed.')
            if dst.execute('PRAGMA foreign_key_check').fetchall():
                raise RuntimeError('Snapshot foreign key check failed.')
            counts = {t: dst.execute('SELECT COUNT(*) FROM ' + t).fetchone()[0] for t in TABLES}
            version = dst.execute('PRAGMA user_version').fetchone()[0]
    temporary.replace(target)
    manifest = {
        'format_version': 1,
        'created_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'snapshot': 'data/fortune.snapshot.sqlite3',
        'sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
        'schema_version': version,
        'counts': counts,
    }
    target.with_name('snapshot_manifest.json').write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return manifest


if __name__ == '__main__':
    print(json.dumps(make_snapshot(), ensure_ascii=False, indent=2))
