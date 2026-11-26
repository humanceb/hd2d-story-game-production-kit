# Packaging the King's Gambit demo

A delivery is one validated build folder, its `_Data` and QA frames, a written record, and hashes — not a source tree, not an editor scene, not a folder of loose screenshots.

## Build and ship

1. Close the running copy. Two Unity players on the same save file make every later result meaningless.
2. Build into a **new** named folder under `Builds\` — the practice name is `<Theme><Pass>`, e.g. `KingsGambitDevelopment`, `KingsGambitCombat`. Never rebuild over a folder that already passed QA.
3. Run the build through `Motopunk1749.exe`. There is **no launcher and no `CURRENT_BUILD.txt`** in this project, so "repointing" means either documenting the new folder or adding those two files deliberately — not editing a selector that does not exist.
4. If a launcher is added, it must be `START MOTOPUNK.cmd` at the root (the name the design docs already promise), with a one-line `Launchers\CURRENT_BUILD.txt` pointing at one exe. Never introduce a silent fallback to an older build.
5. Record the build result from `dev\WINDOWS_BUILD_REPORT.txt` verbatim: `Result: Succeeded`, `Errors: 0`, **`Warnings: 1`** (`CS0414` unused `trainingSignature`, `CampaignCombat.cs(9,139)`), `Size: 336878257`, `Time: 00:00:27.6287581`, output path. A build report is not a QA report, and a warning is not zero just because the build runs. Its `Size` field need not equal a later folder measurement — state which one you counted.

## What ships

- The whole `Builds\KingsGambitDevelopment\` folder: `Motopunk1749.exe`, `Motopunk1749_Data`, `UnityPlayer.dll`, `UnityCrashHandler64.exe`, `MonoBleedingEdge`, and the `QA` folder.
- Exclude `_BurstDebugInformation_DoNotShip`, `Player.log`, crash dumps, and editor caches.
- The exe is 666,624 bytes; the build report says 336,878,257 bytes and a folder measurement is 336,825,337 bytes. Copying only the exe produces a game that cannot start.

## The release record has to be written by hand here

`Tools\Campaign\write_release_report.py` was written for the previous slice and cannot run in this project (see `qa-and-evidence.md`). Until a new collector exists:

- Write `dev\KINGS_GAMBIT_RELEASE_NOTE.md` with: build folder, date, the six report counts as read at a stated time with SHA-256 (latest: 35 / 60 / 109 / 60 / 74 / 8; 0 `FAIL`), the build warning (`CS0414`), the performance `DETAIL` line verbatim, the controls as printed on screen, and what is still unfinished.
- Hash the shipped set with `scripts\release_gate.py`: exe, `Motopunk1749_Data\Managed\Assembly-CSharp.dll`, the six report files, and the story JSONs that the build reads. Store as `dev\KINGS_GAMBIT_MANIFEST.json` with path, bytes, sha256.
- Never let a note say "all checks pass" without the read time and hash: the QA file is rewritten by test runs, and one earlier read had a save/load `FAIL`. The build carries one warning; state both, or state neither.

## Handover checklist

- Launch from the build folder; **New Game**, **Continue**, and **Settings** all work; starting over asks for confirmation.
- Creation: twelve points allocate, Next unlocks only when spent, five scenarios reach review, attributes persist into the campaign.
- One full weapon loop: doorway → Keeper → case → receive → Resolve; then land one ordinary strike with that weapon.
- Saves restore equipment, signature, checks, discoveries, and relationship prose — latest report passes, an earlier read failed, so re-run and quote the fresh tail.
- HUD shows real HP/stamina in exteriors and interiors; `C`, `K`, `J`, `I`, `G` all open and close.
- Say demo, not campaign; name the thirty-minute target and the unbuilt regions.

## Counterexamples

| What someone does | What breaks | Do instead |
|---|---|---|
| Rebuilds into `KingsGambitDevelopment` | The passing build is half-overwritten and rollback is gone | New folder per validated state |
| Copies only `Motopunk1749.exe` | No `_Data`; blank or crashing window | Ship the folder |
| Runs the inherited report writer | Fails on missing specs and README | Write the note and manifest |
| Adds `START MOTOPUNK.cmd` that guesses a build | Silent fallback hides a broken build | One explicit `CURRENT_BUILD.txt` |
| Deletes an old `Builds` folder for space | No git; rollback lost | Keep it, or archive outside `Builds` |
| Ships with `Player.log` and crash dumps | Leaks session detail, bloats the package | Exclude before hashing |
