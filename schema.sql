PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS metadata (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

-- This is an expandable research taxonomy, not a claim of complete cultural coverage.
CREATE TABLE IF NOT EXISTS traditions (
    slug TEXT PRIMARY KEY,
    name_zh TEXT NOT NULL,
    region TEXT NOT NULL,
    context_notes TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS features (
    slug TEXT PRIMARY KEY,
    name_zh TEXT NOT NULL,
    user_need TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS research_runs (
    id TEXT PRIMARY KEY,
    started_at TEXT NOT NULL,
    finished_at TEXT,
    status TEXT NOT NULL CHECK(status IN ('running','completed','partial','failed')),
    notes TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS sources (
    id INTEGER PRIMARY KEY,
    url TEXT NOT NULL,
    original_url TEXT NOT NULL,
    title TEXT NOT NULL,
    publisher TEXT NOT NULL DEFAULT '',
    source_kind TEXT NOT NULL CHECK(source_kind IN ('official','official_store','api_docs','institution','community','secondary')),
    access_status TEXT NOT NULL CHECK(access_status IN ('opened','search_only','blocked')),
    retrieved_at TEXT NOT NULL,
    published_at TEXT,
    summary TEXT NOT NULL,
    summary_sha256 TEXT NOT NULL,
    training_rights TEXT NOT NULL DEFAULT 'unknown' CHECK(training_rights IN ('unknown','restricted','permitted')),
    rights_notes TEXT NOT NULL DEFAULT '',
    UNIQUE(url, retrieved_at, summary_sha256)
);
CREATE TABLE IF NOT EXISTS sites (
    id INTEGER PRIMARY KEY,
    url TEXT NOT NULL UNIQUE,
    domain TEXT NOT NULL,
    name TEXT NOT NULL,
    kind TEXT NOT NULL CHECK(kind IN ('consumer_app','web_tool','api_provider','knowledge_platform','community')),
    summary TEXT NOT NULL,
    ai_status TEXT NOT NULL DEFAULT 'unknown' CHECK(ai_status IN ('vendor_claimed','independently_verified','explicitly_non_ai','unknown')),
    verification_status TEXT NOT NULL CHECK(verification_status IN ('official_page_checked','candidate','unavailable')),
    languages_json TEXT NOT NULL DEFAULT '[]' CHECK(json_valid(languages_json)),
    countries_json TEXT NOT NULL DEFAULT '[]' CHECK(json_valid(countries_json)),
    platforms_json TEXT NOT NULL DEFAULT '[]' CHECK(json_valid(platforms_json)),
    pricing_notes TEXT NOT NULL DEFAULT '未核实',
    personal_data_notes TEXT NOT NULL DEFAULT '未核实',
    wellbeing_notes TEXT NOT NULL DEFAULT '',
    primary_source_id INTEGER NOT NULL REFERENCES sources(id),
    first_seen_at TEXT NOT NULL,
    last_seen_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS site_sources (
    site_id INTEGER NOT NULL REFERENCES sites(id),
    source_id INTEGER NOT NULL REFERENCES sources(id),
    PRIMARY KEY(site_id, source_id)
);
CREATE TABLE IF NOT EXISTS site_traditions (
    site_id INTEGER NOT NULL REFERENCES sites(id),
    tradition_slug TEXT NOT NULL REFERENCES traditions(slug),
    PRIMARY KEY(site_id, tradition_slug)
);
CREATE TABLE IF NOT EXISTS site_features (
    site_id INTEGER NOT NULL REFERENCES sites(id),
    feature_slug TEXT NOT NULL REFERENCES features(slug),
    details TEXT NOT NULL DEFAULT '',
    source_id INTEGER NOT NULL REFERENCES sources(id),
    PRIMARY KEY(site_id, feature_slug)
);
CREATE TABLE IF NOT EXISTS integrations (
    id INTEGER PRIMARY KEY,
    site_id INTEGER NOT NULL REFERENCES sites(id),
    mode TEXT NOT NULL CHECK(mode IN ('api','sdk','embed','deeplink','link','partnership')),
    status TEXT NOT NULL CHECK(status IN ('documented','unknown','restricted','tested')),
    url TEXT NOT NULL,
    auth_notes TEXT NOT NULL DEFAULT '未核实',
    licensing_notes TEXT NOT NULL DEFAULT '未核实',
    source_id INTEGER NOT NULL REFERENCES sources(id),
    UNIQUE(site_id, mode, url)
);
CREATE TABLE IF NOT EXISTS entities (
    id INTEGER PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    name_zh TEXT NOT NULL,
    native_name TEXT NOT NULL,
    aliases_json TEXT NOT NULL DEFAULT '[]' CHECK(json_valid(aliases_json)),
    entity_type TEXT NOT NULL CHECK(entity_type IN ('deity','kami','bodhisattva','divine_concept','spirit','ancestor','cultural_hero','symbol')),
    summary TEXT NOT NULL,
    context_notes TEXT NOT NULL,
    verification_status TEXT NOT NULL CHECK(verification_status IN ('source_checked','candidate')),
    source_id INTEGER NOT NULL REFERENCES sources(id),
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS entity_traditions (
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    tradition_slug TEXT NOT NULL REFERENCES traditions(slug),
    PRIMARY KEY(entity_id, tradition_slug)
);
CREATE TABLE IF NOT EXISTS site_entities (
    site_id INTEGER NOT NULL REFERENCES sites(id),
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    source_id INTEGER NOT NULL REFERENCES sources(id),
    PRIMARY KEY(site_id, entity_id)
);
CREATE TABLE IF NOT EXISTS search_queries (
    id INTEGER PRIMARY KEY,
    tradition_slug TEXT NOT NULL REFERENCES traditions(slug),
    language TEXT NOT NULL,
    query TEXT NOT NULL UNIQUE,
    purpose TEXT NOT NULL CHECK(purpose IN ('products','entities','integration')),
    enabled INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1))
);
CREATE TABLE IF NOT EXISTS search_executions (
    id INTEGER PRIMARY KEY,
    run_id TEXT NOT NULL REFERENCES research_runs(id),
    query_id INTEGER NOT NULL REFERENCES search_queries(id),
    searched_at TEXT NOT NULL,
    outcome TEXT NOT NULL CHECK(outcome IN ('found','no_verified_result','error')),
    notes TEXT NOT NULL DEFAULT '',
    UNIQUE(run_id, query_id)
);
CREATE TABLE IF NOT EXISTS site_observations (
    id INTEGER PRIMARY KEY,
    run_id TEXT NOT NULL REFERENCES research_runs(id),
    site_id INTEGER NOT NULL REFERENCES sites(id),
    observed_at TEXT NOT NULL,
    snapshot_json TEXT NOT NULL CHECK(json_valid(snapshot_json)),
    snapshot_sha256 TEXT NOT NULL,
    UNIQUE(run_id, site_id, snapshot_sha256)
);
CREATE TABLE IF NOT EXISTS insights (
    id INTEGER PRIMARY KEY,
    run_id TEXT NOT NULL REFERENCES research_runs(id),
    title TEXT NOT NULL,
    hypothesis TEXT NOT NULL,
    validation_needed TEXT NOT NULL,
    evidence_urls_json TEXT NOT NULL CHECK(json_valid(evidence_urls_json)),
    created_at TEXT NOT NULL,
    UNIQUE(run_id, title)
);
-- Populated later with reviewed, licensed examples; collection does not imply model training.
CREATE TABLE IF NOT EXISTS training_examples (
    id INTEGER PRIMARY KEY,
    source_id INTEGER NOT NULL REFERENCES sources(id),
    prompt TEXT NOT NULL,
    response TEXT NOT NULL,
    rights_status TEXT NOT NULL CHECK(rights_status IN ('unknown','restricted','permitted')),
    license_evidence_url TEXT,
    quality_status TEXT NOT NULL CHECK(quality_status IN ('pending','approved','rejected')),
    created_at TEXT NOT NULL,
    CHECK(rights_status <> 'permitted' OR (license_evidence_url IS NOT NULL AND length(license_evidence_url) > 0))
);
CREATE INDEX IF NOT EXISTS sites_domain ON sites(domain);
CREATE INDEX IF NOT EXISTS queries_tradition ON search_queries(tradition_slug);
CREATE INDEX IF NOT EXISTS executions_query_date ON search_executions(query_id, searched_at);
CREATE INDEX IF NOT EXISTS observations_site ON site_observations(site_id, observed_at);
CREATE VIEW IF NOT EXISTS culture_coverage AS
SELECT t.slug,t.name_zh,t.region,
 (SELECT count(*) FROM site_traditions st JOIN sites s ON s.id=st.site_id
  WHERE st.tradition_slug=t.slug AND s.verification_status='official_page_checked') AS verified_sites,
 (SELECT count(*) FROM entity_traditions et JOIN entities e ON e.id=et.entity_id
  WHERE et.tradition_slug=t.slug AND e.verification_status='source_checked') AS verified_entities,
 (SELECT max(se.searched_at) FROM search_queries q JOIN search_executions se ON se.query_id=q.id
  WHERE q.tradition_slug=t.slug) AS last_searched_at
FROM traditions t;
CREATE VIEW IF NOT EXISTS training_ready AS
SELECT te.* FROM training_examples te JOIN sources s ON s.id=te.source_id
WHERE te.rights_status='permitted' AND s.training_rights='permitted'
 AND te.quality_status='approved' AND length(te.license_evidence_url)>0;
CREATE TRIGGER IF NOT EXISTS training_license_insert BEFORE INSERT ON training_examples
WHEN NEW.rights_status='permitted' AND (NEW.license_evidence_url IS NULL OR length(NEW.license_evidence_url)=0)
BEGIN SELECT RAISE(ABORT, 'training license evidence required'); END;
CREATE TRIGGER IF NOT EXISTS training_license_update BEFORE UPDATE ON training_examples
WHEN NEW.rights_status='permitted' AND (NEW.license_evidence_url IS NULL OR length(NEW.license_evidence_url)=0)
BEGIN SELECT RAISE(ABORT, 'training license evidence required'); END;
