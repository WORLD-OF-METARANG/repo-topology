# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/{{REPO_SLUG}}`)

## 0. Autonomous Preflight Bootloader (Self-Discovering Governance Context)
Before designing, editing, or opening Pull Requests in any `WORLD-OF-METARANG` repository, autonomous AI agents (Antigravity / Gemini CLI) MUST extract live governance laws, contract boundaries, active `TH-04` leases, forensic dossiers, and registered algorithms directly from the repositories instead of relying on static prompt memory:
- **Local CLI Preflight:** `python3 ../task-hub/scripts/metarang_preflight.py --repos {{REPO_SLUG}}`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["{{REPO_SLUG}}"] })`
- **Living Constitution:** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json` · Digest: `WORLD-OF-METARANG/executive-specs/constitution/CONSTITUTION.md`
- **Core Algorithm Registry:** `WORLD-OF-METARANG/core-algorithms/catalog/algorithms-registry.json`

## 1. Repository Identity & Dynamic Topology
- **Repository:** `WORLD-OF-METARANG/{{REPO_SLUG}}`
- **Active Org Registry:** Dynamically resolved from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` (never hardcode repository counts).
- **Machine-Readable DNA:** `metarang.dna.json` · Cross-repo edges: `WORLD-OF-METARANG/repo-topology/topology/edges.json`

## 2. Mandatory Governance & Verification Workflow
- **No Direct Main Commits:** Every change requires a pre-push `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Refs`/`Closes WORLD-OF-METARANG/...#<issue>`.
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), regression tests on non-docs bugfix PRs (`AUD-04`), and zero inline SAST/secret-scanner bypass annotations.
- **Task Handoff:** Document deliverables in bilingual `docs/tasks/<TASK-UID>/README.md` without manually regressing `METARANG-DOC-REV`.
