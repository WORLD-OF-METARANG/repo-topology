# AI Agent Engineering Guide — `WORLD-OF-METARANG/{{REPO_SLUG}}`

## 0. Autonomous Preflight Bootloader
Before designing, refactoring, or opening Pull Requests in `WORLD-OF-METARANG/{{REPO_SLUG}}`, run live preflight discovery to load the active constitution, contract consumers, open `TH-04` leases, forensic dossiers, and cataloged algorithms:
- **CLI:** `python3 ../task-hub/scripts/metarang_preflight.py --repos {{REPO_SLUG}}`
- **MCP (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["{{REPO_SLUG}}"] })`
- **Constitution:** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`

## 1. Architectural Identity
- **Dynamic Registry:** Resolve active repositories dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` (zero hardcoded repo counts).
- **Machine-Readable Spec:** `metarang.dna.json`

## 2. Pre-Merge Guards
- Link an active `WORLD-OF-METARANG/task-hub` Issue (`Task-UID`), include valid `Citizen-ID`, sign commits with `git commit -s` (`GNU AGPL-3.0-only`), and pass `ci-actions@v2` + `governance-arbitration-quorum` (`TH-04`, `CG-ALGO-01`, `arbiter:consumer:<repo>`).
