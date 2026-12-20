# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/world-3d-client`)

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `0880bc19065ebca306704de673cd259ff618f58e` (`origin/main`)  
> **4D Taxonomy:** `REPO-028` · `3d-spatial-unity` · `Spatial-Unity-GIS` · `Tier-1-Mission-Critical` · Readiness `83%`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/world-3d-client` (`Meta_Linked_World (com.metargb.linkedworld)`, `AGPL-3.0-only`)
- **Primary Stack:** Unity 6 (6000.2.6f2), C# (URP 17.2.0), OpenXR 1.15.1, AndroidXR 1.0.1, AR Foundation 6.2.0, XR Interaction Toolkit 3.2.1, XR Hands 1.6.1, Addressables 2.7.6, Mirror Networking, Native gRPC (Grpc.Core), WebGL .jslib WebSocket Bridges, RTL TextMeshPro 3.4.5
- **Footprint:** `5881` tracked files, `50,709` non-test code LOC, `414` exported symbols, `35` test/selftest files (0 NUnit [Test]/[UnityTest] automated EditMode/PlayMode tests (35 C# files / 13,200+ LOC under Assets/Scripts/Network_A/Tests/ are manual MonoBehaviour smoke-test controllers); Unity 6000.2.6f2 headless editor is required for compilation and PlayMode execution.).
- **Key Entrypoints:** `ProjectSettings/ProjectVersion.txt`, `Packages/manifest.json`, `Assets/Script/Addressable/Meta_NetworkBootManager.cs`, `Assets/Script/Addressable/Meta_SceneFlowManager.cs`, `Assets/Script/Login/Runtime/Meta_LoginManager.cs`, `Assets/Scripts/Network_A/Auth/AuthManager.cs`, `Assets/Scripts/Network_A/Core/GrpcNativeUnaryClient.cs`, `Assets/Scripts/Network_A/Realtime/Transport/GrpcStreaming/GrpcStreamingRealtimeTransport.cs`, `Assets/Scripts/Network_A/GameServerControl/GameServerTicketClient.cs`, `Assets/Plugins/WebGL/RealtimeWebGLWebSocket.jslib`
- **Atomic-Lock Peers:** `world-3d-server`, `assets-3d-models`, `shared-contracts`, `sso-core`, `ci-actions`
- **Mapped Bale Working Group:** `repo:world-3d-client (team_chat_id: 4662887635, github-bale-router/kv-seed.json)`

## 2. Active Security, Architecture & CI Guardrails (Do Not Regress)
- **`SEC-W3C-01` (CRITICAL) — `Packages/manifest.json:26`:** `org.khronos.unitygltf` resolves to `file:E:/Meta RGB/Packages/UnityGLTF-release-2.15.0/UnityGLTF-release-2.15.0`, guaranteeing Unity Package Manager resolution failure on every Linux CI runner, macOS workstation, or external open-source contributor machine.
- **`SEC-W3C-02` (CRITICAL) — `Assets/Script/Login/Runtime/Meta_LoginManager.cs:87-107`:** `Meta_LoginManager.cs` reads and writes raw citizen passwords in plaintext via `PlayerPrefs.SetString("SavedPassword", PasswordInput.text)` (stored unencrypted in Windows Registry / macOS plist / Android XML / browser IndexedDB).
- **`SEC-W3C-03` (HIGH) — `Assets/Scripts/Network_A/Core/GrpcNativeUnaryClient.cs:127; Assets/Scripts/Network_A/Realtime/Transport/GrpcStreaming/GrpcStreamingRealtimeTransport.cs:284-287; Assets/Scripts/Network_A/Auth/ServerConfig.cs:24,71,183; Assets/Scripts/Network_A/Realtime/Core/RealtimeConfig.cs:9,38,132`:** Native unary and streaming gRPC clients silently fall back to `ChannelCredentials.Insecure` whenever `UseTls` is false or URI begins with `http://`/`grpc://`; `RealtimeConfig` defaults to `ws://127.0.0.1:8080`, and `Meta_AutoStart.cs:35,44` / `Meta_LoginManager.cs:163,168` hardcode legacy `3ddevelop.irpsc.com` and `accounts.irpsc.com`.
- **`SEC-W3C-04` (HIGH) — `Packages/manifest.json:1-70; ProjectSettings/ProjectSettings.asset`:** Zero `com.unity.cloud.ktx` (KTX2/Basis Universal) or Meta XR Audio SDK / VME2 spatializer dependencies exist in `Packages/manifest.json`; Standalone, VisionOS, and iOS `applicationIdentifier` entries still retain `com.Default-Company.VR-Template`.
- **`SEC-W3C-05` (HIGH) — `.github/workflows/metarang-core.yml:16-36; Assets/Scripts/Network_A/Tests/`:** All 35 test scripts under `Assets/Scripts/Network_A/Tests/` are manual MonoBehaviour smoke controllers (`0` `[Test]`/`[UnityTest]` methods); `.github/workflows/metarang-core.yml` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]` and uses broad top-level `write` permissions.

## 3. Mandatory Verification & Issue-First Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID` (`HM-\d{4,10}`), and `Closes WORLD-OF-METARANG/world-3d-client#<issue>` in the 4-section bilingual PR template.
- **Mandatory Local Verification Commands:**
  ```bash
grep -n 'm_EditorVersion' ProjectSettings/ProjectVersion.txt
python3 -m json.tool Packages/manifest.json > /dev/null
# Unity 6000.2.6f2 headless EditMode/PlayMode runner when Unity toolchain is installed
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), zero hardcoded secrets/tokens, and zero inline scanner bypass directives.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`, `dir="ltr"` for others) and record every deliverable in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 4. Autonomous Gemini CLI & Edge MCP Tooling
- Inspect `code-graph/snapshots/repos/world-3d-client.symbols.json` and query `get_repo_evidence_pack("world-3d-client")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, spatial protocol, or asset schema.
