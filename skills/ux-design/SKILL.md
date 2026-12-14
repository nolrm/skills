---
name: ux-design
description: How to approach UX on any project - who the user is and where they are, the task flow, every state, copy, and scope honesty. Use before building a new screen, flow or feature, when planning one, or when the user asks to review a flow, "is this the right UX", "how should this work", onboarding, empty states, error handling or copy. Loads the project's own UX skill (named <project>-ux) when one exists, and its rules win; can draft one when the user says "set up UX rules for this project".
---

# UX design

This skill is the method. It holds no product knowledge and no visual taste. Each project adds its
own rules in a `<project>-ux` skill, and those rules win over anything here.

## 0. Load the project's rules first

1. Look in the repo's skills folders (`.claude/skills/`, `.agents/skills/`, `.cursor/skills/`) for a
   `*-ux` skill (and `*-ui` if the work is visual). Load it.
2. No project skill: read what exists - product overview, design brief, personas, journeys, feedback
   log, review logs (`docs/**/*{brief,persona,overview,journey,feedback,review}*`, `README.md`).
3. Nothing at all: ask at most three questions - who uses this, on what device, in what setting.
4. Say in one line which sources you used.
5. If there was no project skill, offer once to set one up (see "Set up project rules"). Don't
   block the task on it.

## Set up project rules

When the user agrees, or asks to "set up UX rules for this project":

1. Fill `templates/project-ux.md` (in this skill's folder) from what step 0 found and the answers
   to the three questions. Write only what is specific to this project; leave out what this skill
   already says. Drop sections with nothing real in them; never invent users or rules.
2. Name it after the project, for example `acme-ux`. Save to the folder the repo already uses for
   skills (`.claude/skills/` if none), as `<project>-ux/SKILL.md`.
3. Show the file, and suggest committing it so teammates get it too.

## 1. User and setting

Before designing, write down:

- **Who** - the role, how expert they are with this kind of tool.
- **Device and input** - phone with a thumb (or gloves), desktop with mouse and keyboard, both.
- **Setting** - outdoors in glare, interrupted, one-handed, mid-debug, at a desk in the evening.
- **Frequency** - several times a day, weekly, once at setup.
- **What they have in hand** - what they just did, what they know, what they don't.

Every later decision should trace back to this. "It looks cleaner" is not a reason; "they're
holding a drill" is.

## 2. Task flow

- Name the job in one sentence: "Send a quote to the customer before leaving site."
- **Entry points:** where the user arrives from (list, notification, deep link, empty state).
- **Fewest steps:** one main task per phone screen. Order fields the way the user thinks about the
  task, not the way the database stores it.
- **Don't ask twice:** prefill from the account, earlier steps, the last time, the linked record.
- **Safe defaults:** anything that costs money, contacts another person or is hard to undo
  defaults off, or needs an explicit tap with a preview of the outcome.
- **Never lose input:** autosave or save drafts; back, close and lost signal keep what was typed;
  warn before discarding.
- **Undo over confirm** for routine actions. Confirm only destructive or outward-facing ones.
- **Exit:** where the user lands after success, and what the next likely action is.

## 3. Every state

For each screen, say what the user sees and what they can do:

| State | Check |
| --- | --- |
| First use / empty | Explains why it's empty and offers the one next action |
| Loading | Shape of the final layout, no jumping |
| Partial / one item / many items | Still reads well at 1, 5 and 500 |
| Long content | Long names, long addresses, many line items |
| Validation error | Inline at the field, says how to fix |
| Network / server error | Plain message, retry, input kept |
| Offline / slow | Clear about what did and didn't send |
| No permission / wrong role | Says why and who can do it |
| Success | Confirms what happened and what's next |

## 4. Copy

- Buttons name the action and the thing: "Send invoice", not "Continue" or "OK".
- Errors say what happened and how to fix it, next to the field.
- Empty states say why and give the one action.
- Use the user's words (the project's glossary), not table or code names.
- Numerals for counts. Casing follows the project's convention; if none exists, pick one and
  record it in the project skill.
- Never blame the user.

## 5. Scope honesty

- Don't show controls for features the backend can't deliver yet.
- Review and summary screens show the real values from earlier steps, never placeholders.
- Required steps have no Skip. Optional steps say they're optional.
- Sample or demo data is clearly marked as such.

## 6. Output

**When building**, write a short flow spec before code, in chat or the project's plan doc:

```
Job:          one sentence
User/setting: who, device, where
Flow:         entry -> step -> step -> exit
States:       the ones from section 3 that matter here
Copy:         key buttons, errors, empty state
Open:         questions that change the design (only those)
```

**When reviewing**, rank findings by impact on the user's task, each with screen or `file:line`,
the problem in the user's terms, and the fix. Group as: blocks the task / friction / polish.

## 7. Improve the skills

- A finding specific to this project that is likely to repeat: propose adding it to the project's
  `*-ux` skill under "Mistakes our reviews keep finding".
- The same lesson showing up in a second project: propose moving it into this skill and removing it
  from both project skills.
- Propose only; don't edit skill files unasked.
