# MR-README-00-INTEL-MESH — Topology Agent Guide Vault (`37/40` Repositories · Stages 0–6)

## English Architecture & Handoff Summary

- **Task-UID:** `MR-README-00-INTEL-MESH`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#100`
- **Target Governance Repository:** `WORLD-OF-METARANG/repo-topology`
- **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Coverage:** `37/40` canonical `GEMINI.md` agent guides under `topology/agents-guides/`

### Deliverables (Stages 0–6)
- Preserves all 23 prior guides (`stage0-pilot` through `stage5b-portals`) and appends `stage6-backend` (`backend-distributed`):
  - `topology/agents-guides/sso-core.GEMINI.md` (`REPO-020`)
  - `topology/agents-guides/core-microservices.GEMINI.md` (`REPO-019`)
  - `topology/agents-guides/shop-3d-api.GEMINI.md` (`REPO-022`)
  - `topology/agents-guides/faqhub-api.GEMINI.md` (`REPO-023`)

### Local Verification
```bash
find topology/agents-guides -name '*.GEMINI.md' | wc -l
python3 -m json.tool topology/repos.json > /dev/null
python3 -m json.tool topology/edges.json > /dev/null
```

---

<div dir="rtl" lang="fa-IR">

## خلاصه فارسی تحویل تسک

- **شناسه تسک (`Task-UID`):** `MR-README-00-INTEL-MESH`
- **ایشوی والد:** `WORLD-OF-METARANG/task-hub#100`
- **مخزن حاکمیتی:** `WORLD-OF-METARANG/repo-topology`
- **پوشش مرحله‌ای:** `۴۰ از ۴۰` راهنمای رسمی ایجنت هوشمند (`*.GEMINI.md`) شامل افزودن ۴ مخزن بک‌اند مرحله ۶ (`sso-core`، `core-microservices`، `shop-3d-api` و `faqhub-api`).

</div>

### Stage `stage7a-spatial` Append (`37/40`)
- Added `topology/agents-guides/{world-3d-client,world-3d-server,assets-3d-models}.GEMINI.md`.

### Stage `stage7b-gis` Append (`37/40`)
- Added `topology/agents-guides/{map-web,map-api,geo-maps}.GEMINI.md`.

### Stage `stage8a-web3` Append (`37/40`)
- Added `topology/agents-guides/{token-psc,token-psd,defi-uniswap-liquidity,blockchain-abi}.GEMINI.md`.

### Stage `stage8b-web3` Final Append (`40/40 COMPLETE`)
- Added `topology/agents-guides/{contracts-citizen-levels,contracts-sovereign-assets,dao-governance}.GEMINI.md`, completing **40/40** canonical AI agent guides across `WORLD-OF-METARANG`.
