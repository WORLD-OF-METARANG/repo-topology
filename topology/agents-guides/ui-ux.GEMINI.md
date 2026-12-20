# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/ui-ux`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `83a0c9e74d475974c7270535ecc4d067c0ca9e25`  
> **4D Taxonomy:** `REPO-018` · `ui-ux-design-systems` · `Web-Portal-SSR-SPA` · `Tier-2-Core-Domain` · Readiness `88%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/ui-ux` (`REPO-018`, `AGPL-3.0-only`)
- **Primary UI Baseline Standard:** **Dark Mode (`#090D16`, `00-design-system/tokens/colors-dark.json` `base_standard: true`) + RTL Persian (`fa-IR`, `Vazirmatn`/`IRANSansX`)** as the primary reference baseline, cleanly localized and themed to **Light Mode (`#F8FAFC`)** and **LTR locales (`en-US`, `ru-RU`, `zh-CN`, `tr-TR`, `ja-JP`)** + **RTL Arabic (`ar-SA`)**.
- **Primary Stack:** W3C DTCG Design Token JSONs (`00-design-system/tokens/`), GitHub YAML Issue Forms (`.github/ISSUE_TEMPLATE/`), Markdown UI/UX Specifications, Raster/3D Design Assets (`119` PNG/JPG files, `13.07 MB`).
- **Codebase Scale:** `218` tracked files (`0` `.pyc`), `358` config/token/workflow LOC, `11` indexed token/form/workflow symbols, `0` automated tests, `0` npm/CSS/Tailwind build scripts.
- **Atomic-Lock Peers:** `i18n-engine`, `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`, `world-3d-client`, `ci-actions`, `task-hub`.

## 2. Active Forensic Guardrails & High-Priority Security Invariants (`AUDIT-v2026.12.19-R3`)
Before modifying tokens, assets, templates, or workflows, every autonomous agent MUST respect these verified findings from `audit-engine/catalog/ui-ux-design-systems/ui-ux/FORENSIC_DOSSIER.md`:

- **`SEC-UI-01` (CRITICAL) — `.github/workflows/` & `scaffold_result.json`:** Advertised DesignOps workflows (`pr-guard.yml` and `issue-scaffold.yml`) are **absent** from `.github/workflows/`, leaving `main` without automated directory/size/naming/JSON enforcement; orphaned `scaffold_result.json` sits in repo root.
- **`SEC-UI-02` (HIGH) — `03-3d-environments/`, `01-external-index/`, `02-internal-index/`:** `100%` baseline inversion against MetaRang's **Dark + RTL (`fa-IR`)** standard (`0/119` visual assets in `dark/rtl/fa`, `119/119` solely in `light/ltr/en`); `01-external-index/` and `02-internal-index/` have zero assets; all `48` scaffolded READMEs have blank specification sections.
- **`SEC-UI-03` (HIGH) — `00-design-system/tokens/`:** WCAG 2.1 AA contrast failures (`dark.deep_purple` `#4C1D95` = `1.77:1`; `light.sky` `#0EA5E9` = `2.65:1`; `light.cyan`/`turquoise`/`champagne_gold` `< 4.5:1`); zero semantic status/focus/ARIA/spacing tokens; `typography.json` omits `ja-JP` (`Noto Sans JP`).
- **`SEC-UI-04` (HIGH) — `.github/workflows/metarang-core.yml:16-20,37` & `.github/CODEOWNERS:11`:** `ai-spec-gate` omits `security-gate` from `needs`; global `write` permissions; `/CODEOWNERS` path mismatch; docs still reference legacy `@iranpsc/ui-ux-manager` and `github.com/iranpsc/Metaverse-Rang-UI-UX`.
- **`SEC-UI-05` (MEDIUM) — `00-design-system/`:** Zero machine-consumable token package (`package.json`, CSS variables, Tailwind v4 `@theme` preset, or TS types) exists for `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, and `faqhub-web`.
- **`SEC-UI-06` (MEDIUM) — `.gitattributes` & `13.07 MB` raw images:** Missing `* text=auto eol=lf` and raster Git LFS / WebP pipeline; `7` image filenames contain typos (`jepg`, `lable`, `joysyick`).

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/ui-ux#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  python3 -m json.tool 00-design-system/tokens/colors-dark.json > /dev/null
  python3 -m json.tool 00-design-system/tokens/colors-light.json > /dev/null
  python3 -m json.tool 00-design-system/tokens/typography.json > /dev/null
  python3 -m json.tool 05-contributors/TEMPLATE-contributor.json > /dev/null
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), Dark Mode + RTL Persian (`fa-IR`) primary baseline parity, WCAG 2.1 AA (`>= 4.5:1` text / `>= 3.0:1` UI), and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`) and document deliverables in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/ui-ux.symbols.json` and call `get_repo_evidence_pack("ui-ux")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any design token contract or downstream frontend theme boundary.
