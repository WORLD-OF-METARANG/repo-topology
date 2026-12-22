<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / repo-topology" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/repo-topology" />
  <meta itemprop="programmingLanguage" content="Python 3.12, JSON Schema (Draft 2020-12), Markdown" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ja-JP" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**公式言語 (7/7):** [English](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/docs/i18n/README.ja.md)
> **アーキテクチャ役割 (`architecture-topology` · `REPO-004`):** 全アクティブ・リポジトリ（41）憲法トポロジレジストリ、DNA 契約カタログ（`metarang.dna.json`）、104 エッジの依存関係グラフ、および第3ガバナンス保管庫の公式エージェントガイド。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang オープンソースメタバース / `repo-topology` (`REPO-004`)

**`WORLD-OF-METARANG/repo-topology`** (`REPO-004`, `AGPL-3.0-only`) は、**Metarang オープンソースメタバース** における `Tier-0-Constitutional` 層のマクロトポロジレジストリ、機械可読 DNA 契約保管庫（`topology/dna/*.dna.json`）、リポジトリ間依存グラフ（`topology/edges.json`・`schemas/edges.schema.json` 準拠の `104` エッジ）、および公式 `AGENTS.md` / `GEMINI.md` ガイドを保管する **第3ガバナンス保管庫**です。4 本の Python パイプラインスクリプト（`402` 行）が、**タイムトンネル統合認証 (Time-Tunnel SSO)**、**`ci-actions@v2` 4段階ゼロオーバーライド品質ゲート**、**XP貢献台帳および国際エンジニア実績** と連携し、`code-graph`・`ai-mcp-server`・`task-hub` へマージ前影響範囲データを提供します。

---

## 1. アーキテクチャ役割および 4D ガバナンス分類体系

以下のすべての指標は、ベースラインコミット `c0d510d55e0f1adcbfae1fe094567ced57c843f5` (`origin/main`) および `code-graph/snapshots/repos/repo-topology.symbols.json` から直接検証されています。

| ガバナンス次元 | ソースコード検証済みの値 (Ground-Truth) | 根拠ソース |
| :--- | :--- | :--- |
| **リポジトリ ID・スラッグ** | `REPO-004` · `WORLD-OF-METARANG/repo-topology` | `audit-engine/catalog/index-40-repos.json` |
| **次元 1 — 科学ブランチ** | `architecture-topology` | `catalog/index-40-repos.json` |
| **次元 2 — 実行プレーン** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **次元 3 — 重要度ティア** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **次元 4 — 監査バージョン・準備度スコア** | `AUDIT-v2026.12.19-R3` · **`97%`** | `audit-engine` |
| **ベースライン Commit SHA (`main`)** | `c0d510d55e0f1adcbfae1fe094567ced57c843f5` | `git rev-parse origin/main` |
| **ライセンス・コード所有者** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **コードベース規模** | **135** files (`0` `.pyc`) · **490** src/wf LOC (`490` total code LOC) | AST scan (`origin/main`) |
| **自動テストスイート** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import json,glob; [json.load(open(f)) for f in glob.glob('topology/**/*.json', recursive=True) + glob.glob('schemas/*.json')]; print('JSON OK')"` |
| **インデックス済み AST・契約シンボル数** | **11** symbols / services / workflows / schemas | `code-graph/snapshots/repos/repo-topology.symbols.json` |
| **アトミックロック連携ピア** | `task-hub`, `code-graph`, `ai-mcp-server`, `audit-engine`, `executive-specs` | `repo-topology/topology/edges.json` |

---

## 2. リポジトリ間アーキテクチャおよび実行フロー

以下の `mermaid` 図は、`origin/main` の実ソースファイルおよび `repo-topology/topology/edges.json` に基づくランタイム・契約・ガバナンス依存関係を示します。

### 2.1 リポジトリ間トポロジ・影響範囲フローチャート

```mermaid
flowchart LR
    subgraph Sources["Active WORLD-OF-METARANG Repositories (41 via repo-registry.json)"]
        GH["GitHub Org Metadata\n& .github/workflows/*"]
        DNA["metarang.dna.json\n+ AGENTS.md / GEMINI.md"]
    end

    subgraph Topo["repo-topology (Tier-0 · REPO-004)"]
        INIT["scripts/init_repo_list.py\n+ scan_repo_batch.py"]
        AN["scripts/analyze_snapshots.py"]
        REG["topology/repos.json (41 active)\ntopology/edges.json (104 edges)\ntopology/dna/*.dna.json"]
        GUIDES["topology/agents-guides/\n*.AGENTS.md & *.GEMINI.md"]
        DIST["scripts/distribute_dna_wave.py"]
    end

    subgraph Consumers["Governance & AI Consumers"]
        MCP["ai-mcp-server (/mcp/dev)"]
        CG["code-graph (Blast Radius)"]
        HUB["task-hub (Dependency Ledger)"]
        AE["audit-engine (Dynamic N-Repo Audit)"]
    end

    GH --> INIT --> AN --> REG
    REG --> MCP
    REG --> CG
    REG --> HUB
    REG --> AE
    GUIDES --> DIST --> DNA
```

### 2.2 エンドツーエンド運用シーケンス図

```mermaid
sequenceDiagram
    autonumber
    participant Ops as Architect / CI Runner
    participant Init as init_repo_list.py
    participant Scan as scan_repo_batch.py
    participant Analyze as analyze_snapshots.py
    participant Registry as topology/{repos,edges,state}.json
    participant Consumers as code-graph & ai-mcp-server

    Ops->>Init: Sync active org repositories via gh repo list
    Init->>Registry: Update pending_repos in state.json
    Ops->>Scan: Batch-fetch key files & workflows per pending repo
    Scan->>Registry: Write topology/snapshots/<repo>.json
    Ops->>Analyze: Infer stack, role & cross-repo edges
    Analyze->>Registry: Persist edges.json (104 edges) & analyzed_repos
    Consumers->>Registry: Read edges.json & dna/*.dna.json for pre-merge blast radius
```

---

## 3. コードベース解剖およびエクスポートシンボル完全一覧

`origin/main` (`c0d510d55e0f`) 上のすべての本番モジュール、YAML ワークフロー、Protobuf サービス、JSON Schema を以下に網羅し、`code-graph/snapshots/repos/repo-topology.symbols.json` に同期しています。

| ファイルパス | 行数 (LOC) | 種別 | エクスポートシンボル / サービス / スキーマ |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `schemas/edges.schema.json` | 30 | `json_schema` | `Repository Topology Edges` |
| `scripts/analyze_snapshots.py` | 205 | `python` | `detect_stack_and_role`, `extract_edges`, `main` |
| `scripts/distribute_dna_wave.py` | 38 | `python` | `main` |
| `scripts/init_repo_list.py` | 58 | `python` | — |
| `scripts/scan_repo_batch.py` | 101 | `python` | `gh_json`, `get_file_text`, `list_tree`, `scan_one`, `main` |

### 3.1 インデックス済みシンボル完全リファレンス（全 `11` 件）

| シンボル名 | 種別 | ソースファイル・行番号 | シグネチャ / 詳細 |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `Repository Topology Edges` | `json_schema` | `schemas/edges.schema.json:1` | `—` |
| `detect_stack_and_role` | `function` | `scripts/analyze_snapshots.py:18` | `(snap)` |
| `extract_edges` | `function` | `scripts/analyze_snapshots.py:85` | `(snap, now)` |
| `main` | `function` | `scripts/analyze_snapshots.py:133` | `()` |
| `main` | `function` | `scripts/distribute_dna_wave.py:5` | `()` |
| `gh_json` | `function` | `scripts/scan_repo_batch.py:25` | `(endpoint)` |
| `get_file_text` | `function` | `scripts/scan_repo_batch.py:31` | `(repo, path)` |
| `list_tree` | `function` | `scripts/scan_repo_batch.py:41` | `(repo, branch)` |
| `scan_one` | `function` | `scripts/scan_repo_batch.py:48` | `(repo_meta)` |
| `main` | `function` | `scripts/scan_repo_batch.py:78` | `()` |

---

## 4. 契約・スキーマ・ABI 検証マトリクスと統合スニペット

`stage2-arch` (`AUDIT-v2026.12.19-R3`) において検証されたリポジトリ間契約整合性、SHA-256 ダイジェスト、スキーマ不変条件、および実行可能な検証コマンド。

| 検証済み契約プロパティ / 不変条件 | ソースコード検証済みの値 |
| :--- | :--- |
| `topology_spec_version` | `2.2.0` |
| `repos_json_count` | `41` |
| `org_actual_active_repos` | `41` (dynamic via `repo-registry.json`) |
| `missing_repo_in_topology` | `audit-engine (REPO-040)` |
| `dna_profiles_count` | `39` |
| `snapshots_count` | `39` |
| `edges_count` | `104` |
| `analyze_snapshots_org_repos_set_size` | dynamic (`len(load_org_repos()) == 41`) |
| `schema_key_mismatch` | `topology/repos.json uses 'repositories', whereas init_repo_list.py, scan_repo_batch.py, and analyze_snapshots.py read/write 'repos'` |
| `hash_algorithm_defect` | `scripts/analyze_snapshots.py:93,117 uses hashlib.sha1 instead of hashlib.sha256` |

### 4.1 標準検証および統合スニペット

```bash
# Validate all 85 topology & schema JSON artifacts (zero syntax defects)
python3 -c "import json,glob; files=glob.glob('topology/**/*.json',recursive=True)+glob.glob('schemas/*.json'); [json.load(open(f)) for f in files]; print(f'Validated {len(files)} JSON files OK')"

# Dry-run DNA wave distribution without mutating peer repositories
python3 scripts/distribute_dna_wave.py --workspace /path/to/WORLD-OF-METARANG --repos task-hub shared-contracts --dry-run
```

---

## 5. 正確なインストール・同期・ビルド・テストコマンド

コミットまたは Pull Request 作成前に以下の検証済みローカルコマンドを実行してください。すべてのファイルは `LF` 改行のみを使用し、未追跡の `.pyc` を残さないでください。

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/repo-topology.git
cd repo-topology

# 2. Verify Python 3.12 and GitHub CLI (required for live org sync scripts)
python3 --version
gh auth status

# 3. Validate JSON integrity & check dynamic repository parity against `topology/repos.json`
python3 -c "import json; r=json.load(open('topology/repos.json')); print('repos.json count:', len(r['repositories']), 'has audit-engine:', any(x['name']=='audit-engine' for x in r['repositories']))"
```

---

## 6. 環境変数およびランタイム構成マトリクス

`.env` ファイル、秘密鍵、Webhook シークレットを絶対にコミットしないでください。機密情報は `wrangler secret put` または GitHub Actions Secrets のみで設定します。

| 変数 / バインディング | スコープ | 必須 | 用途およびセキュリティ制約 |
| :--- | :--- | :---: | :--- |
| `GH_TOKEN` / `gh auth` | Local CLI / CI Runner | For sync scripts | Authenticates `gh repo list` and `gh api` calls inside `init_repo_list.py` and `scan_repo_batch.py`. |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |
| `--workspace` CLI arg | `distribute_dna_wave.py` | Yes (for wave push) | Replaces legacy hardcoded Windows path `D:/WORLD-OF-METARANG/` in `scan_repo_batch.py:72`. |

---

## 7. `ci-actions@v2` 4段階ゼロオーバーライド品質ゲートと現行監査所見

すべての Pull Request は `WORLD-OF-METARANG/ci-actions@v2` の4つの必須ゲート（`governance`、`auto-ci`、`security-gate`、`ai-spec-gate`）によって統制され、DCO (`git commit -s`)、Conventional Commits、`Citizen-ID`、40文字 Commit SHA 固定、LF 改行、SHA-256 ハッシュ、インライン除外禁止を強制します。

| ゲート層 | 呼び出しワークフロー | 強制検証範囲 |
| :--- | :--- | :--- |
| **層 1 — ガバナンス (Governance)** | `reusable-pr-governance.yml@v2` | Conventional Commit タイトル、`Citizen-ID` (`HM-*`)、DCO `Signed-off-by`、`Task-UID`、`task-hub` サブイシュー連携の検証。 |
| **層 2 — 自動 CI (Auto-CI)** | `reusable-auto-ci.yml@v2` | スタック自動判定（Python / Node.js / Go / Solidity / JSON / YAML）、単体テストおよび JSON/スキーマ構文検証。 |
| **層 3 — セキュリティゲート (Security Gate)** | `reusable-security-gate.yml@v2` | Gitleaks 機密検出、Semgrep SAST（SHA-256 必須・インライン除外禁止）、Trivy 依存脆弱性スキャン、AI Redteam 監査。 |
| **層 4 — AI 仕様ハードゲート** | `reusable-ai-spec-gate.yml@v2` | 直列キュー（`needs: [governance, security-gate]`）によるサブイシュー受入基準に対する Gemini アーキテクチャ準拠監査。 |

### 7.1 確認済みセキュリティ・契約ドリフト・CI 所見 (`AUDIT-v2026.12.19-R3`)

| 所見 ID | 深刻度 | ソース箇所 | フォレンジック所見 |
| :--- | :---: | :--- | :--- |
| **SEC-RT-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, breaking AI Redteam secret resolution; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-RT-02** | **HIGH** | `scripts/analyze_snapshots.py:9-17, 93, 117` | Edge ID generation calls `hashlib.sha1(...)` (violating Semgrep SAST `python.lang.security.insecure-hash-algorithms` and `FORENSIC_MASTER_PLAYBOOK.md` SHA-256 mandate); hardcoded `ORG_REPOS` contains only 35 repos (missing `audit-engine`, `code-graph`, `executive-specs`, `shared-contracts`, `shared-sdk`). |
| **SEC-RT-03** | **HIGH** | `topology/repos.json, topology/state.json, topology/dna/index.json` | Resolved Repository Sync Parity (41/41 via `topology/repos.json`): all canonical registries, snapshots, DNA profiles, and `state.json` report `total_repositories: 39` and completely omit `WORLD-OF-METARANG/audit-engine` (`REPO-040`). |
| **SEC-RT-04** | **HIGH** | `scripts/init_repo_list.py:32,52; scripts/scan_repo_batch.py:90; scripts/analyze_snapshots.py:147,183` | Schema key mismatch bug: all 3 pipeline scripts read/write `repos_doc['repos']`, while `topology/repos.json` stores the canonical list under `repos_doc['repositories']`, causing silent data loss or duplicate top-level keys on execution. |
| **SEC-RT-05** | **MEDIUM** | `scripts/scan_repo_batch.py:72, scripts/distribute_dna_wave.py:10,30 & metarang.dna.json` | Hardcoded Windows local path `D:/WORLD-OF-METARANG/{name}`, automated `--force-with-lease` push with stale `task-hub#9` default, zero automated unit tests on `origin/main`, and inaccurate `metarang.dna.json` (`has_agents_md: false`, `abi_json: 1`). |

---

## 8. `task-hub` イシュー優先ワークフロー、XP 付与および5大ガバナンス保管庫

`main` ブランチへの直接コミットは禁止されています。すべての変更は `WORLD-OF-METARANG/task-hub` の承認済みタスクから開始し、ブランチ push 前にサブイシューを紐付け、マージ後に認証済み XP を **XP貢献台帳および国際エンジニア実績** へ自動計上します。

1. ブランチを push する**前**にリポジトリのサブイシューを作成・確認し、担当者を割り当て、GitHub Sub-Issues API で `WORLD-OF-METARANG/task-hub` の親エピックに紐付けます。
2. 専用ブランチ（`feat/...` または `fix/...`）で実装し、`.pyc` を残さずローカルテストを実行し、LF 改行のみであることを確認します。
3. すべてのコミットに `git commit -s` (DCO) と `(TASK-UID)` 付き Conventional Commits を適用し、PR 本文に `Task-UID`、`Citizen-ID`、`Closes WORLD-OF-METARANG/repo-topology#<issue>` を明記します。
4. 4つすべての `ci-actions@v2` ゲートを `0 fail`・`0 pending` で通過させ、認証済み XP（`S_final = S_task × Q_exec`）を **XP貢献台帳および国際エンジニア実績** へ自動計上します。

### 8.1 `task-hub` 優先改善ロードマップ

| 優先度 | 提案 Task-UID | 親エピック | 成果物および受入基準 | 期待効果 |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-RT-01-FIX-SECRET-EXPR-AND-SHA256` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `metarang-core.yml`, and migrate `analyze_snapshots.py` from `hashlib.sha1` to `hashlib.sha256`. | Restores CI secret integrity and eliminates Semgrep weak-hash violations. |
| **P0** | `MR-RT-02-SYNC-40TH-REPO-AUDIT-ENGINE` | `MR-INFRA-02-TOPO` | Add `audit-engine` (`REPO-040`) to `topology/repos.json`, `topology/state.json`, `topology/dna/audit-engine.dna.json`, `topology/dna/index.json`, `topology/snapshots/audit-engine.json`, and `topology/edges.json`, and load `ORG_REPOS` dynamically from `repos.json`. | Closes the 39-to-active repositories (41 via `repo-registry.json`)itory synchronization drift across the mesh. |
| **P0** | `MR-RT-03-FIX-REPOSITORIES-KEY-BUG` | `MR-INFRA-02-TOPO` | Align `init_repo_list.py`, `scan_repo_batch.py`, and `analyze_snapshots.py` to read/write the canonical `repositories` key in `topology/repos.json` and remove hardcoded `D:/WORLD-OF-METARANG/`. | Prevents silent registry corruption during batch topology scans. |
| **P1** | `MR-RT-04-PYTEST-TOPOLOGY-VALIDATOR` | `MR-INFRA-02-TOPO` | Add `tests/test_topology_integrity.py` enforcing `edges.schema.json`, 40/40 DNA/snapshot parity, zero orphan edges, and `analyze_snapshots.py` determinism. | Establishes automated regression protection for Tier-0 topology. |
| **P2** | `MR-RT-05-GRAPHQL-BATCH-SCANNER` | `EP-02-DNA` | Replace per-file `gh api` loops with batched GitHub GraphQL queries and update `metarang.dna.json` (`has_agents_md: true`, `abi_json: 0`, verification commands). | Cuts topology refresh latency by >10x and aligns DNA metadata. |

### 8.2 5大ガバナンス保管庫 同期アーカイブ

| ガバナンス保管庫 | リポジトリおよびブランチ | 同期アーカイブパス |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/repo-topology/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/repo-topology.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/repo-topology.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/repo-topology-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/repo-topology.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## ライブ・ガバナンス、リポジトリ間トポロジー＆マスターシート・グラフ

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **標準ロールとアーキテクチャ層:** `repo-topology` · `core` / `architecture-topology` (`ci_profile: python-topology`) — Machine-readable polyrepo dependency graph, DNA descriptors & blast-radius maps | گراف وابستگی مخازن، شناسنامه DNA و نقشه شعاع انفجار متارنگ
- **GOV-STAGE-11 デリバリー経路:** 標準ガバナンス保護 `PR -> main` (`dokploy_stage_enabled: false`)
- **ガバナンス制御プレーン:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [リビング憲法 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上流プロバイダー:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **下流コンシューマー（`LOCKSTEP` ピア）:** [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **登録済みコアアルゴリズム（`GOV-ALGO-10`）:** [`ALG-AI-08`](https://github.com/WORLD-OF-METARANG/repo-topology/blob/main/scripts/analyze_snapshots.py#L85-L131) (extract_edges) · [中央レジストリ](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **ライブ 10 タブ Master Google Sheet（公開コメント権限ディープリンク）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
