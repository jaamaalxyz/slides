#!/usr/bin/env bash
# Publish reviewed changes: commit -> push -> wait for the Pages deployment.
#
# Usage: scripts/publish.sh "commit message"
# Requires: git; the GitHub CLI (gh) is optional and only used to watch the deploy.
set -euo pipefail

cd "$(dirname "$0")/.."

MSG="${1:-}"
if [ -z "$MSG" ]; then
  echo "Usage: scripts/publish.sh \"commit message\"" >&2
  exit 1
fi

if [ -z "$(git status --porcelain)" ]; then
  echo "Nothing to publish: no local changes."
  exit 0
fi

echo "Changes to be published:"
git status --short
echo
read -r -p "Publish these changes to GitHub Pages? [y/N] " ans
case "$ans" in
  y|Y|yes|YES) ;;
  *) echo "Cancelled. Nothing was committed."; exit 1 ;;
esac

git add -A
git commit -m "$MSG"
git push

if command -v gh >/dev/null 2>&1; then
  echo "Waiting for the Pages deployment..."
  sleep 5
  RUN_ID=$(gh run list --limit 1 --json databaseId --jq '.[0].databaseId')
  gh run watch "$RUN_ID" --exit-status && echo "Deployed: https://jaamaalxyz.github.io/slides/"
else
  echo "Pushed. The deployment takes about a minute: https://jaamaalxyz.github.io/slides/"
fi
