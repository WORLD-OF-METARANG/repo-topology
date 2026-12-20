# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/shop-3d-web`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `f30023c647be6fef5e41de82a727929baaafe7f8` (`origin/main`)  
> **4D Taxonomy:** `REPO-015` · `frontend-engineering` · `Web-Portal-SSR-SPA` · `Tier-2-Core-Domain` · Readiness `85%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/shop-3d-web` (`3drgb-frontend`, `AGPL-3.0-only`)
- **Primary Stack:** Next.js 16.3.8 (App Router, Standalone), React 19.2.4, TypeScript ^5, Tailwind CSS 4, Three.js ^0.185.1 (GLTFLoader + OrbitControls), Swiper 14, SweetAlert2 11, Sentry Next.js ^10.72.0, Playwright ^1.62.0
- **Footprint:** `238` tracked files, `15,133` non-test code LOC, `357` exported symbols, `23` automated test cases (12 Playwright E2E files in e2e/ (23 test cases, 342 LOC; 0 unit tests); tsc --noEmit, ESLint & next build pass in clean npmjs sandbox, while baseline `npm ci` fails with EALLOWREMOTE due to 202 liara.ir mirror URLs in package-lock.json).
- **Key Entrypoints:** `next.config.ts`, `proxy.ts`, `app/layout.tsx`, `app/page.tsx`, `app/products/page.tsx`, `app/products/[sku]/page.tsx`, `app/cart/page.tsx`, `app/checkout/page.tsx`, `app/admin/dashboard/page.tsx`, `app/api/health/route.ts`
- **Atomic-Lock Peers:** `shop-3d-api`, `sso-core`, `assets-3d-models`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions`
- **Mapped Bale Working Group:** `repo:shop-3d-web (routed via github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-S3W-01` (HIGH) — `next.config.ts:4-40`:** Emits **zero HTTP security headers** (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` are all absent), and `images.remotePatterns:33-36` allows placeholder wildcard `https://**.example.com/storage/**`.
- **`SEC-S3W-02` (HIGH) — `lib/sanitize-html.ts:134-147; components/product/ProductDetailTabs.tsx:60`:** Uses a hand-rolled regex HTML sanitizer (`decodeEscapedMarkup` + single-pass `.replace()`) before rendering rich product descriptions via `dangerouslySetInnerHTML`, which is susceptible to nested-tag / mXSS bypasses compared to a parser-backed sanitizer (`DOMPurify` / `sanitize-html`).
- **`SEC-S3W-03` (HIGH) — `package-lock.json (202 occurrences)`:** Supply-chain & CI reproducibility defect: `package-lock.json` pins `202` package tarballs to third-party mirror `https://package-mirror.liara.ir/artifactory/api/npm/npm/...`, causing standard `npm ci` on npm v12 / GitHub Actions to fail deterministically with `EALLOWREMOTE`.
- **`SEC-S3W-04` (MEDIUM) — `proxy.ts:1-24; components/auth/RequireAuth.tsx:19-44`:** Next.js 16 `proxy.ts` is an empty pass-through (`NextResponse.next()`); `/admin/*` and authenticated routes rely solely on client-side `RequireAuth` because Sanctum cookies remain cross-origin instead of proxied via a same-origin BFF (unlike `sso-web`).
- **`SEC-S3W-05` (MEDIUM) — `.github/workflows/metarang-core.yml:37; app/layout.tsx:45; components/layout/AppShell.tsx:18`:** `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; UI is Persian-only (`0/7` `i18n-engine`), initializes in Light Mode (`useState(false)`) before hydration, and has `0` `@world-of-metarang/shared-sdk` imports.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/shop-3d-web#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
  npx tsc --noEmit
npm run lint
npm run build
npm run test:e2e
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/shop-3d-web.symbols.json` and query `get_repo_evidence_pack("shop-3d-web")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any route contract, auth/RBAC boundary, or `shared-sdk` integration.
