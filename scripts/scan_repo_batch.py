#!/usr/bin/env python3
"""Batch-snapshot pending repositories with confined portable workspace path resolution."""
from __future__ import annotations

import base64
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any, Callable

ORG = "WORLD-OF-METARANG"
REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9._-]+$")
KEY_FILES = [
    "README.md", "package.json", "go.mod", "foundry.toml", "composer.json",
    "pyproject.toml", "requirements.txt", "wrangler.toml", "wrangler.json",
    "wrangler.jsonc", "docker-compose.yml", "docker-compose.yaml", ".env.example",
]


def read_repositories(repos_doc: dict[str, Any]) -> list[dict[str, Any]]:
    raw = repos_doc["repositories"] if "repositories" in repos_doc else repos_doc.get("repos", [])
    return [dict(item) for item in (raw or []) if isinstance(item, dict) and item.get("name")]


def write_repositories(repos_doc: dict[str, Any], entries: list[dict[str, Any]], now: str | None = None) -> dict[str, Any]:
    repos_doc.pop("repos", None)
    repos_doc["repositories"] = list(entries)
    repos_doc["total_repositories"] = len(repos_doc["repositories"])
    if now is not None:
        repos_doc["updated_at"] = now
    return repos_doc


def validate_repo_slug(name: str) -> str:
    slug = str(name or "").strip()
    if not slug or slug in {".", ".."} or not REPO_SLUG_RE.match(slug):
        raise ValueError(f"Invalid repository slug: {name!r}")
    return slug


def resolve_workspace_root(workspace_root: str | Path | None = None) -> Path:
    raw = workspace_root if workspace_root is not None else os.environ.get("METARANG_WORKSPACE_ROOT")
    base = Path(raw).expanduser() if raw else Path(__file__).resolve().parents[2]
    return base.resolve()


def resolve_local_repo_dir(name: str, workspace_root: str | Path | None = None) -> Path:
    slug = validate_repo_slug(name)
    root = resolve_workspace_root(workspace_root)
    candidate = (root / slug).resolve()
    if candidate == root or root not in candidate.parents:
        raise ValueError(f"Repository directory escapes confined workspace root: {name!r}")
    return candidate


def gh_json(endpoint: str) -> Any:
    res = subprocess.run(["gh", "api", endpoint], capture_output=True, text=True, check=False)
    return json.loads(res.stdout) if res.returncode == 0 else None


def get_file_text(repo: str, path: str) -> str | None:
    slug = validate_repo_slug(repo)
    data = gh_json(f"/repos/{ORG}/{slug}/contents/{path}")
    if not data or isinstance(data, list) or data.get("encoding") != "base64":
        return None
    try:
        return base64.b64decode(data["content"].replace("\n", "")).decode("utf-8", errors="replace")[:4000]
    except Exception:
        return None


def list_tree(repo: str, branch: str) -> list[str]:
    slug = validate_repo_slug(repo)
    data = gh_json(f"/repos/{ORG}/{slug}/git/trees/{branch}?recursive=1")
    if not data or "tree" not in data:
        return []
    return [item["path"] for item in data["tree"] if item.get("type") == "blob"][:250]


def scan_one(repo_meta: dict[str, Any], workspace_root: str | Path | None = None) -> dict[str, Any]:
    name = validate_repo_slug(repo_meta["name"])
    branch = repo_meta.get("default_branch") or "main"
    local_dir = resolve_local_repo_dir(name, workspace_root=workspace_root)
    tree = list_tree(name, branch)
    files_content = {kf: txt for kf in KEY_FILES if (txt := get_file_text(name, kf))}
    wf_paths = [p for p in tree if p.startswith(".github/workflows/") and p.endswith((".yml", ".yaml"))][:10]
    workflows = {wp: txt[:2000] for wp in wf_paths if (txt := get_file_text(name, wp))}
    return {
        "repo": name,
        "default_branch": branch,
        "description": repo_meta.get("description", ""),
        "local_exists": local_dir.is_dir(),
        "scanned_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "file_count_sample": len(tree),
        "sample_paths": tree,
        "key_files": files_content,
        "workflows": workflows,
    }


def main(
    argv: list[str] | None = None,
    base_dir: str | Path | None = None,
    workspace_root: str | Path | None = None,
    scanner: Callable[[dict[str, Any], str | Path | None], dict[str, Any]] | None = None,
) -> int:
    args = argv if argv is not None else sys.argv[1:]
    count = int(args[0]) if args else 5
    root = Path(base_dir).resolve() if base_dir is not None else Path.cwd().resolve()
    state = json.loads((root / "topology/state.json").read_text(encoding="utf-8"))
    repos_doc = json.loads((root / "topology/repos.json").read_text(encoding="utf-8"))
    repos_by_name = {r["name"]: r for r in read_repositories(repos_doc)}
    batch = list(state.get("pending_repos", []))[:count]
    if not batch:
        print("No pending repos left.")
        return 0
    snap_dir = (root / "topology/snapshots").resolve()
    snap_dir.mkdir(parents=True, exist_ok=True)
    scan_fn = scanner or scan_one
    for raw_name in batch:
        slug = validate_repo_slug(raw_name)
        out_fp = (snap_dir / f"{slug}.json").resolve()
        if out_fp.parent != snap_dir:
            raise ValueError(f"Snapshot path escapes topology/snapshots: {raw_name!r}")
        snap = scan_fn(repos_by_name.get(slug, {"name": slug, "default_branch": "main"}), workspace_root)
        out_fp.write_text(json.dumps(snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"Snapshotted: {slug} ({snap['file_count_sample']} paths sampled, {len(snap['key_files'])} key files)")
    print("BATCH_DONE:", ", ".join(batch))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
