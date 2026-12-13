#!/usr/bin/env bash
# Publish the study guide ebooks as a GitHub release: one zip per language
# (guide_<lang>.pdf + guide_<lang>.epub) plus one zip with every language.
#
# Releases are tagged by UTC date (vYYYY.MM.DD). Nothing is published when
# pdf/ and epub/ are unchanged since the latest release. A second run on the
# same day updates that day's release and moves its tag to the current commit.
#
# Usage: release-ebooks.sh [--dry-run]   (needs GH_TOKEN for gh)
set -euo pipefail

dry_run=false
[[ "${1:-}" == "--dry-run" ]] && dry_run=true

tag="v$(date -u +%Y.%m.%d)"
head="$(git rev-parse HEAD)"

# Skip when the ebooks match the latest release.
last="$(gh release list --limit 1 --exclude-drafts --json tagName -q '.[0].tagName // empty')"
if [[ -n "$last" ]]; then
  git fetch -q --depth=1 origin "refs/tags/$last:refs/tags/$last"
  if [[ "$(git rev-parse "$last:pdf")" == "$(git rev-parse HEAD:pdf)" &&
        "$(git rev-parse "$last:epub")" == "$(git rev-parse HEAD:epub)" ]]; then
    echo "Ebooks unchanged since $last, nothing to release."
    exit 0
  fi
fi

# Never publish broken ebooks: every PDF and EPUB must match its guide.
python3 utils/check_artifacts.py --only markdown,pdf,epub

declare -A names=(
  [ar]="Arabic" [de]="German" [en]="English" [es]="Spanish" [fr]="French"
  [he]="Hebrew" [hi]="Hindi" [it]="Italian" [ja]="Japanese" [ko]="Korean"
  [pt-br]="Portuguese (Brazil)" [ru]="Russian" [tr]="Turkish" [uk]="Ukrainian"
  [ur]="Urdu" [vi]="Vietnamese" [zh]="Chinese (Simplified)"
  [zh-tw]="Chinese (Traditional, Taiwan)"
)

out="$(mktemp -d)"
rows=""
for pdf in pdf/guide_*.pdf; do
  lang="${pdf#pdf/guide_}"; lang="${lang%.pdf}"
  epub="epub/guide_$lang.epub"
  if [[ ! -f "$epub" ]]; then
    echo "Missing $epub for $lang" >&2
    exit 1
  fi
  zip -q -j -X "$out/claude-certified-architect-guide-$lang.zip" "$pdf" "$epub"
  rows+="| \`$lang\` | ${names[$lang]:-$lang} |"$'\n'
done
zip -q -X -r "$out/claude-certified-architect-guide-all-languages.zip" pdf epub

cat > "$out/notes.md" <<EOF
Ebook editions (PDF + EPUB) of the Claude Certified Architect study guide, one archive per language.

Each \`claude-certified-architect-guide-<lang>.zip\` contains \`guide_<lang>.pdf\` and \`guide_<lang>.epub\`. \`claude-certified-architect-guide-all-languages.zip\` contains every language.

| Code | Language |
|---|---|
${rows}
Anki decks for the practical tests are in the [\`anki/\`](https://github.com/${GITHUB_REPOSITORY:-paullarionov/claude-certified-architect}/tree/main/anki) folder.
EOF

echo "Release $tag at $head (previous: ${last:-none}), $(ls "$out"/*.zip | wc -l | tr -d ' ') archives"
if $dry_run; then
  ls -l "$out"
  cat "$out/notes.md"
  exit 0
fi

title="Study guide ebooks — $(date -u +%Y-%m-%d)"
if gh release view "$tag" >/dev/null 2>&1; then
  git push -q --force origin "$head:refs/tags/$tag"
  gh release edit "$tag" --title "$title" --notes-file "$out/notes.md"
  gh release upload "$tag" "$out"/*.zip --clobber
  echo "Updated release $tag"
else
  gh release create "$tag" "$out"/*.zip --target "$head" --title "$title" --notes-file "$out/notes.md"
  echo "Created release $tag"
fi
