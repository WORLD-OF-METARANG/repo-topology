import hashlib
import json
import re
import sys
from datetime import datetime, timezone

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def load_org_repos(repos_json_path: Path = REPO_ROOT / "topology" / "repos.json") -> set[str]:
    if not repos_json_path.is_file():
        return set()
    data = json.loads(repos_json_path.read_text(encoding="utf-8"))
    return {
        str(r.get("name") or "").strip()
        for r in (data["repositories"] if "repositories" in data else data.get("repos", []))
        if isinstance(r, dict) and str(r.get("name") or "").strip()
    }


def load_role_map(repos_json_path: Path = REPO_ROOT / "topology" / "repos.json") -> dict[str, str]:
    if not repos_json_path.is_file():
        return {}
    data = json.loads(repos_json_path.read_text(encoding="utf-8"))
    return {
        str(r["name"]): str(r.get("role") or r.get("science_branch") or r.get("layer") or "unclassified")
        for r in (data["repositories"] if "repositories" in data else data.get("repos", []))
        if isinstance(r, dict) and r.get("name")
    }


# Active repositories are resolved dynamically via load_org_repos() without module-level I/O.


def detect_stack_and_role(snap, role_map=None, org_repos=None):
    repo = snap["repo"]
    kf = snap.get("key_files", {})
    wfs = snap.get("workflows", {})
    paths = snap.get("sample_paths", [])
    blob = "\n".join([snap.get("description", "")] + list(kf.values()) + list(wfs.values())).lower()

    stack = []
    if "package.json" in kf:
        stack.append("Node.js/JS")
        if "react" in blob:
            stack.append("React")
        if "next" in blob:
            stack.append("Next.js")
    if "go.mod" in kf:
        stack.append("Go")
    if "foundry.toml" in kf or any(p.endswith(".sol") for p in paths):
        stack.append("Solidity/Foundry")
    if "composer.json" in kf:
        stack.append("PHP")
    if "pyproject.toml" in kf or "requirements.txt" in kf or any(p.endswith(".py") for p in paths):
        stack.append("Python")
    if "wrangler.toml" in kf or "wrangler.json" in kf or "wrangler.jsonc" in kf:
        stack.append("Cloudflare Workers")
    if any(p.endswith(".unity") or p.startswith("Assets/") for p in paths):
        stack.append("Unity")
    if any(p.endswith(".glb") or p.endswith(".gltf") or p.endswith(".fbx") for p in paths):
        stack.append("3D Assets")

    resolved_roles = role_map if role_map is not None else load_role_map()
    role = resolved_roles.get(repo, "unclassified")

    exposes = []
    if "mcp" in repo or "mcp" in blob:
        exposes.append("MCP tools/endpoints")
    if "api" in repo or "/api/" in blob or "grpc" in blob:
        exposes.append("API/RPC interface")
    if "web" in repo or "reactjs" in repo or "admin" in repo:
        exposes.append("Web UI")

    consumes = []
    for target in sorted(org_repos if org_repos is not None else load_org_repos()):
        if target != repo and target in blob:
            if target == "ci-actions":
                consumes.append("ci-actions@v2")
            elif target in {"task-hub", "repo-topology"}:
                consumes.append(target)

    entry_points = [p for p in paths if re.search(r"(main\.(go|py|ts|js)|index\.(ts|tsx|js|jsx)|server\.(go|ts|js|py)|worker\.(ts|js))$", p)][:8]

    return {
        "role": role,
        "primary_stack": sorted(set(stack)),
        "entry_points": entry_points,
        "exposes": sorted(set(exposes)),
        "consumes": sorted(set(consumes)),
    }


def extract_edges(snap, now, org_repos=None):
    src = snap["repo"]
    kf = snap.get("key_files", {})
    wfs = snap.get("workflows", {})
    active_repos = org_repos if org_repos is not None else load_org_repos()
    edges = []

    for wf_path, wf_txt in wfs.items():
        if "ci-actions" in wf_txt:
            eid = hashlib.sha256(f"{src}->ci-actions:uses_ci_workflow:{wf_path}".encode()).hexdigest()[:12]
            edges.append({
                "id": f"edge_{eid}",
                "source": src,
                "target": "ci-actions",
                "relation_type": "uses_ci_workflow",
                "protocol_or_medium": "GitHub Actions reusable workflow",
                "contracts": ["ci-actions@v2"],
                "direction": "outbound",
                "evidence": [wf_path],
                "confidence": "high",
                "notes": "Referenced in repository GitHub Actions workflow",
                "updated_at": now,
            })

    combined_sources = {**{f"key_files/{k}": v for k, v in kf.items()}, **wfs}
    for path, text in combined_sources.items():
        for target in sorted(active_repos):
            if target == src:
                continue
            if re.search(rf"\b{re.escape(target)}\b", text):
                rel = "governs_or_tracks" if target in {"task-hub", "repo-topology"} else "embeds_or_integrates"
                if path.startswith(".github/workflows/"):
                    continue
                eid = hashlib.sha256(f"{src}->{target}:{rel}:{path}".encode()).hexdigest()[:12]
                edges.append({
                    "id": f"edge_{eid}",
                    "source": src,
                    "target": target,
                    "relation_type": rel,
                    "protocol_or_medium": "repository/config/code reference",
                    "contracts": [target],
                    "direction": "outbound",
                    "evidence": [path],
                    "confidence": "medium",
                    "notes": f"Referenced in {path}",
                    "updated_at": now,
                })
    return edges

def main(argv=None, base_dir=None):
    targets = list(argv) if argv is not None else sys.argv[1:]
    root = Path(base_dir).resolve() if base_dir is not None else Path.cwd().resolve()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    state_path = root / "topology" / "state.json"
    repos_path = root / "topology" / "repos.json"
    edges_path = root / "topology" / "edges.json"

    state = json.loads(state_path.read_text(encoding="utf-8"))
    repos_doc = json.loads(repos_path.read_text(encoding="utf-8"))
    edges_doc = json.loads(edges_path.read_text(encoding="utf-8"))

    if not targets:
        targets = state.get("pending_repos", [])[:5]

    raw_repos = repos_doc["repositories"] if "repositories" in repos_doc else repos_doc.get("repos", [])
    repos_by_name = {r["name"]: dict(r) for r in (raw_repos or []) if isinstance(r, dict) and r.get("name")}
    edges_by_id = {e["id"]: dict(e) for e in edges_doc.get("edges", [])}
    analyzed_set = set(state.get("analyzed_repos", []))
    pending_list = list(state.get("pending_repos", []))
    role_map = load_role_map(repos_path)
    org_repos = load_org_repos(repos_path)

    processed = []
    for name in targets:
        snap_path = root / "topology" / "snapshots" / f"{name}.json"
        if not snap_path.is_file():
            print(f"SKIP (no snapshot): {name}")
            continue
        snap = json.loads(snap_path.read_text(encoding="utf-8"))

        meta = detect_stack_and_role(snap, role_map=role_map, org_repos=org_repos)
        entry = repos_by_name.get(name, {"name": name})
        entry.update(meta)
        entry["analyzed"] = True
        entry["last_analyzed_at"] = now
        repos_by_name[name] = entry

        for ed in extract_edges(snap, now, org_repos=org_repos):
            if ed["id"] in edges_by_id:
                existing = edges_by_id[ed["id"]]
                existing["evidence"] = sorted(set(existing.get("evidence", []) + ed["evidence"]))
                existing["contracts"] = sorted(set(existing.get("contracts", []) + ed["contracts"]))
                existing["updated_at"] = now
            else:
                edges_by_id[ed["id"]] = ed

        analyzed_set.add(name)
        if name in pending_list:
            pending_list.remove(name)
        processed.append(name)

    repos_doc.pop("repos", None)
    repos_doc["repositories"] = [repos_by_name[k] for k in sorted(repos_by_name.keys())]
    repos_doc["total_repositories"] = len(repos_doc["repositories"])
    repos_doc["updated_at"] = now

    edges_doc["edges"] = [edges_by_id[k] for k in sorted(edges_by_id.keys())]
    edges_doc["updated_at"] = now

    state["analyzed_repos"] = sorted(analyzed_set)
    state["pending_repos"] = pending_list
    state["last_updated"] = now

    repos_path.write_text(json.dumps(repos_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    edges_path.write_text(json.dumps(edges_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    state_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    print("ANALYZED:", ", ".join(processed))
    print(f"TOTAL_ANALYZED: {len(state['analyzed_repos'])} | REMAINING_PENDING: {len(state['pending_repos'])}")
    print(f"TOTAL_EDGES: {len(edges_doc['edges'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
