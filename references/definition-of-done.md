# Definition of done — King's Gambit areas

A slice is done when each area passes its own test. "It compiles", "the report is green", and "the screenshot looks fine" are preconditions, not completion.

## Title and first play

- `Motopunk1749.exe` from `Builds\KingsGambitDevelopment` opens straight to a title with **New Game**, **Continue**, and **Settings**.
- Continue is disabled or explained with no save; New Game asks before replacing saves; Settings returns to the same title.
- New Game reaches the creation interface without a dead camera beat.

## Fate creation

- Interface opens with twelve points to allocate; Next stays disabled until they are spent.
- All five scenarios reach the review page; back-navigation keeps earlier choices.
- Six attributes and the background persist into the campaign; unanswered scenarios and over-budget scores are rejected.
- Review page shows what the player will actually play, not a preview of a different build.

## Weapon gambit

- Street doorway opens a **separate** guild interior with its own spawn and return.
- Keeper is physically reachable and offers exactly five values; the case is selectable at arm's length.
- Opening the case saves the selection before any reward; the weapon model is visible in the cradle.
- Receive is a physical action, not a menu; the weapon is equipped **before** the Resolve check.
- Resolve DC 15 commits once; natural 1 keeps the blade and opens the servo recovery; natural 20 unlocks the counterattack.
- The weapon lands one ordinary strike on the servo; equipment and signature survive save/load.

## Checks

- `Presence`, `Resolve`, `Insight`, `Engineering` each show die, modifier, total, DC, and outcome.
- Reopening a panel shows the stored result; no re-roll, no second reward.
- Story-critical gear is awarded in the scene, never behind the roll.
- Optional loot is deterministic per seed and cannot influence a story check.

## Combat

- Ordinary strikes work without any d20 resolution.
- Guard timing produces a visible exposed window and a critical opportunity.
- Dodge consumes stamina and grants a bounded invulnerability.
- A natural 1 on a special maneuver adds cooldown; movement and ordinary attacks remain.
- Defeat or escape restores safe ground without erasing story state.

## Exploration and depth

- Closed gates have real collision; the marker permits approach but does not unlock the tunnel.
- Guidance follows walkable waypoints at the player's elevation; doorway transfers invalidate stale guidance.
- Ground probing blocks the unsupported step at raised edges while an axis slide remains available.
- Interiors are separate scenes; the player is visible inside and restored on exit.
- The camera stays fixed and readable through stairs, arches, and the guild doorway.

## UI and HUD

- At 1280×720 nothing clips: task banner, `Character [C]`, `Tasks [J]`, `Journal [K]`, satchel, dialogue.
- **HP/stamina values populate in every scene, including interiors.** An empty frame is a defect, not a style. **Known failure in the current build:** `dev\kings-gambit\GUILD_HALL_REVIEW.png` shows an empty HP/stamina frame, so this area is not done.
- `C`, `K`, `J`, `I`, `G`, `F5`, `Esc` all open and close; Esc closes without consuming a choice.
- Long task lists paginate; Next changes the visible rows.

## Save and continue

**Verification note:** the latest `CAMPAIGN_STANDALONE_QA.txt` read passes save/load, but the same file earlier failed it. Re-run and record the report's time and hash before accepting this area.

- Title → Continue restores chapter, attributes, weapon and signature, committed checks, discoveries, and relationship prose.
- Creation decisions and guild choices survive a restart.
- Re-entering a scene cannot duplicate a reward.
- Automated tests never touch the player's saves.

## Packaging

- `WINDOWS_BUILD_REPORT.txt` says Succeeded with zero errors, and every warning is named and dispositioned. **Current build:** one `CS0414` warning for unused `CopperLaneRuntime.trainingSignature`; fix it or record why it stays.
- Report counts are quoted with their read time and hash; the latest read has 346 `PASS` / 0 `FAIL`, and any earlier failure is recorded as history, not as the current state.
- A release note and a hash manifest exist for the shipped folder; no strong claim is made without them.
- Performance numbers carry resolution and capture conditions.
- Handover says demo, names the thirty-minute scope, and lists unbuilt regions.

## Counterexamples

| Claim | What is actually true | Required instead |
|---|---|---|
| "The build runs" | The exe starts | Walk title → creation → one weapon loop |
| "Creation works" | Attributes save | Next-gate, review, and rejection cases |
| "The weapon is in the game" | A model exists | Doorway → Keeper → case → Resolve → strike |
| "Checks are fine" | One check passed | All four, including natural 1 and 20 |
| "Combat works" | One hit landed | Guard window, dodge, special cooldown |
| "The HUD is fine" | It shows outdoors | Interior frames with real HP/stamina |
| "The gate passes" | Reports exist, but counts change between reads | Run the gate; quote time + hash |
| "The campaign is coming along" | A demo exists | Say demo; list what is missing |
