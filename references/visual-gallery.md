# Reference gallery — eleven frames, what each proves

All frames are 1280×720 JPEGs from the packaged build `Builds\KingsGambitDevelopment\Motopunk1749.exe`, windowed, fixed camera and zoom, captured 2026-11-21. Total 1,774 KB. Frames 01–07 are gameplay; 08–11 are register, journal, victory, and plan evidence.

| File | Frame |
|---|---|
| `01-guild-hall.jpg` | Guild interior, six weapon pedestals, Keeper below, task banner "Find the Keeper in the forgotten guild" |
| `02-case-opening.jpg` | Case interior with the `E` prompt, "Task updated: Use Orin's key on the weapon case" |
| `03-character-sheet.jpg` | Aren · Courier of the Unfinished Atlas, Level 2, equipment and relationships |
| `04-resolve-dice.jpg` | Resolve check against DC 15, "One committed roll · outcomes remain in your journal" |
| `05-inventory.jpg` | Courier satchel: quest items, carried items, "Use linen dressing" |
| `06-market.jpg` | Wide courtyard between Copper Lane and the guild, street furniture and pitched stalls |
| `07-critical-maneuver.jpg` | Servo arena, "NATURAL 20 · Royal breakthrough", combat control strip |
| `08-civic-register.jpg` | "BELLWEATHER CIVIC REGISTER · 300 CITIZENS", six rows, Previous/Close/Next |
| `09-discovery-journal.jpg` | Field journal: six discoveries and three committed rolls with totals and DCs |
| `10-servo-victory.jpg` | "Servo stopped · Level 2 · Measured Cut and Anchor Step ready", HP 24/30, ST 23/24 |
| `11-town-plan.jpg` | Top-down plan of roads, river, quays, walled compounds, and approach spurs |

## What each frame proves — and does not

**01-guild-hall** proves the spatial contract: one room, six occupied pedestals, a visible Keeper, a reachable case, and working `Character [C]`/`Tasks [J]`/`Journal [K]`. It also exposes a defect: **the bottom-left HP/stamina panel is an empty frame with no numbers**, while `02-case-opening` in the same room family shows `HP 24/24 · ST 20/20 · Level 1`. Treat 01 as both reference and bug report. It does not prove the pedestals are individually interactable.

**02-case-opening** proves the case loop's front half: `E` prompt on the case, task banner before/after the update line, and a populated HUD. It does not prove the selection was saved at case-open, nor that the blade is received before the roll — that lives in `WEAPON_FIXTURES_QA.txt`.

**03-character-sheet** proves the sheet's information design: name and rank line, Level 2 / XP 210, Health 24/30 and Stamina 20/24, six attributes with modifiers, equipment "Qin King's Blade · 秦王剑", signature "Imperial Judgment [F]", inventory, and prose relationships. It does **not** prove persistence: the packaged save/load check passed on the latest read but failed earlier, so this sheet is not evidence of a working restore.

**04-resolve-dice** proves the check surface: title, copy that the blade is already owned, DC 15, a single die, and the committed-roll sentence. It does not prove a natural 1 outcome or that reopening returns the same result.

**05-inventory** proves the satchel's grouping (quest items separated from carried items) and a usable item action. It does not prove the "used" key cannot be reused.

**06-market** proves wide-frame composition, road and plaza materials, and that ambient citizens appear in the streets. It does **not** prove population density: only three figures are visible. Density claims need the register and the active-cast measurement, not this frame.

**07-critical-maneuver** proves combat feedback and the combat-specific control strip, which drops `J`, `K`, and `G`. It does not prove guard timing fairness or that the servo stays inside its arena.

**08-civic-register** proves the register's pagination surface: a 300-name claim, six visible rows with trade and met state, and three page controls. It does not prove every page changes rows; that needs a Next-press test.

**09-discovery-journal** proves the journal records real arithmetic: `Presence d20 20 + 1 = 21 / DC 12 · natural 20`, `Resolve d20 11 + 2 = 13 / DC 15 · setback`, `Insight d20 18 + 1 = 19 / DC 12 · success`, plus six discoveries. It also shows a Resolve **setback**, useful for failure-branch study. It does not prove these lines persist across a reload.

**10-servo-victory** proves the combat scene's HUD is populated and progression fires: HP 24/30, ST 23/24, Level 2, "Measured Cut and Anchor Step ready", task "Repair the escape lift's damaged regulator". This is the direct counter-frame to 01's empty bar. It does not prove the abilities are usable or that the lift then works.

**11-town-plan** proves the town was planned as road, river, quay, compound, and approach — useful when judging layout. It is a plan render, not the player camera, and its blank areas are not "empty level space"; check `STORY_MAP_QA` and walk the route.

## How to use and refresh

- Prefer these frames as the visual contract: same camera, same HUD, same keys.
- When UI or controls change, regenerate all eleven, keep the numbering, update the byte total, and state the date. A stale frame that contradicts the build is a defect.
- Keep each JPEG under ~300 KB and the set under ~2 MB. No frame may be reused to prove a different claim than its caption.

## Counterexamples

| Counterexample | Why it fails |
|---|---|
| Caption says "populated market" over 06 | Three figures; the frame disproves the claim |
| Uses 01 as proof of a correct HUD | The empty bar is visible |
| Uses 10 to claim save/load works | It shows state in-session, not after reload |
| Cites 04 as proof of one-roll commitment | The screen shows the offer, not the stored result |
| Ships frames from before a UI change | Testers compare against a game that no longer exists |
| Renames files `screen1.jpg`… | Order and claim are lost |
| Crops away the control strip | The frame can no longer prove the keys |
