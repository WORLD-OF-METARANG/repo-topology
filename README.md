<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / repo-topology" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/repo-topology" />
  <meta itemprop="programmingLanguage" content="Python 3.12, JSON Schema (Draft 2020-12), Markdown" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.ja.md)
> **Architectural Role (`architecture-topology` · `REPO-004`):** Constitutional 41-Repository Topology Registry, DNA Contract Catalog (metarang.dna.json), 104-Edge Cross-Repo Dependency Graph, and Vault 3 Canonical Agent Guides.
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `repo-topology` (`REPO-004`)

`WORLD-OF-METARANG/repo-topology` (`REPO-004`, `AGPL-3.0-only`) is the Tier-0 Constitutional macro-topology registry, machine-readable DNA contract vault (`topology/dna/*.dna.json`), cross-repository dependency graph (`topology/edges.json`, `104` verified edges backed by `schemas/edges.schema.json`), and **Governance Vault 3** hosting canonical `AGENTS.md` and `GEMINI.md` guides for **WORLD-OF-METARANG**. Four Python pipeline scripts (`scripts/init_repo_list.py`, `scan_repo_batch.py`, `analyze_snapshots.py`, `distribute_dna_wave.py`, `402` LOC) feed `code-graph`, `ai-mcp-server`, and `task-hub` for pre-merge blast-radius verification alongside **Time-Tunnel SSO**, **Zero-Override CI Gates (`ci-actions@v2`)**, and the **XP Equity Ledger**.

---

## 1. Architectural Role & 4D Governance Taxonomy

All metrics below are verified directly against baseline commit `c0d510d55e0f1adcbfae1fe094567ced57c843f5` (`origin/main`) and `code-graph/snapshots/repos/repo-topology.symbols.json`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-004` · `WORLD-OF-METARANG/repo-topology` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`97%`** | `audit-engine` |
| **Baseline Commit SHA (`main`)** | `c0d510d55e0f1adcbfae1fe094567ced57c843f5` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **135** files (`0` `.pyc`) · **490** src/wf LOC (`490` total code LOC) | AST scan (`origin/main`) |
| **Automated Test Suite** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import json,glob; [json.load(open(f)) for f in glob.glob('topology/**/*.json', recursive=True) + glob.glob('schemas/*.json')]; print('JSON OK')"` |
| **Indexed AST / Contract Symbols** | **11** symbols / services / workflows / schemas | `code-graph/snapshots/repos/repo-topology.symbols.json` |
| **Atomic-Lock Peers** | `task-hub`, `code-graph`, `ai-mcp-server`, `audit-engine`, `executive-specs` | `repo-topology/topology/edges.json` |

---

## 2. Cross-Repository Architecture & Execution Flows

The following `mermaid` diagrams map verified runtime, contract, and governance dependencies grounded in `origin/main` source files and `repo-topology/topology/edges.json`.

### 2.1 Cross-Repository Topology & Blast-Radius Flowchart

```mermaid
flowchart LR
    subgraph Sources["Active WORLD-OF-METARANG Repositories (41 via repo-registry.json)"]
        GH["GitHub Org Metadata\n& .github/workflows/*"]
        DNA["metarang.dna.json\n+ AGENTS.md / GEMINI.md"]
    end

    subgraph Topo["repo-topology (Tier-0 · REPO-004)"]
        INIT["scripts/init_repo_list.py\n+ scan_repo_batch.py"]
        AN["scripts/analyze_snapshots.py"]
        REG["topology/repos.json (41 active)\ntopology/edges.json (104 edges)\ntopology/dna/*.dna.json"]
        GUIDES["topology/agents-guides/\n*.AGENTS.md & *.GEMINI.md"]
        DIST["scripts/distribute_dna_wave.py"]
    end

    subgraph Consumers["Governance & AI Consumers"]
        MCP["ai-mcp-server (/mcp/dev)"]
        CG["code-graph (Blast Radius)"]
        HUB["task-hub (Dependency Ledger)"]
        AE["audit-engine (Dynamic N-Repo Audit)"]
    end

    GH --> INIT --> AN --> REG
    REG --> MCP
    REG --> CG
    REG --> HUB
    REG --> AE
    GUIDES --> DIST --> DNA
```

### 2.2 End-to-End Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Ops as Architect / CI Runner
    participant Init as init_repo_list.py
    participant Scan as scan_repo_batch.py
    participant Analyze as analyze_snapshots.py
    participant Registry as topology/{repos,edges,state}.json
    participant Consumers as code-graph & ai-mcp-server

    Ops->>Init: Sync active org repositories via gh repo list
    Init->>Registry: Update pending_repos in state.json
    Ops->>Scan: Batch-fetch key files & workflows per pending repo
    Scan->>Registry: Write topology/snapshots/<repo>.json
    Ops->>Analyze: Infer stack, role & cross-repo edges
    Analyze->>Registry: Persist edges.json (104 edges) & analyzed_repos
    Consumers->>Registry: Read edges.json & dna/*.dna.json for pre-merge blast radius
```

---

## 3. Codebase Anatomy & Complete Exported Symbols Table

Every production module, workflow YAML, Protobuf service, and JSON Schema on `origin/main` (`c0d510d55e0f`) is indexed below and mirrored in `code-graph/snapshots/repos/repo-topology.symbols.json`.

| File Path | LOC | Kind | Exported Symbols / Services / Schemas |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `schemas/edges.schema.json` | 30 | `json_schema` | `Repository Topology Edges` |
| `scripts/analyze_snapshots.py` | 205 | `python` | `detect_stack_and_role`, `extract_edges`, `main` |
| `scripts/distribute_dna_wave.py` | 38 | `python` | `main` |
| `scripts/init_repo_list.py` | 58 | `python` | — |
| `scripts/scan_repo_batch.py` | 101 | `python` | `gh_json`, `get_file_text`, `list_tree`, `scan_one`, `main` |

### 3.1 Complete Indexed Symbols Reference (`11` Symbols)

| Symbol Name | Kind | Source File & Line | Signature / Detail |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `Repository Topology Edges` | `json_schema` | `schemas/edges.schema.json:1` | `—` |
| `detect_stack_and_role` | `function` | `scripts/analyze_snapshots.py:18` | `(snap)` |
| `extract_edges` | `function` | `scripts/analyze_snapshots.py:85` | `(snap, now)` |
| `main` | `function` | `scripts/analyze_snapshots.py:133` | `()` |
| `main` | `function` | `scripts/distribute_dna_wave.py:5` | `()` |
| `gh_json` | `function` | `scripts/scan_repo_batch.py:25` | `(endpoint)` |
| `get_file_text` | `function` | `scripts/scan_repo_batch.py:31` | `(repo, path)` |
| `list_tree` | `function` | `scripts/scan_repo_batch.py:41` | `(repo, branch)` |
| `scan_one` | `function` | `scripts/scan_repo_batch.py:48` | `(repo_meta)` |
| `main` | `function` | `scripts/scan_repo_batch.py:78` | `()` |

---

## 4. Contracts, Schemas, ABIs & Verification Matrix

Cross-repository contract alignment verified during `stage2-arch` (`AUDIT-v2026.12.19-R3`), including authoritative digests, schema invariants, and executable verification snippet.

| Verified Contract / Invariant Property | Ground-Truth Value |
| :--- | :--- |
| `topology_spec_version` | `2.2.0` |
| `repos_json_count` | `41` |
| `org_actual_active_repos` | `41` (dynamic via `repo-registry.json`) |
| `missing_repo_in_topology` | `audit-engine (REPO-040)` |
| `dna_profiles_count` | `39` |
| `snapshots_count` | `39` |
| `edges_count` | `104` |
| `analyze_snapshots_org_repos_set_size` | dynamic (`len(load_org_repos()) == 41`) |
| `schema_key_mismatch` | `topology/repos.json uses 'repositories', whereas init_repo_list.py, scan_repo_batch.py, and analyze_snapshots.py read/write 'repos'` |
| `hash_algorithm_defect` | `scripts/analyze_snapshots.py:93,117 uses hashlib.sha1 instead of hashlib.sha256` |

### 4.1 Canonical Verification & Integration Snippet

```bash
# Validate all 85 topology & schema JSON artifacts (zero syntax defects)
python3 -c "import json,glob; files=glob.glob('topology/**/*.json',recursive=True)+glob.glob('schemas/*.json'); [json.load(open(f)) for f in files]; print(f'Validated {len(files)} JSON files OK')"

# Dry-run DNA wave distribution without mutating peer repositories
python3 scripts/distribute_dna_wave.py --workspace /path/to/WORLD-OF-METARANG --repos task-hub shared-contracts --dry-run
```

---

## 5. Exact Install, Sync, Build & Test Commands

Execute these verified local commands before committing or opening a Pull Request. All commands preserve LF-only line endings and avoid leaving untracked `.pyc` bytecode artifacts.

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/repo-topology.git
cd repo-topology

# 2. Verify Python 3.12 and GitHub CLI (required for live org sync scripts)
python3 --version
gh auth status

# 3. Validate JSON integrity & check dynamic repository parity against `topology/repos.json`
python3 -c "import json; r=json.load(open('topology/repos.json')); print('repos.json count:', len(r['repositories']), 'has audit-engine:', any(x['name']=='audit-engine' for x in r['repositories']))"
```

---

## 6. Environment & Runtime Configuration Matrix

Never commit `.env` files, private keys, or webhook secrets. Configure runtime secrets exclusively through Cloudflare `wrangler secret put` or GitHub Actions repository/organization secrets.

| Variable / Binding | Scope | Required | Purpose & Security Constraint |
| :--- | :--- | :---: | :--- |
| `GH_TOKEN` / `gh auth` | Local CLI / CI Runner | For sync scripts | Authenticates `gh repo list` and `gh api` calls inside `init_repo_list.py` and `scan_repo_batch.py`. |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |
| `--workspace` CLI arg | `distribute_dna_wave.py` | Yes (for wave push) | Replaces legacy hardcoded Windows path `D:/WORLD-OF-METARANG/` in `scan_repo_batch.py:72`. |

---

## 7. Zero-Override 4-Gate `ci-actions@v2` Governance & Active Forensic Findings

Every Pull Request is governed by the four mandatory `WORLD-OF-METARANG/ci-actions@v2` gates (`governance`, `auto-ci`, `security-gate`, `ai-spec-gate`) enforcing DCO (`git commit -s`), Conventional Commits, valid `Citizen-ID`, 40-char Commit SHA action pinning, LF line endings, SHA-256 hashing, and zero inline scanner suppressions.

| Gate Layer | Workflow Caller | Enforcement Scope |
| :--- | :--- | :--- |
| **Layer 1 — Governance** | `reusable-pr-governance.yml@v2` | Conventional Commit title, `Citizen-ID` (`HM-*`), DCO `Signed-off-by`, `Task-UID`, and `task-hub` linked sub-issue verification. |
| **Layer 2 — Auto-CI** | `reusable-auto-ci.yml@v2` | Stack detection (Python / Node.js / Go / Solidity / JSON / YAML), deterministic unit tests, and zero-error JSON/schema linting. |
| **Layer 3 — Security Gate** | `reusable-security-gate.yml@v2` | Gitleaks secret scan, Semgrep SAST (SHA-256 mandatory, zero inline bypasses), Trivy dependency scan, and AI Redteam review. |
| **Layer 4 — AI Spec Hard Gate** | `reusable-ai-spec-gate.yml@v2` | Gemini architectural compliance audit against linked sub-issue acceptance criteria, sequential queueing (`needs: [governance, security-gate]`). |

### 7.1 Verified Security, Drift & CI Findings (`AUDIT-v2026.12.19-R3`)

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-RT-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, breaking AI Redteam secret resolution; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-RT-02** | **HIGH** | `scripts/analyze_snapshots.py:9-17, 93, 117` | Edge ID generation calls `hashlib.sha1(...)` (violating Semgrep SAST `python.lang.security.insecure-hash-algorithms` and `FORENSIC_MASTER_PLAYBOOK.md` SHA-256 mandate); hardcoded `ORG_REPOS` contains only 35 repos (missing `audit-engine`, `code-graph`, `executive-specs`, `shared-contracts`, `shared-sdk`). |
| **SEC-RT-03** | **HIGH** | `topology/repos.json, topology/state.json, topology/dna/index.json` | Resolved Repository Sync Parity (41/41 via `topology/repos.json`): all canonical registries, snapshots, DNA profiles, and `state.json` report `total_repositories: 39` and completely omit `WORLD-OF-METARANG/audit-engine` (`REPO-040`). |
| **SEC-RT-04** | **HIGH** | `scripts/init_repo_list.py:32,52; scripts/scan_repo_batch.py:90; scripts/analyze_snapshots.py:147,183` | Schema key mismatch bug: all 3 pipeline scripts read/write `repos_doc['repos']`, while `topology/repos.json` stores the canonical list under `repos_doc['repositories']`, causing silent data loss or duplicate top-level keys on execution. |
| **SEC-RT-05** | **MEDIUM** | `scripts/scan_repo_batch.py:72, scripts/distribute_dna_wave.py:10,30 & metarang.dna.json` | Hardcoded Windows local path `D:/WORLD-OF-METARANG/{name}`, automated `--force-with-lease` push with stale `task-hub#9` default, zero automated unit tests on `origin/main`, and inaccurate `metarang.dna.json` (`has_agents_md: false`, `abi_json: 1`). |

---

## 8. `task-hub` Issue-First Workflow, XP Attribution & Governance Vaults

No direct commits to `main` are permitted. Every engineering change originates as an approved issue in `WORLD-OF-METARANG/task-hub`, links a repository sub-issue assigned before branch push, and settles verified XP into the international open-source portfolio upon merge.

1. Verify or create the linked repository sub-issue, assign the contributor, and attach it to its parent `WORLD-OF-METARANG/task-hub` epic via the GitHub Sub-Issues API **before** pushing any branch.
2. Implement changes on a scoped feature branch (`feat/...` or `fix/...`), run local tests without leaving `.pyc` binaries, and verify LF-only line endings.
3. Sign every commit with `git commit -s` (DCO) using Conventional Commit format referencing `(TASK-UID)`, and declare `Task-UID`, `Citizen-ID`, and `Closes WORLD-OF-METARANG/repo-topology#<issue>` in the PR body.
4. Pass all 4 `ci-actions@v2` gates with `0 fail` and `0 pending` so verified XP (`S_final = S_task × Q_exec`) settles automatically into the **XP Equity Ledger**.

### 8.1 Prioritized `task-hub` Evolution Roadmap

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-RT-01-FIX-SECRET-EXPR-AND-SHA256` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `metarang-core.yml`, and migrate `analyze_snapshots.py` from `hashlib.sha1` to `hashlib.sha256`. | Restores CI secret integrity and eliminates Semgrep weak-hash violations. |
| **P0** | `MR-RT-02-SYNC-40TH-REPO-AUDIT-ENGINE` | `MR-INFRA-02-TOPO` | Add `audit-engine` (`REPO-040`) to `topology/repos.json`, `topology/state.json`, `topology/dna/audit-engine.dna.json`, `topology/dna/index.json`, `topology/snapshots/audit-engine.json`, and `topology/edges.json`, and load `ORG_REPOS` dynamically from `repos.json`. | Closes the 39-to-active repositories (41 via `repo-registry.json`)itory synchronization drift across the mesh. |
| **P0** | `MR-RT-03-FIX-REPOSITORIES-KEY-BUG` | `MR-INFRA-02-TOPO` | Align `init_repo_list.py`, `scan_repo_batch.py`, and `analyze_snapshots.py` to read/write the canonical `repositories` key in `topology/repos.json` and remove hardcoded `D:/WORLD-OF-METARANG/`. | Prevents silent registry corruption during batch topology scans. |
| **P1** | `MR-RT-04-PYTEST-TOPOLOGY-VALIDATOR` | `MR-INFRA-02-TOPO` | Add `tests/test_topology_integrity.py` enforcing `edges.schema.json`, 40/40 DNA/snapshot parity, zero orphan edges, and `analyze_snapshots.py` determinism. | Establishes automated regression protection for Tier-0 topology. |
| **P2** | `MR-RT-05-GRAPHQL-BATCH-SCANNER` | `EP-02-DNA` | Replace per-file `gh api` loops with batched GitHub GraphQL queries and update `metarang.dna.json` (`has_agents_md: true`, `abi_json: 0`, verification commands). | Cuts topology refresh latency by >10x and aligns DNA metadata. |

### 8.2 Synchronized Five-Vault Forensic Archive

| Governance Vault | Repository & Branch | Synchronized Artifact Path |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/repo-topology/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/repo-topology.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/repo-topology.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/repo-topology-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/repo-topology.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `repo-topology` · `core` / `architecture-topology` (`ci_profile: python-topology`) — Machine-readable polyrepo dependency graph, DNA descriptors & blast-radius maps | گراف وابستگی مخازن، شناسنامه DNA و نقشه شعاع انفجار متارنگ
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **Downstream Consumers (`LOCKSTEP` Peers):** [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-AI-08`](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/scripts/analyze_snapshots.py#L85-L131) (extract_edges) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
