import copy
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

import fortune_db as db


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.conn = db.connect(Path(self.temp.name) / 'test.sqlite3')
        db.init(self.conn)
        self.batch = json.loads((db.ROOT / 'catalog' / 'initial_research.json').read_text(encoding='utf-8'))

    def tearDown(self):
        self.conn.close()
        self.temp.cleanup()

    def test_seed_is_idempotent_and_references_are_valid(self):
        db.import_batch(self.conn, self.batch)
        before = db.stats(self.conn)
        db.import_batch(self.conn, self.batch)
        self.assertEqual(before, db.stats(self.conn))
        self.assertEqual(before['sites'], 21)
        self.assertEqual(before['verified_sites'], 18)
        self.assertEqual(before['entities'], 19)
        self.assertEqual(list(self.conn.execute('PRAGMA foreign_key_check')), [])
        self.assertEqual(self.conn.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
        original = self.conn.execute("SELECT original_url FROM sources WHERE title='Muslim Pro 官网'").fetchone()[0]
        self.assertEqual(original, 'https://www.muslimpro.com/')

    def test_url_dedup_and_functional_parameters(self):
        self.assertEqual(db.canonical_url('https://www.Example.com/?utm_source=ad&b=2&a=1#part'), 'https://example.com/?a=1&b=2')
        self.assertNotEqual(db.canonical_url('https://example.com/?lang=en'), db.canonical_url('https://example.com/?lang=zh'))
        with self.assertRaises(ValueError):
            db.canonical_url('file:///secret.txt')
        with self.assertRaises(ValueError):
            db.canonical_url('https://user:password@example.com/')

    def test_bad_batch_rolls_back_all_changes(self):
        db.import_batch(self.conn, self.batch)
        before = db.stats(self.conn)
        bad = copy.deepcopy(self.batch)
        bad['run_id'] = 'bad-run'
        bad['observed_at'] = '2026-10-15T09:00:00+08:00'
        bad['sites'][0]['features'] = ['nonexistent-feature']
        with self.assertRaises(sqlite3.IntegrityError):
            db.import_batch(self.conn, bad)
        self.assertEqual(before, db.stats(self.conn))

    def test_search_snippets_cannot_become_verified_products(self):
        bad = copy.deepcopy(self.batch)
        bad['sources'][0]['access_status'] = 'search_only'
        with self.assertRaises(ValueError):
            db.import_batch(self.conn, bad)
        self.assertEqual(db.stats(self.conn)['sites'], 0)

    def test_update_retains_history_and_stale_batch_cannot_revert_site(self):
        db.import_batch(self.conn, self.batch)
        changed = copy.deepcopy(self.batch)
        changed['run_id'] = 'new-run'
        changed['observed_at'] = '2026-10-15T09:00:00+08:00'
        changed['sites'] = [changed['sites'][0]]
        changed['sites'][0]['summary'] = '已更新的说明'
        changed['sites'][0]['features'] = ['tarot']
        changed['entities'] = []
        changed['searches'] = []
        changed['insights'] = []
        db.import_batch(self.conn, changed)
        stale = copy.deepcopy(self.batch)
        stale['run_id'] = 'stale-run'
        stale['observed_at'] = '2026-10-13T09:00:00+08:00'
        stale['sites'] = [stale['sites'][0]]
        stale['entities'] = []; stale['searches'] = []; stale['insights'] = []
        db.import_batch(self.conn, stale)
        site = self.conn.execute("SELECT id,summary FROM sites WHERE name='Labyrinthos'").fetchone()
        self.assertEqual(site['summary'], '已更新的说明')
        self.assertEqual([r[0] for r in self.conn.execute('SELECT feature_slug FROM site_features WHERE site_id=?', (site['id'],))], ['tarot'])
        self.assertEqual(self.conn.execute('SELECT count(*) FROM site_observations WHERE site_id=?', (site['id'],)).fetchone()[0], 3)

    def test_planning_does_not_claim_searches_and_rotates_all_queries(self):
        first = db.plan(self.conn, 12)
        self.assertEqual(len(first['queries']), 12)
        self.assertEqual(len({q['tradition_slug'] for q in first['queries']}), 12)
        self.assertGreaterEqual(len({q['region'] for q in first['queries']}), 8)
        self.assertEqual(db.stats(self.conn)['search_executions'], 0)
        visited = set()
        for day in range(1, 21):
            selected = db.plan(self.conn, 12)['queries']
            visited.update(q['id'] for q in selected)
            batch = {'run_id': f'plan-day-{day}', 'observed_at': f'2026-11-{day:02d}T09:00:00+08:00',
                     'searches': [{'query_id': q['id'], 'outcome': 'no_verified_result'} for q in selected]}
            db.import_batch(self.conn, batch)
        enabled = {r[0] for r in self.conn.execute('SELECT id FROM search_queries WHERE enabled=1')}
        self.assertEqual(visited, enabled)

    def test_timestamp_must_include_timezone(self):
        bad = copy.deepcopy(self.batch)
        bad['observed_at'] = '2026-10-14T09:00:00'
        with self.assertRaises(ValueError):
            db.import_batch(self.conn, bad)

    def test_training_export_requires_license_and_quality(self):
        db.import_batch(self.conn, self.batch)
        sid = self.conn.execute('SELECT min(id) FROM sources').fetchone()[0]
        with self.conn:
            self.conn.execute('INSERT INTO training_examples(source_id,prompt,response,rights_status,quality_status,created_at) VALUES(?,?,?,?,?,?)',
                              (sid, 'q', 'a', 'unknown', 'approved', db.now()))
        self.assertEqual(self.conn.execute('SELECT count(*) FROM training_ready').fetchone()[0], 0)
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("UPDATE training_examples SET rights_status='permitted'")
        self.conn.rollback()
        with self.conn:
            self.conn.execute("UPDATE training_examples SET rights_status='permitted',license_evidence_url='https://example.com/license'")
        self.assertEqual(self.conn.execute('SELECT count(*) FROM training_ready').fetchone()[0], 0)
        with self.conn:
            self.conn.execute("UPDATE sources SET training_rights='permitted' WHERE id=?", (sid,))
        self.assertEqual(self.conn.execute('SELECT count(*) FROM training_ready').fetchone()[0], 1)

    def test_backup_is_complete_in_wal_mode(self):
        db.import_batch(self.conn, self.batch)
        with closing(sqlite3.connect(Path(self.temp.name) / 'backup.sqlite3')) as dest:
            self.conn.backup(dest)
            self.assertEqual(dest.execute('SELECT count(*) FROM sites').fetchone()[0], 21)
            self.assertEqual(dest.execute('PRAGMA integrity_check').fetchone()[0], 'ok')


if __name__ == '__main__':
    unittest.main()
