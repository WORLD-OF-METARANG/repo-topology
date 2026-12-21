# Task Handoff — `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS` (`WORLD-OF-METARANG/repo-topology`)

- **Task-UID:** `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Hub Issue:** `Refs WORLD-OF-METARANG/task-hub#141`
- **Sub-Issue:** `Closes WORLD-OF-METARANG/repo-topology#17`

## English — Deliverables
- Added canonical `topology/agents-guides/TEMPLATE.GEMINI.md` and `topology/agents-guides/TEMPLATE.AGENTS.md` embedding the **Autonomous Preflight Bootloader** (`metarang_preflight.py` / `metarang_get_live_governance_context`) for Stage 5 org-wide guide sync.
- Updated root `GEMINI.md` and `AGENTS.md` with the Autonomous Preflight Bootloader and added `tests/test_bootloader_templates.py`.

<div dir="rtl">

## فارسی — خلاصه تحویل
- افزودن قالب‌های مرجع `topology/agents-guides/TEMPLATE.GEMINI.md` و `TEMPLATE.AGENTS.md` شامل بوت‌لودر خودکاشف پیش‌پرواز برای همگام‌سازی سراسری مرحله ۵ و به‌روزرسانی `GEMINI.md` و `AGENTS.md`.

</div>

## Verification
```bash
python3 -B -m unittest discover -s tests -v
```
