# WORLD-OF-METARANG — Cross-Repository Topology Specification (`repo-topology`)

This repository is the **Single Source of Truth** for repository metadata, inter-repository dependencies, shared contracts/protocols, and incremental discovery state across `WORLD-OF-METARANG`.

---

## 1. Core Principles
1. **Single Source of Truth:** All cross-repo relationships discovered by AI agents (`Gemini CLI`, `Google Antigravity`) or engineers are recorded here rather than guessed during task creation.
2. **Incremental & Resumable Discovery:** Analysis MUST run in small batches or single-repo steps and persist findings immediately to disk (`topology/repos.json`, `topology/edges.json`, and `topology/state.json`) so rate/quota limits never lose completed work.
3. **Upsert & Merge (No Destructive Overwrite):** When re-analyzing a repository or discovering a new edge:
   - Existing valid edges MUST be preserved and updated (`last_verified`, `confidence`, `evidence`, `notes`) rather than wiped.
   - Duplicate edges with the same `(source, target, relation_type, contract)` MUST be merged cleanly.
4. **Evidence-Backed Edges Only:** Every dependency edge MUST cite concrete evidence (file path, endpoint/RPC/event/schema/CI workflow reference, or shared package).

---

## 2. Canonical Files in `topology/`
* `topology/state.json`: Tracks discovery progress (`analyzed_repos`, `pending_repos`, `skipped_repos`, `last_run_at`, `batch_cursor`).
* `topology/repos.json`: Registry of all repositories (`name`, `role`, `primary_stack`, `entry_points`, `exposes`, `consumes`, `status`).
* `topology/edges.json`: Directed/bidirectional relationship edges between repositories (`id`, `source`, `target`, `relation_type`, `protocol_or_medium`, `contracts`, `direction`, `evidence`, `confidence`, `updated_at`).

---

## 3. Supported Relationship Types (`relation_type`)
* `calls_api` / `calls_grpc`: Synchronous HTTP/REST, GraphQL, or gRPC calls from `source` to `target`.
* `publishes_event` / `consumes_event`: Async messaging, webhooks, queues, or worker dispatches.
* `shares_schema` / `shares_types`: Shared Protobuf, OpenAPI, JSON schema, DB models, or TypeScript/Go/PHP contracts.
* `uses_ci_workflow`: Consumes reusable workflows or actions (e.g., `ci-actions@v2`).
* `governs_or_tracks`: Governance, task orchestration, or topology indexing (e.g., `task-hub`, `repo-topology`, `ai-mcp-server`).
* `embeds_or_integrates`: SDK embedding, WebGL/Unity bridge, auth/SSO integration, or UI-to-backend binding.

---

## 4. Incremental Execution Rule for AI Agents (Pro Quota Safe)
* Process **1 to 3 repositories per turn/session** unless explicitly asked for more.
* After analyzing a repository:
  1. Update `topology/repos.json` for that repository.
  2. Upsert any new or updated edges in `topology/edges.json`.
  3. Update `topology/state.json` (move repo from `pending_repos` to `analyzed_repos` with timestamp).
  4. Commit changes (`feat(topology): analyze <repo-name> and update dependency graph`) before moving to the next batch.
