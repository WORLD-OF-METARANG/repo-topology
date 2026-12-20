# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/world-3d-server`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `d9c507b86296a2f5469cfc8c12427370d3596cd1` (`origin/main`)  
> **4D Taxonomy:** `REPO-029` · `3d-spatial-unity` · `Spatial-Unity-GIS` · `Tier-1-Mission-Critical` · Readiness `95%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/world-3d-server` (`metaverse-grpc-server`, `AGPL-3.0-only`)
- **Primary Stack:** Node.js 22.22.3 (ESM), @grpc/grpc-js ^1.12.0, @grpc/proto-loader ^0.7.13, ws ^8.19.0, Mongoose ^9.1.5 (MongoDB 8.0.23), jsonwebtoken ^9.0.2 (RS256 + JWKS), bcryptjs ^2.4.3, Envoy 1.32.2 (gRPC-Web), Nginx 1.18.0 (Brotli WebGL), PM2 7.0.1, Unity Linux Dedicated Game Server
- **Footprint:** `300` tracked files, `53,392` non-test code LOC, `785` exported symbols, `24` test/selftest files (24 test/selftest JS scripts across voice & gameServerControl: 2/2 Voice suites (`runVoiceProtocolV1Tests.js`, `runVoiceCompleteRoadmapTests.js`) PASS (`rc=0`), while 7/7 `gameServerControl/*.selftest.js` scripts FAIL (`rc=1`) because `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars` whereas selftest fixtures still pass 26-char secrets; `server/package.json` omits a `test` script entirely.).
- **Key Entrypoints:** `server/src/index.js`, `server/src/transport/grpc/server.js`, `server/src/realTime/index.js`, `server/src/gameServerControl/attachGameServerControl.js`, `server/src/gameServerControl/tools/warmPoolKeepAlive.js`, `server/src/http/jwks.js`, `server/src/voice/bootstrap/createVoiceRuntimeServices.js`, `server/src/voice/directional/voiceDirectionalRoutingExtension.js`, `server/src/voice/npc/voiceNpcPublisher.proto`, `infrastructure/envoy/envoy.vps.yaml`
- **Atomic-Lock Peers:** `world-3d-client`, `shared-contracts`, `core-microservices`, `sso-core`, `ai-npc-engine`, `ci-actions`
- **Mapped Bale Working Group:** `repo:world-3d-server (team_chat_id: 4662887635, github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-W3S-01` (HIGH) — `infrastructure/envoy/envoy.vps.yaml:24-30; infrastructure/nginx/sites-available/metaverse-server:7-13`:** The production VPS Envoy configuration whitelists four local HTTP origins (`http://localhost:3000`, `http://127.0.0.1:3000`, `http://localhost:3001`, `http://127.0.0.1:3001`) alongside `https://dev-world-3d.metarang.com`, while Nginx exposes `/completed-buildings.json` with `Access-Control-Allow-Origin "*"`.
- **`SEC-W3S-02` (HIGH) — `server/src/gameServerControl/gameServerControlConfig.js:9,98,132; server/src/gameServerControl/*.selftest.js`:** `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars`, breaking all 7 committed `gameServerControl/*.selftest.js` suites (which pass 26-char secrets like `phase1_selftest_secret_123`). Furthermore, `server/package.json:7-9` defines only `"start": "nodemon src/index.js"` with no `test` script, so `ci-actions@v2` `ci-node` cannot execute either the passing voice suites or the broken control-plane selftests.
- **`SEC-W3S-03` (MEDIUM) — `server/src/integrations/microservice/microservice.config.js:24-30; infrastructure/nginx/sites-available/metaverse-server:3`:** Nginx server config targets `dev-world-3d.metarang.com` and microservice defaults point to `accounts.irpsc.com`; `server/src/http/jwks.js` exposes a single static RSA public key from disk without dual-key zero-downtime rotation.
- **`SEC-W3S-04` (HIGH) — `.github/workflows/metarang-core.yml:16-36`:** `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`, risking concurrent Gemini `429` rate-limit collisions with `security-gate/ai-redteam`, and top-level permissions grant `contents/pull-requests/issues/security-events: write` across all jobs.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/world-3d-server#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
node server/src/voice/tests/runVoiceProtocolV1Tests.js
node server/src/voice/tests/runVoiceCompleteRoadmapTests.js
# Fix 64-char secret fixtures before enabling server/src/gameServerControl/*.selftest.js
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/world-3d-server.symbols.json` and query `get_repo_evidence_pack("world-3d-server")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, spatial protocol, or asset schema.
