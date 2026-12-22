# Scale and pivot
A model must not enter the game giant or tiny, or rotate around the wrong point. Set this at the start, not at the end.

## Scale
- Work in real dimensions: Metric in Blender, Unit Scale 1.0, 1 unit = 1 meter.
- To be sure, put a simple 1.75 m human reference in the scene and remove it when exporting.
- All models in the same game use the same scale.
- Apply scale before export: it should read 1, 1, 1 in Object Mode. Leave no negative scale, and check normals after applying.
- On rigged or animated models, apply scale before rigging and animating. Applying it later can break the animation, so back up first.
- If the size is wrong in the game, do not resize the object by hand. Fix the unit in the export or import settings.

## Pivot (called Origin in Blender)
Rule: the pivot is the point where the object rotates, stands or is held in the game.
- Furniture and props standing on the floor: center of the base, at floor level.
- Characters and animals: between the feet, at floor level. The rig's root bone goes there too.
- Doors, windows, chest lids: the hinge line.
- Wheels, gears, pulleys: the exact center of the rotation axis.
- Levers and switches: the attachment point.
- Handheld items (tool, weapon, container): the grip.
- Wall-mounted items: center of the back face touching the wall.
- Items hanging from the ceiling: the hanging point.
- Modular pieces (wall, floor): always the same corner, snapped to the grid.
- Make every separately moving part its own object with its own pivot (e.g. a door and its frame).
- When exporting a single model, bring the pivot to the world origin (0, 0, 0). For a multi-part model, center the main object and keep the parts' relative positions.

## Checks
- Write out the dimensions in meters and compare them with the real ones.
- Rotate each moving part 90 degrees around its pivot, look, then undo.
- In the game, place it next to the character: is the size right, does it touch the ground, does it rotate around the right point?

## Before you finish
- [ ] Real dimensions, scale 1, 1, 1 and pivot in the right place
