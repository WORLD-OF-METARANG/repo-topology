# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/metarang-media`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `5e358511c219b2df9dbf875371a435de7d4ebe87`  
> **4D Taxonomy:** `REPO-011` · `ai-mcp-graph` · `AI-Governance-Specs` · `Tier-2-Core-Domain` · Readiness `86%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/metarang-media` (`REPO-011`)
- **Primary Stack:** Node.js 22 ESM (`scripts/build-seo-geo-index.mjs`), JSON Ledger Schemas, XML Sitemap, Markdown GEO (`.json(28), .md(3), .mjs(2), .yml(1)`)
- **Runtime Platform:** GitHub Discussions + Node.js 22 GEO/SEO Indexer + `task-hub` Cron Publisher + `github-bale-router`
- **Codebase Scale:** `42` files (`0` committed `.pyc`), `220` source/workflow LOC (`263` total LOC), `6` indexed AST/workflow symbols, `1` automated tests.
- **Atomic-Lock Peers:** `task-hub`, `github-bale-router`, `audit-engine`, `repo-topology`, `i18n-engine`

## 2. Active Forensic Guardrails & High-Priority Security Invariants (`AUDIT-v2026.12.19-R3`)
Before editing code, contracts, or workflows in this repository, every autonomous agent MUST respect these verified findings from `audit-engine/catalog/ai-mcp-graph/metarang-media/FORENSIC_DOSSIER.md`:

- **`SEC-MED-01` (HIGH) — `scripts/build-seo-geo-index.mjs:44-97`:** Stored XSS & HTML attribute injection in `buildBilingualSeoGeoRecord`: `microdataHtml` interpolates `uid`, `titleEn`, `titleFa`, `publishedAt`, `discussionUrl`, `specialistGithub`, `summaryEn`, and `summaryFa` completely unescaped with no `https://` protocol allowlist (`javascript:`/`data:` accepted), and `jsonLd` omits `<` -> `\u003c` escaping against `</script>` breakout.
- **`SEC-MED-02` (MEDIUM) — `scripts/build-seo-geo-index.mjs:8-16,107-138`:** Unescaped XML & Markdown/prompt-injection in `llms.txt`, `llms-full.txt`, and `sitemap-discussions.xml` (category slugs and channel URLs interpolated raw without XML entity escaping or slug regex); `L125` ignores `c.enabled` publishing disabled channels; `countPureProseWords` does not strip inline HTML tags or invisible Unicode tag/bidi characters.
- **`SEC-MED-03` (HIGH) — `.github/workflows/metarang-core.yml:11-20,37,48-50 & .github/CODEOWNERS:11`:** `ai-spec-gate` declares `needs: [governance]` omitting `security-gate` (violating `ci-actions` sequential AI queueing guardrail); workflow grants global `contents/pull-requests/issues/security-events: write`; missing `paths-ignore: ['archives/**']` triggers `semantic-release` up to ~144 times/day on bot archive pushes; `.github/CODEOWNERS:11` references non-existent `/CODEOWNERS`.
- **`SEC-MED-04` (HIGH) — `scripts/build-seo-geo-index.mjs:140-147 & package.json:6-11`:** No-op `--check` mode (`npm run lint` / `typecheck`) only tests `fs.existsSync` without verifying content parity or XML validity, while `pretest: 'npm run build'` silently mutates crawler files before tests; `package.json:6` declares `MIT` contradicting `AGPL-3.0`, and `LICENSE`, `SECURITY.md`, `metarang.dna.json`, `GEMINI.md`, and `.gitattributes` are missing.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/metarang-media#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  npm run lint
npm test
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), SHA-256 digests (`hashlib.sha256`), zero committed `.pyc` or runtime artifacts, and zero inline SAST or secret-scanner bypass annotations.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`) and document deliverables in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/metarang-media.symbols.json` and call `get_repo_evidence_pack("metarang-media")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, RPC signature, schema, or workflow boundary.
