# Bone names and ready-made animations
Goal: ready-made animations such as walking and running fit the model with little work. Skip this file for models without animation.

## Decide first
1. If the project has a skeleton or animations, use their names, order and pose exactly. That comes before the table.
2. If not, pick the column below for the animation source or the target platform.
3. If neither is known, use the Godot / VRM names. They are clear and easy to convert.

## Basic human skeleton
The left side is shown. For the right, use `Right` instead of `Left` and `_r` instead of `_l`.

| Part | Unreal (UE5) | Mixamo | Godot / VRM | Roblox R15 |
|---|---|---|---|---|
| Root | `root` | none | `Root` | `Root`, `HumanoidRootNode` |
| Hips | `pelvis` | `Hips` | `Hips` | `LowerTorso` |
| Spine | `spine_01`-`spine_05` | `Spine`, `Spine1`, `Spine2` | `Spine`, `Chest`, `UpperChest` | `UpperTorso` |
| Neck | `neck_01`, `neck_02` | `Neck` | `Neck` | none |
| Head | `head` | `Head` | `Head` | `Head` |
| Collarbone | `clavicle_l` | `LeftShoulder` | `LeftShoulder` | none |
| Upper arm | `upperarm_l` | `LeftArm` | `LeftUpperArm` | `LeftUpperArm` |
| Forearm | `lowerarm_l` | `LeftForeArm` | `LeftLowerArm` | `LeftLowerArm` |
| Hand | `hand_l` | `LeftHand` | `LeftHand` | `LeftHand` |
| Thigh | `thigh_l` | `LeftUpLeg` | `LeftUpperLeg` | `LeftUpperLeg` |
| Lower leg | `calf_l` | `LeftLeg` | `LeftLowerLeg` | `LeftLowerLeg` |
| Foot | `foot_l` | `LeftFoot` | `LeftFoot` | `LeftFoot` |
| Toes | `ball_l` | `LeftToeBase` | `LeftToes` | none |

- Mixamo names usually start with `mixamorig:`, and some programs drop the colon. Check the actual name in the file.
- In VRM the same names start with a lowercase letter (`hips`, `leftUpperArm`) and no root bone is defined.
- Capitalization and underscores matter, so write them exactly. They can change between versions, so compare with the engine's sample skeleton before exporting.

## By platform
- **Unreal:** To share the same skeleton, names, order and pose must match. If they do not, use IK Rig and IK Retargeter. Renaming alone is not enough.
- **Unity:** Bone names are free, and Humanoid needs at least 15 bones. Choose Humanoid in the model's Rig settings and map the bones in the Avatar screen. Use clear names and check the mapping. Use Generic for non-human beings.
- **Godot:** On import, map with a BoneMap to SkeletonProfileHumanoid. Matching names make this easier.
- **Roblox:** The body is split into R15 parts and names must match exactly. At most 4 bones per vertex, and no weights on `Root`.
- **Web (Three.js, Babylon.js etc.):** There is no common standard. Animations find bones by name, so use the same names in model and animation. Skeletons with different proportions need retargeting. Avoid dots, spaces and colons in names.
- **Java (jMonkeyEngine, libGDX etc.) and custom engines:** Export model and animation with the same skeleton, in the same file or with the same names. Do not assume built-in retargeting.
- **VR and avatars:** If VRM is used, include all required bones: `hips`, `spine`, `head`, arms, hands, legs and feet.
- **2D and CSS games:** No bones reach the game. Use whatever skeleton is comfortable in Blender and render the animation frame by frame.
- **Platform not listed:** Learn names, pose and bone limits from its documentation or sample character.

## Fitting a ready-made animation
1. Compare the model's bind pose (T or A) with the animation's. If they differ, match them first. Most offsets come from this.
2. Check bone order and rotation direction. Even with the right name, a limb turns the wrong way if the direction differs.
3. When you rename a bone, rename its vertex group too. Otherwise the mesh does not follow the bone.
4. In animations that travel, check whether the movement is on the root or the hips. If the engine expects root motion, transfer the hip movement to the root.
5. Try walking, running and sitting. Do feet slide or sink into the ground, do hands enter the body?

## Animals and creatures
- There is no common naming standard. Do not force human names.
- If there is a ready-made animation pack, take its skeleton. Otherwise use clear names: `spine_01`, `tail_01`, `front_upperleg_l`, `hind_foot_l`.
- Do not try to put a human animation on a four-legged animal. Use animations for its own kind.

## Before you finish
- [ ] On animated models, bone names match the target and at least one ready-made animation was tried
