---
name: ui-design
description: How to approach UI on any project - use the project's tokens and components, visual hierarchy, spacing, states, density per platform, motion, and a review mode with a pinned web interface checklist. Use when building or reviewing a screen, component or layout, or when the user asks "review the UI", "does this look right", "polish this", "check accessibility" or "audit this page". Loads the project's own UI skill (named <project>-ui) when one exists, and its rules win; can draft one when the user says "set up UI rules for this project". Pairs with visual style skills such as frontend-design.
---

# UI design

This skill is the method. It picks no fonts, colours or style. Each project adds its own rules in a
`<project>-ui` skill, and those rules win over anything here, including the upstream checklist.

## 0. Load the project's rules and design sources

1. Look in the repo's skills folders (`.claude/skills/`, `.agents/skills/`, `.cursor/skills/`) for a
   `*-ui` skill (and `*-ux` for flow questions). Load it.
2. Find the design sources and use them: tokens (`tokens.ts`, `tailwind.config.*`, CSS custom
   properties in `globals.css`, `theme.ts`), the component library (`packages/ui`,
   `components/ui`), the brand doc, where fonts are loaded.
3. No sources: propose a minimal token set (colours, type scale, spacing, radius) before building.
   Never scatter raw values.
4. Say in one line which sources you used.
5. If there was no project skill, offer once to set one up (see "Set up project rules"). Don't
   block the task on it.

## Set up project rules

When the user agrees, or asks to "set up UI rules for this project":

1. Fill `templates/project-ui.md` (in this skill's folder) from the sources step 0 found: token
   files, component library, brand doc, how neighbouring screens are built. Write only what is
   specific to this project. Drop sections with nothing real in them; never invent tokens or rules.
2. Name it after the project, for example `acme-ui`. Save to the folder the repo already uses for
   skills (`.claude/skills/` if none), as `<project>-ui/SKILL.md`.
3. Show the file, and suggest committing it so teammates get it too.

## 1. Build with what exists

- Existing component first. Extend with a prop before forking. A new component only when nothing
  fits, placed where the project's architecture says.
- Tokens only for colour, spacing, radius, type and shadow. A raw hex or px value is a finding.
- Match neighbouring screens: same page header, list row, empty state and form layout.

## 2. Hierarchy

- **One primary action per view.** Secondary actions are visually quieter. Destructive actions look
  distinct and are never the default.
- **Type:** sizes from the scale, about three per screen. Use weight and colour before size.
- **Spacing:** from the scale only. Related things sit closer than unrelated things. The same
  component type has the same padding everywhere.
- **Alignment:** one left edge per column. Numbers right-aligned with `tabular-nums`.
- **Colour:** brand colour for action and selection. Semantic colours for status, always paired
  with text or an icon, never colour alone.
- **Contrast:** WCAG AA - 4.5:1 for text, 3:1 for large text and UI parts.

## 3. States look like what they are

Default, hover, focus-visible, pressed, selected, disabled, loading, error, read-only.

- Disabled looks disabled, and the reason is visible when it isn't obvious.
- Loading buttons keep their width and show a spinner; skeletons match the final layout.
- Focus is always visible for keyboard users.

## 4. Density and platform

Take density from the project skill:

- **Touch-first:** targets 44px minimum (48px on Android), list rows 56px, 8px or more between
  targets, primary action within thumb reach.
- **Pointer-dense:** compact rows, keyboard shortcuts, visible focus, nothing hover-only that
  matters.

Platform notes:

- **Web app:** works from the smallest width the project supports, no horizontal page scroll,
  sticky bars never cover the focused field.
- **React Native:** see `references/react-native.md`.
- **Browser extension popup or panel:** fixed width and limited height; the main content fits
  without scrolling; follow the browser or DevTools theme.
- **Marketing pages:** a different job. Bolder layout and motion only where the project skill
  allows it.

## 5. Motion

Only for feedback and continuity. 150 to 250ms, `transform` and `opacity` only, interruptible,
`prefers-reduced-motion` respected. No scroll-triggered entrances or parallax inside an app.

## 6. Review mode

1. Run the checklists that apply:
   - `references/web-interface-guidelines.md` for web code (upstream copy - ignore its
     frontmatter and `$ARGUMENTS`; use its rules and output format).
   - `references/react-native.md` for React Native code.
   - Sections 1 to 5 above.
   - The project skill's checklist.
2. Project rules override upstream ones (for example copy casing). Note an override once at the
   top, don't flag it per file.
3. Output grouped by file, `file:line - issue -> fix`, `✓ pass` for clean files, no preamble.
4. If the app can be run (the `run` skill, a screenshot, a simulator), look at it at the smallest
   supported width. Code review alone misses overflow and spacing.

## 7. Upstream checklist

`references/web-interface-guidelines.md` is a pinned copy; see `SOURCE.md`. To check for upstream
changes:

```
bash <this skill's folder>/scripts/check-upstream.sh
```

It only prints a diff. Merge changes by reading them, keep our overrides, then update the pinned
commit in `SOURCE.md`. Never fetch rules live during a review.

## 8. Improve the skills

- A finding specific to this project that is likely to repeat: propose adding it to the project's
  `*-ui` skill under "Mistakes our reviews keep finding".
- The same lesson showing up in a second project: propose moving it into this skill and removing it
  from both project skills.
- Propose only; don't edit skill files unasked.
