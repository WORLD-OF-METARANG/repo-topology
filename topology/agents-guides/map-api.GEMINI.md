# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/map-api`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `108f670422c3023347e1a740f1a659674b07b696` (`origin/main`)  
> **4D Taxonomy:** `REPO-026` · `3d-spatial-unity` · `Backend-Go-Laravel` · `Tier-2-Core-Domain` · Readiness `83%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/map-api` (`map-api (Meli MAP Backend)`, `AGPL-3.0-only`)
- **Primary Stack:** Node.js 22 (Express 4.22.3, Axios 1.21.0, MySQL2 3.24.6, CORS 2.8.5), MySQL 8.4 LONGBLOB cache (`schema.sql`), Docker Compose (`docker.arvancloud.ir/node:22-alpine`)
- **Footprint:** `18` tracked files, `344` non-test code/workflow LOC, `12` indexed symbols, `0` test files (0 automated unit/integration tests (`0` test files, no `test`/`lint` scripts in `package.json`); `npm ci --omit=dev` installs `96` lockfile packages cleanly and `node --check index.js` exits `0`; `package.json` and `vercel.json` pass `python3 -m json.tool`.).
- **Offline-Sovereignty Posture:** `CRITICAL_FAILURE (HARD_EXTERNAL_CDN_ON_CACHE_MISS)` — CRITICAL offline-sovereignty gap: uncached tiles and font glyphs require live egress to CartoCDN (`basemaps.cartocdn.com`). Zero local PMTiles/MBTiles reader, zero local glyph/sprite disk store, zero PostGIS spatial DB, and zero zoom-0..20 pre-baked archive exist in runtime code.
- **Key Entrypoints:** `index.js`, `schema.sql`, `Dockerfile`, `docker-compose.yml`, `vercel.json`, `.env.example`
- **Atomic-Lock Peers:** `map-web`, `geo-maps`, `app-reactjs`, `web-nextjs`, `shared-contracts`, `ci-actions`
- **Mapped Bale Working Group:** `repo:map-api (team_chat_id: 5540189949, github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-MA-01` (CRITICAL) — `index.js:67-78, 84-122, 154-195; .github/readme.md:1-130`:** `downloadTile()` (`index.js:67-78`) and `downloadFontData()` (`index.js:154-169`) fetch uncached MVT vector tiles and PBF glyphs from external `tiles-a.basemaps.cartocdn.com` / `tiles.basemaps.cartocdn.com`. During international internet outages or CDN blocks, every cache miss returns HTTP `500` across `map-web`, `app-reactjs`, and `web-nextjs`. Meanwhile `.github/readme.md` documents a non-existent 100% offline Go/PostGIS/PMTiles zoom-20 architecture (`cmd/`, `internal/`, `data/tiles/`, `/api/v1/geocode/*`).
- **`SEC-MA-02` (HIGH) — `index.js:70-122, 171-195`:** `GET /tiles/:zoom/:x/:y` (`index.js:84-99`) checks only `/^\d+$/` and `Number.isSafeInteger`, never bounding `0 <= zoom <= 20` or `0 <= x,y < 2^zoom`; `downloadTile()` (`index.js:72-76`) calls `axios()` with NO `timeout` and NO `maxRedirects: 0` (unlike `downloadFontData()` at lines 164-165); there is zero rate limiting (`express-rate-limit` absent) and no storage quota/eviction on MySQL `LONGBLOB` tables, allowing unauthenticated attackers to exhaust upstream quotas and fill the MySQL disk.
- **`SEC-MA-03` (HIGH) — `index.js:11-65, 80-82; .env.example:3`:** `handleDisconnect()` (`index.js:27-51`) opens a single `mysql.createConnection()` instead of `mysql.createPool()`, serializing all concurrent spatial tile queries across 3 frontend apps and risking dropped queries during reconnect; `GET /health` (`index.js:80-82`) never pings MySQL; `.env.example:3` contains a broken bare origin `5175` and insecure `http://` production origins (`http://map.metarang.com`, `http://world.metarang.com`); Express omits `helmet`, `X-Powered-By` removal, `Cache-Control`, `ETag`, and `Content-Encoding`.
- **`SEC-MA-04` (MEDIUM) — `package.json:1-14; Dockerfile:1-14; vercel.json:1-16; .github/workflows/metarang-core.yml:32-46`:** `package.json` lacks `name`, `version`, `test`, and `lint` scripts; `Dockerfile:1` uses floating `docker.arvancloud.ir/node:22-alpine` as `root` without `HEALTHCHECK`; legacy `vercel.json` is incompatible with stateful MySQL caching; no OpenAPI 3.1 contract exists in `shared-contracts`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/map-api#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
npm ci --omit=dev --no-audit --no-fund
node --check index.js
python3 -m json.tool package.json > /dev/null
python3 -m json.tool vercel.json > /dev/null
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/map-api.symbols.json` and query `get_repo_evidence_pack("map-api")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any spatial protocol, vector-tile contract, or GeoJSON schema.
