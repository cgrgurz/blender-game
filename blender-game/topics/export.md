# Export and naming
Platform-specific rules are in `platforms.md`. This list applies to all of them.

## Which format
| Format | When | Note |
|---|---|---|
| glTF / GLB | Web, Godot and any platform that supports it | Carries PBR materials, skeleton and animation |
| FBX | Unreal, Unity, Roblox | Carries skeleton and animation, materials are usually rebuilt in the engine |
| OBJ | Static, simple models or a last resort | No skeleton, animation or shape keys |

## Naming
- If the project has a convention, follow it. If not, use the one below.
- In file, object, bone and material names use only English letters, digits and underscores. Accented letters, spaces and dots cause trouble in some engines.

| Type | Example |
|---|---|
| Static model | `SM_chair` |
| Rigged model | `SK_villager` |
| Part | `SM_chair_leg_01` |
| Material | `M_wood` |
| Texture | `T_wood_basecolor`, `T_wood_normal`, `T_wood_orm` |
| Animation | `A_villager_walk` |
| Simpler copy | `SM_chair_LOD1` |

- Collision model names depend on the engine (e.g. Unreal `UCX_`, Godot `-col`). Check the documentation.
- Write left and right the same way everywhere: `_l`, `_r`.

## Before exporting
1. **Make a copy.** Do the following on an export copy, not in the original file.
2. Run `scripts/check.py` (see `self-check.md`).
3. Scale 1, rotation 0. On rigged models apply mesh and skeleton together, before animation.
4. Pivot in the right place, model centered.
5. Normals face outward, no negative scale.
6. Mirror, bevel and array are applied, or get applied on export. If there are shape keys, try applying modifiers on a copy first.
7. No empty material slots, unused bones, hidden objects, cameras or lights.
8. Export only the selected objects.
9. Check unit and orientation. Up is Z in Blender and Y in glTF. The exporter converts this, so do not tilt the model by hand.
10. Turn off the extra end bones the exporter adds (leaf bones) if you do not need them.

## After exporting
1. Import the file back into an empty Blender scene. Compare object, triangle, bone, material and shape key counts with the original.
2. Bring it into the engine: are size, orientation, ground, pivot, materials and animation right?
3. Do not patch the problem by hand in the engine. Fix it in Blender or in the export settings and export again.

| What you see | Check this first |
|---|---|
| Giant or tiny | Unit and unapplied scale |
| Lying on its side | Export axis and unapplied rotation |
| Inside visible, faces missing | Flipped normals, negative scale |
| Light falls the wrong way | Green channel of the normal map |
| Faceted shading | Smooth shading and the normals export setting |
| Falls apart when bent | Missing weights, bone limit, different bind pose |
| Gray or colorless | Procedural material, missing texture path |

## Before you finish
- [ ] Re-import test done, counts match
- [ ] Names are tidy, with no accented letters or spaces
