#!/usr/bin/env bash
# Commit generated build outputs (PDF, EPUB, Anki) back to the branch.
#
# Usage: commit-generated.sh "<commit message>" <dir> [<dir>...]
#
# Generated files are binary, so they cannot be rebased onto a commit from
# another run that rebuilt the same files. Instead, every attempt copies the
# freshly built directories aside, resets to the latest remote branch and
# lays the copies on top. The newest build always wins and nothing conflicts.
set -euo pipefail

message="$1"; shift
branch="${GITHUB_REF_NAME:?GITHUB_REF_NAME is not set}"
remote="https://x-access-token:${GITHUB_TOKEN:?GITHUB_TOKEN is not set}@github.com/${GITHUB_REPOSITORY}.git"

git config --global user.name "GitHub Actions"
git config --global user.email "actions@github.com"

stash="$(mktemp -d)"
tar -cf "$stash/out.tar" "$@"

for attempt in 1 2 3 4 5; do
  git fetch -q "$remote" "$branch"
  git reset -q --hard FETCH_HEAD
  tar -xf "$stash/out.tar"
  git add -A -- "$@"

  if git diff --cached --quiet; then
    echo "No changes in $*, skipping commit."
    exit 0
  fi

  git commit -q -m "$message"
  if git push "$remote" "HEAD:${branch}"; then
    echo "Push succeeded on attempt $attempt"
    exit 0
  fi
  echo "Push rejected on attempt $attempt; retrying on top of latest ${branch}"
  sleep $((attempt * 2))
done

echo "Push failed after retries" >&2
exit 1
