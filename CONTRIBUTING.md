# Contributing

## Working on the skills

Clone and symlink, so edits in the clone are live in every agent folder:

```bash
git clone https://github.com/nolrm/skills.git
skills/scripts/link.sh
```

`scripts/link.sh` links each skill into `${CLAUDE_CONFIG_DIR:-~/.claude}/skills`. For several
profiles, pass the folders or set them once in your shell config:

```bash
export SKILLS_TARGETS="$HOME/.claude-a/skills:$HOME/.claude-b/skills"
```

A real folder with the same name is kept, not overwritten, unless you pass `--replace` (the old
copy goes to `<target>/.trash/<date>/`). Links to skills that no longer exist here are removed.

## Finding stale copies

```bash
python3 -I scripts/doctor.py ~/code       # global folders + every project under ~/code
```

It lists every copy of these skills in global folders and in project `.claude/skills` and
`.agents/skills` folders, marked `linked`, `cli` (managed by `npx skills`), `same`, `stale`,
`renamed` or `missing`, with the fix. It reports only and never changes anything.

## Rules for this repo

- **Method only.** Nothing about a specific product, client, employer or internal system. That
  goes in the project's own skills or a work toolkit.
- **Promote on a second project.** A lesson starts in a project skill; it moves here when a
  second project needs it, and is removed from both project skills.
- **Never copy a general skill into a project.** Projects get a `<project>-*` overlay with only
  what differs ([UX template](skills/ux-design/templates/project-ux.md),
  [UI template](skills/ui-design/templates/project-ui.md)).
- **Don't clash with built-in commands.** Check a new skill name isn't already a slash command in
  the main agents (that's why it's `ship-it`, not `ship`).
- **Renames:** add the old name to `RENAMED` in `scripts/doctor.py` and note it in `CHANGELOG.md`.
- **Every user-visible change gets a line in `CHANGELOG.md`.**
- **Third-party content is copied and pinned, never fetched live.** See
  [`ui-design/SOURCE.md`](skills/ui-design/SOURCE.md); `scripts/check-upstream.sh` only prints a
  diff, and changes are merged by review.
