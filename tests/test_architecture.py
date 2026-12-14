import copy
import json
import unittest
from contextlib import closing

import catalog_architecture as architecture
import fortune_db as db
import test_catalog as common


class ArchitectureTests(unittest.TestCase):
    setUp = common.CatalogTests.setUp
    tearDown = common.CatalogTests.tearDown
    def patch_batch(self, run_id='patch-run'):
        return {'run_id':run_id,'observed_at':'2026-10-15T09:00:00+08:00',
                'sources':[{'key':'new','url':'https://labyrinthos.co/','title':'New check','source_kind':'official','access_status':'opened','summary':'Updated official explanation'}],
                'sites':[{'url':'https://labyrinthos.co/','update_mode':'patch','source_key':'new','summary':'新的概括'}]}

    def test_partial_recheck_keeps_old_fields_and_their_provenance(self):
        db.import_batch(self.conn, self.batch)
        site = self.conn.execute("SELECT * FROM sites WHERE name='Labyrinthos'").fetchone()
        old_source = site['primary_source_id']
        old_features = [r[0] for r in self.conn.execute('SELECT feature_slug FROM site_features WHERE site_id=?', (site['id'],))]
        db.import_batch(self.conn, self.patch_batch())
        updated = self.conn.execute('SELECT * FROM sites WHERE id=?', (site['id'],)).fetchone()
        self.assertEqual(updated['summary'], '新的概括')
        self.assertEqual(updated['pricing_notes'], site['pricing_notes'])
        self.assertEqual(old_features, [r[0] for r in self.conn.execute('SELECT feature_slug FROM site_features WHERE site_id=?', (site['id'],))])
        source = self.conn.execute("SELECT source_id FROM field_claims WHERE run_id='patch-run' AND field_name='pricing_notes'").fetchone()[0]
        self.assertEqual(source, old_source)

    def test_import_receipt_rejects_mutated_run(self):
        db.import_batch(self.conn, self.batch)
        self.assertTrue(db.import_batch(self.conn, self.batch)['replayed'])
        changed = copy.deepcopy(self.batch)
        changed['notes'] = 'A different payload'
        with self.assertRaises(ValueError):
            db.import_batch(self.conn, changed)

    def test_concept_is_excluded_from_application_catalog(self):
        batch = copy.deepcopy(self.batch)
        batch['sites'][0]['product'] = {'availability':'concept','source_key':'labyrinthos'}
        db.import_batch(self.conn, batch)
        export = architecture.export_app(self.conn, db.now())
        self.assertNotIn('Labyrinthos', {p['name'] for p in export['products']})
        self.assertIn('Labyrinthos', {r[0] for r in self.conn.execute('SELECT name FROM products')})

    def test_documented_api_is_not_ready_without_permission_and_test(self):
        db.import_batch(self.conn, self.batch)
        rows = self.conn.execute('SELECT * FROM integration_readiness').fetchall()
        self.assertEqual(len(rows), 2)
        self.assertEqual({r['readiness'] for r in rows}, {'needs_permission'})
        export = architecture.export_app(self.conn, db.now())
        self.assertTrue(all(p['available_inside_aggregator'] is False for p in export['products']))

    def test_different_sites_need_identity_evidence_to_merge(self):
        db.import_batch(self.conn, self.batch)
        key = self.conn.execute("SELECT product_key FROM products WHERE name='Labyrinthos'").fetchone()[0]
        patch = self.patch_batch('identity-run')
        patch['sites'][0]['product'] = {'key':key,'name':'Labyrinthos'}
        patch['sites'][0]['url'] = 'https://labyrinthos.co/new'
        patch['sites'][0]['update_mode'] = 'snapshot'
        patch['sites'][0].update({'name':'Another entry','kind':'web_tool','traditions':['tarot'],'features':['tarot'],'integrations':[]})
        with self.assertRaises(ValueError):
            db.import_batch(self.conn, patch)
        patch['sites'][0]['product']['identity_notes'] = 'Officially declared to be the same product.'
        db.import_batch(self.conn, patch)
        self.assertEqual(self.conn.execute('SELECT count(*) FROM product_sites WHERE product_key=?', (key,)).fetchone()[0], 2)

    def test_older_entity_cannot_alter_current_cultural_links(self):
        db.import_batch(self.conn, self.batch)
        older = copy.deepcopy(self.batch)
        older['run_id'] = 'old-entity'
        older['observed_at'] = '2026-10-13T09:00:00+08:00'
        older['sites'] = []; older['searches'] = []; older['insights'] = []
        older['entities'] = [older['entities'][0]]
        older['entities'][0]['traditions'] = ['norse']
        db.import_batch(self.conn, older)
        rows = self.conn.execute('SELECT tradition_slug FROM entity_traditions et JOIN entities e ON e.id=et.entity_id WHERE e.slug=?', (older['entities'][0]['slug'],)).fetchall()
        self.assertEqual([r[0] for r in rows], ['maori'])

    def test_source_metadata_conflict_is_not_silently_ignored(self):
        db.import_batch(self.conn, self.batch)
        conflicting = copy.deepcopy(self.batch)
        conflicting['run_id'] = 'conflicting-source'
        conflicting['sources'][0]['training_rights'] = 'restricted'
        with self.assertRaises(ValueError):
            db.import_batch(self.conn, conflicting)

    def test_http_nondefault_port_is_preserved(self):
        self.assertEqual(db.canonical_url('http://example.com:443/'), 'http://example.com:443/')
        self.assertEqual(db.canonical_url('https://example.com:80/'), 'https://example.com:80/')

    def test_entity_update_removes_explicitly_withdrawn_site_links(self):
        db.import_batch(self.conn, self.batch)
        changed = copy.deepcopy(self.batch)
        changed['run_id'] = 'entity-revision'
        changed['observed_at'] = '2026-10-15T09:00:00+08:00'
        changed['sites'] = []; changed['searches'] = []; changed['insights'] = []
        changed['entities'] = [next(e for e in changed['entities'] if e['slug'] == 'amaterasu')]
        changed['entities'][0]['site_urls'] = []
        db.import_batch(self.conn, changed)
        count = self.conn.execute("SELECT count(*) FROM site_entities se JOIN entities e ON e.id=se.entity_id WHERE e.slug='amaterasu'").fetchone()[0]
        self.assertEqual(count, 0)

    def test_entity_fields_can_reference_distinct_sources(self):
        changed = copy.deepcopy(self.batch)
        changed['entities'][0]['field_sources'] = {'context_notes':'norse'}
        db.import_batch(self.conn, changed)
        row = self.conn.execute("SELECT s.title FROM field_claims c JOIN sources s ON s.id=c.source_id JOIN entities e ON e.id=c.entity_id WHERE e.slug='ranginui' AND c.field_name='context_notes'").fetchone()
        self.assertEqual(row[0], '丹麦国家博物馆：北欧旧宗教')


if __name__ == '__main__':
    unittest.main()
