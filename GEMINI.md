# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/repo-topology` · `REPO-004`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Living Constitution:** `v2.9.0`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/architecture-topology/repo-topology/FORENSIC_DOSSIER.md`

## 0. Autonomous Preflight Bootloader (Self-Discovering Governance Context)
Before designing, editing, or opening Pull Requests in any `WORLD-OF-METARANG` repository, autonomous AI agents (Antigravity / Gemini CLI) MUST extract live governance laws, contract boundaries, active `TH-04` leases, forensic dossiers, and registered algorithms directly from the repositories instead of relying on static prompt memory:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos repo-topology`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["repo-topology"] })`
- **Living Constitution (`v2.9.0`):** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`
- **Canonical Templates:** [`topology/agents-guides/TEMPLATE.GEMINI.md`](./topology/agents-guides/TEMPLATE.GEMINI.md) · [`topology/agents-guides/TEMPLATE.AGENTS.md`](./topology/agents-guides/TEMPLATE.AGENTS.md)

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/repo-topology` (`REPO-004`) · License `AGPL-3.0-only` · DNA Schema `2.1.0`
- **Science Branch / Execution Plane:** `architecture-topology` · `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-0-Constitutional` (Zero-Manifest Python 3.12 Stdlib Pipeline; active fleet resolved dynamically from `topology/repos.json` and `task-hub/schema/repo-registry.json` per `AE-HC-02`)
- **Atomic-Lock Peers:** `task-hub`, `code-graph`, `ai-mcp-server`, `audit-engine`, `executive-specs`, `multiverse-foundation`.

## 2. Ground-Truth Module Boundaries & Remediated Security Posture
- **`.github/workflows/metarang-core.yml`:** Workflow-root default-deny `permissions: {}`, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), and `GEMINI_API_KEY_POOL` wired to `security-gate` & `ai-spec-gate`.
- **`scripts/init_repo_list.py` (`SEC-RT-04`):** Pure-stdlib importable module reading/writing canonical `repos_doc["repositories"]` and purging legacy `"repos"`.
- **`scripts/scan_repo_batch.py` (`SEC-RT-04`, `SEC-RT-05`):** Portable `METARANG_WORKSPACE_ROOT` / `Path(__file__).resolve().parents[2]` workspace confinement with `^[A-Za-z0-9._-]+$` slug validation.
- **`scripts/analyze_snapshots.py` (`SEC-RT-02`, `SEC-RT-04`, `ALG-AI-08`):** Dynamic `load_org_repos()` from `topology/repos.json`, SHA-256 `extract_edges()` (`ALG-AI-08` AST-locked), and canonical `"repositories"` persistence.
- **`scripts/distribute_dna_wave.py` (`SEC-RT-05`):** Safe `--dry-run` default requiring explicit `--apply` and validated `--issue-ref` without `--force-with-lease`.
- **`topology/dna/` & `topology/snapshots/` (`SEC-RT-03`):** Full active-fleet DNA profile & snapshot parity indexed in schema-preserving `topology/dna/index.json`.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/repo-topology#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/
  ```
- **Zero-Override Invariants:** Keep zero Python dependency manifests (`requirements.txt` / `pyproject.toml`) so `ci-actions@v2` `detect_stack_probe.py` executes AST-guarded stdlib `pytest` automatically (`has_pytest_tests=true`), enforce strict `LF` line endings, and delete zero files under `topology/**` (`TOPO-01`).

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.9.0`)
- **Preflight CLI:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos repo-topology --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["repo-topology"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.9.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`, `GOV-PRIV-13`, `GOV-DATA-14`, `GOV-AUTONOMY-15`, `GOV-BUGFIRST-16`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `ci-actions` · **Downstream `LOCKSTEP` Consumers:** `ai-mcp-server`, `code-graph`, `task-hub`
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-AI-08` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`
<!-- METARANG-GOV-GRAPH:END -->
