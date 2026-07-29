#!/usr/bin/env bash
#
# Install a Skillsmith skill into ~/.claude/skills/ for Claude Code.
#
#   curl -fsSL https://raw.githubusercontent.com/bloodyburger/skillsmith/main/scripts/install.sh | bash -s -- market-researcher
#
# Needs only curl and tar. No git clone, no jq, no Python.
# For claude.ai (web) install the ZIP from the Releases page instead; the web
# app takes an uploaded archive, not a directory.

set -euo pipefail

REPO="${SKILLSMITH_REPO:-bloodyburger/skillsmith}"
REF="${SKILLSMITH_REF:-main}"
DEST="${SKILLSMITH_DEST:-$HOME/.claude/skills}"
TARBALL="https://codeload.github.com/${REPO}/tar.gz/refs/heads/${REF}"

for tool in curl tar; do
  command -v "$tool" >/dev/null 2>&1 || { echo "error: '$tool' is required but not installed" >&2; exit 1; }
done

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "Fetching ${REPO}@${REF}..."
if ! curl -fsSL "$TARBALL" | tar -xz -C "$TMP" --strip-components=1; then
  echo "error: could not download ${TARBALL}" >&2
  exit 1
fi

# Collect available skills as "name<TAB>path".
AVAILABLE=""
for skill_dir in "$TMP"/plugins/*/skills/*/; do
  [ -f "${skill_dir}SKILL.md" ] || continue
  skill_dir="${skill_dir%/}"
  AVAILABLE="${AVAILABLE}$(basename "$skill_dir")	${skill_dir}
"
done

if [ -z "$AVAILABLE" ]; then
  echo "error: no skills found in ${REPO}@${REF}" >&2
  exit 1
fi

install_one() {
  local name="$1" src="$2"
  local target="${DEST}/${name}"
  if [ -e "$target" ]; then
    local backup="${target}.backup-$(date +%Y%m%d%H%M%S)"
    mv "$target" "$backup"
    echo "  existing ${name} moved to ${backup}"
  fi
  mkdir -p "$DEST"
  cp -R "$src" "$target"
  find "$target" -name '.DS_Store' -delete 2>/dev/null || true
  echo "  installed ${name} -> ${target}"
}

if [ "$#" -eq 0 ]; then
  echo
  echo "Available skills:"
  printf '%s' "$AVAILABLE" | while IFS="	" read -r name _; do
    [ -n "$name" ] && echo "  - ${name}"
  done
  echo
  echo "Install one:   curl -fsSL https://raw.githubusercontent.com/${REPO}/main/scripts/install.sh | bash -s -- <skill-name>"
  echo "Install all:   curl -fsSL https://raw.githubusercontent.com/${REPO}/main/scripts/install.sh | bash -s -- --all"
  exit 0
fi

echo "Installing into ${DEST}"

if [ "$1" = "--all" ]; then
  printf '%s' "$AVAILABLE" | while IFS="	" read -r name path; do
    [ -n "$name" ] && install_one "$name" "$path"
  done
else
  for requested in "$@"; do
    match="$(printf '%s' "$AVAILABLE" | awk -F'\t' -v n="$requested" '$1 == n {print $2; exit}')"
    if [ -z "$match" ]; then
      echo "error: no skill named '${requested}'. Run with no arguments to list available skills." >&2
      exit 1
    fi
    install_one "$requested" "$match"
  done
fi

echo
echo "Done. Restart Claude Code (or run /reload-skills) to pick up the new skill."
