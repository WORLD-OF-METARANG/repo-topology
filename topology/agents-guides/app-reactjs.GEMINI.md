# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/app-reactjs`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `87e3b0572173d32959a24dd37bfa6c1c478a9098` (`origin/main`)  
> **4D Taxonomy:** `REPO-013` · `frontend-engineering` · `Web-Portal-SSR-SPA` · `Tier-1-Mission-Critical` · Readiness `83%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/app-reactjs` (`metaverse-rang@1.1.119`, `AGPL-3.0-only`)
- **Primary Stack:** React 19.0.0, Vite 7.3.1 SPA, React Router 8.5.3, MapLibre GL 6.9.0, Three.js 0.159 + @react-three/fiber 9.7, Socket.IO 4.8.3, @walletconnect/ethereum-provider 2.26.0, i18next 27.2.10, styled-components 5.3.6
- **Footprint:** `509` tracked files, `38,355` non-test code LOC, `190` exported symbols, `0` automated test cases (0 automated unit or E2E tests (no test script in package.json; static lint/knip/jscpd only)).
- **Key Entrypoints:** `index.html`, `vite.config.js`, `nginx.conf`, `src/main.jsx`, `src/App.jsx`, `src/layouts/map/Routers.jsx`, `src/middleware/AuthMiddleware.jsx`, `src/hooks/useAuth.js`, `src/hooks/useRequest.js`, `src/hooks/useWalletLink.js`
- **Atomic-Lock Peers:** `shared-sdk`, `core-microservices`, `sso-web`, `sso-core`, `i18n-engine`, `ui-ux`, `map-api`, `ci-actions`
- **Mapped Bale Working Group:** `5619503559` (`repo:app-reactjs`)

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-AR-01` (CRITICAL) — `src/middleware/AuthMiddleware.jsx:9-25; src/hooks/useAuth.js:119; src/hooks/useRequest.js:62-66`:** Bearer tokens are accepted via URL query string (`?token=...&expires_at=...`), leaking credentials into browser history, Referer headers, and proxy logs before `history.replaceState`, and stored in plaintext `localStorage['user']` (vulnerable to any XSS) instead of OAuth 2.1 Authorization Code + PKCE (`shared-sdk/sso`) with HttpOnly cookies.
- **`SEC-AR-02` (HIGH) — `src/hooks/useRequest.js:10-13 & src/hooks/useWalletLink.js:14-15`:** `DEV_BASE_URL` and `PROD_BASE_URL` both hardcode `'https://api.metarang.com/api/'` (routing dev/staging sessions directly to production API); `WALLETCONNECT_PROJECT_ID = '1592...e31d (redacted 32-hex WalletConnect projectId)'` is hardcoded in source; `CHAIN_IDS = [1]` targets Ethereum Mainnet instead of Arbitrum One (`42161`).
- **`SEC-AR-03` (HIGH) — `nginx.conf:1-65`:** Production Nginx container serves SPA on HTTP port 80 with zero HTTP security headers (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`), amplifying `localStorage` session token exposure.
- **`SEC-AR-04` (HIGH) — `package.json & .github/workflows/metarang-core.yml:35-56`:** Zero automated tests (`0` unit tests, `0` E2E specs, no `test` script in `package.json`) across `38,355` LOC of financial/real-estate/KYC citizen UI; `ai-spec-gate` omits `security-gate` from `needs:`.
- **`SEC-AR-05` (MEDIUM) — `src/services/reducers/ThemeContext.jsx:17; index.html:7-10; src/layouts/map/Routers.jsx:265,327; package.json`:** `ThemeProviderContext` defaults to `'light'` instead of MetaRang Dark-Mode baseline; `index.html:9` ships Persian placeholder `<meta description>`; `Routers.jsx` duplicates `<Route path='verification'>` at lines `265` and `327`; `jscpd` and `knip` sit in runtime `dependencies`; `@world-of-metarang/shared-sdk` has `0` adoption.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/app-reactjs#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
  npm run lint
  npm run build
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/app-reactjs.symbols.json` and query `get_repo_evidence_pack("app-reactjs")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any route contract, auth/SSO flow, or `shared-sdk` integration.
