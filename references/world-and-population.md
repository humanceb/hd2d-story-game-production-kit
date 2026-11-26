# Bellweather: layout, population, movement

## Place the town by route, not by scatter

Bellweather is an authored 2.5D town: **39 story locations**, a public garden, an eastern approach with maintenance stairs, a lower quay, a civic block, and interiors behind real doorways. Park and terrain rectangles keep their authored dimensions; buildings, stairs, retaining walls, and bridges are native Blender geometry with separate collision roles.

- Street hierarchy: main route, secondary street, local frontage, service yard, and passages that reach something.
- Every doorway transfers to a separate interior scene with its own spawn and return point.
- A gate is either open or closed with real collision; the future marker permits **approach** but never unlocks the tunnel, and the public garden must not be a bypass.
- Guidance chooses waypoints on the walkable graph at the player's elevation. It must not point down through a bridge or across a locked gate.

## Population

- `Assets\Resources\StoryAtlas\BellweatherCitizens.json` holds 300 profiles: stable ID, name, trade, household, goal, manner, clue, visual variant, behaviour type, neighbor and colleague links, seed, memories.
- Positions derive from `hash(seed, stableId)`, never array order: adding profile 301 must not move 1–300.
- A spatial index keeps a bounded active cast near the player; authored story characters stay on their own manager and are never pooled.
- Interiors disable the outdoor cast. The civic register paginates the full roster; Next must change the visible rows.
- Relationship state is prose; the register is a directory, not a friendship score.

## Movement and collision

- Foot point per sprite frame; measured row rectangles; steering-free walking with four directional rows.
- Before a grounded move at a raised edge, probe the feet and a short distance ahead; block only the unsafe component and allow an axis slide.
- Save the last safe point; recovery keeps quest and character state. Never snap onto a roof above the actor.
- Stairs and slopes descend normally; closed gate leaves animate and clear collision rather than teleport the player.

## Validation

Check parcel overlap, entrance approach, road connectivity, support surface, stair continuity, gate collision, NPC overlap, reachable interaction distance, and save recovery. Use the editor overlays while generating, then walk the route in the packaged build — `STORY_MAP_QA.txt` covers 39 locations and connectivity, but not feet or occlusion.

## Counterexamples

| Counterexample | Symptom | Do instead |
|---|---|---|
| Places citizens by array index | Register reshuffles after an insertion; overrides break | Key by stable ID |
| Ignores the elevation in guidance | Arrow points through a bridge or a locked gate | Waypoints on the walkable graph |
| Leaves the garden open past a closed gate | Marker gate bypassed without the unlock | Gate collision plus explicit unlock state |
| Pools a quest NPC into the ambient cast | Quest target vanishes after a scene transition | Separate manager |
| Equal enter and exit radius | Actors pop at the boundary | Hysteresis, at least one cell |
| Judges from the editor view | Feet, seams, and HUD differ in the build | Walk the packaged build |
