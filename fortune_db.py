"""Global spiritual product research catalog. Python standard library only."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from contextlib import closing
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from uuid import uuid4

import catalog_architecture as architecture

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / 'data' / 'fortune.sqlite3'
SHANGHAI = timezone(timedelta(hours=8))


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def digest(obj):
    return hashlib.sha256(dump(obj).encode('utf-8')).hexdigest()


def canonical_url(url):
    parts = urlsplit(url.strip())
    if parts.scheme.lower() not in ('http', 'https') or not parts.hostname:
        raise ValueError(f'需要有效的 HTTP(S) URL: {url}')
    if parts.username or parts.password:
        raise ValueError('URL 不得包含账户凭证')
    host = parts.hostname.lower().encode('idna').decode('ascii')
    if host.startswith('www.'):
        host = host[4:]
    if ':' in host:
        host = '[' + host + ']'
    default_port = 80 if parts.scheme.lower() == 'http' else 443
    if parts.port and parts.port != default_port:
        host += ':' + str(parts.port)
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
             if not k.lower().startswith('utm_') and k.lower() not in ('fbclid', 'gclid')]
    # Preserve functional path, query parameters and HTTP/HTTPS distinctions.
    return urlunsplit((parts.scheme.lower(), host, parts.path or '/', urlencode(sorted(query)), ''))


def connect(path=DB_PATH):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys=ON')
    conn.execute('PRAGMA journal_mode=WAL')
    return conn


def init(conn):
    version = conn.execute('PRAGMA user_version').fetchone()[0]
    if version not in (0, 1, 2, 3):
        raise ValueError(f'不支持的数据库版本: {version}')
    conn.executescript((ROOT / 'schema.sql').read_text(encoding='utf-8'))
    if 'original_url' not in {r['name'] for r in conn.execute('PRAGMA table_info(sources)')}:
        conn.execute("ALTER TABLE sources ADD COLUMN original_url TEXT NOT NULL DEFAULT ''")
        conn.execute('UPDATE sources SET original_url=url')
    conn.commit()
    conn.executescript('BEGIN IMMEDIATE;\n' + (ROOT / 'schema_v3.sql').read_text(encoding='utf-8') + '\nCOMMIT;')
    taxonomy = json.loads((ROOT / 'catalog' / 'taxonomy.json').read_text(encoding='utf-8'))
    with conn:
        for t in taxonomy['traditions']:
            conn.execute('INSERT OR IGNORE INTO traditions VALUES(?,?,?,?)',
                         (t['slug'], t['name_zh'], t['region'], t['context_notes']))
            for q in t['queries']:
                conn.execute('INSERT OR IGNORE INTO search_queries(tradition_slug,language,query,purpose) VALUES(?,?,?,?)',
                             (t['slug'], q['language'], q['query'], q['purpose']))
        for f in taxonomy['features']:
            conn.execute('INSERT OR IGNORE INTO features VALUES(?,?,?)', (f['slug'], f['name_zh'], f['user_need']))
        conn.execute("INSERT OR IGNORE INTO metadata VALUES('created_at',?)", (now(),))
        conn.execute("INSERT OR REPLACE INTO metadata VALUES('timezone','Asia/Shanghai')")
        architecture.ensure_products(conn)
        architecture.seed_needs(conn, ROOT)
        conn.execute('INSERT OR IGNORE INTO schema_migrations VALUES(?,?,?)', (3, now(), 'Product identity, field evidence, entity history, import receipts, integration readiness and user needs'))
        conn.execute('PRAGMA user_version=3')


def require_timestamp(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError('时间戳必须包含时区')
    return dt.astimezone(timezone.utc).isoformat(timespec='seconds')


def add_source(conn, s, at):
    source_at = require_timestamp(s.get('retrieved_at', at))
    url = canonical_url(s['url'])
    summary = s['summary'].strip()
    if not summary:
        raise ValueError('来源必须包含人工概括的证据摘要')
    conn.execute('''INSERT OR IGNORE INTO sources
      (url,original_url,title,publisher,source_kind,access_status,retrieved_at,published_at,summary,summary_sha256,training_rights,rights_notes)
      VALUES(?,?,?,?,?,?,?,?,?,?,?,?)''',
      (url, s['url'].strip(), s['title'], s.get('publisher', ''), s['source_kind'], s['access_status'], source_at,
       s.get('published_at'), summary, digest(summary), s.get('training_rights', 'unknown'), s.get('rights_notes', '')))
    source_id = conn.execute('SELECT id FROM sources WHERE url=? AND retrieved_at=? AND summary_sha256=?',
                            (url, source_at, digest(summary))).fetchone()[0]
    existing = conn.execute('SELECT access_status,source_kind,training_rights FROM sources WHERE id=?', (source_id,)).fetchone()
    if tuple(existing) != (s['access_status'], s['source_kind'], s.get('training_rights', 'unknown')):
        raise ValueError('同一来源时间和摘要存在冲突元数据；请使用新的 retrieved_at 保留修订证据')
    conn.execute('UPDATE sources SET original_url=? WHERE id=?', (s['url'].strip(), source_id))
    return source_id


def checked_source(conn, source_id, kinds):
    row = conn.execute('SELECT * FROM sources WHERE id=?', (source_id,)).fetchone()
    if row['access_status'] != 'opened' or row['source_kind'] not in kinds:
        raise ValueError('已核实条目必须有实际打开的官方/机构来源')


def import_batch(conn, batch):
    architecture.validate_batch(batch)
    at = require_timestamp(batch['observed_at'])
    run_id = batch['run_id']
    payload_sha = architecture.payload_hash(batch)
    with conn:
        # Serialize import, receipt lookup and all mutations across concurrent collectors.
        conn.execute('BEGIN IMMEDIATE')
        receipt = conn.execute('SELECT * FROM import_receipts WHERE run_id=?', (run_id,)).fetchone()
        if receipt:
            if receipt['payload_sha256'] != payload_sha:
                raise ValueError('该 run_id 已导入不同内容；修订请使用新 run_id')
            return {**json.loads(receipt['result_json']), 'replayed': True}
        before = stats(conn)
        conn.execute("INSERT OR IGNORE INTO research_runs(id,started_at,status) VALUES(?,?,'running')", (run_id, at))
        source_ids = {s['key']: add_source(conn, s, at) for s in batch.get('sources', [])}
        if len(source_ids) != len(batch.get('sources', [])):
            raise ValueError('来源 key 重复')
        for incoming in batch.get('sites', []):
            s = architecture.merge_patch(conn, incoming, source_ids, canonical_url) if incoming.get('update_mode') == 'patch' else incoming
            url = canonical_url(s['url'])
            sid = source_ids[s['source_key']]
            previous = conn.execute('SELECT id,last_seen_at FROM sites WHERE url=?', (url,)).fetchone()
            if previous and previous['last_seen_at'] > at:
                conn.execute('INSERT OR IGNORE INTO site_observations(run_id,site_id,observed_at,snapshot_json,snapshot_sha256) VALUES(?,?,?,?,?)',
                             (run_id, previous['id'], at, dump(s), digest(s)))
                continue
            verification = s.get('verification_status', 'candidate')
            if verification == 'official_page_checked':
                checked_source(conn, sid, ('official', 'official_store', 'api_docs'))
            fields = (url, urlsplit(url).hostname, s['name'], s['kind'], s['summary'],
                      s.get('ai_status', 'unknown'), verification, dump(s.get('languages', [])),
                      dump(s.get('countries', [])), dump(s.get('platforms', [])),
                      s.get('pricing_notes', '未核实'), s.get('personal_data_notes', '未核实'),
                      s.get('wellbeing_notes', ''), sid, at, at)
            conn.execute('''INSERT INTO sites(url,domain,name,kind,summary,ai_status,verification_status,languages_json,
              countries_json,platforms_json,pricing_notes,personal_data_notes,wellbeing_notes,primary_source_id,first_seen_at,last_seen_at)
              VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(url) DO UPDATE SET
              domain=excluded.domain,name=excluded.name,kind=excluded.kind,summary=excluded.summary,
              ai_status=excluded.ai_status,verification_status=excluded.verification_status,languages_json=excluded.languages_json,
              countries_json=excluded.countries_json,platforms_json=excluded.platforms_json,pricing_notes=excluded.pricing_notes,
              personal_data_notes=excluded.personal_data_notes,wellbeing_notes=excluded.wellbeing_notes,
              primary_source_id=excluded.primary_source_id,last_seen_at=max(sites.last_seen_at,excluded.last_seen_at)
              WHERE excluded.last_seen_at >= sites.last_seen_at''', fields)
            site_id = conn.execute('SELECT id FROM sites WHERE url=?', (url,)).fetchone()[0]
            for key in set([s['source_key']] + s.get('additional_source_keys', [])):
                conn.execute('INSERT OR IGNORE INTO site_sources VALUES(?,?)', (site_id, source_ids[key]))
            # Each site is a complete current snapshot; history remains in site_observations.
            conn.execute('DELETE FROM site_traditions WHERE site_id=?', (site_id,))
            conn.execute('DELETE FROM site_features WHERE site_id=?', (site_id,))
            if 'integrations' in s:
                conn.execute('DELETE FROM integrations WHERE site_id=?', (site_id,))
            for tradition in s.get('traditions', []):
                conn.execute('INSERT OR IGNORE INTO site_traditions VALUES(?,?)', (site_id, tradition))
            for f in s.get('features', []):
                item = {'slug': f} if isinstance(f, str) else f
                fid = source_ids[item.get('source_key', s['source_key'])]
                conn.execute('INSERT INTO site_features VALUES(?,?,?,?) ON CONFLICT(site_id,feature_slug) DO UPDATE SET details=excluded.details,source_id=excluded.source_id',
                             (site_id, item['slug'], item.get('details', ''), fid))
            for i in s.get('integrations', []):
                isid = source_ids[i.get('source_key', s['source_key'])]
                if i['status'] in ('documented', 'tested'):
                    checked_source(conn, isid, ('official', 'api_docs'))
                conn.execute('''INSERT INTO integrations(site_id,mode,status,url,auth_notes,licensing_notes,source_id)
                  VALUES(?,?,?,?,?,?,?) ON CONFLICT(site_id,mode,url) DO UPDATE SET status=excluded.status,
                  auth_notes=excluded.auth_notes,licensing_notes=excluded.licensing_notes,source_id=excluded.source_id''',
                  (site_id, i['mode'], i['status'], canonical_url(i['url']), i.get('auth_notes', '未核实'), i.get('licensing_notes', '未核实'), isid))
            snapshot = dump(s)
            conn.execute('INSERT OR IGNORE INTO site_observations(run_id,site_id,observed_at,snapshot_json,snapshot_sha256) VALUES(?,?,?,?,?)',
                         (run_id, site_id, at, snapshot, digest(s)))
            architecture.attach_product(conn, site_id, s, source_ids, at)
            architecture.record_site_claims(conn, run_id, at, site_id, s, source_ids)
            architecture.record_checks(conn, run_id, at, site_id, s, source_ids, canonical_url)
        for e in batch.get('entities', []):
            sid = source_ids[e['source_key']]
            status = e.get('verification_status', 'candidate')
            if status == 'source_checked':
                checked_source(conn, sid, ('official', 'institution'))
            previous = conn.execute('SELECT id,updated_at FROM entities WHERE slug=?', (e['slug'],)).fetchone()
            if previous and previous['updated_at'] > at:
                conn.execute('INSERT OR IGNORE INTO entity_observations(run_id,entity_id,observed_at,snapshot_json,snapshot_sha256) VALUES(?,?,?,?,?)',
                             (run_id, previous['id'], at, dump(e), digest(e)))
                continue
            conn.execute('''INSERT INTO entities(slug,name_zh,native_name,aliases_json,entity_type,summary,context_notes,
              verification_status,source_id,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)
              ON CONFLICT(slug) DO UPDATE SET name_zh=excluded.name_zh,native_name=excluded.native_name,
              aliases_json=excluded.aliases_json,entity_type=excluded.entity_type,summary=excluded.summary,
              context_notes=excluded.context_notes,verification_status=excluded.verification_status,
              source_id=excluded.source_id,updated_at=excluded.updated_at WHERE excluded.updated_at >= entities.updated_at''',
              (e['slug'], e['name_zh'], e['native_name'], dump(e.get('aliases', [])), e['entity_type'], e['summary'],
               e['context_notes'], status, sid, at))
            eid = conn.execute('SELECT id FROM entities WHERE slug=?', (e['slug'],)).fetchone()[0]
            conn.execute('DELETE FROM entity_traditions WHERE entity_id=?', (eid,))
            for t in e['traditions']:
                conn.execute('INSERT OR IGNORE INTO entity_traditions VALUES(?,?)', (eid, t))
            if 'site_urls' in e:
                conn.execute('DELETE FROM site_entities WHERE entity_id=?', (eid,))
            for site_url in e.get('site_urls', []):
                site = conn.execute('SELECT id FROM sites WHERE url=?', (canonical_url(site_url),)).fetchone()
                if not site:
                    raise ValueError(f'实体关联网站不存在: {site_url}')
                conn.execute('INSERT OR IGNORE INTO site_entities VALUES(?,?,?)', (site[0], eid, sid))
            conn.execute('INSERT OR IGNORE INTO entity_observations(run_id,entity_id,observed_at,snapshot_json,snapshot_sha256) VALUES(?,?,?,?,?)',
                         (run_id, eid, at, dump(e), digest(e)))
            for field in ('name_zh','native_name','entity_type','summary','context_notes'):
                field_sid = source_ids[e.get('field_sources', {}).get(field, e['source_key'])]
                architecture.claim(conn, run_id, at, field_sid, field, e[field], entity_id=eid)
        for q in batch.get('searches', []):
            qid = q.get('query_id')
            if qid is None:
                row = conn.execute('SELECT id FROM search_queries WHERE query=?', (q['query'],)).fetchone()
                if not row:
                    conn.execute('INSERT INTO search_queries(tradition_slug,language,query,purpose,enabled) VALUES(?,?,?,?,0)',
                                 (q['tradition'], q['language'], q['query'], q.get('purpose', 'products')))
                    row = conn.execute('SELECT id FROM search_queries WHERE query=?', (q['query'],)).fetchone()
                qid = row[0]
            conn.execute('''INSERT INTO search_executions(run_id,query_id,searched_at,outcome,notes) VALUES(?,?,?,?,?)
              ON CONFLICT(run_id,query_id) DO UPDATE SET outcome=excluded.outcome,notes=excluded.notes''',
              (run_id, qid, at, q['outcome'], q.get('notes', '')))
        for i in batch.get('insights', []):
            urls = [canonical_url(u) for u in i['evidence_urls']]
            if not urls:
                raise ValueError('价值假设必须有证据 URL')
            for u in urls:
                if not conn.execute("SELECT 1 FROM sources WHERE url=? AND access_status='opened'", (u,)).fetchone():
                    raise ValueError(f'价值假设的来源未实际打开: {u}')
            conn.execute('''INSERT INTO insights(run_id,title,hypothesis,validation_needed,evidence_urls_json,created_at)
              VALUES(?,?,?,?,?,?) ON CONFLICT(run_id,title) DO UPDATE SET hypothesis=excluded.hypothesis,
              validation_needed=excluded.validation_needed,evidence_urls_json=excluded.evidence_urls_json''',
              (run_id, i['title'], i['hypothesis'], i['validation_needed'], dump(urls), at))
        status = batch.get('status', 'completed')
        if status == 'running':
            raise ValueError('导入批次必须明确 completed / partial / failed')
        conn.execute('UPDATE research_runs SET finished_at=?,status=?,notes=? WHERE id=?',
                     (now(), status, batch.get('notes', ''), run_id))
        after = stats(conn)
        result = {'run_id': run_id, 'sites_in_batch': len(batch.get('sites', [])), 'entities_in_batch': len(batch.get('entities', [])),
                  'new_sites':after['sites']-before['sites'], 'new_entities':after['entities']-before['entities'],
                  'new_sources':after['sources']-before['sources'], 'replayed':False}
        conn.execute('INSERT INTO import_receipts VALUES(?,?,?,?)', (run_id, payload_sha, now(), dump(result)))
    return result


def plan(conn, limit):
    rows = conn.execute('''SELECT q.*,t.region,t.name_zh,c.verified_sites,
      (SELECT max(se.searched_at) FROM search_executions se WHERE se.query_id=q.id) AS last_executed
      FROM search_queries q JOIN traditions t ON t.slug=q.tradition_slug
      JOIN culture_coverage c ON c.slug=t.slug WHERE q.enabled=1
      ORDER BY COALESCE(last_executed,''),c.verified_sites,q.id''').fetchall()
    buckets = {}
    for row in rows:
        buckets.setdefault(row['region'], []).append(dict(row))
    selected, seen = [], set()
    while len(selected) < limit:
        advanced = False
        for bucket in buckets.values():
            while bucket and bucket[0]['tradition_slug'] in seen:
                bucket.pop(0)
            if bucket and len(selected) < limit:
                candidate = bucket.pop(0)
                selected.append(candidate)
                seen.add(candidate['tradition_slug'])
                advanced = True
        if not advanced:
            break
    return {'generated_at': now(), 'timezone': 'Asia/Shanghai', 'queries': selected,
            'recheck_sites': [dict(r) for r in conn.execute('SELECT id,name,url,last_seen_at FROM sites ORDER BY last_seen_at,id LIMIT 3')]}


def stats(conn):
    counts = {t: conn.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in
              ('sites', 'traditions', 'entities', 'features', 'sources', 'search_queries', 'search_executions', 'research_runs', 'site_observations', 'insights', 'training_examples', 'products', 'field_claims', 'entity_observations', 'integration_checks', 'import_receipts')}
    counts['verified_sites'] = conn.execute("SELECT count(*) FROM sites WHERE verification_status='official_page_checked'").fetchone()[0]
    counts['documented_api_sites'] = conn.execute("SELECT count(DISTINCT site_id) FROM integrations WHERE mode='api' AND status IN ('documented','tested')").fetchone()[0]
    counts['cultures_with_verified_sites'] = conn.execute('SELECT count(*) FROM culture_coverage WHERE verified_sites>0').fetchone()[0]
    counts['trial_ready_integrations'] = conn.execute("SELECT count(*) FROM integration_readiness WHERE readiness='ready_for_trial'").fetchone()[0]
    return counts


def report(conn):
    c = stats(conn)
    lines = ['# 全球玄学与精神支持产品研究目录', '', f'更新时间：{datetime.now(SHANGHAI).isoformat(timespec="seconds")}（北京时间）', '',
             f'收录 {c["sites"]} 个产品/平台；已核实 {c["verified_sites"]} 个页面，关联 {c["cultures_with_verified_sites"]} 个研究分类；规划 {c["traditions"]} 个分类。',
             '“页面核实”表示查看了产品的官方说明，不代表已实测产品、验证预测效果或完成接入。AI 标记主要来自厂商自述。', '',
             '## 网站与功能', '', '| 产品 | 核实状态 | AI 状态 | 功能 | 已发现 API | 来源 |', '|---|---|---|---|---|---|']
    for r in conn.execute('''SELECT s.*,p.original_url AS source_url,pr.availability FROM sites s JOIN sources p ON p.id=s.primary_source_id
      JOIN product_sites ps ON ps.site_id=s.id JOIN products pr ON pr.product_key=ps.product_key ORDER BY s.name'''):
        fs = '、'.join(x[0] for x in conn.execute('SELECT f.name_zh FROM features f JOIN site_features sf ON sf.feature_slug=f.slug WHERE sf.site_id=?', (r['id'],)))
        api = conn.execute("SELECT url FROM integrations WHERE site_id=? AND mode='api' AND status IN ('documented','tested')", (r['id'],)).fetchone()
        label = '厂商声称使用 AI' if r['ai_status'] == 'vendor_claimed' else '未核实'
        status = '已读官方说明' if r['verification_status'] == 'official_page_checked' else '待复核'
        if r['availability'] == 'concept':
            status += '；概念提案'
        lines.append(f'| [{r["name"]}]({r["url"]}) | {status} | {label} | {fs} | {"[文档]("+api[0]+")" if api else "待研究"} | [页面]({r["source_url"]}) |')
    lines += ['', '## 全球覆盖进度', '', '以下分类是可扩充的搜索起点，不代表穷尽全球文化。产品数量和神祇知识数量分别统计。', '',
              '| 研究分类 | 区域 | 已核实产品 | 已核实神祇/象征 | 最近计划查询 |', '|---|---|---:|---:|---|']
    for r in conn.execute('SELECT * FROM culture_coverage ORDER BY region,name_zh'):
        lines.append(f'| {r["name_zh"]} | {r["region"]} | {r["verified_sites"]} | {r["verified_entities"]} | {r["last_searched_at"] or "待开展"} |')
    lines += ['', '## 神祇与精神象征', '', '保留各自文化语境；相似功能不会自动合并为同一神祇。']
    for r in conn.execute('SELECT e.*,s.original_url AS url FROM entities e JOIN sources s ON s.id=e.source_id ORDER BY e.id'):
        lines += ['', f'- **{r["name_zh"]} / {r["native_name"]}**（{r["entity_type"]}）：{r["summary"]} {r["context_notes"]} [来源]({r["url"]})']
    lines += ['', '## 可验证的产品价值假设', '', '这是基于目录的产品研究假设，尚未完成客户验证或模型训练。']
    for r in conn.execute('SELECT * FROM insights ORDER BY id'):
        citations = ' '.join(f'[依据 {n+1}]({u})' for n, u in enumerate(json.loads(r['evidence_urls_json'])))
        lines += ['', f'### {r["title"]}', '', f'{r["hypothesis"]} {citations}', '', f'待验证：{r["validation_needed"]}']
    lines += ['', '## 数据学习阶段', '', '先积累目录、原始链接与自主编写的短摘要，之后用检索与人工审核总结产品价值。',
              'training_examples 预留经授权且审核通过的训练样本；未确认许可的内容不会进入 training_ready 导出。',
              '精神慰藉、文化体验和自我反思是产品定位；厂商的疗愈宣传不作为已证实的医疗效果。', '']
    lines += ['## 接入研究状态', '', '| 网站 | 接入方式 | 就绪状态 |', '|---|---|---|']
    for r in conn.execute('SELECT s.name,ir.* FROM integration_readiness ir JOIN sites s ON s.id=ir.site_id ORDER BY s.name'):
        lines.append(f'| {r["name"]} | {r["mode"]} | {r["readiness"]} |')
    lines += ['', '就绪状态区分文档、许可、凭证和实测；ready_for_trial 仅表示可进入接入试验。concept 产品只留作研究。', '']
    return '\n'.join(lines)


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=DB_PATH)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('init')
    p = sub.add_parser('import'); p.add_argument('file', type=Path)
    p = sub.add_parser('plan'); p.add_argument('--limit', type=int, default=12); p.add_argument('--out', type=Path)
    sub.add_parser('stats')
    p = sub.add_parser('search'); p.add_argument('text')
    p = sub.add_parser('report'); p.add_argument('--out', type=Path, default=ROOT / 'reports' / 'latest.md')
    p = sub.add_parser('export'); p.add_argument('--out', type=Path, default=ROOT / 'exports' / 'catalog.json')
    p = sub.add_parser('backup'); p.add_argument('--out', type=Path)
    p = sub.add_parser('start-run'); p.add_argument('--id')
    p = sub.add_parser('finish-run'); p.add_argument('id'); p.add_argument('--status', choices=['completed','partial','failed'], required=True); p.add_argument('--notes', default='')
    sub.add_parser('check')
    sub.add_parser('health')
    p = sub.add_parser('snapshot'); p.add_argument('url'); p.add_argument('--out', type=Path)
    p = sub.add_parser('export-app'); p.add_argument('--out', type=Path, default=ROOT / 'exports' / 'app_catalog.json')
    p = sub.add_parser('export-training'); p.add_argument('--out', type=Path, default=ROOT / 'exports' / 'training.jsonl')
    args = parser.parse_args()
    with closing(connect(args.db)) as conn:
        init(conn)
        if args.command == 'init':
            result = {'database': str(args.db.resolve()), **stats(conn)}
        elif args.command == 'import':
            result = import_batch(conn, json.loads(args.file.read_text(encoding='utf-8-sig')))
        elif args.command == 'plan':
            if args.limit < 1:
                parser.error('--limit 必须大于 0')
            result = plan(conn, args.limit)
            if args.out:
                write_json(args.out, result)
        elif args.command == 'stats':
            result = stats(conn)
        elif args.command == 'search':
            term = '%' + args.text.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_') + '%'
            result = {'sites': [dict(r) for r in conn.execute("SELECT * FROM sites WHERE name LIKE ? ESCAPE '\\' OR summary LIKE ? ESCAPE '\\'", (term, term))],
                      'entities': [dict(r) for r in conn.execute("SELECT * FROM entities WHERE name_zh LIKE ? ESCAPE '\\' OR native_name LIKE ? ESCAPE '\\' OR aliases_json LIKE ? ESCAPE '\\'", (term, term, term))]}
        elif args.command == 'report':
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(report(conn), encoding='utf-8')
            result = {'report': str(args.out.resolve())}
        elif args.command == 'export':
            tables = ('traditions', 'features', 'sources', 'sites', 'site_sources', 'site_traditions', 'site_features', 'integrations', 'entities', 'entity_traditions', 'site_entities', 'insights', 'research_runs', 'search_queries', 'search_executions', 'products', 'product_sites', 'field_claims', 'entity_observations', 'integration_checks', 'user_needs', 'feature_needs', 'import_receipts', 'schema_migrations')
            write_json(args.out, {t: [dict(r) for r in conn.execute(f'SELECT * FROM {t}')] for t in tables})
            result = {'export': str(args.out.resolve())}
        elif args.command == 'backup':
            path = args.out or ROOT / 'backups' / (datetime.now(SHANGHAI).strftime('%Y%m%d-%H%M%S') + '-' + uuid4().hex[:8] + '.sqlite3')
            if path.resolve() == args.db.resolve() or path.exists():
                raise ValueError('备份目标必须是不同且不存在的新文件')
            path.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(path)) as dest:
                conn.backup(dest)
            result = {'backup': str(path.resolve())}
        elif args.command == 'start-run':
            run_id = args.id or datetime.now(SHANGHAI).strftime('%Y-%m-%d') + '-' + uuid4().hex[:8]
            conn.execute("INSERT INTO research_runs(id,started_at,status) VALUES(?,?,'running')", (run_id, now()))
            conn.commit()
            result = {'run_id': run_id}
        elif args.command == 'finish-run':
            cursor = conn.execute('UPDATE research_runs SET status=?,finished_at=?,notes=? WHERE id=?', (args.status, now(), args.notes, args.id))
            if cursor.rowcount != 1:
                raise ValueError('找不到运行记录')
            conn.commit()
            result = {'run_id': args.id, 'status': args.status}
        elif args.command == 'check':
            integrity = [r[0] for r in conn.execute('PRAGMA integrity_check')]
            foreign_keys = [tuple(r) for r in conn.execute('PRAGMA foreign_key_check')]
            result = {'integrity': integrity, 'foreign_key_errors': foreign_keys}
            if integrity != ['ok'] or foreign_keys:
                print(dump(result)); return 1
        elif args.command == 'health':
            result = architecture.health(conn, now())
        elif args.command == 'snapshot':
            result = architecture.snapshot_site(conn, canonical_url(args.url))
            if args.out:
                write_json(args.out, result)
        elif args.command == 'export-app':
            payload = architecture.export_app(conn, now())
            write_json(args.out, payload)
            result = {'export':str(args.out.resolve()),'products':len(payload['products'])}
        elif args.command == 'export-training':
            rows = [dict(r) for r in conn.execute('SELECT * FROM training_ready')]
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(''.join(dump(r) + '\n' for r in rows), encoding='utf-8')
            result = {'export': str(args.out.resolve()), 'approved_licensed_examples': len(rows)}
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, sqlite3.Error) as exc:
        print(f'错误：{exc}', file=sys.stderr)
        raise SystemExit(1)
