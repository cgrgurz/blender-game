# Visual style: low-poly, mid-poly, realistic
Settle the style during preparation and keep it the same for all models in the project. Style decides where detail goes. The triangle budget is in `polygon-budget.md`.

If the user did not name a style, look at the project's models. If there are none, add it to the questions in your single message. If there is no answer, choose mid-poly and say so.

## Differences
| | Low-poly | Mid-poly | Realistic |
|---|---|---|---|
| Silhouette | Angular, corners deliberately visible | Rounded, corners noticeable only very close | Smooth |
| Edges | No bevel or a single one | 1-2 segment bevel on prominent edges | Fine bevel on all important edges |
| Folds, wrinkles | Large masses only | Large folds in geometry, small ones in texture | Large and medium in geometry, fine ones in the normal map |
| Face | Eyes and nose as simple shapes or texture | Eyelids, lips and nose in geometry | All in geometry, pores in maps |
| Fingers | Joined or with few sides | Separate, with visible knuckles | Separate, with detailed nails and knuckles |
| Hair | One solid mass | Large clumps | Hair cards or strands |
| Texture | Flat color or simple gradient | Color variation, light normal and roughness | Full PBR |
| Shading | Flat or plain smooth | Smooth, hard edges split | Smooth plus normal map |

**Stylized** is a choice of form, not a polygon count: proportions are exaggerated, small detail is reduced, shapes are simplified. Both low-poly and mid-poly can be stylized.

## The mid-poly line ("not too little, not too much")
When deciding on a detail, ask in order:
1. Does it change the silhouette? **Geometry.**
2. Is its shadow visible from the game camera? **Geometry.**
3. Does it move, or is it a separate part? **Geometry.**
4. Is it noticeable only up close? **Normal map.**
5. Is it only a color difference? **Base Color.**
6. Is it never noticed? **Do not make it.**

- **In geometry:** protrusions such as handles, belts, collars and buttons, large folds, the mass of brow and nose, gaps between boards.
- **In texture:** stitches, weave, grain, small scratches, pores, fine wrinkles.

Too simple: round parts look angular from the game camera, materials cannot be told apart.
Too detailed: removing an edge goes unnoticed, tiny screws and stitches are modeled, the wireframe is packed with lines.

## Consistency
- Models in the same scene share similar edge softness, texture density, color saturation and exaggeration.
- Do not put realistic photo textures on a low-poly object, or a flat-colored prop next to a realistic character.
- When a new model is done, place it next to the older ones and take a screenshot in the same light.

## Before you finish
- [ ] Next to the project's other models, it looks like it is from the same game
- [ ] Detail is in the right place: silhouette in geometry, fine detail in texture
