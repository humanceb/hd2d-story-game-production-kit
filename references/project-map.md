# M-1798 project map — MOTOPUNK 1749, The King's Gambit

Verified on this machine on 2026-11-21. Paths contain spaces; quote them in PowerShell. Re-check before acting.

## The working project

| Item | Value |
|---|---|
| Project root | `C:\Users\joeyc\Desktop\THE QUALITY CREATIONS OF MY DEAR CODEX\MOTOPUNK-1749-KINGS-GAMBIT` |
| Engine | Unity `2022.3.62f3c1` (`ProjectSettings\ProjectVersion.txt`); open with that exact version |
| Build | `Builds\KingsGambitDevelopment\Motopunk1749.exe` (666,624 B) plus `Motopunk1749_Data`; folder measured 336,825,337 bytes on 2026-11-21 |
| Build report | `dev\WINDOWS_BUILD_REPORT.txt`: `Result: Succeeded`, `Errors: 0`, **`Warnings: 1`** — `CS0414` unused `CopperLaneRuntime.trainingSignature` at `Assets\Scripts\CopperLane\CampaignCombat.cs(9,139)`; `Size: 336878257`; `Time: 00:00:27.6287581` |
| Scenes | `Main.unity`, `CopperLane.unity`, `BellweatherAtlas.unity`, `CityGenerator.unity`, `UrbanBlockPrototype.unity` |
| Launcher | **None.** No `START MOTOPUNK.cmd`, no `Launchers\`, no `CURRENT_BUILD.txt`; run the exe from `Builds\KingsGambitDevelopment` |
| Root docs | **None.** No `README.md`, no `START HERE.md`; the design documents still tell the player to run `START MOTOPUNK.cmd` |
| Version control | No git in this copy, in `MOTOPUNK-1798`, or in the original under `THE GREAT CAR GAME ONE` |

## Three labels, one project

- Folder: `MOTOPUNK-1749-KINGS-GAMBIT`. Commission title: **MOTOPUNK 1749 — The King's Gambit** (v4.2). Executable: `Motopunk1749.exe`. Skill id: `m-1798`.
- Do not rename the exe, its `_Data` folder, or the project folder to "fix" the numbering. The build, any saved paths, and the manifests reference them.
- `MOTOPUNK-1798` is the **previous** tabletop-campaign deliverable (its own `Builds\TabletopCampaignRelease`, its own launchers and report). Its rules and evidence do not apply here.
- `MOTOPUNK-ART OF DRIVING` is a separate top-down driving proof with sprite cars and no 3D bodies. Never merge it into this project.

## Where the project keeps its knowledge

| Purpose | Path |
|---|---|
| Master commission (story, systems, production script) | `Design\MASTER_DEVELOPMENT_COMMISSION_V4_2.txt` (88 KB) |
| Story bible and chapter plan | `Design\StoryAtlas\STORY_BIBLE.md`, `CH01_THE_ENGINE_THAT_SHOULDNT_EXIST.md`, `USER_STORY_COMMISSION.md` |
| Playable scope and controls | `Design\StoryAtlas\PLAYABLE_CONTENT_AND_CONTROLS.md` |
| Production workflow and delivery | `Design\StoryAtlas\WORKFLOW_AND_DELIVERY.md` |
| Campaign workflow | `Design\Campaign\WORKFLOW.md`; `DETERMINISTIC_ALGORITHMS.md`; `CITIZEN_PLACEMENT_OVERRIDES.json` |
| Asset briefs and provenance | `Design\Campaign\ASSET_PROMPTS.md`, `PROP_PRODUCTION_BRIEF.md`; `Assets\Art\ASSET_CREDITS.md` |
| Art direction references | `Assets\Art\References\Motopunk_1749_First_Demo_Guidelines_v1.md`, `..._Reference_Review_and_Dev_Plan_v1.md` |
| Runtime data | `Assets\Resources\StoryAtlas\*.json` (citizens, map, adventure kit, interiors, environment); `Assets\Resources\CopperLane\*.json` (street/road/factory kits) |
| Generators | `Tools\*.py` (`author_story_atlas.py`, `build_story_map_blender.py`, `build_campaign_props.py`, `prepare_atlas.py`, …) |
| Release tooling | `Tools\Campaign\write_release_report.py` — inherited and **incompatible**, see `qa-and-evidence.md` |

## Controls as the build prints them

The in-game strip reads: `WASD / Arrows move · Shift run · E use · C sheet · K journal · J tasks · I items · G guide · F5 save · Esc menu`.

- In the servo encounter the strip changes to: `WASD move · E use · Space strike · Ctrl guard · Q step · F maneuver · C sheet · I items · Esc menu`. `Tasks [J]`, `Journal [K]`, and `G guide` are absent there, so do not promise them mid-fight.
- `E` also finishes a typed dialogue line and advances it; number keys select dialogue choices; `1`, `2`, `3` rotate the latch's three rings and `Enter` attempts release.
- `F11` fullscreen and `F6` title appear in `PLAYABLE_CONTENT_AND_CONTROLS.md` but not in the strip; verify on screen before quoting them.
- `PLAYABLE_CONTENT_AND_CONTROLS.md` omits `C sheet` and `K journal`; the build shows both. The build wins. Record the drift instead of quietly following either side.

## Numbers worth knowing

- Six legendary weapons, each with ten fixture assertions: Qin King's Blade, Green Dragon Crescent Blade, Fangtian Halberd, Serpent Spear, Ruyi Jingu Bang, Fire-Tipped Spear.
- Fate creation: six attributes, 72 points, five scenarios, review page; the interface opens with twelve points to allocate and unlocks Next only when they are spent.
- Resolve attunement DC 15; four committed story checks are `Presence`, `Resolve`, `Insight`, `Engineering`.
- Population register: 300 profiles, bounded active cast nearby (the previous campaign recorded 16 active; re-measure in this build rather than quoting it).
- QA: latest read 346 `PASS` lines, 0 `FAIL` (the same packaged report earlier showed a save/load `FAIL`; re-read and record the hash). Build: 0 errors, 1 warning.
- Performance sample: 1280×720, 599 warmed frames, mean 16.70 ms, p95 16.67 ms, worst 35.79 ms, offscreen with editor and browser host closed.

## Counterexamples

| What someone does | What breaks | Do instead |
|---|---|---|
| Follows `START MOTOPUNK.cmd` from the design docs | Nothing launches; the file does not exist here | Run `Motopunk1749.exe` from the build folder |
| Renames the exe or folder to match 1798 | `_Data` lookup, saved paths, and any launcher break | Keep the names; treat path + exe as identity |
| Applies the old tabletop report's rules | Nine specs that do not exist here; a README that does not exist | Use this project's six reports |
| Merges the driving proof project | Sprite top-down art meets 3D bodies and a different camera contract | Keep them separate unless asked |
| Treats the `PLAYABLE_CONTENT_AND_CONTROLS` key list as complete | Misses `C` and `K` | Trust the on-screen strip, note the drift |
