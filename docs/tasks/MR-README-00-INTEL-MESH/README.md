# MR-README-00-INTEL-MESH — Topology Agent Guide Vault (`20/40` Repositories · Stages 0–5a)

## English Architecture & Handoff Summary

- **Task-UID:** `MR-README-00-INTEL-MESH`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#100`
- **Target Governance Repository:** `WORLD-OF-METARANG/repo-topology`
- **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Coverage:** `20/40` canonical `GEMINI.md` agent guides under `topology/agents-guides/`

### Deliverables (Stages 0–5a)
- Preserves all 17 prior guides (`stage0-pilot` through `stage4-ui-i18n`) and appends `stage5a-portals` (`frontend-engineering`):
  - `topology/agents-guides/web-nextjs.GEMINI.md` (`REPO-012`)
  - `topology/agents-guides/app-reactjs.GEMINI.md` (`REPO-013`)
  - `topology/agents-guides/sso-web.GEMINI.md` (`REPO-014`)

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
- **پوشش مرحله‌ای:** `۲۰ از ۴۰` راهنمای رسمی ایجنت هوشمند (`*.GEMINI.md`) شامل افزودن ۳ پرتال مرحله ۵الف (`web-nextjs`، `app-reactjs` و `sso-web`).

</div>
