#!/usr/bin/env bash
# Symlink every skill in ./skills into each target skills folder.
#
#   ./install.sh                      # default targets (below)
#   ./install.sh ~/some/agent/skills  # explicit targets instead
#
# Safe by default: an existing real folder (not a symlink) with the same name is left alone and
# reported, so a profile's own tuned copy is never overwritten. Pass --replace to move such
# folders into <target>/.trash/<date>/ and link ours instead.
set -euo pipefail

repo="$(cd "$(dirname "$0")" && pwd)"
replace=0
targets=()
for arg in "$@"; do
  case "$arg" in
    --replace) replace=1 ;;
    *) targets+=("$arg") ;;
  esac
done
if [ ${#targets[@]} -eq 0 ]; then
  for t in "$HOME/.claude-personal/skills" "$HOME/.claude-work/skills"; do
    [ -d "$t" ] && targets+=("$t")
  done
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
done
