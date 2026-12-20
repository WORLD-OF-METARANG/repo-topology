# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/faqhub-web`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `1f6465a870198f54b0d421998d09656f7f2a7933` (`origin/main`)  
> **4D Taxonomy:** `REPO-016` · `frontend-engineering` · `Web-Portal-SSR-SPA` · `Tier-3-Experience-Edge` · Readiness `83%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/faqhub-web` (`faq-frontend`, `AGPL-3.0-only`)
- **Primary Stack:** Next.js 15.5.27 (App Router, Standalone), React 19.1.0, TypeScript ^5, Tailwind CSS 3.4.17, CKEditor 5 (49.0.0), xss ^1.0.15, Lucide React, Swiper 14, SweetAlert2 11, Sentry Next.js ^10.71.0
- **Footprint:** `149` tracked files, `17,349` non-test code LOC, `181` exported symbols, `0` automated test cases (0 automated test files (0 unit tests, 0 E2E tests across 17,349 LOC); type-check (`tsc --noEmit`), ESLint & `next build` verified in clean npmjs sandbox, while baseline `npm ci` fails with EALLOWREMOTE due to 279 liara.ir mirror URLs in package-lock.json).
- **Key Entrypoints:** `next.config.ts`, `src/app/layout.tsx`, `src/app/page.tsx`, `src/app/questions/[slug]/page.tsx`, `src/app/categories/[slug]/page.tsx`, `src/app/tags/[slug]/page.tsx`, `src/app/authors/[username]/page.tsx`, `src/app/activities/page.tsx`, `src/app/profile/page.tsx`, `src/app/api/auth/session/route.ts`
- **Atomic-Lock Peers:** `faqhub-api`, `sso-core`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions`
- **Mapped Bale Working Group:** `repo:faqhub-web (routed via github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-FHW-01` (HIGH) — `src/app/layout.tsx:24,30; src/contexts/AuthContext.tsx:88,211-223; src/app/api/auth/session/route.ts:22-38`:** Defeats `HttpOnly` cookie protection by serializing the raw bearer token (`initialToken`) from server-side `getServerAuth()` into the client RSC payload and mirroring it into `localStorage['auth_token']` (`20` references); `POST /api/auth/session` also sets the `HttpOnly` cookie for any unverified token string without checking `faqhub-api /auth/me` or CSRF origin.
- **`SEC-FHW-02` (HIGH) — `package-lock.json (279 occurrences)`:** Supply-chain & CI reproducibility defect: `package-lock.json` pins `279` package tarballs to third-party mirror `https://package-mirror.liara.ir/repository/npm/api/npm/npm/...`, causing standard `npm ci` on npm v12 / GitHub Actions to fail deterministically with `EALLOWREMOTE`.
- **`SEC-FHW-03` (MEDIUM) — `next.config.ts:103, 118-145`:** Omits `Strict-Transport-Security` (HSTS) header, permits `script-src 'self' 'unsafe-inline'` in production (weakening XSS defense on a rich CKEditor UGC Q&A site), and sends deprecated `X-XSS-Protection: 1; mode=block`.
- **`SEC-FHW-04` (MEDIUM) — `Repository root (missing .env.example & AGENTS.md); README.md (origin/main); ecosystem.config.js:8,12,46`:** Missing `.env.example` template; `ecosystem.config.js:8,12,46` contradicts its own comment (`instances: 'max'` cluster mode, `PORT: 3000` vs `Dockerfile` `3005`, legacy `iranpsc/faq-frontend.git` URL); `origin/main` `README.md` erroneously documented a legacy Laravel + Vue 3 app.
- **`SEC-FHW-05` (MEDIUM) — `.github/workflows/metarang-core.yml:37; package.json:14,27; src/app/layout.tsx:27`:** `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; `package.json` includes removed `next export` script and lists `typescript` under runtime `dependencies`; monolingual Persian-only (`0/7` `i18n-engine`, `0` `@world-of-metarang/shared-sdk` imports).

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/faqhub-web#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
  npm run type-check
npm run lint
npm run build
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/faqhub-web.symbols.json` and query `get_repo_evidence_pack("faqhub-web")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any route contract, auth/RBAC boundary, or `shared-sdk` integration.
