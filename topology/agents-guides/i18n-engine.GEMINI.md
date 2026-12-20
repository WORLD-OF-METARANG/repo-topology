# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/i18n-engine`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `6ad6bca3cdce71ce09eab2c80c6aa106544b5541`  
> **4D Taxonomy:** `REPO-024` · `ui-ux-design-systems` · `AI-Governance-Specs` · `Tier-1-Mission-Critical` · Readiness `89%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/i18n-engine` (`REPO-024`, `@world-of-metarang/i18n-engine@1.1.0`, `AGPL-3.0-only`)
- **Primary Stack:** Node.js 22 ESM (`scripts/sync-i18n-keys.mjs`), JSON Localization Registry (`registry/locales.json`), 7 Flat JSON Dictionaries (`lang/*.json`, `1,819` keys each), SVG Flag Assets (`flags/*.svg`)
- **Contract Parity Baseline:** `bundle_sha256: dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9` — verified `100%` byte-for-byte against `shared-contracts/i18n/locales-manifest.json` and `shared-sdk/src/i18n/locales.ts`.
- **Codebase Scale:** `293` tracked files (`272` SVGs, `0` `.pyc`), `313` script/config/workflow LOC (`339` total code LOC), `11` indexed symbols, `2` `node:test` parity tests.
- **Atomic-Lock Peers:** `shared-contracts`, `shared-sdk`, `ui-ux`, `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`, `audit-engine`, `ci-actions`.

## 2. Active Forensic Guardrails & High-Priority Security Invariants (`AUDIT-v2026.12.19-R3`)
Before modifying dictionaries, scripts, flags, or workflows, every autonomous agent MUST respect these verified findings from `audit-engine/catalog/ui-ux-design-systems/i18n-engine/FORENSIC_DOSSIER.md`:

- **`SEC-I18N-01` (HIGH) — `scripts/sync-i18n-keys.mjs:9,101-113` & `dist/index.mjs:101-112`:** `SAFE_PATHS` uses `Object.freeze({...})` with `Object.prototype`, so `loadLocaleDictionary("constructor")` or `"toString"` resolves to `Function` and crashes `path.join()`. Always harden with `Object.create(null)` + `Object.hasOwn()`, and enforce XSS/HTML-tag and ICU/placeholder parity guards in CI.
- **`SEC-I18N-02` (HIGH) — `.github/workflows/metarang-core.yml:16-20,37` & `.github/CODEOWNERS:11`:** `ai-spec-gate` omits `security-gate` from `needs` (violating sequential AI queueing); top-level permissions grant broad `write` scopes; `.github/CODEOWNERS:11` references non-existent `/CODEOWNERS`.
- **`SEC-I18N-03` (HIGH) — `scripts/sync-i18n-keys.mjs:75-88` & `package.json:26-30`:** `--check` only validates `dist/i18n-manifest.json`'s `bundle_sha256` without verifying `dist/index.mjs` or `dist/index.d.ts` byte integrity or non-empty string values; `pretest` mutates tracked `dist/` artifacts.
- **`SEC-I18N-04` (MEDIUM) — `flags/`:** `265` of `272` flag SVGs (`1.83 MB`) are unreferenced by `registry/locales.json` and `flags/svg.svg` is a corrupted `1-byte` file.
- **`SEC-I18N-05` (MEDIUM) — `lang/*.json`:** Key `"1000"` (`"انتخاب کنید"`) is untranslated Persian across all 6 non-Persian locales (`en`, `ar`, `ru`, `zh`, `tr`, `ja`), and `lang/fa.json` has `29` untranslated pure-Latin English strings (`"1859"`..`"1895"`).
- **`PERF-I18N-01` (HIGH) — `dist/index.mjs:108-112`:** `loadLocaleDictionary()` performs uncached synchronous `fs.readFileSync()` + `JSON.parse()` incompatible with browsers and Cloudflare Workers.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/i18n-engine#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  npm run lint
  npm run build
  npm test
  ```
- **Contract Sync Rule:** Any edit to `registry/locales.json` or `lang/*.json` changes `bundle_sha256` and MUST be coordinated atomically with `WORLD-OF-METARANG/shared-contracts` (`i18n/locales-manifest.json`) and `WORLD-OF-METARANG/shared-sdk` (`src/i18n/locales.ts`).
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero committed runtime junk, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`) and document deliverables in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/i18n-engine.symbols.json` and call `get_repo_evidence_pack("i18n-engine")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any locale schema, key set, or contract hash.
