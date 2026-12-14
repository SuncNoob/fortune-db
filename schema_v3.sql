CREATE TABLE IF NOT EXISTS schema_migrations (
    version INTEGER PRIMARY KEY,
    applied_at TEXT NOT NULL,
    description TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS import_receipts (
    run_id TEXT PRIMARY KEY REFERENCES research_runs(id),
    payload_sha256 TEXT NOT NULL,
    imported_at TEXT NOT NULL,
    result_json TEXT NOT NULL CHECK(json_valid(result_json))
);
CREATE TABLE IF NOT EXISTS products (
    product_key TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    availability TEXT NOT NULL DEFAULT 'unverified'
      CHECK(availability IN ('unverified','vendor_listed','concept','retired')),
    availability_source_id INTEGER REFERENCES sources(id),
    cultural_review TEXT NOT NULL DEFAULT 'pending'
      CHECK(cultural_review IN ('pending','approved','rejected')),
    context_notes TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS product_sites (
    site_id INTEGER PRIMARY KEY REFERENCES sites(id),
    product_key TEXT NOT NULL REFERENCES products(product_key),
    identity_source_id INTEGER REFERENCES sources(id)
);
CREATE TABLE IF NOT EXISTS field_claims (
    id INTEGER PRIMARY KEY,
    run_id TEXT NOT NULL REFERENCES research_runs(id),
    site_id INTEGER REFERENCES sites(id),
    entity_id INTEGER REFERENCES entities(id),
    field_name TEXT NOT NULL CHECK(length(field_name)>0),
    value_json TEXT NOT NULL CHECK(json_valid(value_json)),
    source_id INTEGER NOT NULL REFERENCES sources(id),
    evidence_level TEXT NOT NULL CHECK(evidence_level IN ('vendor_statement','institution_statement','independent_test','uncertain')),
    observed_at TEXT NOT NULL,
    CHECK((site_id IS NOT NULL AND entity_id IS NULL) OR (site_id IS NULL AND entity_id IS NOT NULL))
);
CREATE INDEX IF NOT EXISTS claims_site_field ON field_claims(site_id,field_name,observed_at);
CREATE INDEX IF NOT EXISTS claims_entity_field ON field_claims(entity_id,field_name,observed_at);
CREATE TABLE IF NOT EXISTS entity_observations (
    id INTEGER PRIMARY KEY,
    run_id TEXT NOT NULL REFERENCES research_runs(id),
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    observed_at TEXT NOT NULL,
    snapshot_json TEXT NOT NULL CHECK(json_valid(snapshot_json)),
    snapshot_sha256 TEXT NOT NULL,
    UNIQUE(run_id,entity_id,snapshot_sha256)
);
CREATE TABLE IF NOT EXISTS integration_checks (
    id INTEGER PRIMARY KEY,
    run_id TEXT NOT NULL REFERENCES research_runs(id),
    site_id INTEGER NOT NULL REFERENCES sites(id),
    mode TEXT NOT NULL CHECK(mode IN ('api','sdk','embed','deeplink','link','partnership')),
    url TEXT NOT NULL,
    commercial_permission TEXT NOT NULL DEFAULT 'unknown' CHECK(commercial_permission IN ('unknown','permitted','restricted')),
    permission_source_id INTEGER REFERENCES sources(id),
    credentials_status TEXT NOT NULL DEFAULT 'unknown' CHECK(credentials_status IN ('unknown','available','not_required')),
    functional_test TEXT NOT NULL DEFAULT 'not_tested' CHECK(functional_test IN ('not_tested','passed','failed')),
    test_evidence TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '',
    checked_at TEXT NOT NULL,
    CHECK(commercial_permission <> 'permitted' OR permission_source_id IS NOT NULL),
    CHECK(functional_test <> 'passed' OR length(test_evidence)>0),
    UNIQUE(run_id,site_id,mode,url)
);
CREATE TABLE IF NOT EXISTS user_needs (
    slug TEXT PRIMARY KEY,
    name_zh TEXT NOT NULL,
    description TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS feature_needs (
    feature_slug TEXT NOT NULL REFERENCES features(slug),
    need_slug TEXT NOT NULL REFERENCES user_needs(slug),
    design_notes TEXT NOT NULL DEFAULT '产品设计假设，待用户验证。',
    PRIMARY KEY(feature_slug,need_slug)
);
CREATE VIEW IF NOT EXISTS integration_readiness AS
SELECT i.site_id,i.mode,i.url,i.status AS documentation_status,
  COALESCE(c.commercial_permission,'unknown') AS commercial_permission,
  COALESCE(c.credentials_status,'unknown') AS credentials_status,
  COALESCE(c.functional_test,'not_tested') AS functional_test,
  c.checked_at,
  CASE
    WHEN i.status='restricted' OR c.commercial_permission='restricted' THEN 'restricted'
    WHEN i.status NOT IN ('documented','tested') THEN 'needs_documentation'
    WHEN c.commercial_permission IS NULL OR c.commercial_permission<>'permitted' THEN 'needs_permission'
    WHEN c.credentials_status NOT IN ('available','not_required') THEN 'needs_credentials'
    WHEN c.functional_test<>'passed' THEN 'needs_test'
    ELSE 'ready_for_trial'
  END AS readiness
FROM integrations i LEFT JOIN integration_checks c ON c.id=(
  SELECT c2.id FROM integration_checks c2 WHERE c2.site_id=i.site_id AND c2.mode=i.mode AND c2.url=i.url
  ORDER BY c2.checked_at DESC,c2.id DESC LIMIT 1
);
CREATE VIEW IF NOT EXISTS capability_catalog AS
SELECT p.product_key,p.name AS product_name,p.availability,p.cultural_review,
  s.id AS site_id,s.url,s.verification_status,s.ai_status,
  sf.feature_slug,f.name_zh AS feature_name,sf.source_id,
  CASE
    WHEN p.availability IN ('concept','retired') OR s.verification_status<>'official_page_checked' THEN 'research_only'
    WHEN EXISTS(SELECT 1 FROM integration_readiness ir WHERE ir.site_id=s.id AND ir.mode IN ('api','sdk','embed') AND ir.readiness='ready_for_trial') THEN 'trial_candidate'
    WHEN EXISTS(SELECT 1 FROM integration_readiness ir WHERE ir.site_id=s.id AND ir.mode IN ('api','sdk','embed') AND ir.documentation_status IN ('documented','tested')) THEN 'integration_research'
    ELSE 'external_discovery'
  END AS delivery_stage
FROM product_sites ps JOIN products p ON p.product_key=ps.product_key
JOIN sites s ON s.id=ps.site_id JOIN site_features sf ON sf.site_id=s.id
JOIN features f ON f.slug=sf.feature_slug;
