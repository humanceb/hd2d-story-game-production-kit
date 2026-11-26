# M-1798 — HD-2D Story Game Production Kit

This reusable production skill helps an AI build original HD-2D story games in Unity. It captures the practical workflow used while making MOTOPUNK 1749: plan playable districts first, mix 2D characters with selected 3D world pieces, wire quest/UI loops, and test the standalone build continuously.

## Use it

1. Put this folder in a Codex skills location, or point your agent to this folder and ask it to use `$m-1798`.
2. Give the agent your game idea, engine/project location, and visual references you own or are allowed to use.
3. Have it copy the files in `references/templates/` into the new game’s `docs/` folder and fill them in before it builds content.
4. Ask for one complete playable slice first: title screen → exploration → interaction → challenge → reward → save/load.

The brief files are the editable free spaces for a new game. Change their art style, layout theme, story, camera, and systems without changing the production discipline in `SKILL.md`.

## Contents

| Location | Purpose |
|---|---|
| `SKILL.md` | Operating instructions for an AI agent. |
| `references/templates/` | Editable brief, art, layout, and gameplay documents. |
| `references/production-workflow.md` | End-to-end method from planning through release. |
| `references/unity-code-patterns.md` | Reusable Unity/C# design patterns and implementation phrases. |
| `references/qa-and-evidence.md` | Visual checks, playable checks, performance checks, and release evidence. |
| `references/original-reference-gallery.md` | Notes for using the supplied visual references. |
| `references/m-1798-case-study.md` | What the original Motopunk work taught us. |
| `assets/original-reference/` | The supplied visual references. |
| `assets/reference-gallery/` | Captured frames from the Motopunk prototype. |

## Starting prompt for a new project

```text
Use $m-1798 to make an original playable HD-2D story-game slice in [ENGINE/PROJECT PATH].

First, create and fill docs/project-brief.md, docs/art-direction.md,
docs/world-layout.md, and docs/gameplay-loop.md using the templates in this skill.

Keep these design choices open for me to change later:
- Art style: [STYLE]
- Layout theme: [THEME]
- Player fantasy: [FANTASY]
- Camera and dimensional mix: [2D / 2.5D / 3D]

Build the smallest complete session, run the standalone build, inspect actual frames,
and leave a short release note with controls and tested evidence.
```

## Asset rights

The supplied reference images are for internal visual analysis. They are not a license to copy a third party’s artwork, characters, logos, UI, or level layouts. Create original assets and use the gallery to study composition, detail layering, lighting, readability, and interaction staging.

## Motopunk case study

The original implementation lives separately at `C:\Users\joeyc\Desktop\THE QUALITY CREATIONS OF MY DEAR CODEX\MOTOPUNK-1749-KINGS-GAMBIT`. It is a case study, not a required starting project.

## More from Joey C

This kit is part of Joey C's growing collection of game experiments, AI-assisted creative tools, and interactive projects. Explore other work at [github.com/humanceb](https://github.com/humanceb).
