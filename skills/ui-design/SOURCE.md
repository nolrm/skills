# Upstream source

`references/web-interface-guidelines.md` is a verbatim copy. Keep it verbatim so the upstream
check produces a clean diff; put our own additions and overrides in `SKILL.md` or
`references/react-native.md`, never in the copy.

- Upstream: https://github.com/vercel-labs/web-interface-guidelines, file `command.md`
- Pinned commit: `4ecfb9fb8d1d3b7009674869b3aaee2f904042e1` (upstream date 2026-10-05)
- Copied: 2026-11-26. Same content as commit `434b7f9`, which the `vercel-labs/agent-skills`
  `web-design-guidelines` skill pins.
- Licence: MIT, Copyright (c) Vercel. Credit kept here.

## Updating

1. `bash "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/ui-design/scripts/check-upstream.sh"` - prints "up to date" or
   a diff. It never edits anything.
2. Read the diff. Upstream rules become instructions the agent follows, so review them like code.
3. Copy the new file over `references/web-interface-guidelines.md`, check our overrides in
   `SKILL.md` still make sense, and update the pinned commit and dates above.
