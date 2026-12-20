# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/shop-3d-api`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `8e83d14a7d6f2c019af4a55c3e550b5ac6caeab1` (`origin/main`)  
> **4D Taxonomy:** `REPO-022` · `backend-distributed` · `Backend-Go-Laravel` · `Tier-2-Core-Domain` · Readiness `89%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/shop-3d-api` (`world-of-metarang/shop-3d-api (composer: laravel/laravel)`, `AGPL-3.0-only`)
- **Primary Stack:** PHP 8.4 (composer ^8.3), Laravel 13.46, Sanctum 4.3, Pion Chunk Upload 1.6, Maatwebsite Excel 3.1, Parsian IPG SOAP, Predis 3.8, MySQL 8.0, Redis 7.4, OpenAPI 3.1.0 (69 paths / 91 ops)
- **Footprint:** `330` tracked files, `15,791` non-test code LOC, `653` exported symbols, `290` automated test cases (49 PHPUnit test files (290 test cases, 6,922 test LOC); committed coverage.xml claims 100% statement coverage (2935/2935) via mock-heavy tests that missed 4 CRITICAL payment/download/RCE/IDOR bypasses; vendor/ not installed in read-only host sandbox (PHP 8.3.6 vs Dockerfile 8.4)).
- **Key Entrypoints:** `artisan`, `bootstrap/app.php`, `routes/api.php`, `routes/web.php`, `openapi.yaml`, `app/Services/CheckoutService.php`, `app/Http/Controllers/FileUploadController.php`, `app/Http/Controllers/Api/V1/UserAssetController.php`, `app/Rules/SecureFile.php`, `app/Jobs/DownloadFileJob.php`
- **Atomic-Lock Peers:** `shop-3d-web`, `sso-core`, `shared-contracts`, `world-3d-client`, `ci-actions`
- **Mapped Bale Working Group:** `repo:shop-3d-api (team_chat_id: 5336516852, github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-S3A-01` (CRITICAL) — `app/Services/CheckoutService.php:135, 157-164; app/Models/Order.php:104-107`:** Zero-cost payment bypass: on failed Parsian SOAP verification, CheckoutService::verify() writes client-controlled query parameter status (e.g. status=0) to transactions.status and orders.status, marking unpaid orders as paid (Order::isPaid() === true) and unlocking permanent paid 3D asset downloads.
- **`SEC-S3A-02` (CRITICAL) — `app/Policies/ProductPolicy.php:39-44; app/Http/Resources/ProductResource.php:15, 67`:** Zero-cost paid 3D asset download bypass: ProductPolicy::download() checks $user->orders()->whereHas('products', ...)->exists() without filtering where('status', 0), so creating an unpaid checkout order immediately unlocks permanent signed download URLs on GET /api/v1/products/{sku}.
- **`SEC-S3A-03` (CRITICAL) — `app/Http/Requests/Api/StoreSubmitOrderRequest.php:44; app/Services/SubmitOrderService.php:24; docker/nginx/default.conf:23-34`:** Unauthenticated arbitrary file upload to public webroot RCE/Stored XSS: POST /api/v1/submit-order lacks MIME/extension validation and stores files on the public disk (/storage/attachments/), while Nginx executes *.php under /var/www/html/public without denying /storage/.
- **`SEC-S3A-04` (CRITICAL) — `app/Http/Controllers/Api/V1/UserAssetController.php:100-121`:** IDOR exposing paid 3D assets: GET /api/v1/user/assets/products/{product} returns permanent signed $file->url download links for any product ID without verifying user ownership.
- **`SEC-S3A-05` (HIGH) — `app/Http/Requests/Api/StoreAvatarRequest.php:21-22; app/Jobs/DownloadFileJob.php:37-38; app/Models/File.php:48-51; app/Http/Controllers/Api/V1/{AvatarController,BuildPackageController}.php`:** SSRF via raw file_get_contents($this->url) in DownloadFileJob writing arbitrary responses to public/avatars/*.png and products/*.glb; permanent non-expiring signed URLs (URL::signedRoute); unauthenticated AvatarController::download() serving unpublished/paid avatars and unauthenticated BuildPackageController exposing signed URLs.
- **`SEC-S3A-06` (HIGH) — `app/Services/CheckoutService.php:84-232; config/payment-gateway.php:4; routes/web.php:42-44; app/Rules/SecureFile.php:79-104; app/Services/AdminProductService.php:209,245-266`:** Zero DB::transaction/lockForUpdate (double-fulfillment races), unauthenticated state-mutating GET /checkout/verify, hardcoded default Parsian merchant ID in config/payment-gateway.php:4, unused non-admin 100 MB POST /upload endpoint, extension-only 3D file checks + >=10MB scan skip in SecureFile, and 0777 upload directory creation.
- **`SEC-S3A-07` (MEDIUM) — `app/Providers/AppServiceProvider.php:31-33; app/Support/IntendedUrl.php:17; app/Services/ProductService.php:170-174; config/cors.php:22-43; bootstrap/app.php:20-27; app/Models/User.php:23-46; .github/workflows/metarang-core.yml:37`:** Dead rate limiter (0 routes throttled); open redirect prefix bypass (str_starts_with); ungrouped orWhere in ProductService leaking draft products & private avatars; hardcoded localhost/dev CORS origins with credentials:true and trustProxies('*'); plaintext OAuth tokens omitted from User::$hidden; ephemeral APP_KEY fallback in docker/entrypoint.sh; ai-spec-gate missing security-gate dependency.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/shop-3d-api#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
vendor/bin/pint --test
php artisan test
composer test
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/shop-3d-api.symbols.json` and query `get_repo_evidence_pack("shop-3d-api")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, auth/RBAC boundary, or database schema.
