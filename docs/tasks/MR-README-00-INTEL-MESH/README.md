# MR-README-00-INTEL-MESH — Topology Agent Guide Vault (`shared-sdk` / `REPO-007`)

## English Architecture & Handoff Summary

- **Task-UID:** `MR-README-00-INTEL-MESH`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#100`
- **Target Governance Repository:** `WORLD-OF-METARANG/repo-topology`
- **Pilot Target:** `WORLD-OF-METARANG/shared-sdk` (`REPO-007`, Baseline SHA `361c05761616fe150fbbd6cc7e2d6eb4ede317b6`, `AUDIT-v2026.12.19-R3`)

### Deliverables
1. `topology/agents-guides/shared-sdk.GEMINI.md` — Ground-truth Gemini CLI & autonomous agent engineering context for `shared-sdk`, indexing its 4D taxonomy, 47 exported symbols, 5 ESM subpath entrypoints, 5 atomic-lock peers (`shared-contracts`, `sso-core`, `app-reactjs`, `web-nextjs`, `ai-mcp-server`), verified ABI/proto drift alerts, and CI workflow hardening items.

### Local Verification
```bash
test -s topology/agents-guides/shared-sdk.GEMINI.md
python3 -m json.tool topology/repos.json > /dev/null
python3 -m json.tool topology/edges.json > /dev/null
```

---

<div dir="rtl" lang="fa-IR">

## خلاصه فارسی تحویل تسک

- **شناسه تسک (`Task-UID`):** `MR-README-00-INTEL-MESH`
- **ایشوی والد:** `WORLD-OF-METARANG/task-hub#100`
- **مخزن حاکمیتی:** `WORLD-OF-METARANG/repo-topology`
- **مخزن پایلوت مرحله صفر:** `WORLD-OF-METARANG/shared-sdk` (`REPO-007` در نسخه بازرسی `AUDIT-v2026.12.19-R3`)

### خروجی‌ها
1. افزودن راهنمای تخصصی ایجنت هوشمند و Gemini CLI در مسیر `topology/agents-guides/shared-sdk.GEMINI.md` شامل توپولوژی ۵ همتای قفل‌شده، ۴۷ نماد صادرشده، هشدارهای انحراف قراردادها (۱۱ در برابر ۸ ABI) و دستورات اجباری اعتبارسنجی محلی.

</div>
