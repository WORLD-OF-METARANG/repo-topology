# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/blockchain-abi`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `b0b6cb5dbc642be5fe6e8b746068f88ffb883533` (`origin/main`)  
> **4D Taxonomy:** `REPO-036` · `blockchain-cryptography` · `OnChain-Web3-Arbitrum` · `Tier-1-Mission-Critical` · Readiness `89%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/blockchain-abi` (`@world-of-metarang/blockchain-abi`, `MIT`)
- **Primary Stack:** Node.js >=22 ESM (`scripts/build-abi-registry.mjs`, `dist/index.{json,mjs,d.ts}`, `node:test`) + 11 Arbitrum One (`chainId: 42161`) Contract ABIs
- **Footprint:** `38` tracked files, `288` non-test code LOC, `21` exported symbols, `1` test files (`npm run lint` (`[ABI-CHECK-PASS] 11/11 contracts verified, bundle_sha256=19082e2373813c11...`) and `npm test` (`2/2` `node --test` cases passing in `140ms`); 3-way reconciliation proved `11/11` AST equality vs `0/11` SHA-256 parity against `shared-contracts` (compact JS vs spaced Python JSON serialization), `8/11` export coverage in `shared-sdk`, and `0%` semantic overlap for `PSCToken` (`StepVestingWallet`) and `UniswapV3Liquidity` (`UniswapV2Factory`) against live Solidity repos.).
- **Web3 / Arbitrum One Posture:** `PIPELINE_GREEN_SEMANTIC_AND_SHA256_DRIFT` — Build & node:test pipeline passes 2/2 cleanly, but semantic ABI mismatch for PSCToken/UniswapV3Liquidity, compact-vs-spaced SHA-256 drift vs shared-contracts, and 3 missing exports in shared-sdk require coordinated cross-repo sync.
- **Key Entrypoints:** `scripts/build-abi-registry.mjs`, `dist/index.json`, `dist/index.mjs`, `dist/index.d.ts`, `tests/abi-pipeline.test.mjs`, `package.json`, `.github/workflows/metarang-core.yml`
- **Atomic-Lock Peers:** `shared-contracts`, `shared-sdk`, `token-psc`, `token-psd`, `defi-uniswap-liquidity`, `contracts-citizen-levels`, `contracts-sovereign-assets`, `ci-actions`
- **Mapped Bale Working Group:** `repo:blockchain-abi (team_chat_id: 4529250228, github-bale-router/kv-seed.json)`

## 2. Active Security, `sharp-edges`, `insecure-defaults` & CI Guardrails (Do Not Regress)
- **`SEC-ABI-01` (HIGH) — `PSC_ABI.json.txt; LqABI.json.txt; dist/abis/PSCToken.abi.json; dist/abis/UniswapV3Liquidity.abi.json`:** `dist/abis/PSCToken.abi.json` (`11` functions: `beneficiary`, `release`, `stepDuration`, `totalSteps`, `vestedAmount`, etc.) is a legacy `StepVestingWallet` ABI with `0/21` overlap against live `token-psc/src/ParadiseSupplyChain.sol` (`ERC20`/`ERC20Burnable`/`ERC20Permit`/`setTreasury`). `dist/abis/UniswapV3Liquidity.abi.json` (`createPair`, `getPair`) is a Uniswap V2 Factory ABI with `0/7` overlap against Uniswap V3 `defi-uniswap-liquidity`. `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, and `token-psd` are completely absent from the registry, and `CitizenLevelCore`/`CitizenLevelsPele` are 1-function stubs.
- **`SEC-ABI-02` (HIGH) — `scripts/build-abi-registry.mjs:46-47,76-78; dist/index.json:6 vs shared-contracts/abis/index.json:6`:** All `11/11` ABI ASTs are 100% identical between `blockchain-abi/dist/abis/*.abi.json` and `shared-contracts/abis/*.abi.json`, yet `0/11` per-contract digests match (`bundle_sha256` = `19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4` vs `cf221a919611fdd4d2733cbad59b95d46368a9d4b2a783ab40ef207900be8e66`). `build-abi-registry.mjs:46` hashes compact JS `JSON.stringify(abi)`, whereas `shared-contracts` hashed Python's default spaced `json.dumps(abi)`, breaking cross-repo cryptographic provenance verification.
- **`SEC-ABI-03` (MEDIUM) — `dist/index.json vs shared-sdk/src/contracts/abis.ts; Pele.jason.txt`:** `shared-sdk/src/contracts/abis.ts` exports only `8/11` contracts (omitting `CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`); `dist/index.json` carries no Arbitrum One (`42161`) / Arbitrum Sepolia (`421614`) deployment address map; and `5` root legacy ABI files (`LevelRewardNFT_ABI.json.txt`, `LqABI.json.txt`, `PSC_ABI.json.txt`, `Pele.jason.txt`, `levelABI.json.txt`) retain `CRLF` endings and typo extensions.
- **`SEC-ABI-04` (MEDIUM) — `scripts/build-abi-registry.mjs:96-109; .github/workflows/metarang-core.yml:34`:** `scripts/build-abi-registry.mjs:96-109` checks only `dist/index.json`'s `bundle_sha256` without verifying individual `dist/abis/*.abi.json`, `dist/index.mjs`, or `dist/index.d.ts` byte-for-byte against regenerated output; `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/blockchain-abi#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
npm run lint
npm test
node -e "import('./dist/index.mjs').then(m => console.log(m.ABI_MANIFEST.total_contracts, m.ABI_MANIFEST.bundle_sha256))"
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded private keys/RPC secrets, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/blockchain-abi.symbols.json` and query `get_repo_evidence_pack("blockchain-abi")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any Solidity interface, tokenomics constant, Uniswap V3 pool parameter, or Arbitrum ABI.
