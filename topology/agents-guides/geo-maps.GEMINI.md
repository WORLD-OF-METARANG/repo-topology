# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/geo-maps`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `45114abc79b801ee7a3ccc1b6b4adaaf7e85c334` (`origin/main`)  
> **4D Taxonomy:** `REPO-027` · `3d-spatial-unity` · `Spatial-Unity-GIS` · `Tier-2-Core-Domain` · Readiness `86%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/geo-maps` (`Metaverse-Rang-Geographical-Maps`, `AGPL-3.0-only`)
- **Primary Stack:** GeoJSON (`176` files, `6.21 MB`, `9,386` MultiPolygon parcel features: `7,527` canonical + `1,859` legacy duplicates) + QGIS `3.26.0-Buenos Aires` XML Metadata (`.qmd`, `176` paired files)
- **Footprint:** `356` tracked files, `60` non-test code/workflow LOC, `16` indexed symbols, `0` test files (0 automated GIS/CI validation scripts (`0` test files); forensic Python scan verified `176/176` `.geojson` files parse as valid JSON (`9,386` `MultiPolygon` features, `0` empty collections, `0` missing `.qmd` pairs), while detecting `174/176` projected `EPSG:32640` RFC 7946 CRS violations, `124` byte-identical SHA-256 duplicates, and `1/176` invalid non-UTF-8 `.qmd` XML (`Earh/AryanaIsland/OneTower/TowerOne_F0.qmd:23`).).
- **Offline-Sovereignty Posture:** `SOVEREIGN_RAW_DATA_REQUIRES_CRS_NORMALIZATION` — 100% self-contained offline geospatial dataset (`6.21 MB`, zero external network/API dependencies), ready for local QGIS/PostGIS/Tippecanoe pipelines once `174` `EPSG:32640` files are reprojected to RFC 7946 `EPSG:4326`, `124` root duplicates are deduplicated, and `Earh/` is migrated to `Earth/`.
- **Key Entrypoints:** `Earh/AryanaIsland/Airport/airport.geojson`, `Earh/AryanaIsland/ArianaTower/ArianaTower_F1.geojson`, `Earh/AryanaIsland/MiddleTower/MiddleTower_F1.geojson`, `Earh/AryanaIsland/OneTower/TowerOne_F0.geojson`, `Earh/AryanaIsland/Park/park.geojson`, `Earh/AryanaIsland/Tejari/tejari.geojson`, `Earh/AryanaIsland/ZeroTower/ZeroTower_F1.geojson`, `.github/workflows/metarang-core.yml`
- **Atomic-Lock Peers:** `map-web`, `map-api`, `core-microservices`, `world-3d-client`, `ci-actions`
- **Mapped Bale Working Group:** `repo:geo-maps (team_chat_id: 4677517077, github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-GM-01` (HIGH) — `Earh/AryanaIsland/{ArianaTower,MiddleTower,OneTower,Park,Tejari,ZeroTower}/*.geojson (174/176 files)`:** Only `2` files (`Earh/AryanaIsland/Airport/airport.geojson` and `airport/airport.geojson`) use WGS84 `OGC:1.3:CRS84` (`[54.228015, 25.210513, 54.240532, 25.217893]`). The remaining `174` GeoJSON files declare legacy `urn:ogc:def:crs:EPSG::32640` with meter coordinates (`[217853.42, 2791948.52, 221822.68, 2795637.51]`), violating RFC 7946 §4 and breaking direct Leaflet, MapLibre GL JS, and Tippecanoe ingestion.
- **`SEC-GM-02` (HIGH) — `Earh/AryanaIsland/ vs. {airport,aryana-tower,middle-tower,park,tejari,zero-tower}/`:** All `62` `.geojson` and `62` `.qmd` files under root `airport/`, `aryana-tower/`, `middle-tower/`, `park/`, `tejari/`, and `zero-tower/` are `100%` byte-for-byte SHA-256 duplicates of `Earh/AryanaIsland/*`, while `OneTower/` (`52` floors) exists only inside `Earh/AryanaIsland/OneTower/`. Maintaining two parallel trees causes silent parcel divergence.
- **`SEC-GM-03` (MEDIUM) — `Earh/AryanaIsland/OneTower/TowerOne_F0.qmd:23; 175/176 *.qmd files`:** `Earh/AryanaIsland/OneTower/TowerOne_F0.qmd` fails UTF-8 / XML parsing at line 23 col 1273 due to raw Latin-1 degree byte `0xb0` (`Between 54\xb0E and 60\xb0E`), and `175` of `176` `.qmd` sidecars contain empty `<wkt></wkt><proj4></proj4>` tags (`151/176` also have empty `<title>`).
- **`SEC-GM-04` (MEDIUM) — `.github/workflows/metarang-core.yml:32-46; README.md:6-9,86,193`:** No Python/GDAL CI script validates RFC 7946 WGS84 coordinates, right-hand winding order, unique parcel `id`s, or UTF-8 `.qmd` XML; no Tippecanoe script compiles `.geojson` layers into `.pmtiles` for `map-api`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/geo-maps#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
python3 -c "import json,pathlib; fs=list(pathlib.Path('.').rglob('*.geojson')); [json.loads(p.read_text()) for p in fs]; print(f'OK: {len(fs)} GeoJSON files parsed')"
find Earh -name '*.geojson' | wc -l
find . -name '*.qmd' | wc -l
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/geo-maps.symbols.json` and query `get_repo_evidence_pack("geo-maps")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any spatial protocol, vector-tile contract, or GeoJSON schema.
