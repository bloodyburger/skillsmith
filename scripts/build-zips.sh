#!/usr/bin/env bash
#
# Package every skill in this repo into a ZIP that claude.ai's Skills uploader
# accepts: a single top-level <skill-name>/ folder containing SKILL.md.
#
# CI runs this on every tag and attaches the output to the GitHub Release, so a
# download link is never out of sync with the source in git.
#
# Usage: ./scripts/build-zips.sh [output-dir]   (default output-dir: dist)

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="${1:-$REPO_ROOT/dist}"

if ! command -v zip >/dev/null 2>&1; then
  echo "error: 'zip' is not installed" >&2
  exit 1
fi

rm -rf "$OUT_DIR"
mkdir -p "$OUT_DIR"

count=0
for skill_dir in "$REPO_ROOT"/plugins/*/skills/*/; do
  [ -d "$skill_dir" ] || continue
  skill_dir="${skill_dir%/}"
  skill_name="$(basename "$skill_dir")"
  parent="$(dirname "$skill_dir")"

  if [ ! -f "$skill_dir/SKILL.md" ]; then
    echo "error: $skill_name has no SKILL.md" >&2
    exit 1
  fi

  # Build from the skill's parent so the archive root is exactly <skill_name>/.
  # -X drops extra file attributes; the excludes keep macOS metadata out, which
  # otherwise causes the uploader to reject the archive.
  (
    cd "$parent"
    zip -qrX "$OUT_DIR/${skill_name}.zip" "$skill_name" \
      -x '*.DS_Store' '__MACOSX/*' '*/__MACOSX/*'
  )

  # Fail loudly rather than shipping an archive with the wrong root layout.
  # The listing is captured first because `grep -q` closes the pipe early, which
  # kills `unzip` with SIGPIPE and trips `set -o pipefail`.
  listing="$(unzip -l "$OUT_DIR/${skill_name}.zip")"
  if ! printf '%s\n' "$listing" | grep -q " ${skill_name}/SKILL\.md$"; then
    echo "error: ${skill_name}.zip does not contain ${skill_name}/SKILL.md at its root" >&2
    exit 1
  fi

  size="$(du -h "$OUT_DIR/${skill_name}.zip" | cut -f1 | tr -d ' ')"
  echo "built ${skill_name}.zip (${size})"
  count=$((count + 1))
done

if [ "$count" -eq 0 ]; then
  echo "error: no skills found under plugins/*/skills/*" >&2
  exit 1
fi

echo "$count skill(s) packaged into $OUT_DIR"
