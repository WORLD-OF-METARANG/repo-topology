import json
import subprocess
from datetime import datetime, timezone

repos_raw = json.loads(
    subprocess.check_output(
        ["gh", "repo", "list", "WORLD-OF-METARANG", "--limit", "200", "--json", "name,description,isArchived,isPrivate,defaultBranchRef,url"],
        text=True,
    )
)

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
active_names = sorted([r["name"] for r in repos_raw if not r.get("isArchived")])
archived_names = sorted([r["name"] for r in repos_raw if r.get("isArchived")])

state_path = "topology/state.json"
with open(state_path, "r", encoding="utf-8") as f:
    state = json.load(f)

already_done = set(state.get("analyzed_repos", []))
state["pending_repos"] = [name for name in active_names if name not in already_done]
state["skipped_repos"] = archived_names
state["last_updated"] = now

with open(state_path, "w", encoding="utf-8") as f:
    json.dump(state, f, indent=2, ensure_ascii=False)

repos_path = "topology/repos.json"
with open(repos_path, "r", encoding="utf-8") as f:
    repos_doc = json.load(f)

existing_by_name = {item["name"]: item for item in repos_doc.get("repos", [])}
for r in repos_raw:
    if r.get("isArchived"):
        continue
    name = r["name"]
    prev = existing_by_name.get(name, {})
    existing_by_name[name] = {
        "name": name,
        "url": r.get("url", ""),
        "default_branch": (r.get("defaultBranchRef") or {}).get("name", "main"),
        "description": r.get("description") or "",
        "role": prev.get("role", "unclassified"),
        "primary_stack": prev.get("primary_stack", []),
        "entry_points": prev.get("entry_points", []),
        "exposes": prev.get("exposes", []),
        "consumes": prev.get("consumes", []),
        "analyzed": name in already_done,
        "last_analyzed_at": prev.get("last_analyzed_at"),
    }

repos_doc["repos"] = [existing_by_name[k] for k in sorted(existing_by_name.keys())]
repos_doc["updated_at"] = now

with open(repos_path, "w", encoding="utf-8") as f:
    json.dump(repos_doc, f, indent=2, ensure_ascii=False)

print(f"Active repos: {len(active_names)} | Pending: {len(state['pending_repos'])} | Archived skipped: {len(archived_names)}")
