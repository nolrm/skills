# Skills

Agent skills for the work around the code: framework migrations, UX and UI reviews, regression
checks, shipping, and retros. They work in Claude Code, Cursor, Codex, Copilot and other agents
that read `SKILL.md` files.

## Install

```bash
npx skills add nolrm/skills -g
```

That installs all of them once for your user, so they work in every project. If you leave out
`-g` and it asks for a scope, pick **Global**; pick Project only if your team wants a fixed version
committed in the repo (see [Teams](#teams-pin-versions-in-a-repo)). To update later:

```bash
npx skills update -g
```

Only want one? `npx skills add nolrm/skills -g -s cleanroom`

## Skills

| Skill | What it does | Try saying |
| --- | --- | --- |
| [`cleanroom`](skills/cleanroom/SKILL.md) | *Experimental.* Migrate an app or module to a new framework or language: inventory the old system, write a spec and scenarios, build from the spec only, prove parity | "migrate this app from AngularJS to React" |
| [`ux-design`](skills/ux-design/SKILL.md) | User and setting first, task flow, every state, copy, scope honesty. Flow spec before code; flow review | "how should this onboarding flow work?" |
| [`ui-design`](skills/ui-design/SKILL.md) | Project tokens and components first, hierarchy, states, density, motion. Review mode with web and React Native checklists | "review the UI on this page" |
| [`confidence-check`](skills/confidence-check/SKILL.md) | Reviews the diff, runs checks for the affected packages, reports a confidence level and risks | "did we break anything?" |
| [`ship-it`](skills/ship-it/SKILL.md) | Verify, update docs, commit in the repo's style, flag DB migrations, push | "ship it" |
| [`retro`](skills/retro/SKILL.md) | Reviews a session and proposes the smallest lasting fixes to checks, docs, standards and skills | "retro on this session" |

See [`CHANGELOG.md`](CHANGELOG.md) for what changed in each update.

`ux-design` and `ui-design` don't pick a visual style. They keep work inside the project's own
design system, cover every state, and review what was built. They pair well with style skills
such as `frontend-design`.

### What you get

`ux-design`, before building, writes a short flow spec:

```
Job:          Invite a teammate to the workspace
User/setting: workspace admin, laptop or phone, between other tasks
Flow:         members list -> "Invite" -> email + role (default: member) -> send -> back to list
States:       first invite (empty list), already a member, send failed (retry, input kept)
Copy:         "Send invite", "Invite sent to sam@example.com"
Open:         can admins invite people outside the company domain?
```

`ui-design`, in review mode, reports by file:

```
src/members/InviteForm.tsx
  :42 - raw #1a73e8 on the submit button -> use token color.action.primary
  :88 - two primary buttons ("Cancel", "Send invite") -> make "Cancel" secondary
  :120 - error shown in a toast only -> show it inline under the email field
src/members/MembersList.tsx ✓ pass
```

## Project rules (optional)

The skills work on their own. To teach them a project's specifics, ask in that project:

> set up UX rules for this project  /  set up UI rules for this project

The skill drafts `.claude/skills/<project>-ux/SKILL.md` (or `-ui`) from the project's docs, tokens
and components, plus up to three questions. Commit it so teammates get it too. From then on, the
general skill loads it and its rules win. Templates:
[`project-ux.md`](skills/ux-design/templates/project-ux.md),
[`project-ui.md`](skills/ui-design/templates/project-ui.md).

Don't copy the general skills into a project by hand; a copy stops getting updates. To have them
in the repo, use the lock file below.

## Teams: pin versions in a repo

If a team wants everyone on the same version, install into the project instead and commit the
lock file:

```bash
npx skills add nolrm/skills -p     # writes skills-lock.json; commit it
npx skills install                 # teammates: restore from the lock file
npx skills update -p               # bump the version, then commit the lock file
```

## Licence

MIT, see [`LICENSE`](LICENSE). Contributing: see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Credits

`skills/ui-design/references/web-interface-guidelines.md` is a verbatim copy of
[vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines)
`command.md`, MIT licence, Copyright (c) Vercel.
