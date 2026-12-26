#!/usr/bin/env python3
"""Reconcile active organization repositories into topology/state.json & topology/repos.json."""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
from typing import Any, Callable


def read_repositories(repos_doc: dict[str, Any]) -> list[dict[str, Any]]:
    """Read canonical 'repositories' key, falling back to legacy 'repos' only when absent."""
    raw = repos_doc["repositories"] if "repositories" in repos_doc else repos_doc.get("repos", [])
    return [dict(item) for item in (raw or []) if isinstance(item, dict) and item.get("name")]


def write_repositories(
    repos_doc: dict[str, Any],
    entries: list[dict[str, Any]],
    now: str | None = None,
) -> dict[str, Any]:
    """Write strictly canonical 'repositories' key and purge any legacy 'repos' key."""
    repos_doc.pop("repos", None)
    repos_doc["repositories"] = list(entries)
    repos_doc["total_repositories"] = len(repos_doc["repositories"])
    if now is not None:
        repos_doc["updated_at"] = now
    return repos_doc


def fetch_org_repos(org: str = "WORLD-OF-METARANG") -> list[dict[str, Any]]:
    output = subprocess.check_output(
        [
            "gh",
            "repo",
            "list",
            org,
            "--limit",
            "200",
            "--json",
            "name,description,isArchived,isPrivate,defaultBranchRef,url",
        ],
        text=True,
    )
    return list(json.loads(output))


def reconcile_repo_catalog(
    repos_doc: dict[str, Any],
    state: dict[str, Any],
    repos_raw: list[dict[str, Any]],
    now: str | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    ts = now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    active_names = sorted(str(r["name"]) for r in repos_raw if not r.get("isArchived") and r.get("name"))
    archived_names = sorted(str(r["name"]) for r in repos_raw if r.get("isArchived") and r.get("name"))

    already_done = set(state.get("analyzed_repos", []))
    state["pending_repos"] = [name for name in active_names if name not in already_done]
    state["skipped_repos"] = archived_names
    state["last_updated"] = ts
    if "total_repositories" in state:
        state["total_repositories"] = len(active_names)

    existing_by_name = {item["name"]: item for item in read_repositories(repos_doc)}
    for r in repos_raw:
        if r.get("isArchived") or not r.get("name"):
            continue
        name = str(r["name"])
        prev = existing_by_name.get(name, {})
        existing_by_name[name] = {
            **prev,
            "name": name,
            "url": r.get("url") or prev.get("url", ""),
            "default_branch": (r.get("defaultBranchRef") or {}).get("name") or prev.get("default_branch", "main"),
            "description": r.get("description") if r.get("description") is not None else prev.get("description", ""),
            "role": prev.get("role", "unclassified"),
            "primary_stack": prev.get("primary_stack", []),
            "entry_points": prev.get("entry_points", []),
            "exposes": prev.get("exposes", []),
            "consumes": prev.get("consumes", []),
            "analyzed": name in already_done,
            "last_analyzed_at": prev.get("last_analyzed_at"),
        }

    ordered_entries = [existing_by_name[k] for k in sorted(existing_by_name.keys())]
    write_repositories(repos_doc, ordered_entries, now=ts)
    return repos_doc, state


def main(
    repos_path: str | Path = "topology/repos.json",
    state_path: str | Path = "topology/state.json",
    fetcher: Callable[[], list[dict[str, Any]]] | None = None,
) -> int:
    rp = Path(repos_path)
    sp = Path(state_path)
    repos_raw = (fetcher or fetch_org_repos)()
    state = json.loads(sp.read_text(encoding="utf-8"))
    repos_doc = json.loads(rp.read_text(encoding="utf-8"))

    repos_doc, state = reconcile_repo_catalog(repos_doc, state, repos_raw)
    sp.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    rp.write_text(json.dumps(repos_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    active_count = len(repos_doc["repositories"])
    print(
        f"Active repos: {active_count} | Pending: {len(state['pending_repos'])} | "
        f"Archived skipped: {len(state['skipped_repos'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
