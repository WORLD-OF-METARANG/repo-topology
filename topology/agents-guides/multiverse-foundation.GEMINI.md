# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/multiverse-foundation` · `REPO-041`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Governance Charter:** `IDEA-RFC-001` (`MR-IDEA-RFC-001-BIRTH-REPO041-MFL`)
> **4D Taxonomy:** `REPO-041` · `ai-mcp-graph` · `Edge-Worker` / `Compiler-IoT-Mesh` · `Tier-1-Mission-Critical` · License `AGPL-3.0-only`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/multiverse-foundation` (`REPO-041`)
- **Primary Stack:** Pure Python 3.12 stdlib (`src/mflc/`, `<1,000 LOC` core), JSON Schema 2020-12, synthesized C99 / POSIX C99 / TypeScript / Unity 6 C# / MCP JSON targets
- **Core Capabilities:**
  1. Declarative `.mfl` Parser & IR Validator (`src/mflc/parser.py`)
  2. Stateless In-Memory Presence Micro-Engine & `MFL1` CRC16 Binary Wire Framing (`src/mflc/engine.py`)
  3. 4-Tier Universal IoT & Multiverse Device Tool Synthesizer (`src/mflc/synthesizer.py`)
  4. 41-Repo Cross-Repository Commonality Extractor (`src/mflc/commonality_analyzer.py`) & Dry-Run Branch Sync (`scripts/sync_mfl_branches.py`)
- **Atomic-Lock Peers:** `task-hub`, `ci-actions`, `audit-engine`, `executive-specs`, `repo-topology`, `github-bale-router`, `code-graph`, `ai-mcp-server`, `metarang-media`, `.github`, `shared-contracts`, `shared-sdk`

## 2. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Refs`/`Closes WORLD-OF-METARANG/task-hub#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  python3 -m compileall -q src scripts tests
  pytest -v
  PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), SHA-256 digests (`hashlib.sha256`), zero committed `.pyc` artifacts, and zero inline SAST or secret-scanner bypass annotations.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`) and document deliverables in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 3. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/multiverse-foundation.symbols.json` and call `get_repo_evidence_pack("multiverse-foundation")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `mfl_synthesize_iot_device_tool` on `ai-mcp-server` (`/mcp/dev`) before changing MFL grammar, IR schemas, or 4-tier codegen targets.
