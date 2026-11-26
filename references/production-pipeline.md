# Production pipeline for The King's Gambit demo

## Preserve, then extend

The playable target is a **thirty-minute demo**, not a campaign: title → fate creation → bedroom → Copper Lane → Bellweather rooms → one guild-hall weapon → servo encounter → engineering escape → departure hook. Preserve that route. Do not regenerate Bellweather to fix one block, and do not replace the project with a tutorial base.

Work from the packaged build `Builds\KingsGambitDevelopment\Motopunk1749.exe` (with its `Motopunk1749_Data` sibling) and the `Main`/`CopperLane`/`BellweatherAtlas` scenes. There is no launcher; invoking one is the most common way to "lose" a working build.

## Dependency order

1. **Input and scale** — actor height, camera plane, ground plane, collision, walkable layers; keep `WASD / Arrows · Shift · E · C · K · J · I · G · F5 · Esc` working.
2. **Route and doors** — street, guild doorway, interior spawn, return point, gate collision, elevation changes. Walk it before adding content.
3. **Task state** — one objective at a time; banner copy and "Task updated" line must match the step actually reached.
4. **Fate creation** — twelve points, five scenarios, review; Next gated, invalid submissions rejected; persist on confirm.
5. **Saved flags and checks** — story rewards guaranteed, four checks committed by ID, optional loot on its own stream.
6. **UI** — sheet, tasks, journal, satchel, dialogue, pause, settings; populate HP/stamina in every scene, interiors included.
7. **Art** — authored meshes and materials, sprite rows and foot offsets, citizen variants, lighting, composition.
8. **Combat** — ordinary strikes real-time, guard/dodge, one signature on `F`; weapon must land a real hit on the servo.
9. **Save/load** — checkpoint, reload, return to title, continue.
10. **Package** — build, run the exe, capture frames, write the note.

Each step must leave the build launching. When a step needs risky work, copy the folder first: there is no git.

## Iteration, evidence, handoff

Inspect the packaged build at the eight checkpoints: title, creation review, first street, first guild doorway, case-open, Resolve roll, servo wind-up, departure. Record each defect as trigger / expected / actual / likely system / severity, then fix blockers before readability.

Reports belong in `dev\` (design and fixture QA) or `Builds\KingsGambitDevelopment\QA\` (packaged). Handoff has five parts: how to launch (exe path), what can be completed, controls as the build prints them, checks that actually ran with counts, and what remains planned. Never call thirty minutes a campaign.

## Guidelines and counterexamples

- Timebox the first pass to one closed loop; cut content, not correctness.
- Repair at block level; regenerate a district only when the road graph changed.
- Write acceptance criteria first; they are the only defence against scope drift.
- Capture frames from the build you are shipping, not the editor.

| Counterexample | Symptom | Do instead |
|---|---|---|
| Adds a second district before the loop ends | Two half-working areas, no ending | Close one loop |
| Tests in the editor at 4K | Player meets different HUD scale and input | Windowed 1280×720 build |
| Points the docs at `START MOTOPUNK.cmd` | Nothing launches | Exe path in every note |
| Deletes `write_release_report.py` specs to pass | Green report describing another project | Write this project's own gate |
| Ships without a departure hook | Tester cannot say what they finished | Author the ending beat |
| Ships a "campaign" claim | Forty hours implied, thirty minutes delivered | Say demo, give the measured scope |
