# UVs and texture preparation
Goal: textures do not slide or stretch, seams do not show, and everything looks clean in the engine.

## Unwrapping
- Put seams where they are not seen: inner faces, undersides, under the arm, under hair, where parts join. Never through the middle of the face.
- Unwrap a cylinder with one lengthwise seam, a box along its edges.
- Apply a checker texture. Squares should be square everywhere and about the same size.
- Keep pixel density even across a model. Deliberately give more to areas seen up close, such as the face, and less to undersides.
- Identical parts can be stacked. Do not stack where there is writing, stains or a one-way pattern, because they will look mirrored or repeated.
- Leave space between islands: at least 4-8 pixels on a 1024 texture, 8-16 on 2048. Otherwise seam lines show from a distance.

## Tiling textures (fabric weave, carpet pattern, wood grain)
- The texture must join perfectly on all four sides. Tile it 3x3, look from a distance and clean up any spot that stands out.
- Set the scale from reality: thread, grain and motif at their true size.
- **Direction matters:** Weave follows the cut of the fabric piece, grain follows the length of the board, pattern follows the direction of the object.
- For pieces with a border and central motif, such as carpets, do not tile the pattern. Keep the whole design in one texture and add only the fine weave on top as a tiling detail.
- To hide repetition, add large, subtle color variation on top.

## Atlas or tiling?
- **One unique model:** Its own texture.
- **Many small items seen together:** A shared atlas and one material. This lowers draw calls.
- **Walls, floors, large fabric:** A tiling texture. Do not put it in an atlas, because a region of an atlas does not tile cleanly.
- Keep the number of materials low. Each material is a separate draw call.

## Baking
1. The low-detail model's UVs are finished and do not overlap. Move stacked copies exactly one unit outside the UV area while baking.
2. Scale is applied and normals face outward.
3. Triangulate the mesh before baking and export it to the game with the same triangles. Otherwise diagonal shading appears in the normal map.
4. Split hard edges with a UV seam.
5. When baking high to low, adjust the cage or extrusion. If there are holes, increase it. If another part leaves a mark, decrease it or bake the parts separately.
6. Do not bake light and shadow into Base Color. Take only the color contribution. Exception: unlit styles.
7. Set the margin to match the spacing between UV islands.

- Base Color is sRGB. All other maps are Non-Color.
- Roughness, metallic and AO can be packed into one texture's channels. Learn the channel order from the platform.
- Choose texture size by size on screen, and usually use powers of two. Do not make needless 4K textures.
- If the engine precomputes lighting (lightmaps), a second, non-overlapping UV channel may be needed.

## Before you finish
- [ ] No stretching on the checker texture
- [ ] Tiling textures show no seam or direction errors
- [ ] The bake was tried on a new material, with no stains or diagonal shading
- [ ] The maps' color spaces are right
