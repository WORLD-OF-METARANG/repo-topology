#!/usr/bin/env python3
"""Controlled Wave PR Distributor for metarang.dna.json & AGENTS.md across WORLD-OF-METARANG."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import shutil
import subprocess

REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9._-]+$")
ISSUE_REF_RE = re.compile(r"^WORLD-OF-METARANG/[A-Za-z0-9._-]+#\d+$")
CITIZEN_ID_RE = re.compile(r"^HM-\d{4,10}$")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Distribute metarang.dna.json & AGENTS.md wave updates (defaults to safe --dry-run)."
    )
    parser.add_argument("--workspace", required=True, help="Path to local organization workspace")
    parser.add_argument("--repos", nargs="+", required=True, help="Target repository slugs for this wave")
    parser.add_argument("--citizen-id", default="HM-2000001", help="Operator Citizen-ID")
    parser.add_argument(
        "--issue-ref",
        default="",
        help="Approved issue reference (e.g. WORLD-OF-METARANG/repo-topology#15); mandatory when --apply is set",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="Safe read-only preview mode (enabled by default unless --apply is explicitly passed)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        default=False,
        help="Execute git branch/commit/push mutations (requires explicit --issue-ref)",
    )
    return parser


def resolve_confined_repo_dir(workspace: str | Path, slug: str) -> Path:
    clean = str(slug or "").strip()
    if not clean or clean in {".", ".."} or not REPO_SLUG_RE.match(clean):
        raise ValueError(f"Invalid repository slug: {slug!r}")
    root = Path(workspace).expanduser().resolve()
    target = (root / clean).resolve()
    if target == root or root not in target.parents:
        raise ValueError(f"Target repository escapes confined workspace: {slug!r}")
    return target


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.apply and args.dry_run:
        parser.error("Cannot combine --apply and --dry-run.")
    is_dry_run = not args.apply

    if not CITIZEN_ID_RE.match(str(args.citizen_id or "").strip()):
        parser.error(f"Invalid --citizen-id: {args.citizen_id!r}")
    issue_ref = str(args.issue_ref or "").strip()
    if args.apply and (not issue_ref or not ISSUE_REF_RE.match(issue_ref)):
        parser.error("--apply requires an explicit valid --issue-ref (WORLD-OF-METARANG/<repo>#<number>).")

    rt_root = Path(__file__).resolve().parents[1]
    for repo in args.repos:
        repo_dir = resolve_confined_repo_dir(args.workspace, repo)
        dna_src = rt_root / "topology" / "dna" / f"{repo}.dna.json"
        ag_src = rt_root / "topology" / "agents-guides" / f"{repo}.AGENTS.md"
        if not repo_dir.is_dir() or not dna_src.is_file():
            print(f"[SKIP] {repo}")
            continue
        if is_dry_run:
            print(f"[DRY-RUN] Would prepare standard PR branch on WORLD-OF-METARANG/{repo} (no git mutations).")
            continue

        branch = "chore/dna-governance-sync"
        subprocess.run(["git", "-C", str(repo_dir), "checkout", "main"], check=True)
        subprocess.run(["git", "-C", str(repo_dir), "pull", "--ff-only"], check=True)
        subprocess.run(["git", "-C", str(repo_dir), "checkout", "-B", branch], check=True)
        shutil.copy2(dna_src, repo_dir / "metarang.dna.json")
        if ag_src.is_file() and not (repo_dir / "AGENTS.md").exists():
            shutil.copy2(ag_src, repo_dir / "AGENTS.md")
        subprocess.run(["git", "-C", str(repo_dir), "add", "metarang.dna.json", "AGENTS.md"], check=True)
        commit_msg = (
            f"chore(dna): sync machine-readable metarang.dna.json and AGENTS.md\n\n"
            f"Citizen-ID: {args.citizen_id}\n"
            f"Refs {issue_ref}"
        )
        subprocess.run(["git", "-C", str(repo_dir), "commit", "-s", "-m", commit_msg], check=True)
        subprocess.run(["git", "-C", str(repo_dir), "push", "-u", "origin", branch], check=True)
        print(f"[PUSHED] {repo}:{branch}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
