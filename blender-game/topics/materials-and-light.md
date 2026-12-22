# Materials and light
Goal: fabric, leather, wood, metal, skin and hair are clearly distinct, and none of them shines like a plastic toy.

## Starting values (Principled BSDF)
| Surface | Roughness | Metallic | Note |
|---|---|---|---|
| Cotton, wool | 0.8-0.95 | 0 | Slight sheen on wool |
| Silk, satin | 0.3-0.5 | 0 | Highlights stretch along the folds (anisotropic) |
| Matte leather | 0.55-0.75 | 0 | Shinier on folds and touched areas |
| Polished leather | 0.3-0.5 | 0 | More matte at cracks and stitches |
| Raw wood | 0.65-0.85 | 0 | Grain color and roughness vary together |
| Varnished wood | 0.25-0.45 | 0 | Use coat for the varnish |
| Shiny metal | 0.1-0.3 | 1 | Scratches and fingerprints in the roughness map |
| Old, dull metal | 0.4-0.6 | 1 | Edges shinier |
| Rust, paint on metal, dirt | 0.7-0.9 | 0 | Not metal, separate it with a map |
| Skin | 0.4-0.55 | 0 | Details in `skin.md` |
| Hair, beard, fur | 0.35-0.6 | 0 | Highlights stretch across the strands' flow (anisotropic) |
| Stone, earth, plaster | 0.75-0.95 | 0 | Darker and shinier when wet |
| Glass, glazed ceramic | 0.02-0.2 | 0 | Transmission for glass |

These are starting numbers. Decide by the reference and the image.

## Balancing the four settings
- **Base Color:** The surface's color without light. Do not paint in shadows or highlights. Avoid pure black and pure white on non-metals.
- **Roughness:** The most common cause of a plastic look is low, uniform roughness. Vary it with a map.
- **Specular (IOR Level):** Leave at 0.5 on non-metals. To reduce shine, raise roughness instead of lowering this.
- **Metallic:** 0 or 1. In-between values belong only at dirty or painted transitions. On metal the color comes from Base Color: copper is orange, gold is yellow.

## Checking in light
- Before judging a material, set up neutral light: a soft key light, a weak fill and a back light, or a neutral HDRI.
- Do not judge metal in an empty black scene. With nothing to reflect, it looks black.
- Look in at least three lights: neutral, hard side light, dim. If it is good in one and plastic in another, the material is wrong.
- If color looks duller or brighter than it should, check View Transform and exposure before changing the color.
- Do the last comparison in the game's own lighting.

## If it looks plastic, check in order
1. Is roughness low and the same everywhere?
2. Is the color uniform or oversaturated?
3. Is the normal map missing or too strong?
4. Are edges overly soft or razor sharp?
5. Is the light too hard or too bright?

## Before you finish
- [ ] Different materials side by side can be told apart at first glance
- [ ] Tried in three different lights, no plastic-looking surface
- [ ] Metallic is 0 on non-metals
