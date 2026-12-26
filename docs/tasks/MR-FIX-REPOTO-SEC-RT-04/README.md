# Task Handoff — `MR-FIX-REPOTO-SEC-RT-04` (`SEC-RT-04`, `SEC-RT-02`, `SEC-RT-03`, `SEC-RT-05`)

- **Co-Delivered Task-UIDs:** `MR-FIX-REPOTO-SEC-RT-04`, `MR-FIX-REPOTO-SEC-RT-02`, `MR-FIX-REPOTO-SEC-RT-03`, `MR-FIX-REPOTO-SEC-RT-05`
- **Resolved Repository Issues:** `#12` (`SEC-RT-04`), `#13` (`SEC-RT-02`), `#14` (`SEC-RT-03`), `#15` (`SEC-RT-05`)
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Architecture & Remediation Summary

1. **`SEC-RT-04` (`#12` — Canonical `'repositories'` Key & Side-Effect-Free Imports):**
   - Refactored `scripts/init_repo_list.py`, `scripts/scan_repo_batch.py`, and `scripts/analyze_snapshots.py` (strictly outside `extract_edges()`) so importing any module triggers zero `gh` CLI calls or disk writes.
   - All three scripts read `repos_doc["repositories"]` (falling back to `repos_doc.get("repos", [])` only when `"repositories"` is absent) and write strictly `repos_doc["repositories"]`, removing any legacy `"repos"` key.
2. **`SEC-RT-02` (`#13` — Dynamic Active-Fleet Resolution & `ALG-AI-08` AST Preservation):**
   - Kept `extract_edges()` (`L96-L143`, SHA-256 edge IDs) AST-identical (`e4b4d90606a11b5258b29636504ab6dc77966284dc1ee9d9ffcd5027be05e594`) while dynamically resolving all active organization repositories from `topology/repos.json` via `load_org_repos()`.
3. **`SEC-RT-03` (`#14` — Full Active-Fleet DNA Catalog, Snapshots & Schema-Preserving Index):**
   - Synchronized updated root `metarang.dna.json` profiles from verified local clones, added missing DNA profiles and snapshots (`audit-engine`, `multiverse-foundation`), normalized `shared-contracts.dna.json` to `2.1.0`, and rebuilt `topology/dna/index.json` preserving its exact top-level schema keys (`schema_version`, `updated_at`, `total_profiles`, `repos`).
4. **`SEC-RT-05` (`#15` — Portable Confined Workspace Path, Safe Wave CLI, DNA `2.1.0`, `.gitignore` & Workflow):**
   - Replaced hardcoded `D:/WORLD-OF-METARANG/{name}` in `scripts/scan_repo_batch.py` with `METARANG_WORKSPACE_ROOT` (defaulting to `Path(__file__).resolve().parents[2]`), `^[A-Za-z0-9._-]+$` slug validation, and symlink-safe workspace path confinement.
   - Hardened `scripts/distribute_dna_wave.py` to default to `--dry-run`, require explicit `--apply` + validated `--issue-ref`, remove stale `task-hub#9` default, and drop `--force-with-lease`.
   - Added root `.gitignore`, upgraded `metarang.dna.json` to `2.1.0` (`has_agents_md: true`, `abi_json: 0`), enforced workflow-root `permissions: {}` and `GEMINI_API_KEY_POOL` in `.github/workflows/metarang-core.yml`, and added isolated stdlib regression suite `tests/test_sec_rt_02_05_remediation.py`.

## Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/
```

---

<div dir="rtl" lang="fa-IR">

## خلاصه فنی تحویل تسک (فارسی)

- **`SEC-RT-04` (`#12`):** استانداردسازی کلید رسمی `repositories` در هر سه اسکریپت `init_repo_list.py`، `scan_repo_batch.py` و `analyze_snapshots.py` (حذف کلید قدیمی `repos` هنگام نوشتن و حذف کامل اثرات جانبی هنگام `import`).
- **`SEC-RT-02` (`#13`):** بازیابی پویا و بدون هاردکد فهرست مخازن فعال از `topology/repos.json` در `load_org_repos()` با حفظ کامل اثر انگشت AST تابع `extract_edges()` (`ALG-AI-08` با هش SHA-256).
- **`SEC-RT-03` (`#14`):** تکمیل ۱۰۰٪ پروفایل‌های `topology/dna/*.dna.json` و اسنپ‌شات‌های `topology/snapshots/*.json` برای تمام مخازن فعال (از جمله `audit-engine` و `multiverse-foundation`) و بازسازی `topology/dna/index.json` با حفظ دقیق کلیدهای اسکیمای موجود.
- **`SEC-RT-05` (`#15`):** حذف مسیر ویندوزی هاردکدشده و اعمال محصورسازی مسیر (`METARANG_WORKSPACE_ROOT`) در `scan_repo_batch.py`، پیش‌فرض امن `--dry-run` و الزام `--apply` + `--issue-ref` بدون `--force-with-lease` در `distribute_dna_wave.py`، افزودن `.gitignore`، ارتقای `metarang.dna.json` به نسخه `2.1.0`، اعمال `permissions: {}` و `GEMINI_API_KEY_POOL` در `metarang-core.yml` و افزودن تست‌های رگرسیون ایزوله در `tests/test_sec_rt_02_05_remediation.py`.

</div>
