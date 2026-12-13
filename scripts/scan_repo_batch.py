import base64
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

ORG = "WORLD-OF-METARANG"
KEY_FILES = [
    "README.md",
    "package.json",
    "go.mod",
    "foundry.toml",
    "composer.json",
    "pyproject.toml",
    "requirements.txt",
    "wrangler.toml",
    "wrangler.json",
    "wrangler.jsonc",
    "docker-compose.yml",
    "docker-compose.yaml",
    ".env.example",
]

def gh_json(endpoint):
    res = subprocess.run(["gh", "api", endpoint], capture_output=True, text=True)
    if res.returncode != 0:
        return None
    return json.loads(res.stdout)

def get_file_text(repo, path):
    data = gh_json(f"/repos/{ORG}/{repo}/contents/{path}")
    if not data or isinstance(data, list) or data.get("encoding") != "base64":
        return None
    try:
        raw = base64.b64decode(data["content"].replace("\n", ""))
        return raw.decode("utf-8", errors="replace")[:4000]
    except Exception:
        return None

def list_tree(repo, branch):
    data = gh_json(f"/repos/{ORG}/{repo}/git/trees/{branch}?recursive=1")
    if not data or "tree" not in data:
        return []
    paths = [item["path"] for item in data["tree"] if item.get("type") == "blob"]
    return paths[:250]

def scan_one(repo_meta):
    name = repo_meta["name"]
    branch = repo_meta.get("default_branch") or "main"
    tree = list_tree(name, branch)
    files_content = {}
    for kf in KEY_FILES:
        txt = get_file_text(name, kf)
        if txt:
            files_content[kf] = txt

    wf_paths = [p for p in tree if p.startswith(".github/workflows/") and (p.endswith(".yml") or p.endswith(".yaml"))][:10]
    workflows = {}
    for wp in wf_paths:
        txt = get_file_text(name, wp)
        if txt:
            workflows[wp] = txt[:2000]

    local_dir = f"D:/WORLD-OF-METARANG/{name}"
    return {
        "repo": name,
        "default_branch": branch,
        "description": repo_meta.get("description", ""),
        "local_exists": os.path.isdir(local_dir),
        "scanned_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "file_count_sample": len(tree),
        "sample_paths": tree,
        "key_files": files_content,
        "workflows": workflows,
    }

def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    with open("topology/state.json", "r", encoding="utf-8") as f:
        state = json.load(f)
    with open("topology/repos.json", "r", encoding="utf-8") as f:
        repos_doc = json.load(f)

    repos_by_name = {r["name"]: r for r in repos_doc.get("repos", [])}
    pending = state.get("pending_repos", [])
    batch = pending[:count]
    if not batch:
        print("No pending repos left.")
        return

    for name in batch:
        snap = scan_one(repos_by_name.get(name, {"name": name, "default_branch": "main"}))
        with open(f"topology/snapshots/{name}.json", "w", encoding="utf-8") as f:
            json.dump(snap, f, indent=2, ensure_ascii=False)
        print(f"Snapshotted: {name} ({snap['file_count_sample']} paths sampled, {len(snap['key_files'])} key files)")

    print("BATCH_DONE:", ", ".join(batch))

if __name__ == "__main__":
    main()
