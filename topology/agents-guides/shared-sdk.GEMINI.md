# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/shared-sdk` · `REPO-007`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `361c05761616fe150fbbd6cc7e2d6eb4ede317b6`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/frontend-engineering/shared-sdk/FORENSIC_DOSSIER.md`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/shared-sdk` (`REPO-007`) · Package `@world-of-metarang/shared-sdk@1.0.0` (`AGPL-3.0-only`, ESM)
- **Science Branch:** `frontend-engineering` (`metarang.dna.json`: `shared-client-runtime-sdk`)
- **Execution Plane:** `Web-Portal-SSR-SPA` (`metarang.dna.json`: `declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-1-Mission-Critical` (`93%` Audit Readiness Score)
- **Source Footprint:** `12` TypeScript files (`3,292` TS LOC), `1` sync script (`scripts/sync-contracts.mjs`, `77` LOC), `1` test suite (`tests/sdk.test.mjs`, `105` LOC, `5` tests), **`47` exported symbols** across 5 ESM subpath entrypoints (`.`, `./contracts`, `./web3`, `./sso`, `./i18n`).
- **Atomic-Lock Peers:** `shared-contracts`, `sso-core`, `app-reactjs`, `web-nextjs`, `ai-mcp-server`.

## 2. Ground-Truth Module Boundaries & Contract Invariants
1. **`./contracts` (`src/contracts/abis.ts`, `src/contracts/canonicalAuth.ts`):**
   - Exports `ARBITRUM_ONE_CHAIN_ID` (`42161`), `ARBITRUM_SEPOLIA_CHAIN_ID` (`421614`), 8 `as const` Arbitrum ABIs (`PSCTokenAbi`, `CitizenLevelCoreAbi`, `LevelKeyNFTAbi`, `LevelRewardNFTAbi`, `BatchUserStorageAbi`, `UniswapV3LiquidityAbi`, `UserStorageAbi`, `WhitelistWithLevelsAdvancedAbi`), `MetarangContractAbis`, `MetarangContractName`, and `CanonicalAuthBridge` types + `isValidCitizenId()`.
   - **Active Forensic Drift Alert:** `shared-contracts/abis/index.json` holds **11** ABIs (`bundle_sha256: cf221a919611fdd4d2733cbad59b95d46368a9d4b2a783ab40ef207900be8e66`); `CitizenLevelsPele`, `LevelAssets1155`, and `LevelRewardNFTLegacy` are not yet regenerated into `src/contracts/abis.ts` by `scripts/sync-contracts.mjs`. `canonicalAuth.ts` also omits `IntrospectCitizenSessionRequest`, `IntrospectCitizenSessionResponse`, and `PaginationRequest`.
2. **`./web3` (`src/web3/transports.ts`, `src/web3/wagmiConfig.ts`, `src/web3/accountAbstraction.ts`):**
   - Built on `viem@^2.22.0` + `@wagmi/core@^2.16.0` (note: `wagmi@^2.14.0` in `package.json` is unused and slated for removal under `MR-SDK-04-HYPERSCALE-BUNDLE`).
   - Private keys MUST remain 100% inside browser wallets via EIP-6963 `injected({ shimDisconnect: true })`.
   - EntryPoint v0.7 constant: `0x0000000071727De22E5E9d8BAf0edAc6f37da032`.
3. **`./sso` (`src/sso/timeTunnelClient.ts`):**
   - Zero-dependency Web Crypto OAuth 2.1 + PKCE (`S256`) client targeting `https://accounts.irpsc.com` (`TimeTunnelSsoClient`, `generatePkceChallenge`).
   - **Security Guard:** Never allow `extraParams` to overwrite `code_challenge`, `code_challenge_method`, `redirect_uri`, or `state`.
4. **`./i18n` (`src/i18n/locales.ts`):**
   - Frozen 7-locale registry (`fa` default, `fa`/`ar` RTL, `en`/`ru`/`zh`/`tr`/`ja` LTR, `1,819` keys/locale, `I18N_BUNDLE_SHA256 = dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9`) synchronized from `shared-contracts/i18n/locales-manifest.json` and `i18n-engine/registry/locales.json`.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires a `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), `Citizen-ID`, and `Closes WORLD-OF-METARANG/shared-sdk#<issue>`.
- **Mandatory Local Commands:**
  ```bash
  npm ci
  npm run typecheck
  npm run sync:contracts
  npm run build
  npm test
  ```
- **Known CI Gate Defect (P0 `MR-SDK-01-CI-GATE-FIX`):** `.github/workflows/metarang-core.yml` line 55 contains single-brace `${ secrets.GEMINI_API_KEY }` and line 37 omits `security-gate` from `ai-spec-gate.needs`. Always preserve 40-char SHA pinning and zero inline scanner suppressions (`nosemgrep`, `gitleaks:allow`).

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/shared-sdk.symbols.json` and call `get_repo_evidence_pack("shared-sdk")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any exported symbol or subpath contract.
