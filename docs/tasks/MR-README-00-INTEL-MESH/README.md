# MR-README-00-INTEL-MESH — Topology Agent Guide Vault (`23/40` Repositories · Stages 0–5b)

## English Architecture & Handoff Summary

- **Task-UID:** `MR-README-00-INTEL-MESH`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#100`
- **Target Governance Repository:** `WORLD-OF-METARANG/repo-topology`
- **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Coverage:** `23/40` canonical `GEMINI.md` agent guides under `topology/agents-guides/`

### Deliverables (Stages 0–5b)
- Preserves all 20 prior guides (`stage0-pilot` through `stage5a-portals`) and appends `stage5b-portals` (`frontend-engineering`):
  - `topology/agents-guides/admin-panel.GEMINI.md` (`REPO-021`)
  - `topology/agents-guides/shop-3d-web.GEMINI.md` (`REPO-015`)
  - `topology/agents-guides/faqhub-web.GEMINI.md` (`REPO-016`)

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
- **پوشش مرحله‌ای:** `۲۳ از ۴۰` راهنمای رسمی ایجنت هوشمند (`*.GEMINI.md`) شامل افزودن ۳ پرتال مرحله ۵ب (`admin-panel`، `shop-3d-web` و `faqhub-web`).

</div>
