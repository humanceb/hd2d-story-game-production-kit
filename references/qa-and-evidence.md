# QA and evidence

## Visual pass

Capture title, first playable view, densest world view, conversation, menu, combat telegraph, reward, and interior transition. Check for stretched/cropped art, inconsistent perspective, floating/overlapping geometry, unreadable UI, empty unplanned ground, and camera framing that hides interaction.

## Playable pass

Run the built executable and complete the normal route. Verify new game, movement, camera, collision, interaction, the main challenge, reward, promised UI, save/load, and restart/title flow.

## Performance pass

Measure in the densest representative area at target resolution. Record average/high-percentile frame time, active actor count, and the cost of particles/shadows. Fix repeated expensive work, unbounded NPC updates, and excess geometry before reducing visual standards.

## Release evidence

Keep a dated text file containing build result, warnings/errors, executable path, test route, screenshots, timing, controls, and known limits. Only claim tests actually run.
