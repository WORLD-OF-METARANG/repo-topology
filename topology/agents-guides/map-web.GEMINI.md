# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/map-web`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `5484ee3887b0a86144906ce66a37656195f9b864` (`origin/main`)  
> **4D Taxonomy:** `REPO-017` · `3d-spatial-unity` · `Spatial-Unity-GIS` · `Tier-2-Core-Domain` · Readiness `83%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/map-web` (`meli-map-frontend`, `AGPL-3.0-only`)
- **Primary Stack:** Vite 8.3.5 (ESM bundler), MapLibre GL JS 6.16.0 (WebGL + bundled Web Worker), Three.js 0.186.1 (FBXLoader custom 3D layer), Nginx Alpine, Docker Compose
- **Footprint:** `21` tracked files, `481` non-test code/workflow LOC, `18` indexed symbols, `0` test files (0 automated unit/E2E tests (`0` test files, no `test`/`lint` scripts in `package.json`); `npm ci && npm run build` passes cleanly in `1.55s` (`15` modules transformed, `dist/assets/index-*.js` `1,070.95 kB` > `500 kB` chunk warning); `public/styleMap.json` and `public/tile.json` pass strict JSON validation; `node --check src/main.js` fails because `package.json` declares `"type": "commonjs"`.).
- **Offline-Sovereignty Posture:** `PARTIAL (FRONTEND_ISOLATED_UPSTREAM_DEPENDENT)` — Frontend bundle has zero direct third-party CDN links (local MapLibre worker, local style/TileJSON, local FBX models), but suffers cascading offline failure from `map-api`'s CartoCDN pull-through proxy, lacks Service Worker / IndexedDB tile caching, caps vector tiles at `maxzoom: 14`, and locks projection to `mercator` instead of 3D `globe`.
- **Key Entrypoints:** `index.html`, `src/main.js`, `src/style.css`, `vite.config.mjs`, `public/styleMap.json`, `public/tile.json`, `nginx.conf`, `Dockerfile`, `docker-compose.yml`
- **Atomic-Lock Peers:** `map-api`, `geo-maps`, `app-reactjs`, `web-nextjs`, `ci-actions`
- **Mapped Bale Working Group:** `repo:map-web (team_chat_id: 5540189949, github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-MW-01` (HIGH) — `nginx.conf:1-16; Dockerfile:1-19; .env:1`:** `nginx.conf:1-16` omits Content-Security-Policy, Strict-Transport-Security, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, gzip/brotli compression, and immutable `Cache-Control` headers; `Dockerfile:1,13` uses floating `node:22-alpine` and `nginx:alpine` images running as `root`; `.env` (`VITE_API_BASE_URL=http://localhost:3001`) is committed on `origin/main` despite `.gitignore:3`, while `.env.example` referenced in `README.md` is missing.
- **`SEC-MW-02` (HIGH) — `src/main.js:91,117-159,184,226; public/tile.json:8,11`:** `addModelLocations()` (`src/main.js:117-159`) creates GeoJSON source `fbx-model-locations` and binds `click`/`mouseenter`/`mouseleave` handlers to `fbx-model-location-points`, but never calls `map.addLayer()` for that layer—leaving click-to-fly markers completely dead. `public/tile.json:8` embeds invalid JSX-like HTML `&copy; <p style={color:red}>نقشه ملی </p>` in attribution and caps vector tiles at `maxzoom: 14` (forcing overzoom above z14 where FBX models load at `z >= 16`), while `src/main.js:91` locks `projection: { type: 'mercator' }` instead of 3D `globe`.
- **`SEC-MW-03` (HIGH) — `src/main.js:205-273; public/office.fbx; public/shahid.fbx`:** `loadModels()` dynamically imports Three.js `FBXLoader` for two legacy `.fbx` files (`office.fbx` 439 KB, `shahid.fbx` 126 KB) rather than `MR-3D-EXEC-V5.0` compressed `.glb`/`.ktx2` models; `modelsLoading = true` (`src/main.js:230`) is never reset when individual `loader.load()` callbacks fail asynchronously (`src/main.js:266`), blocking retry; and `onRemove()` (`src/main.js:205-222`) disposes geometries/materials but leaks embedded GPU textures (`material.map`, `normalMap`, etc.).
- **`SEC-MW-04` (MEDIUM) — `package.json:5-10; .github/workflows/metarang-core.yml:32-46`:** `package.json` omits `test`, `lint`, and `typecheck` scripts (drifting from `map-web.dna.json`), sets `"type": "commonjs"` even though `src/main.js` uses ESM `import`, emits a `1,070.95 kB` main bundle (`>500 kB` Vite threshold), and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/map-web#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
npm ci --no-audit --no-fund
npm run build
node --check vite.config.mjs
python3 -m json.tool public/styleMap.json > /dev/null
python3 -m json.tool public/tile.json > /dev/null
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/map-web.symbols.json` and query `get_repo_evidence_pack("map-web")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any spatial protocol, vector-tile contract, or GeoJSON schema.
