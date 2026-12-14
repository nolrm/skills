---
name: <project>-ui
description: <Project>'s UI rules - feel, sources of truth, tokens, components, density, states, and the visual mistakes our reviews keep finding. Use when building or reviewing any <Project> screen, component or layout. Works with the global ui-design skill; these rules win.
---

# <Project> UI

The method lives in the `ui-design` skill (install: `npx skills add nolrm/skills -g`).
Load it when available. This file holds only what is different about <Project>, and its rules
win where the two disagree, including the upstream web checklist.

<!--
Save as <repo>/.claude/skills/<project>-ui/SKILL.md (or .agents/skills/...) and commit it.
Keep it short: only rules a new teammate would get wrong. Delete any section you don't need.
Keep the key rules here even though the method lives in ui-design: teammates or agents
without ui-design installed still get them.
-->

## Feel

- <Three or four words, with what they mean in practice: "calm - one accent colour per screen".>

## Sources of truth, in order

1. <Tokens file, e.g. `packages/ui/tokens.ts`>
2. <Component library, e.g. `packages/ui/src/components`>
3. <Brand or design doc, Figma link>

## Density and platform

- <Touch-first or pointer-dense; smallest supported width; platforms: web, React Native, extension.>

## Components

- <Which component to use for what; components never to use or fork.>

## Overrides of the general checklist

- <e.g. "Sentence case for buttons", "No ellipsis character in copy".>

## Mistakes our reviews keep finding

- <Added by `retro` when the same mistake shows up twice.>
