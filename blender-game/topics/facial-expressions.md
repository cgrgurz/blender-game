# Facial expressions
Goal: the face looks alive, not frozen or mask-like. If the face is hidden, always far away or never speaks, skip this file or do only the lowest level.

## How much is needed
| Level | When | What to make |
|---|---|---|
| Basic | Seen from afar, does not speak | Blink, open mouth |
| Medium | Seen up close, speaks briefly | Basic + happy, sad, angry, surprised, a few mouth shapes |
| Full | Close-ups, long speech, face capture | ARKit's 52 shapes or the platform's full list |

Higher levels cost performance. On mobile and web, do not add shapes you do not need.

## Method
- **Shape keys (blend shapes, morph targets):** First choice for fine facial movement. Confirm the target platform supports them.
- **Face bones:** Suit the jaw, eyes and eyelids. Roblox does facial animation with bones, so do not use shape keys there.
- **Both together:** Jaw and eyes with bones, lips and brows with shape keys.
- **2D and CSS games:** Render each expression as a separate frame.

## Before you start
- Finish the face mesh. After adding shape keys, do not add, delete or reorder vertices.
- Use loops around the eyes and mouth. Edges should also follow the smile line from nose to mouth corner.
- Eyeballs, upper and lower teeth, tongue and mouth interior are separate parts. An open mouth must not look empty.
- In the neutral face the lips are closed but not merged. Upper and lower lip have separate vertices.
- `Basis` is the neutral face. Do not make a smiling or frowning face the neutral one.

## Shapes and names
If the project has a name list, use it. If not, use the ARKit names, which most face capture tools recognize:

| Movement | ARKit | Roblox |
|---|---|---|
| Blink | `eyeBlinkLeft`, `eyeBlinkRight` | `LeftEyeClosed`, `RightEyeClosed` |
| Open mouth | `jawOpen` | `JawDrop` |
| Smile | `mouthSmileLeft`, `mouthSmileRight` | `LeftLipCornerPuller`, `RightLipCornerPuller` |
| Mouth corner down | `mouthFrownLeft`, `mouthFrownRight` | `LeftLipCornerDown`, `RightLipCornerDown` |
| Raise brows | `browInnerUp`, `browOuterUpLeft`, `browOuterUpRight` | `LeftInnerBrowRaiser`, `LeftOuterBrowRaiser` and their right versions |
| Lower brows | `browDownLeft`, `browDownRight` | `LeftBrowLowerer`, `RightBrowLowerer` |
| Pucker lips | `mouthPucker`, `mouthFunnel` | `Pucker`, `Funneler` |

- Left and right are the character's own left and right, not the screen's.
- VRM has preset expression names: `happy`, `angry`, `sad`, `relaxed`, `surprised`, `blink`, `blinkLeft`, `blinkRight`.
- On other platforms names may be free. Check the documentation.

## An emotion is not a single movement
Use several parts of the face together:
- **Happy:** Mouth corners up and out, cheeks up, eyes slightly narrowed. A smile with only the mouth looks fake.
- **Sad:** Inner brows up, mouth corners down, eyelids low.
- **Angry:** Brows down and in, eyes narrowed, lips tense.
- **Surprised:** Brows up, eyes open, jaw down.
- **Afraid:** Brows up and drawn together, eyes wide open, mouth stretched sideways.

A small left-right difference looks natural. Choose the amount of exaggeration to suit the game's style.

## Speech
- Work with mouth shapes (visemes), not letters. For simple speech these are enough: closed (m, b, p), teeth on lip (f, v), wide open (a), spread (e, i), rounded (o), tightly rounded (u). Add shapes for other sounds of the spoken language if needed.
- In VRM the vowel names are `aa`, `ih`, `ou`, `ee`, `oh`. If a lip-sync tool is used, follow its list.
- Lips must really close on "m, b, p". This is the most noticeable mistake.
- The jaw does not open fully on every sound. Move smoothly between shapes.

## Liveliness
- Blinks are fast and come at irregular intervals. The upper lid moves a lot, the lower lid a little.
- The lid slides over the eyeball and does not pass through it.
- When the gaze shifts, the eyes turn first, then the head.
- Add small movements while idle: breathing, slight gaze drift.

## Animals and creatures
- Do not copy human expressions. Many animals show emotion with ears, eyes, nose, whiskers and mouth. Check the reference.
- Make at least jaw opening and blinking. If the ears move, give them bones.

## Checks
1. Try each shape separately at 0, 0.5 and 1. If it breaks at 0.5, fix it.
2. Try the ones used together: talking while smiling, blinking while smiling, shouting while angry. If they add up and break, add a corrective shape or limit the value.
3. Check that teeth do not poke through the lips with the mouth open, or eyes through the lids during a blink.
4. Beard, mustache, eyebrows and lashes move with the face.
5. Take screenshots from the front, the side and the in-game camera distance. Do not wait for approval. If something is broken, fix it and continue.
6. Include shape keys in the export and play at least one expression in the engine. Some export settings drop shape keys when applying modifiers, so compare the count.

## Before you finish
- [ ] On models with a moving face, expressions were tried separately and together, and work in the engine
