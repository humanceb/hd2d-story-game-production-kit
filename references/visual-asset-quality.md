# Art direction, meshes, and frame checks

## Establish the style system

Fix camera azimuth and elevation, sprite orientation, world-unit scale, target pixel density, light direction, shadow softness, palette, material roughness, silhouette language, and background depth before producing volume. Judge new pieces beside the starter kit in the real camera: a detailed asset that does not read at chase distance fails.

Bellweather's look: exaggerated medieval HD-2D Motopunk — native 3D streets and classical buildings, original light-voxel material atlases, 2D directional characters and trees, small illustrated planes for notices and instrument panels.

## Blender production

- Units in metres; centred pivots; separate objects for moving pieces (gate leaves, calibration rings, switch paddles, lift platform) with named pivots and clearance.
- Mechanical parts need support, connection, guard, and access. Example: the escape lift's crank, ratchet, and platform remain separate exactly so the manual repair reads.
- Keep prop meshes at native unit scale; `dev\campaign-rpg\BLENDER_CAMPAIGN_QA.json` records `all_unit_scale: true`, `degenerate_uv_triangles: 0`, `packed_textures: true`, and per-model counts (QinKingsBlade 108, the six weapons 108–144, servo 108+36, lift 144+120). It does **not** check modelling quality or that every material slot is filled — inspect those yourself.

## Textures and sprites

- Atlas rows have uneven gutters: measure per-row rectangles and foot offsets; never assume a uniform grid.
- Preserve source pixels; alpha edges inspected on a matte and in engine to catch white fringe.
- Road kits: centre/edge/corner/junction pieces with matching footprint and pivot, so collision never moves when the visual changes.
- Generate prompts with material, palette, projection, density, wear, and exclusions; keep provenance in `Design\Campaign\ASSET_PROMPTS.md`.

## Depth, lighting, composition

Layer foreground, gameplay, architecture, skyline, sky. Keep cutaways reversible and test leaving and re-entering. Warm practical lamps, restrained volumetrics, and readable silhouette separation beat extra props.

## Frame sets for this project

- `dev\campaign-rpg\` — eight storytelling frames: case-open, Resolve dice, character sheet, discovery journal, inventory, campaign tasks, critical maneuver, restored campaign.
- `dev\story-atlas\` — ten route frames plus two Tesaro detail frames.
- `dev\kings-gambit\GUILD_HALL_REVIEW.png` — guild interior with six pedestals.
- `Builds\KingsGambitDevelopment\QA\` — thirteen packaged frames including four dice screens, the contact register, populated market, lift victory, and task journal.

Capture rules: windowed 1280×720, fixed camera and zoom, no time-of-day change, HUD visible for UI checks. Name files `<nn>-<subject>.jpg` in route order and state the capture date in the note. Regenerate the set after any UI, control, or title change; a frame that contradicts the build is worse than none.

## Regression pass

Hold camera, player position, and time of day fixed; then check, in order:

1. **Feet** — sprite baseline meets the surface; no hover, no sunk feet, no neighbor fragments.
2. **Facing** — correct directional row after a turn; no stale frame persisting.
3. **Structure** — roof completeness, wall seams, curbs, terrain transitions, no z-fighting.
4. **Depth** — cutaway restores fully; player visible inside; distant skyline at the right elevation.
5. **Atlas** — no white fringe, consistent texture direction across a family.
6. **UI** — task banner, button column, HUD values, and dialogue inside 1280×720 with no clipping. An empty HP/stamina frame in an interior is a defect.

## Counterexamples

| What you see | What it is | Fix |
|---|---|---|
| Empty HP/stamina frame in the guild hall | HUD not initialised for that scene | Populate from player state on scene load |
| Feet sink only in two directions | Uneven row bounds; per-frame pivots | Measured per-row rectangles |
| Gate opens visually but still blocks | Collision not cleared with the animation | Drive collision from the animation state |
| Pale halo around cutouts | White fringe or premultiplied import | Inspect on a matte, fix import flags |
| Task text clipped at the right edge | Panel stretched past its cap | Paginate, never scale |
| Wide frame called "feet check" | Feet are invisible at that range | Close frame for feet, wide for depth |
| Frames dated before the build | Evidence for another build | Regenerate, date the set |
