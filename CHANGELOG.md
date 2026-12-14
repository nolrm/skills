# Changelog

One line per change, newest first. Update with `npx skills update -g` (or `git pull` if you
use `scripts/link.sh`).

## v0.2.0 - 2026-12-15

- **ship-it**: renamed from `ship` so it no longer clashes with Claude Code's built-in `/ship`.
  Remove the old `ship` folder after updating (`scripts/doctor.py` finds it).
- **repo**: `install.sh` replaced by `scripts/link.sh` (defaults to `~/.claude/skills`), plus
  `scripts/doctor.py` to find stale copies.
- **ux-design, ui-design**: find project rules in `.agents/skills` and `.cursor/skills` too, and
  offer to draft `<project>-ux` / `<project>-ui` from the project's sources ("set up UX rules
  for this project"). Templates ship inside each skill.
- **ui-design**: the upstream check runs from the skill's own folder, so it works for project
  installs and other agents.

## v0.1.0 - 2026-11-30

- **cleanroom**: added (experimental).
- **ux-design, ui-design, retro, confidence-check, ship**: first release.
