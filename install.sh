#!/usr/bin/env bash
#
# Install this bench into a Hermes Agent instance.
#
# Hermes discovers user-local skills at $HERMES_HOME/skills/<category>/<name>/SKILL.md
# (HERMES_HOME defaults to ~/.hermes). This script links each skill in skills/
# into that tree, so `git pull` here updates the installed bench with no
# reinstall step.
#
#   ./install.sh                 symlink into $HERMES_HOME/skills
#   ./install.sh --copy          copy instead of symlink
#   ./install.sh --dry-run       print what would happen
#   ./install.sh --uninstall     remove links this script created
#   ./install.sh --force         replace existing non-link entries
#
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$REPO_DIR/skills"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
DEST="$HERMES_HOME/skills"

MODE="symlink"
DRY_RUN=0
UNINSTALL=0
FORCE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --copy)      MODE="copy" ;;
    --dry-run)   DRY_RUN=1 ;;
    --uninstall) UNINSTALL=1 ;;
    --force)     FORCE=1 ;;
    -h|--help)   sed -n '2,16p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *)           echo "unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done

run() {
  if [[ $DRY_RUN -eq 1 ]]; then
    printf '  would: %s\n' "$*"
  else
    "$@"
  fi
}

[[ -d "$SRC" ]] || { echo "error: $SRC not found" >&2; exit 1; }

if [[ ! -d "$HERMES_HOME" ]]; then
  echo "error: HERMES_HOME not found at $HERMES_HOME" >&2
  echo "       Install Hermes Agent first, or set HERMES_HOME explicitly." >&2
  exit 1
fi

installed=0
skipped=0

# skills/<category>/<name>/SKILL.md
while IFS= read -r -d '' skill_md; do
  skill_dir="$(dirname "$skill_md")"
  name="$(basename "$skill_dir")"
  category="$(basename "$(dirname "$skill_dir")")"
  target="$DEST/$category/$name"

  if [[ $UNINSTALL -eq 1 ]]; then
    if [[ -L "$target" ]]; then
      run rm "$target"
      installed=$((installed + 1))
    elif [[ -e "$target" ]]; then
      echo "  skip $category/$name (not a link created by this script)"
      skipped=$((skipped + 1))
    fi
    continue
  fi

  if [[ -e "$target" || -L "$target" ]]; then
    if [[ -L "$target" && "$(readlink "$target")" == "$skill_dir" ]]; then
      skipped=$((skipped + 1))
      continue
    fi
    if [[ $FORCE -eq 0 ]]; then
      echo "  skip $category/$name (exists — use --force to replace)"
      skipped=$((skipped + 1))
      continue
    fi
    run rm -rf "$target"
  fi

  run mkdir -p "$DEST/$category"
  if [[ "$MODE" == "copy" ]]; then
    run cp -R "$skill_dir" "$target"
  else
    run ln -s "$skill_dir" "$target"
  fi
  installed=$((installed + 1))
done < <(find "$SRC" -name SKILL.md -print0 | sort -z)

# Keep the roster next to the skills so the org-chart skill can read it.
if [[ $UNINSTALL -eq 1 ]]; then
  [[ -L "$DEST/ROSTER.md"   ]] && run rm "$DEST/ROSTER.md"
  [[ -L "$DEST/roster.json" ]] && run rm "$DEST/roster.json"
else
  for f in ROSTER.md roster.json; do
    if [[ -f "$REPO_DIR/$f" ]]; then
      [[ -L "$DEST/$f" ]] && run rm "$DEST/$f"
      run ln -s "$REPO_DIR/$f" "$DEST/$f"
    fi
  done
fi

verb="installed"
[[ $UNINSTALL -eq 1 ]] && verb="removed"
echo
echo "$verb $installed skills ($skipped skipped) — $DEST"

if [[ $UNINSTALL -eq 0 && $DRY_RUN -eq 0 ]]; then
  echo
  echo "Next:"
  echo "  hermes                      # start the agent"
  echo "  > list your skills          # confirm the bench is visible"
fi
