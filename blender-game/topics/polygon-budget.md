# Polygon budget
Do not memorize a fixed number. Set each model's triangle (tris) budget by its role in the game.

## What to base it on
In order of importance:
1. **How much screen space does it take?** This matters most. An object that is large in reality but always far away needs few triangles. A small one very close to the camera needs more.
2. **Does it move or bend?** Models with bending joints, a moving face or swinging fabric need extra triangles where they bend. A rigid object that rotates or slides as a whole does not.
3. **How much does the player look at it?** Objects the player uses, inspects or sees constantly get more detail.
4. **How many are in the scene at once?** The more there are, the smaller each one's budget.
5. **How complex is the shape?** Flat, angular shapes need few triangles, round and carved ones more.
6. **How powerful is the platform?** On mobile, web and VR stay clearly lower than on PC and console.

## Levels
| Level | Which objects | How triangles are used |
|---|---|---|
| Very low | Far away, in the background, or repeated many times | Silhouette only, the rest in the texture |
| Low | Small, static, passed by | Main shape and a few soft edges |
| Medium | Medium-sized or used by the player | Distinct parts and edges in geometry |
| High | Large, seen up close, the focus of the scene, or with moving parts | Smooth curves, important details in geometry |
| Highest | Main models constantly near the camera that bend like living things | Dense on face, hands and joints, simple elsewhere |

- Keep a visible gap between levels. A low-level object must not use nearly as many triangles as a highest-level model.
- If an object falls between two levels, start with the lower one and increase it if the image is not good enough.

## Finding the number
1. If the user, project or platform gave a limit, use it.
2. If the project has models in a similar role, check their triangle counts and stay close.
3. If neither, check the platform's current documentation and pick a target that suits the role. State the target and the reason in one sentence, and do not wait for approval.

## Where to spend triangles
- On the silhouette, rounded edges and bending areas.
- Not on flat surfaces, hidden sides or parts inside. Delete faces that will never be seen.
- Give small detail (stitches, scratches, pores, small screws) with a normal map.
- Simple test: if removing an edge changes neither the silhouette nor the bending, that edge is unnecessary.

## Checks
- Count triangles with modifiers applied. Check after blockout and after detail. If over target, reduce before texturing.
- Look at the model from the real in-game camera distance. Remove geometry detail you cannot notice from there.
- Prepare LODs for models seen both near and far, or repeated often. Each LOD is about half the previous one, and the switch should not be noticeable.
- Count hair card triangles separately. Systems such as strand hair (e.g. Groom) and Nanite work differently, so check the engine's documentation.

## Before you finish
- [ ] Triangle count fits the model's role and target, and was reported to the user
