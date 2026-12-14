#!/usr/bin/env bash
# Maintainer install: symlink every skill in ./skills into one or more agent skills folders, so
# edits in this clone are live everywhere. Users should install with `npx skills add nolrm/skills -g`.
#
#   scripts/link.sh                          # ${CLAUDE_CONFIG_DIR:-~/.claude}/skills
#   scripts/link.sh ~/a/skills ~/b/skills    # explicit targets
#   SKILLS_TARGETS="~/a/skills:~/b/skills" scripts/link.sh   # targets from your shell config
#
# Safe by default: an existing real folder (not a symlink) with the same name is left alone and
# reported, so a tuned local copy is never overwritten. Pass --replace to move such folders into
# <target>/.trash/<date>/ and link ours instead. Links into this repo whose skill no longer exists
# (for example after a rename) are removed.
set -euo pipefail

repo="$(cd "$(dirname "$0")/.." && pwd)"
replace=0
targets=()
for arg in "$@"; do
  case "$arg" in
    --replace) replace=1 ;;
    -h|--help) sed -n '2,13p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) targets+=("$arg") ;;
  esac
done
if [ ${#targets[@]} -eq 0 ] && [ -n "${SKILLS_TARGETS:-}" ]; then
  IFS=':' read -r -a raw <<< "$SKILLS_TARGETS"
  for t in "${raw[@]}"; do [ -n "$t" ] && targets+=("${t/#\~/$HOME}"); done
fi
if [ ${#targets[@]} -eq 0 ]; then
  targets+=("${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills")
fi

stamp="$(date +%Y-%m-%d)"
for target in "${targets[@]}"; do
  mkdir -p "$target"
  echo "== $target"
  for src in "$repo"/skills/*/; do
    name="$(basename "$src")"
    dest="$target/$name"
    if [ -L "$dest" ]; then
      ln -sfn "${src%/}" "$dest"
      echo "  linked    $name"
    elif [ -e "$dest" ]; then
      if [ "$replace" -eq 1 ]; then
        mkdir -p "$target/.trash/$stamp"
        mv "$dest" "$target/.trash/$stamp/$name"
        ln -s "${src%/}" "$dest"
        echo "  replaced  $name (old copy in .trash/$stamp/)"
      else
        echo "  kept      $name (a real folder already exists; --replace to swap it)"
      fi
    else
      ln -s "${src%/}" "$dest"
      echo "  linked    $name"
    fi
  done
  # Remove dangling links that point into this repo (renamed or deleted skills).
  for link in "$target"/*; do
    [ -L "$link" ] || continue
    dest_path="$(readlink "$link")"
    case "$dest_path" in
      "$repo"/skills/*)
        if [ ! -e "$link" ]; then
          rm "$link"
          echo "  removed   $(basename "$link") (no longer in this repo)"
        fi
        ;;
    esac
  done
done
