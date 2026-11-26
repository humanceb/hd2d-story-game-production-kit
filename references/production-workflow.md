# Production workflow

## 1. Establish the promise

Write a one-sentence player promise and a one-session promise. The session promise names where the player starts, what they discover, what challenge they face, and what changes after they finish it.

## 2. Plan the playable map

Make a top-down layout with player spawn, first landmark, key interaction, safe rest point, challenge space, reward space, exit/conclusion, and visible future routes. Give every district a purpose. Use roads and paths to connect destinations, not to fill empty space.

For towns, establish a hierarchy: main street, secondary connector, local access, service path, public space. Place shops on traffic routes, residences on quieter edges, workshops beside service access, and landmarks at visible decision points.

## 3. Graybox the route

Implement movement, collision, camera, doors/interior transitions, interactable targeting, quest state, and a minimum HUD. Play the route before commissioning detailed art.

## 4. Turn the route into a visual world

Work from large to small: ground/elevation/light; building masses and landmarks; functional details; narrative details; atmosphere. Every detail must guide, explain, reward observation, or support the world’s function.

## 5. Build connected systems

For every system, identify trigger → player action → feedback → state change → saved state. A quest menu without a completable quest, or combat without a reward/gate, is unfinished.

## 6. Validate continuously

After every material change: build, run the standalone version, visit the altered scene, capture the frame, and fix the highest-impact defect.

## 7. Package honestly

Provide a launch path, controls, tested build date, known limitations, and screenshots for title, exploration, interaction, challenge, reward, and menus. Do not call a vertical slice a full campaign.
