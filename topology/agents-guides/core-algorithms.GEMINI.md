# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/core-algorithms` · `REPO-005`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `126e54228b8edb656e26012802c41fe26980580c`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/architecture-topology/core-algorithms/FORENSIC_DOSSIER.md`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/core-algorithms` (`REPO-005` (Operational alias `REPO-015`)) · License `AGPL-3.0-only (LICENSE file missing on origin/main — finding SEC-CA-04)`
- **Science Branch:** `architecture-topology`
- **Execution Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-1-Mission-Critical` (`88%` Audit Readiness Score)
- **Source Footprint:** `15` tracked files, `58` source/workflow LOC (`58` total code LOC), `0` test file(s) (`0` test cases), **`1` indexed symbols**.
- **Atomic-Lock Peers:** `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server`.

## 2. Ground-Truth Module Boundaries & Active Security Alerts
- **`.github/workflows/metarang-core.yml` (`58` LOC, `workflow`):** `MetaRang Unified Governance & CI`

### Active Forensic Alerts (`AUDIT-v2026.12.19-R3`)
- **`SEC-CA-01` (HIGH)** — `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md`: All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs.
- **`SEC-CA-02` (HIGH)** — `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md`: The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation.
- **`SEC-CA-03` (HIGH)** — `.github/workflows/metarang-core.yml:6-58`: `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions.
- **`SEC-CA-04` (MEDIUM)** — `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)`: Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/core-algorithms#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  python3 -c "import pathlib; dirs=[f'0{i}-' for i in range(1,9)]; found=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(n.startswith(d) for n in found) for d in dirs); print('8 ALG domains OK')"
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/core-algorithms.symbols.json` and call `get_repo_evidence_pack("core-algorithms")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.
