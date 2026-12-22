# Exporting to game platforms
Do not assume a single platform. Work out the target from the project (e.g. `.uproject`, `ProjectSettings/`, `project.godot`, `package.json`, `build.gradle`). If it is unclear, ask the user before starting the model.

## Valid on every platform
- Blender's procedural nodes do not carry over to the game as they are. Bake the maps you need: Base Color, Normal, Roughness, Metallic, AO.
- Rebuild subsurface, sheen and hair materials on the target platform. If unsupported, work the effect into the texture.
- Apply scale and rotation, check normals, unwrap UVs, and place the pivot correctly.
- Choose polygon count and texture size by platform and by the object's size on screen. Put fine detail in the normal map.
- After export, verify size, orientation, materials and animation inside the platform.
- If you are unsure about file format, normal map direction or limits, check the platform's current documentation. Do not guess.

## Unreal Engine
- Use FBX or glTF. The unit is the centimeter, so check the size.
- Normal maps use the DirectX layout: flip the green channel of maps coming from Blender.

## Unity
- Use FBX. Normal maps use the OpenGL layout, so do not flip the green channel.
- Unity uses smoothness instead of roughness: smoothness = 1 - roughness. It usually goes in the alpha channel of the metallic map.
- Find out whether the project uses URP, HDRP or Built-in, and build the material accordingly.

## Godot
- Prefer glTF (`.glb`). Normal maps use the OpenGL layout.
- Check the material with StandardMaterial3D, and add collision shapes separately.

## Roblox
- Use FBX or glTF, and connect textures with SurfaceAppearance.
- Check the triangle limit per mesh and the texture size limit in the current documentation. Split large models into sensible parts.

## HTML and JavaScript (Three.js, Babylon.js, PlayCanvas etc.)
- Use `.glb`. File size matters a lot: few materials, small textures, few polygons.
- Compress geometry with Draco or Meshopt and textures with WebP or KTX2. Confirm the loader supports them.
- Test on a phone too.
- For 2D libraries such as Phaser, prepare sprite sheets instead of models.

## Games made with CSS
- CSS cannot display a Blender model directly. Render the model as a PNG or WebP with a transparent background.
- Make animations as sprite sheets with equal frame sizes and play them in CSS with `steps()`.
- Use the same camera angle, light and scale in all images.
- If real 3D is needed, suggest a library such as Three.js.

## Java (jMonkeyEngine, libGDX, LWJGL etc.)
- Use glTF in jMonkeyEngine.
- In libGDX, use the glTF extension (gdx-gltf) for 3D, and sprite sheets or a texture atlas for 2D.
- LWJGL is not an engine. Find out which formats the project's loader (e.g. Assimp) supports.
- A Minecraft mod needs a block-style model. Work to Blockbench formats.
- Java and JavaScript are different. Confirm from the project which one it is.

## 2D engines (GameMaker, Construct, RPG Maker, Pygame etc.)
- Render the model as a sprite or sprite sheet. Keep frame size, camera and light constant, with a transparent background.

## Platform not listed
- Learn the supported formats from its documentation. If it supports 3D, try `.glb` first, then FBX or OBJ (OBJ carries no animation). If it does not support 3D, render sprites.

## Before you finish
- [ ] Textures are baked, and the model was opened and tried on the target platform
