# Debugging and self-check
Do this at the end of every stage and before exporting. Do not ask the user. Find it, fix it, check again.

## 1. Run the script
Run `scripts/check.py` inside Blender. It changes nothing and only prints a report. Do not read the code and rewrite it. Run it by path:

```python
import runpy
runpy.run_path(r"<skill folder>/scripts/check.py", run_name="__main__")
```

- If meshes are selected it checks only those. With no selection it checks all visible meshes.
- If Blender cannot reach the file, send the script's contents and run that.
- Do not export until every `ERROR` is fixed. A `LOOK` is sometimes intentional, so look at the image and decide. `INFO` is only numbers.

## 2. Fix what it finds
| Report | What to do |
|---|---|
| Unapplied scale or rotation | Make a copy and apply it. If rigged, together with the skeleton |
| Negative scale | Apply it, then turn the normals outward |
| Normals inward or mixed | Recalculate Outside, then check the Face Orientation view: the outside should be blue |
| Overlapping vertices | Merge by Distance with a small distance. If there are shape keys, try on a copy |
| Loose vertices, zero-area faces | Delete them |
| Edge with more than two faces | Delete the face left inside |
| Open edges | Normal on fabric, hair cards and leaves. On parts that should be closed, close the hole |
| Intersecting parts | See below |
| Pivot far away | Move it according to `scale-and-pivot.md` |
| No UVs or material | Add them if you are in the texture stage. Before that it is normal |
| Unweighted vertices, more than 4 bones | Weight rules in `joints.md` |

## 3. Is an intersection an error?
- **Error:** body poking through clothing, an item sunk into a table, a foot in the ground, two overlapping surfaces that flicker.
- **Normal:** a handle slightly inside the body, hair roots in the head, a nail in wood. If it does not move and the join looks clean, leave it.
- Order of fixes for clothing: push the clothing out a little, delete the hidden body underneath, then fix the weights. Check again in a bent pose.
- Separate two faces in the same plane slightly, or delete one.

## 4. Look with your eyes
The script cannot see these:
- Do proportions match the reference? Does the model look good, or is it merely error-free?
- Are there stains, waves or broken lines in the shading?
- Is a part floating, do the feet touch the ground?
- Are the back, underside and inside finished too?

## 5. After fixing
- Run the script again and take a new image. See the result before saying "fixed".
- If the same error survives two attempts, go back to the last good file and try another method.
- At the end, mention the remaining `LOOK` items and the reason in one sentence.

## Before you finish
- [ ] No `ERROR` in the script's report
- [ ] Every remaining `LOOK` item was checked in the image
