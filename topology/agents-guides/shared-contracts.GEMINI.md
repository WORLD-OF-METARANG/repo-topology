# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/shared-contracts` · `REPO-006`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `9ad017ad5bd355cf2bd1a8ac3ece3e097fa1e0b9`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/architecture-topology/shared-contracts/FORENSIC_DOSSIER.md`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/shared-contracts` (`REPO-006`) · License `AGPL-3.0-only`
- **Science Branch:** `architecture-topology`
- **Execution Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-0-Constitutional` (`74%` Audit Readiness Score)
- **Source Footprint:** `57` tracked files, `4671` source/workflow LOC (`4690` total code LOC), `1` test file(s) (`1` test cases), **`63` indexed symbols**.
- **Atomic-Lock Peers:** `shared-sdk`, `blockchain-abi`, `core-microservices`, `world-3d-server`, `sso-core`, `i18n-engine`.

## 2. Ground-Truth Module Boundaries & Active Security Alerts
- **`.github/workflows/contract-breaking-gate.yml` (`21` LOC, `workflow`):** `Contract Schema & Breaking-Change Gate`
- **`.github/workflows/metarang-core.yml` (`58` LOC, `workflow`):** `MetaRang Unified Governance & CI`
- **`proto/canonical/v1/auth_bridge.proto` (`35` LOC, `protobuf`):** `CanonicalAuthBridgeService`
- **`proto/canonical/v1/common.proto` (`22` LOC, `protobuf`):** declarative
- **`proto/core/auth.proto` (`997` LOC, `protobuf`):** `AuthService`, `UserService`, `ProfileLimitationService`, `KYCService`, `CitizenService`, `PersonalInfoService` (+5 more)
- **`proto/core/calendar.proto` (`93` LOC, `protobuf`):** `CalendarService`
- **`proto/core/commercial.proto` (`269` LOC, `protobuf`):** `WalletService`, `TransactionService`, `ReferralService`, `UserVariableService`, `WalletHistoryService`
- **`proto/core/commercial_rates.proto` (`19` LOC, `protobuf`):** `AssetRateService`
- **`proto/core/common.proto` (`62` LOC, `protobuf`):** declarative
- **`proto/core/dynasty.proto` (`287` LOC, `protobuf`):** `DynastyService`, `JoinRequestService`, `FamilyService`, `DynastyPrizeService`
- **`proto/core/features.proto` (`917` LOC, `protobuf`):** `FeatureService`, `FeatureMarketplaceService`, `FeatureProfitService`, `BuildingService`, `MapsService`, `CitizenFeaturesService` (+2 more)
- **`proto/core/financial.proto` (`98` LOC, `protobuf`):** `OrderService`, `StoreService`
- **`proto/core/levels.proto` (`324` LOC, `protobuf`):** `LevelService`, `ActivityService`
- **`proto/core/notifications.proto` (`115` LOC, `protobuf`):** `NotificationService`, `SMSService`, `EmailService`
- **`proto/core/social.proto` (`151` LOC, `protobuf`):** `FollowService`, `ChallengeService`
- **`proto/core/storage.proto` (`138` LOC, `protobuf`):** `FileStorageService`, `ImageService`
- *…plus `12` additional indexed modules in `code-graph/snapshots/repos/shared-contracts.symbols.json`.*

### Active Forensic Alerts (`AUDIT-v2026.12.19-R3`)
- **`SEC-SC-01` (CRITICAL)** — `.github/workflows/metarang-core.yml:34, 55`: `security-gate` uses malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently passing a literal string to AI Redteam; `ai-spec-gate` also omits `security-gate` from `needs:`.
- **`SEC-SC-02` (HIGH)** — `abis/index.json, scripts/validate_contracts.py:72, shared-sdk/src/contracts/abis.ts & blockchain-abi/scripts/build-abi-registry.mjs:46`: 3-Way ABI Drift Reconciled: (1) `shared-sdk/src/contracts/abis.ts` exports 11 `const` symbols total (2 chain IDs + 1 aggregate map + only **8** ABIs), omitting `CitizenLevelsPele`, `LevelAssets1155` (48 entries), and `LevelRewardNFTLegacy` (41 entries) present in `shared-contracts/abis/index.json` (11 contracts). (2) All 11 ABI arrays are semantically identical between `shared-contracts` and `blockchain-abi`, yet **all 11 SHA-256 digests & `bundle_sha256` diverge** (`cf221a919611fdd4...` vs `19082e2373813c11...`) because Python `json.dumps()` inserts spaces while Node `JSON.stringify()` is compact.
- **`SEC-SC-03` (HIGH)** — `scripts/validate_contracts.py:45-83 & schemas/contracts-baseline.lock.json`: `validate_contracts.py` never verifies `abis/index.json:bundle_sha256`, never validates `i18n/locales-manifest.json:bundle_sha256` or per-locale SHA-256s, performs zero OpenAPI 3.1 or `protoc`/`buf` syntax validation, and `contracts-baseline.lock.json` only locks 21/23 `.proto` files (omitting `proto/canonical/v1/{common,auth_bridge}.proto`).
- **`SEC-SC-04` (MEDIUM)** — `scripts/__pycache__/validate_contracts.cpython-314.pyc & tests/__pycache__/test_contracts_gate.cpython-314.pyc`: 2 compiled Python 3.14 `.pyc` bytecode binaries are committed to `origin/main` because `.gitignore` is completely absent.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/shared-contracts#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_contracts.py && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/shared-contracts.symbols.json` and call `get_repo_evidence_pack("shared-contracts")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.
