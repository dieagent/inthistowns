#!/usr/bin/env bash
# New empty GitHub repository only. No force, no update of existing remotes.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ "${1:-}" =~ ^[a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+$ ]] || { echo 'Supply OWNER/NEW-REPO'; exit 2; }
[[ ! -e .git ]] || { echo 'Use an extracted backup in a clean directory';exit 2; }
gh auth status
git init -b main
git add .github .gitignore AGENTS.md CAST.md LEDGER.md README.md analysis episodes examples render.sh requirements.txt skills src tools
git commit -m 'Import In This Towns studio'
gh repo create "$1" --private --source=. --remote=origin --push
