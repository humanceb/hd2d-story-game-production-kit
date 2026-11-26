# Fate, weapons, checks, and combat

## Fate creation

- Six attributes: `Might`, `Agility`, `Engineering`, `Insight`, `Presence`, `Resolve`. 72 points total.
- The interface opens with twelve points to spend; **Next** unlocks only when that allocation is complete, so an empty or partial screen cannot advance.
- Five scenarios follow, each writing a decision plus its attribute consequences, then a review page. Unanswered scenarios and over-budget scores are rejected; the review must match what the campaign actually loads.
- Creation persists background, attributes, and all five decisions. A test save stays separate from the player's save for the lifetime of the runtime instance.

## The six legendary weapons

| Weapon | Signature | Notes |
|---|---|---|
| Qin King's Blade | Imperial Judgment `[F]` | The authored opening weapon; five-value Keeper offer |
| Green Dragon Crescent Blade | heavy reach | Own guild hall doorway |
| Fangtian Halberd | long-haft pressure | Own hall |
| Serpent Spear | piercing line | Own hall |
| Ruyi Jingu Bang | blunt arc | Own hall |
| Fire-Tipped Spear | fire-tipped thrust | Own hall |

Each weapon is a **physical acquisition chain**, identical in shape: street doorway → separate guild interior → Keeper (five values) → case reachable at arm's length → selection saved at case-open → visible model in the cradle → receive action → Resolve attunement → equipped before the check → one ordinary strike landed on the servo. Ten assertions per weapon, sixty in total.

Creation binds the weapon: each of the six "can win from its compatible choices", and ownership survives serialization and seed changes. The guild presents that character-bound weapon; the case saves the player's chosen value, not a swap among all six.

## Checks

Four committed checks carry the demo: `Presence` (Mira's opening conversation and the case key), `Resolve` (DC 15 attunement), `Insight` (the workshop engine), `Engineering` (the escape lift).

- Show die, modifier, total, and DC. Natural 20 succeeds; natural 1 fails with a bounded complication; otherwise compare `die + modifier` to the DC.
- Commit by check ID. Reopening the panel returns the stored outcome — never a new roll, never a second reward.
- Gear is guaranteed: the key comes from the conversation, the case opens without awarding the blade, and the blade is received before the roll. A natural 1 keeps the blade and routes to the servo awakening.
- Optional loot has its own deterministic stream and cannot alter a story check.

## Combat

- Ordinary strikes are real-time: `Space` (the combat strip prints `Space strike`); no dice. Verify any mouse binding on screen before promising it.
- Guard (`Ctrl`) with correct timing exposes a critical opportunity; dodge (`Q`, printed as `Q step`) costs stamina and grants a short invulnerability; special (`F`) resolves the signature maneuver with a d20.
- A natural 1 on the maneuver adds a cooldown; movement and ordinary attacks stay usable. A natural 20 gives a readable counterattack.
- Bound the servo to its arena, pause dialogue during the encounter, and restore safe ground on defeat.

## World-facing state

- Relationship state is prose ("Mira trusts your care with Orin's work"), never a numeric friendship meter.
- Journal holds discoveries and real roll history; character sheet shows equipment, signature, inventory, and relationship lines.
- Save at durable boundaries: chapter, weapon, abilities, checks, discoveries, relationship flags, ring settings, shortcut state, interior checkpoint.
- Guidance follows the walkable graph at the player's elevation; a doorway transfer invalidates it. Closed gates carry real collision.

## Guidelines and counterexamples

- Write the loop before the content: doorway, Keeper, case, receive, check, strike. A weapon that skips one step is a menu, not a gambit.
- Keep creation and guild consistent: only offer the weapon the character's choices made compatible. A guild that displays all six breaks ownership.
- Keep the five offered values distinct — if two Keeper options lead to the same signature, the choice is decoration.
- Test every check at natural 1, 2, 19, and 20, in both success and failure branches.
- Keep test-only state out of the player's saves, permanently.

| Counterexample | Symptom | Do instead |
|---|---|---|
| Awards the weapon on case-open | The Resolve check becomes cosmetic | Receive first, then attune |
| Re-rolls on panel reopen | Farming; authored tension gone | Store by check ID |
| Natural 1 disarms the player | Dead end in a story-critical beat | Keep the blade; open the servo path |
| Case lets the player take a weapon creation did not unlock | Character ownership is bypassed | Present only the compatible weapon |
| Two Keepers offer the same value | Choice is fake | Distinguish values and consequences |
| Guard window under 0.2 s | Reads as unfair damage | Lengthen the tell, not the damage |
| Relationship meter added "for clarity" | Dialogue becomes a progress bar | Show state through behaviour and prose |
