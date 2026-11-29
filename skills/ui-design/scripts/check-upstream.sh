#!/usr/bin/env bash
# Report whether the upstream Web Interface Guidelines changed since our pinned copy.
# Read-only: prints a diff, never edits the skill. Exit 0 = up to date, 1 = changed, 2 = error.
set -euo pipefail

dir="$(cd "$(dirname "$0")/.." && pwd)"
repo="vercel-labs/web-interface-guidelines"
file="command.md"

pinned="$(sed -n 's/^- Pinned commit: `\([0-9a-f]\{40\}\)`.*/\1/p' "$dir/SOURCE.md")"
if [ -z "$pinned" ]; then
  echo "No pinned commit found in $dir/SOURCE.md" >&2
  exit 2
fi

latest="$(curl -sfL "https://api.github.com/repos/$repo/commits?path=$file&per_page=1" \
  | python3 -I -c 'import json,sys; print(json.load(sys.stdin)[0]["sha"])')" || {
  echo "Could not reach the GitHub API" >&2
  exit 2
}

if [ "$latest" = "$pinned" ]; then
  echo "Up to date (pinned $pinned)"
  exit 0
fi

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
curl -sfL "https://raw.githubusercontent.com/$repo/$latest/$file" -o "$tmp/$file"

echo "Upstream changed: pinned $pinned -> latest $latest"
echo "Review the diff, merge by hand, then update SOURCE.md (see its Updating section)."
echo
diff -u "$dir/references/web-interface-guidelines.md" "$tmp/$file" || true
exit 1
