# M-1798 case study

This records lessons from the Motopunk prototype; it is not a lore or asset template for another game.

- Plan city blocks and routes before placing buildings. A beautiful house in a purposeless location makes a town feel random.
- Use independent interior spaces for rooms when an exterior cutaway would create camera or collision problems.
- Keep 2D character weapons embedded in animation frames; use a separately modelled world pickup when the weapon drops.
- Make boss attacks readable through idle → wind-up → strike → recovery/vulnerability. A boss sprite can be visually 2D while collision and navigation stay simple 3D.
- Do not stretch UI. Use appropriate generated sizes or top/middle/bottom segments for resizable panels.
- Let roads, roofs, curbs, bridges, and props share a camera/perspective system.
- A full automated run through the standalone build exposes integration defects that editor-only checks miss.
- Seeded citizens and bounded active populations allow a richer town without every NPC running heavy logic all the time.
