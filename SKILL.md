---
name: m-1798
description: Plan, build, debug, and package a polished playable HD-2D story-game slice in Unity. Use for original action RPGs, exploration games, and cinematic vertical slices that need clear visual direction, linked gameplay systems, and evidence-based playtesting.
metadata:
  short-description: Build a complete HD-2D game slice
---

# M-1798 - HD-2D Story Game Production

Use this skill to produce an **original, playable vertical slice**, not a loose collection of scenes or mockups. It is based on the MOTOPUNK 1749 production experience, but its editable briefs deliberately leave the game’s art direction, layout, genre, story, and technical choices open.

## Start with the project brief

Before making assets or changing code, copy and complete the relevant files under [references/templates](references/templates):

1. [project-brief.md](references/templates/project-brief.md) - game promise, player fantasy, story slice, controls, platform, performance budget.
2. [art-direction.md](references/templates/art-direction.md) - freely editable style, palette, camera, rendering mix, and asset rules.
3. [world-layout.md](references/templates/world-layout.md) - freely editable district plan, landmark order, road/path hierarchy, gating, interiors, and depth plan.
4. [gameplay-loop.md](references/templates/gameplay-loop.md) - player verbs, progression, combat, interaction, UI, and a complete first-session loop.

Do not treat M-1798's own setting, character names, weapons, or assets as requirements. Treat them as a worked reference only.

## Working method

1. Define one session the player can begin, understand, progress through, and complete.
2. Draw the navigation and story map before modelling the district. Every destination needs a purpose, entrance, approach, and return route.
3. Build a rough playable version with collision, camera, player movement, interactions, and UI first.
4. Add art in layers: ground and elevation, architecture, functional props, characters, then lighting and atmosphere.
5. Wire the reward, quest, dialogue, combat, and save state together. A feature does not count until a player can reach it through normal play.
6. Build a standalone executable, play it with real inputs, capture the key frames, and fix the biggest visible or gameplay defect. Repeat.

Read [references/production-workflow.md](references/production-workflow.md) for the delivery sequence, [references/unity-code-patterns.md](references/unity-code-patterns.md) for reusable implementation patterns, and [references/qa-and-evidence.md](references/qa-and-evidence.md) before calling a slice playable.

## Non-negotiable quality rules

- Make original assets and narrative content. References inform composition, density, readability, and interaction quality; they are not asset libraries.
- Give every building, prop, road, and open space a function. Avoid random placement and decorative objects that block movement or contradict the scene.
- Use a consistent camera language, pixel density, world scale, lighting direction, and perspective. Do not stretch UI or art to fit; use repeatable middle segments or generate an appropriate asset.
- Build one coordinate and collision convention. Visual elevation, colliders, interaction ranges, and camera occlusion must agree.
- Separate moving parts from stationary art. A door, gear, lift, weapon, piston, or switch needs a distinct movable object or sprite frame sequence.
- Keep combat characters readable. Held weapons belong in character animation frames when the intended visual style is 2D; a dropped weapon may use a distinct world model.
- Keep the UI useful in every playable space: health/resources, current objective, input hint, dialogue, and menu navigation must be truthful and legible.
- Use bounded populations, pooled effects, and simple collision shapes to protect frame time. Test at the target display size.

## Reference materials

- [Original visual reference gallery](references/original-reference-gallery.md) - five supplied environment and interface references, with observation prompts.
- [M-1798 project case study](references/m-1798-case-study.md) - project-specific practices that worked and failures to avoid.
- Existing `assets/reference-gallery/` contains captured in-game frames. Use it to inspect working examples of a title screen, guild scene, character sheet, dice panel, combat, city, and task UI.
- `assets/original-reference/` contains the original supplied visual references. Do not redistribute a third party’s work without confirming rights.

## Route the request

| Task | Read first | First action |
|---|---|---|
| New game or major remake | project brief + world layout | Make the session map and graybox path |
| Art/style request | art direction + original gallery | Create a style sheet and one finished hero area |
| City or level generation | world layout + production workflow | Plan blocks, parcels, paths, and gates before placement |
| Combat/character animation | gameplay loop + Unity patterns | Define state machine, frames, hit windows, and a test arena |
| Dialogue, quests, inventory, menus | gameplay loop + QA | Make one end-to-end story interaction and save/load it |
| Performance or bug fix | QA + project case study | Reproduce in the built game, capture evidence, then fix |
| Release | QA + README | Build, run, verify the launch instructions and captures |

## Completion standard

The result is ready to hand off only when a new player can launch it from the README, start a fresh session, finish the intended slice without editor intervention, open each promised UI panel, and see correct state after save/load. Record the tested build, controls, known limits, and evidence in the project’s release note.
