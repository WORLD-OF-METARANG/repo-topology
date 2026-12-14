#!/usr/bin/env python3
"""Controlled Wave PR Distributor for metarang.dna.json & AGENTS.md across WORLD-OF-METARANG."""
import argparse, json, os, shutil, subprocess

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", required=True, help="Path to local 39-repo workspace")
    parser.add_argument("--repos", nargs="+", required=True, help="Target repo slugs for this wave")
    parser.add_argument("--citizen-id", default="HM-2000001")
    parser.add_argument("--issue-ref", default="WORLD-OF-METARANG/task-hub#9")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    rt_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for repo in args.repos:
        repo_dir = os.path.join(args.workspace, repo)
        dna_src = os.path.join(rt_root, "topology", "dna", f"{repo}.dna.json")
        ag_src = os.path.join(rt_root, "topology", "agents-guides", f"{repo}.AGENTS.md")
        if not os.path.isdir(repo_dir) or not os.path.exists(dna_src):
            print(f"[SKIP] {repo}")
            continue
        if args.dry_run:
            print(f"[DRY-RUN] Would open standard PR on WORLD-OF-METARANG/{repo} with metarang.dna.json & AGENTS.md")
            continue
        br = "chore/ep-02-dna-onboarding"
        subprocess.run(["git", "-C", repo_dir, "checkout", "main"], check=True)
        subprocess.run(["git", "-C", repo_dir, "pull", "--ff-only"], check=True)
        subprocess.run(["git", "-C", repo_dir, "checkout", "-B", br], check=True)
        shutil.copy2(dna_src, os.path.join(repo_dir, "metarang.dna.json"))
        if not os.path.exists(os.path.join(repo_dir, "AGENTS.md")):
            shutil.copy2(ag_src, os.path.join(repo_dir, "AGENTS.md"))
        subprocess.run(["git", "-C", repo_dir, "add", "metarang.dna.json", "AGENTS.md"], check=True)
        subprocess.run(["git", "-C", repo_dir, "commit", "-s", "-m", "chore(dna): add machine-readable metarang.dna.json v1.0.0 and AGENTS.md"], check=True)
        subprocess.run(["git", "-C", repo_dir, "push", "-u", "origin", br, "--force-with-lease"], check=True)
        print(f"[PUSHED] {repo}:{br}")

if __name__ == "__main__":
    main()
