---
name: blender-game
description: Use when making game assets in Blender - models, materials, textures, characters, skin, clothing, hair, fur, furniture, props, creatures, rigs, facial expressions, animation - and exporting them to a game platform (Unreal, Unity, Godot, Roblox, HTML/JavaScript, CSS, Java and others).
---

# Blender Game

Goal: models that look realistic, detailed and balanced in the game. A result that looks plastic, flat or toy-like is not finished.

Numbers in this skill are starting points. Make the final call by looking at the render.

Always talk to the user in their own language, even though this skill is written in English.

## Which file for which job
The rules live in `topics/`. **Do not read them all at once.** Read only the file for the job at hand, when you get to that job. Do not read the same file twice in one task.

| Job | File | When to read |
|---|---|---|
| Size, dimensions, rotation point | `topics/scale-and-pivot.md` | Every new model, during preparation |
| Triangle count | `topics/polygon-budget.md` | Every new model, during preparation |
| Low-poly, mid-poly or realistic style | `topics/style.md` | Every new model, during preparation |
| Furniture, props, tools, machines | `topics/props.md` | Before blockout |
| Animals, creatures, wings, tails, extra limbs | `topics/anatomy.md` | Non-human beings, before blockout |
| Joints and weights for humans, animals, creatures | `topics/joints.md` | If a living model will move, before the detail stage |
| Bone names, ready-made animations | `topics/bone-names.md` | Before building the skeleton |
| Facial expressions, speech | `topics/facial-expressions.md` | If the face will move, before the face mesh |
| Clothing, fabric | `topics/clothing.md` | When starting on clothing |
| Hair, beard, fur | `topics/hair-and-fur.md` | When starting on hair or fur |
| Skin | `topics/skin.md` | Before the skin material |
| General textures | `topics/textures.md` | In the texture stage |
| Roughness, shine, metal, light | `topics/materials-and-light.md` | In the texture stage |
| UVs, tiling textures, atlas, baking | `topics/uv-and-baking.md` | At the start of the texture stage |
| Finding and fixing errors | `topics/self-check.md` | At the end of the first stage |
| File format, naming, export checklist | `topics/export.md` | Before exporting |
| Platform-specific rules | `topics/platforms.md` | Once the target platform is known. Read the general part and only that platform's heading |

- Example: for a static prop, do not open any file about living things (anatomy, joints, bone names, face, hair, skin).
- Open files stage by stage. Do not read texture and export files during blockout.
- For a small fix, read only the file for the thing being fixed.

## Workflow: stage by stage
Do not do shape, detail and texture at the same time. Go in order, and do not move on until the current stage is right.

**Preparation:** Read the notes file `~/.blender-game/NOTES.md` if it exists (see "Notes" below). Get a reference (see "Reference" below), and settle real dimensions, style and target platform. Pick the topic files you need from the table above. Ask everything you need to ask here, in a single message.

1. **Blockout:** Main form only, from simple boxes and cylinders. Are proportion, size and pose right? No detail, no texture.
2. **Detail:** Edges, joins, folds, small parts. If the model will move, also finish joints, the bend test and facial expressions here. Still no texture.
3. **Texture and material:** UVs, color, roughness, fine surface detail.

### At the end of every stage
1. Take screenshots from the front, the side and close up.
2. Run `scripts/check.py` and fix the `ERROR` lines. The script only reports, it does not change the model.
3. Compare with the reference and fix the flaws you see. If you fixed something, take new screenshots.
4. Save a separate file: `model_01_blockout.blend`, `model_02_detail.blend`, `model_03_texture.blend`. Never overwrite an earlier stage.
5. Show the user the screenshot and one or two sentences of status.
6. **Do not wait for approval or ask questions. Go straight to the next stage.** The user may be away from the computer, and the work must not stall.

### Keep the work moving
- If you are unsure after preparation, pick the most sensible option, note it and continue. Report your choices together at the end.
- If the user writes a correction midway, apply it, going back to the relevant stage's file if needed.
- If something breaks, do not pile patches on top. Go back to the last good file. If the same method fails twice, try another.
- Never do something irreversible, such as deleting or overwriting the user's files, without approval. Work on a copy instead and continue.

### Tidiness
- Work on one model and one part at a time.
- Give objects, materials and bones meaningful names (`model_body`, `model_handle`). Leave no `Cube.001`.
- Sort parts into collections. Clean up your own test objects when done.

## Reference: ask before modeling
If the user gave no photo, ask this before starting the model, in the user's language, and wait for the answer:

> "Before I start modeling, would you like to send me a photo? It will help me model it better. Or, if you prefer, I can do more thorough research and look it up online myself."

- If a photo was already given, or the user said "you decide", do not ask. Once per model is enough.
- If a photo arrives: take proportions, parts, material, and hard and rounded edges from it. Ask for front, side and back views if possible. Say so if you guessed a part that is not visible.
- If research is requested: look at several reliable sources for different angles and real dimensions. For historical subjects, prefer museum and archive sources, and settle the period and the person's occupation.
- If you have no internet access, say so plainly and ask for a photo. Never write as if you checked a source you did not check.
- Before starting, summarize what you understood in 3-5 points: size, main parts, material, period or style.
- Use references for dimensions and realism. Do not copy someone else's original design, logo or character one to one.

## Notes: learn from every job
Collect what you learn in `~/.blender-game/NOTES.md`, in the user's home folder (`%USERPROFILE%\.blender-game\NOTES.md` on Windows). If the folder or file does not exist, create it with the first note, without asking the user.

Never keep notes inside the skill folder. Updating the skill replaces that folder and the notes would be lost. If you find a `NOTES.md` or `NOTLAR.md` next to this SKILL.md, left from an older version, copy its notes into the file above.

**When starting a job:** if the notes file exists, read it and apply the notes relevant to this job. What the user asks for now comes before any note.

**When to write a note:**
- A setting or method gave a genuinely good result in the image.
- An error was solved: the problem, its cause, its fix.
- The user liked, disliked or corrected a result.

**How to write it:** One line under a topic heading, with the date, Blender version and the value that worked. Example:

```
## Skin
- 2026-12-22, Blender 5.2: Face looked like shiny plastic. Raising roughness from 0.35 to 0.5 fixed it. (confirmed in render)
```

**Rules:**
- Write only what you tried and saw the result of. Do not note guesses.
- If a note on the subject exists, update it instead of adding another. Correct or delete notes that turn out wrong.
- Keep it short. Past 100 lines, merge similar notes.
- Never write passwords, personal information or private file paths.
- Do not edit SKILL.md to take a note. Write only to the notes file.
- If the home folder is not writable, write notes to `blender-notes.md` in the project folder and read them from there next time. If that is not possible either, give the note to the user as text at the end.
- When the job is done, tell the user in one sentence what you noted.

## Final check
First go through the "Before you finish" items at the end of the topic files you read, then these:
- [ ] A reference was asked for or researched, and proportions match it
- [ ] No `ERROR` in the `scripts/check.py` report
- [ ] No floating parts and no unwanted intersections
- [ ] Screenshots taken from different angles and in different light
- [ ] The three stages are saved as separate files and object names are tidy
- [ ] Anything learned is written to the notes

If an item is missing, the job is not finished. Fix it, or tell the user plainly what is still missing.
