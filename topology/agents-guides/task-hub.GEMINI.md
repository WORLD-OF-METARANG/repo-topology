# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/task-hub` · `REPO-001`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `e2819ebdf3709605298d7ec0b67afea93d348135`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/architecture-topology/task-hub/FORENSIC_DOSSIER.md`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/task-hub` (`REPO-001`) · License `AGPL-3.0-only`
- **Science Branch:** `architecture-topology`
- **Execution Plane:** `AI-Governance-Specs` (`cloudflare-workers-and-declarative-ledger`)
- **Criticality Tier:** `Tier-0-Constitutional` (`95%` Audit Readiness Score)
- **Source Footprint:** `210` tracked files, `6621` source/workflow LOC (`6942` total code LOC), `5` test file(s) (`13` test cases), **`129` indexed symbols**.
- **Atomic-Lock Peers:** `repo-topology`, `ci-actions`, `github-bale-router`, `metarang-media`, `audit-engine`.

## 2. Ground-Truth Module Boundaries & Active Security Alerts
- **`.github/workflows/build-science-resume.yml` (`65` LOC, `workflow`):** `Rebuild Templates, Science Pages & Contributor Resumes`
- **`.github/workflows/capture-3d-preview.yml` (`67` LOC, `workflow`):** `Capture 3D Architecture Preview`
- **`.github/workflows/metarang-core.yml` (`48` LOC, `workflow`):** `MetaRang Unified Governance & CI`
- **`.github/workflows/sla-watchdog.yml` (`46` LOC, `workflow`):** `Automated SLA Deadline Warning & Stalled Task Unassign Watchdog`
- **`.github/workflows/validate-task-schema.yml` (`66` LOC, `workflow`):** `Task Schema Audit & Autonomous Lifecycle Orchestrator (v2.2.0)`
- **`apps-script/Code.gs` (`332` LOC, `apps_script`):** `onOpen`, `getConfig_`, `optCol_`, `setCellIfCol_`, `publishReadyTasks`, `syncTemplateSchema` (+2 more)
- **`scripts/clean_slate_transfer_prep.py` (`281` LOC, `python`):** `process_repo`, `main`
- **`scripts/compile_historical_events_up_to_date.py` (`335` LOC, `python`):** `build_queue`
- **`scripts/generalize_approved_templates.py` (`157` LOC, `python`):** `validate_yaml_document`, `verify_child_bug_only_template`, `generalize_from_records`, `run_pipeline`
- **`scripts/generate_org_gemini_context.py` (`143` LOC, `python`):** `load_repos`, `render_gemini_md`, `generate_all`, `main`
- **`scripts/google-sheets-oneway-discussions-sync.gs` (`107` LOC, `apps_script`):** `syncDiscussionsFromGitHubOneWay`, `syncRepoReadmesMasterFromAudit`
- **`scripts/org_repo_manager.py` (`264` LOC, `python`):** `clean_desc`, `apply_metadata`, `create_task_hub`, `wait_for_repo`, `transfer_and_configure`, `main`
- **`scripts/rebuild_ledgers.py` (`294` LOC, `python`):** `load_json`, `write_md`, `resolve_tier_badge`, `rank_medal`, `build_readme_developer_component`, `main`
- **`scripts/setup_labels.sh` (`34` LOC, `shell`):** `setup_labels.sh`
- **`scripts/setup_projects_v2.py` (`419` LOC, `python`):** `gql`, `get_org_and_projects`, `get_project_fields`, `ensure_project`, `ensure_fields`, `set_field` (+2 more)
- **`scripts/sync_templates_from_schema.py` (`137` LOC, `python`):** `yq`, `dump_yaml`, `validate_schema`, `build_yaml_dict`, `main`
- *…plus `7` additional indexed modules in `code-graph/snapshots/repos/task-hub.symbols.json`.*

### Active Forensic Alerts (`AUDIT-v2026.12.19-R3`)
- **`SEC-TH-01` (CRITICAL)** — `worker/src/index.js:205-206`: `verifyGithubSignature()` fails open (`if (!env.GITHUB_WEBHOOK_SECRET) return true;`), allowing any unauthenticated HTTP caller to forge `pull_request.closed` webhooks, mint arbitrary XP in `ledger/verified-completions.json`, and trigger privileged GitHub App writes if the secret is ever unset.
- **`SEC-TH-02` (HIGH)** — `worker/src/index.js:200-219, 1520-1545`: `verifyApiKey()`, `verifyGithubSignature()`, and unwired `handleAutoApproveGreenPr()` compare secrets (`WORKER_API_KEY`, `X-Hub-Signature-256`) with non-constant-time `===`/`!==` operators instead of `crypto.subtle.timingSafeEqual`, introducing timing side-channels alongside dead privileged code (`handleAutoApproveGreenPr`).
- **`SEC-TH-03` (HIGH)** — `.github/workflows/metarang-core.yml:1-48`: Tier-0 `task-hub` completely omits the `security-gate` job (`reusable-security-gate.yml@v2`), disabling Gitleaks secret scanning, Semgrep SAST, Trivy, and AI Redteam on Pull Requests; `ai-spec-gate` also lacks `security-gate` in `needs:`.
- **`SEC-TH-04` (MEDIUM)** — `schema/repo-registry.json & worker/src/index.js:1259`: `schema/repo-registry.json` lists `audit-engine` (`REPO-040`) with stale `url: https://github.com/WORLD-OF-METARANG/ci-actions` and `ci_profile: github-actions`; `worker/src/index.js:1259` excludes `'all-39-repos'` but NOT `'all-40-repos'` from `repoSet`, skewing multi-repo XP division on 40-repo epics.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/task-hub#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v && npm --prefix worker test
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/task-hub.symbols.json` and call `get_repo_evidence_pack("task-hub")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.
