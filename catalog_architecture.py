"""Evidence, product identity and application-facing catalog projections."""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path


def payload_hash(batch):
    return hashlib.sha256(json.dumps(batch, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def validate_batch(batch):
    if not isinstance(batch, dict):
        raise ValueError('导入批次必须是 JSON 对象')
    if batch.get('format_version', 1) != 1:
        raise ValueError('不支持的批次格式版本')
    if not isinstance(batch.get('run_id'), str) or not batch['run_id'].strip():
        raise ValueError('run_id 必须是非空字符串')
    for field in ('sources', 'sites', 'entities', 'searches', 'insights'):
        if field in batch and (not isinstance(batch[field], list) or not all(isinstance(x, dict) for x in batch[field])):
            raise ValueError(f'{field} 必须是对象数组')
    for s in batch.get('sites', []):
        if s.get('update_mode', 'snapshot') == 'snapshot' and not all(field in s for field in ('traditions', 'features', 'integrations')):
            # Legacy format can omit integrations; omission is never used to clear existing integrations.
            if not all(field in s for field in ('traditions', 'features')):
                raise ValueError('产品快照需提供 traditions 和 features')
        for field in ('traditions', 'features', 'integrations', 'languages', 'countries', 'platforms'):
            if field in s and not isinstance(s[field], list):
                raise ValueError(f'产品的 {field} 必须是数组')
        if s.get('update_mode', 'snapshot') not in ('snapshot', 'patch'):
            raise ValueError('update_mode 必须是 snapshot 或 patch')


def default_product_key(url):
    # Different URLs are separate products until an explicit identity assertion groups them.
    return 'product-' + hashlib.sha256(url.encode('utf-8')).hexdigest()[:20]


def attach_product(conn, site_id, site, source_ids, at):
    current = conn.execute('SELECT product_key FROM product_sites WHERE site_id=?', (site_id,)).fetchone()
    profile = site.get('product', {})
    url = conn.execute('SELECT url FROM sites WHERE id=?', (site_id,)).fetchone()[0]
    key = profile.get('key') or (current[0] if current else default_product_key(url))
    existing = conn.execute('SELECT * FROM products WHERE product_key=?', (key,)).fetchone()
    identity_source = source_ids[profile.get('source_key', site['source_key'])]
    if current and key != current[0] or not current and existing:
        if not profile.get('identity_notes'):
            raise ValueError('合并不同网站为同一产品需有 identity_notes 与官方证据')
        require_opened(conn, identity_source, ('official', 'official_store', 'api_docs'))
    availability = profile.get('availability', existing['availability'] if existing else 'unverified')
    if 'availability' in profile and availability != 'unverified':
        require_opened(conn, identity_source, ('official', 'official_store', 'api_docs'))
    if not existing or existing['updated_at'] <= at:
        conn.execute('''INSERT INTO products(product_key,name,availability,availability_source_id,context_notes,updated_at)
          VALUES(?,?,?,?,?,?) ON CONFLICT(product_key) DO UPDATE SET name=excluded.name,
          availability=excluded.availability,availability_source_id=excluded.availability_source_id,
          context_notes=excluded.context_notes,updated_at=excluded.updated_at''',
          (key, profile.get('name', existing['name'] if existing else site['name']), availability,
           identity_source if 'availability' in profile else existing['availability_source_id'] if existing else None,
           profile.get('context_notes', existing['context_notes'] if existing else ''), at))
    conn.execute('INSERT INTO product_sites VALUES(?,?,?) ON CONFLICT(site_id) DO UPDATE SET product_key=excluded.product_key,identity_source_id=excluded.identity_source_id',
                 (site_id, key, identity_source))


def require_opened(conn, source_id, kinds):
    row = conn.execute('SELECT access_status,source_kind FROM sources WHERE id=?', (source_id,)).fetchone()
    if not row or row['access_status'] != 'opened' or row['source_kind'] not in kinds:
        raise ValueError('声明需要已打开的对应官方来源')


def ensure_products(conn):
    for s in conn.execute('SELECT s.* FROM sites s LEFT JOIN product_sites ps ON ps.site_id=s.id WHERE ps.site_id IS NULL').fetchall():
        key = default_product_key(s['url'])
        conn.execute('INSERT OR IGNORE INTO products(product_key,name,updated_at) VALUES(?,?,?)', (key, s['name'], s['last_seen_at']))
        conn.execute('INSERT INTO product_sites VALUES(?,?,?)', (s['id'], key, s['primary_source_id']))


def snapshot_site(conn, url):
    row = conn.execute('SELECT * FROM sites WHERE url=?', (url,)).fetchone()
    if not row:
        raise ValueError('找不到网站；patch 仅可更新已有条目')
    site_id = row['id']
    key = lambda sid: 'existing-source-' + str(sid)
    site = {field: row[field] for field in ('url','name','kind','summary','ai_status','verification_status','pricing_notes','personal_data_notes','wellbeing_notes')}
    for field in ('languages','countries','platforms'):
        site[field] = json.loads(row[field + '_json'])
    site['source_key'] = key(row['primary_source_id'])
    site['traditions'] = [r[0] for r in conn.execute('SELECT tradition_slug FROM site_traditions WHERE site_id=?', (site_id,))]
    site['features'] = [{'slug': r['feature_slug'], 'details': r['details'], 'source_key': key(r['source_id'])}
                        for r in conn.execute('SELECT * FROM site_features WHERE site_id=?', (site_id,))]
    site['integrations'] = [{**{field:r[field] for field in ('mode','status','url','auth_notes','licensing_notes')}, 'source_key': key(r['source_id'])}
                            for r in conn.execute('SELECT * FROM integrations WHERE site_id=?', (site_id,))]
    product = conn.execute('SELECT p.* FROM product_sites ps JOIN products p ON p.product_key=ps.product_key WHERE ps.site_id=?', (site_id,)).fetchone()
    if product:
        site['product'] = {'key':product['product_key'],'name':product['name'],'availability':product['availability'],
                           'context_notes':product['context_notes'],'source_key':key(product['availability_source_id'] or row['primary_source_id'])}
    fields = ('summary','ai_status','verification_status','languages','countries','platforms','pricing_notes','personal_data_notes','wellbeing_notes')
    site['field_sources'] = {}
    for field in fields:
        c = conn.execute('SELECT source_id FROM field_claims WHERE site_id=? AND field_name=? AND observed_at<=? ORDER BY observed_at DESC,id DESC LIMIT 1', (site_id, field, row['last_seen_at'])).fetchone()
        site['field_sources'][field] = key(c[0] if c else row['primary_source_id'])
    source_ids = {row['primary_source_id']}
    source_ids.update(r[0] for r in conn.execute('SELECT source_id FROM site_sources WHERE site_id=?', (site_id,)))
    source_ids.update(int(k.rsplit('-',1)[-1]) for k in site['field_sources'].values())
    for f in site['features'] + site['integrations']:
        source_ids.add(int(f['source_key'].rsplit('-',1)[-1]))
    if product and product['availability_source_id']:
        source_ids.add(product['availability_source_id'])
    sources = []
    for sid in sorted(source_ids):
        s = conn.execute('SELECT * FROM sources WHERE id=?', (sid,)).fetchone()
        sources.append({'key':key(sid),'url':s['original_url'],'title':s['title'],'publisher':s['publisher'],
                        'source_kind':s['source_kind'],'access_status':s['access_status'],'retrieved_at':s['retrieved_at'],
                        'published_at':s['published_at'],'summary':s['summary'],'training_rights':s['training_rights'],'rights_notes':s['rights_notes']})
    return {'sites':[site],'sources':sources}


def merge_patch(conn, incoming, source_ids, canonical_url):
    snapshot = snapshot_site(conn, canonical_url(incoming['url']))
    base = snapshot['sites'][0]
    for s in snapshot['sources']:
        source_ids[s['key']] = int(s['key'].rsplit('-',1)[-1])
    proofs = dict(base['field_sources'])
    for field in incoming:
        if field in proofs:
            proofs[field] = incoming.get('field_sources', {}).get(field, incoming.get('source_key', base['source_key']))
    proofs.update(incoming.get('field_sources', {}))
    base.update(incoming)
    base['field_sources'] = proofs
    return base


def claim(conn, run_id, at, source_id, field_name, value, *, site_id=None, entity_id=None):
    s = conn.execute('SELECT source_kind,access_status FROM sources WHERE id=?', (source_id,)).fetchone()
    level = 'uncertain' if s['access_status'] != 'opened' else 'institution_statement' if s['source_kind'] == 'institution' else 'vendor_statement'
    conn.execute('INSERT INTO field_claims(run_id,site_id,entity_id,field_name,value_json,source_id,evidence_level,observed_at) VALUES(?,?,?,?,?,?,?,?)',
                 (run_id, site_id, entity_id, field_name, json.dumps(value, ensure_ascii=False), source_id, level, at))


def record_site_claims(conn, run_id, at, site_id, site, source_ids):
    overrides = site.get('field_sources', {})
    for field in ('summary', 'ai_status', 'verification_status', 'languages', 'countries', 'platforms', 'pricing_notes', 'personal_data_notes', 'wellbeing_notes'):
        if field in site:
            sid = source_ids[overrides.get(field, site['source_key'])]
            claim(conn, run_id, at, sid, field, site[field], site_id=site_id)
    for f in site.get('features', []):
        item = {'slug': f} if isinstance(f, str) else f
        sid = source_ids[item.get('source_key', site['source_key'])]
        claim(conn, run_id, at, sid, 'feature:' + item['slug'], item.get('details', '官方功能说明'), site_id=site_id)


def record_checks(conn, run_id, at, site_id, site, source_ids, canonical_url):
    for c in site.get('integration_checks', []):
        url = canonical_url(c['url'])
        if not conn.execute('SELECT 1 FROM integrations WHERE site_id=? AND mode=? AND url=?', (site_id, c['mode'], url)).fetchone():
            raise ValueError('接入检查必须引用当前存在的接入方式')
        permission_sid = source_ids[c['permission_source_key']] if c.get('permission_source_key') else None
        if c.get('commercial_permission', 'unknown') == 'permitted':
            require_opened(conn, permission_sid, ('official', 'api_docs'))
        conn.execute('''INSERT INTO integration_checks(run_id,site_id,mode,url,commercial_permission,permission_source_id,
          credentials_status,functional_test,test_evidence,notes,checked_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)''',
          (run_id, site_id, c['mode'], url, c.get('commercial_permission', 'unknown'), permission_sid,
           c.get('credentials_status', 'unknown'), c.get('functional_test', 'not_tested'), c.get('test_evidence', ''), c.get('notes', ''), at))


def seed_needs(conn, root):
    data = json.loads((root / 'catalog' / 'user_needs.json').read_text(encoding='utf-8'))
    for n in data['needs']:
        conn.execute('INSERT INTO user_needs VALUES(?,?,?) ON CONFLICT(slug) DO UPDATE SET name_zh=excluded.name_zh,description=excluded.description', (n['slug'], n['name_zh'], n['description']))
        for f in n['features']:
            conn.execute('INSERT OR IGNORE INTO feature_needs(feature_slug,need_slug) VALUES(?,?)', (f, n['slug']))


def health(conn, now):
    return {'schema_version': conn.execute('PRAGMA user_version').fetchone()[0],
            'integrity': [r[0] for r in conn.execute('PRAGMA integrity_check')],
            'foreign_key_errors': [tuple(r) for r in conn.execute('PRAGMA foreign_key_check')],
            'sites_without_product': conn.execute('SELECT count(*) FROM sites s LEFT JOIN product_sites ps ON ps.site_id=s.id WHERE ps.site_id IS NULL').fetchone()[0],
            'running_runs': [dict(r) for r in conn.execute("SELECT * FROM research_runs WHERE status='running'")],
            'products_by_availability': [dict(r) for r in conn.execute('SELECT availability,count(*) AS count FROM products GROUP BY availability')],
            'integrations_by_readiness': [dict(r) for r in conn.execute('SELECT readiness,count(*) AS count FROM integration_readiness GROUP BY readiness')],
            'sites_with_field_evidence': conn.execute('SELECT count(DISTINCT site_id) FROM field_claims').fetchone()[0],
            'generated_at': now}


def export_app(conn, at):
    products = []
    for p in conn.execute("SELECT * FROM products WHERE availability NOT IN ('concept','retired') AND EXISTS(SELECT 1 FROM product_sites ps JOIN sites s ON s.id=ps.site_id WHERE ps.product_key=products.product_key AND s.verification_status='official_page_checked') ORDER BY name"):
        urls, features, needs, traditions, integrations = [], set(), set(), set(), []
        for s in conn.execute("SELECT s.*,src.original_url AS source_url FROM product_sites ps JOIN sites s ON s.id=ps.site_id JOIN sources src ON src.id=s.primary_source_id WHERE ps.product_key=? AND s.verification_status='official_page_checked'", (p['product_key'],)):
            urls.append({'url': s['url'], 'source_url': s['source_url'], 'summary': s['summary'], 'languages': json.loads(s['languages_json']), 'ai_status': s['ai_status'], 'last_checked_at': s['last_seen_at']})
            features.update(r[0] for r in conn.execute('SELECT feature_slug FROM site_features WHERE site_id=?', (s['id'],)))
            traditions.update(r[0] for r in conn.execute('SELECT tradition_slug FROM site_traditions WHERE site_id=?', (s['id'],)))
            integrations += [dict(r) for r in conn.execute('SELECT * FROM integration_readiness WHERE site_id=?', (s['id'],))]
        for f in features:
            needs.update(r[0] for r in conn.execute('SELECT need_slug FROM feature_needs WHERE feature_slug=?', (f,)))
        products.append({'product_key': p['product_key'], 'name': p['name'], 'availability': p['availability'], 'cultural_review': p['cultural_review'],
                         'entrypoints': urls, 'features': sorted(features), 'need_hypotheses': sorted(needs), 'traditions': sorted(traditions),
                         'integration_research': integrations, 'available_inside_aggregator': False})
    return {'format_version': 1, 'generated_at': at, 'purpose': 'Future app discovery catalog; no live provider integrations.',
            'products': products, 'needs': [dict(r) for r in conn.execute('SELECT * FROM user_needs')],
            'traditions': [dict(r) for r in conn.execute('SELECT * FROM traditions')]}
