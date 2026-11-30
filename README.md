# Skills

My general agent skills: how I approach UX, UI, shipping, regression checks, retros and migrations. They hold
method only - no product, client or employer details. Each project adds its own rules in its own
repo (`.claude/skills/<project>-ux`, `<project>-ui`, ...), and those win.

| Skill | What it does |
| --- | --- |
| [`ux-design`](skills/ux-design/SKILL.md) | User and setting first, task flow, every state, copy, scope honesty. Flow spec before code; flow review |
| [`ui-design`](skills/ui-design/SKILL.md) | Project tokens and components first, hierarchy, states, density per platform, motion. Review mode with a pinned web checklist and a React Native checklist |
| [`retro`](skills/retro/SKILL.md) | Reviews a session and proposes the smallest durable fixes to checks, docs, standards and skills |
| [`confidence-check`](skills/confidence-check/SKILL.md) | Reviews the diff, runs checks for affected packages, reports a confidence level and risks |
| [`ship`](skills/ship/SKILL.md) | Verify, update docs, commit in the repo's style, flag DB migrations, push |
| [`cleanroom`](skills/cleanroom/SKILL.md) | *Experimental.* Migrate an app or module to a new framework or language: inventory the old system, spec and scenarios, build from the spec only, prove parity |

## Install

With the [skills](https://skills.sh) CLI (copies the skills into your agent's folder):

```bash
npx skills add nolrm/skills
```

Or clone and symlink, so edits in the clone are live:

```bash
git clone https://github.com/nolrm/skills.git ~/other/skills
~/other/skills/install.sh
```

`install.sh` symlinks each skill into `~/.claude-personal/skills` and `~/.claude-work/skills`
(whichever exist), or into the folders you pass. Edits in the clone are live everywhere. A real
folder with the same name is kept, not overwritten, unless you pass `--replace`.

## Rules for this repo

- **Method only.** Nothing about a specific product, client, employer or internal system. That
  goes in the project's own skills or a work toolkit.
- **Promote on a second project.** A lesson starts in a project skill; it moves here when a
  second project needs it, and is removed from both project skills.
- **Third-party content is copied and pinned, never fetched live.** See
  [`ui-design/SOURCE.md`](skills/ui-design/SOURCE.md); `scripts/check-upstream.sh` only prints a
  diff, and changes are merged by review.

## Licence

MIT, see [`LICENSE`](LICENSE).

## Credits

`skills/ui-design/references/web-interface-guidelines.md` is a verbatim copy of
[vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines)
`command.md`, MIT licence, Copyright (c) Vercel.
