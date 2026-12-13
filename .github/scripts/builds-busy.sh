#!/usr/bin/env bash
# Print busy=<n> to $GITHUB_OUTPUT: how many "Build ..." workflows are still
# running on main. The PDF, EPUB and Anki builds run in parallel; a job that
# reads their output should wait for the last one, whose completion triggers
# it again.
set -euo pipefail
busy=$(gh run list -R "$GITHUB_REPOSITORY" --branch main --limit 20 \
  --json workflowName,status --jq '[.[] | select(.workflowName | startswith("Build ")) |
  select(.status != "completed")] | length')
echo "busy=$busy" >> "$GITHUB_OUTPUT"
if [[ "$busy" != "0" ]]; then echo "$busy build(s) still running; skipping this round."; fi
