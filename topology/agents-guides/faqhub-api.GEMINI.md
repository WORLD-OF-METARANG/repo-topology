# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/faqhub-api`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `d897e832ee15686ece2f82cecc74155de9f4f557` (`origin/main`)  
> **4D Taxonomy:** `REPO-023` · `backend-distributed` · `Backend-Go-Laravel` · `Tier-3-Experience-Edge` · Readiness `89%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/faqhub-api` (`world-of-metarang/faqhub-api (composer: laravel/laravel)`, `AGPL-3.0-only`)
- **Primary Stack:** PHP 8.4, Laravel 13, Sanctum 4.3, Reverb 1.10 (unused), Spatie Activitylog 5.0, Spatie Sitemap 8.2, Flysystem FTP 3.0, Sentry 4.0, MySQL 8.4, Redis 7
- **Footprint:** `365` tracked files, `13,475` non-test code LOC, `373` exported symbols, `897` automated test cases (97 test files (60 Feature + 28 Unit = 88 classes, 897 test methods / 923 DataProvider cases, 16,608 test LOC); host PHP is 8.3.6 vs required php ^8.4 and vendor/ is not installed in read-only sandbox; QuestionSecurityTest:99 & AnswerSecurityTest:84 actively assert unstripped <script> persistence and ApiRateLimiterTest was deleted in d43115aa).
- **Key Entrypoints:** `artisan`, `bootstrap/app.php`, `routes/api.php`, `routes/web.php`, `routes/channels.php`, `app/Http/Controllers/AuthController.php`, `app/Http/Middleware/OptionalAuthSanctum.php`, `app/Services/HtmlSanitizer.php`, `app/Services/QuestionFilterService.php`, `app/Policies/CommentPolicy.php`
- **Atomic-Lock Peers:** `faqhub-web`, `sso-core`, `ai-mcp-server`, `shared-contracts`, `ci-actions`
- **Mapped Bale Working Group:** `repo:faqhub-api (team_chat_id: 5592462467, github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-FHA-01` (CRITICAL) — `app/Http/Controllers/AuthController.php:33, 68-73, 105-110, 158-166; app/Models/User.php:55-72`:** Global non-session-bound oauth_state cache key (OAuth Login CSRF + 2-user login race condition), non-constant-time check, missing PKCE (S256), raw bearer token in URL fragment #token= (root cause of faqhub-web SEC-FHW-01), plaintext OAuth tokens in DB, and access_token omitted from User::$hidden.
- **`SEC-FHA-02` (CRITICAL) — `app/Http/Controllers/Api/{QuestionController:92,196; AnswerController:83; CommentController:62}; app/Services/HtmlSanitizer.php:202-207, 226-237, 247-249, 323-336`:** Server-side XSS sanitization completely bypassed on Question store/update and Answer store because controllers read raw $request->content instead of $request->validated() (codified in QuestionSecurityTest.php:99 & AnswerSecurityTest.php:84); HtmlSanitizer also contains unwrapNode() child-skip, div#sanitizer-wrapper, and data:image/svg+xml bypasses.
- **`SEC-FHA-03` (HIGH) — `bootstrap/app.php:19-25; routes/api.php:1-95 (commit d43115aa); app/Http/Controllers/Api/{AuthorController,TagController,CategoryController}.php`:** Complete absence of API rate limiting on origin/main after ApiRateLimiter was deleted in commit d43115aa; combined with 5 MB content limits, unescaped LIKE '%...%' full-table scans, and unbounded per_page/limit parameters, enables trivial DoS.
- **`SEC-FHA-04` (HIGH) — `app/Http/Middleware/OptionalAuthSanctum.php:26-52; app/Http/Controllers/AuthController.php:138-140; config/sanctum.php:55`:** OptionalAuthSanctum never checks $accessToken->expires_at or config('sanctum.expiration'), allowing expired 1-hour Sanctum tokens to authenticate indefinitely on all auth.optional endpoints and view moderation-pending items, while conflicting with 30-day sanctum.php & faqhub-web cookie TTLs.
- **`SEC-FHA-05` (HIGH) — `app/Http/Controllers/Api/QuestionController.php:24-26, 119-130, 172; app/Http/Controllers/Api/CategoryController.php:95-104; app/Services/ActivityService.php:33-37`:** Unpublished content disclosure IDOR chain: QuestionController::show skips QuestionPolicy::view and eager-loads unpublished comments; CategoryController::questions omits ->published(); /api/dashboard/activity publicly exposes slugs of newly created unpublished items.
- **`SEC-FHA-06` (HIGH) — `app/Policies/CommentPolicy.php:77-96; app/Http/Controllers/Api/QuestionController.php:414-437; app/Http/Controllers/Api/AuthorController.php:36-42, 114-120; app/Http/Controllers/Api/DashboardController.php:47,110,189,255,291`:** Dead-code authorization bypass in CommentPolicy::publish allows any Level-2 user to publish own/higher-level comments; QuestionController::processTags bypasses admin-only TagPolicy::create; AuthorController::index exposes public email enumeration via orWhere('email','like',...) and leaks raw $e->getMessage().
- **`SEC-FHA-07` (MEDIUM) — `docker-compose.yml:33,47-48,81,112-144; config/reverb.php:85; routes/web.php:8-10; bootstrap/app.php:20; .github/workflows/metarang-core.yml:37; composer.json:3-7,20`:** Production docker-compose runs 'php artisan serve' with weak fallback secrets and exposes unused Reverb (allowed_origins:['*']); routes/web.php:9 discloses Laravel version; global StartSession allocates sessions on stateless API calls; ai-spec-gate missing security-gate dependency; composer.json claims MIT (vs AGPL-3.0) and puts ybazli/faker in prod require; tracked build/junit.xml.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/faqhub-api#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
vendor/bin/pint --test
php artisan test
composer test
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/faqhub-api.symbols.json` and query `get_repo_evidence_pack("faqhub-api")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, auth/RBAC boundary, or database schema.
