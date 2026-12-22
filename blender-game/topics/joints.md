# Joints of living things (humans, animals, creatures)
Goal: a bent joint must not shrink, collapse or look like a kinked hose. Skip this file for models that will not move.

## Edge structure (topology)
- Build the surface from quads. Keep triangles and points where five edges meet out of bending areas. Move them to flat places that move little.
- Edge loops wrap around the limb like rings, perpendicular to the bone. On the surface they follow the muscle flow.
- Every hinge-like joint needs at least three loops: one on the joint, one above, one below. Use 5-7 on models seen up close.
- Loops are dense at joints and sparse between them.
- On the outside (elbow tip, kneecap) the surface stretches, so leave enough edges there. On the inside it folds, so space edges far enough apart that they do not overlap.
- Do not rig a voxel remesh, sculpt or AI-generated mesh directly. Retopologize first.

## Areas that crease and fold
- **Baggy trousers, loose pants, shirts:** Loops wrap the leg and arm, and edges also run along the ridge of large folds. Tighten loops at the knee, elbow, groin and waist, and leave extra edges where loose fabric sags.
- **Around the mouth and eyes:** Use concentric loops. Tighten edges at the lip and eye corners so they do not look torn when opened.
- **Where triangles go:** Places that bend little or are hidden, such as below the armpit, the scalp under hair, or the sole. If you must reduce loops, do it midway between two joints, not at a joint.
- **Quad diagonals:** The game engine splits every quad in two. In bending areas the diagonals should follow the fold. Triangulate the export copy and check it while bent.
- **Cuts:** Split clothing at its real seams (sleeve, side, collar, waist). Both the UV seam and the loop flow fit there.

## By joint
- **Elbow and knee:** Bend one way. Keep the bony point on the outside and a clean crease on the inside.
- **Shoulder:** The hardest joint. Loops flow from around the arm into the chest and back, with enough surface in the armpit. Add a collarbone so the shoulder rises with the arm.
- **Hip:** Loops wrap the top of the leg at an angle, from the groin up to the side of the hip. When the leg lifts forward the groin must not cave in and the buttock keeps its volume.
- **Wrist and forearm:** The wrist must not twist like a candy wrapper when the forearm rotates. Spread the rotation along the forearm, adding a helper twist bone if needed.
- **Fingers:** At least three loops per knuckle. Knuckles protrude on top and fold underneath.
- **Neck and spine:** Must not break at a single point. Spread the bend over several bones and evenly spaced loops.
- **Foot:** Ankle and toe base bend separately so the heel can lift when walking.
- **Jaw:** The pivot is just in front of the ear. Wrap the mouth in loops, and do not forget the inside of the mouth.

## Animals and creatures
- Do not apply a human skeleton to an animal as is. Look at the species' real skeleton.
- On many four-legged animals, what looks like a backward knee on the hind leg is the ankle. The real knee is higher, near the body.
- On the front leg the shoulder blade slides over the body. Give it its own bone so the walk is not stiff.
- Use evenly spaced loops and a bone chain for tails, tentacles and long necks.
- On wings and membranes, edges follow the fold direction.
- For imaginary creatures, pick a real animal as the model for each joint.

## Bone placement
- The bone's pivot sits in the middle of the limb, where the real joint is. Align it with the joint loop.
- Leave elbows and knees very slightly bent in the bind pose so IK bends the right way.
- Keep bone axes consistent. Left and right are symmetrical. While working in Blender, end names with `.L` and `.R`, and convert them to the target platform's names on export.

## Weights (weight paint)
- Start with automatic weights but do not leave them as they are. Check every joint by hand.
- The transition at a joint is soft. In the middle of a limb one bone dominates.
- Clean weights that leak to distant parts: a finger must not pull the next finger, an arm the chest, or one leg the other.
- Weights on every vertex add up to 1, and no vertex is left unweighted.
- Reduce bones per vertex to the platform's limit. If you do not know it, 4 is a safe start.
- Clothing must bend like the body under it: transfer weights from the body, then correct them. Delete body surface that is never seen.
- Bind rigid parts (armor, buckle, horn, teeth) fully to one bone so they do not bend.

## Bend test
Do this before animation and final textures. Bend each joint separately and take screenshots:
- Elbow and knee: 45, 90 and near the natural limit.
- Arm: sideways, forward and overhead.
- Leg: forward, backward and sideways. Also a squat.
- Forearm: rotate both ways. Make a fist, turn the neck and torso.
- Animals: the widest step of the walk, sitting, and lowering the head to the ground.

If there is a problem, fix in this order:
1. If the bone is in the wrong place, move it.
2. If loops are missing or wrong, fix the edges.
3. Fix the weights.
4. If it still shrinks, add a helper bone or a corrective shape key. Confirm the target platform supports it.

- Blender's Preserve Volume can make the result look good while the engine shows something else. Test with it off.
- After the test, return the model to its bind pose. After export, bend at least one joint in the engine too.

## Before you finish
- [ ] Every joint on a living model was bent, with no shrinking and no leaking weights
