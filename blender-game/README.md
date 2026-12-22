# Blender Game: Game-Ready 3D Models with Claude

**Turn Claude into a careful 3D artist for your game.** Blender Game is a skill that teaches Claude how to plan, model, texture, rig, check and export game assets in Blender, from a simple wooden chair to a talking character or a winged creature.

```bash
npx skills add cgrgurz/blender-game -g -a claude-code
```

## Why this skill exists

Claude can already control Blender, but without guidance the results often share the same problems. Skin shines like a plastic doll. Clothing looks like painted rubber. Elbows collapse when they bend. A model looks fine in Blender, then enters the game a hundred times too large, lying on its side, with half of its faces missing.

Most of these problems are not about talent. They come from skipped steps: no reference, no real dimensions, detail added before the proportions are right, and nobody checking the model before export.

This skill gives Claude those steps. It tells Claude what to do, in which order, what to look at, and when a model is really finished.

## What it can help you make

- **Props and furniture:** chairs, tables, tools, machines, instruments, kitchenware and decor, with believable edges, joins and wood grain
- **Human characters:** skin, hair, beards, clothing, hands and faces
- **Animals and creatures:** correct joint order, balance, wings, tails, horns, tentacles and extra limbs
- **Rigs:** joints that bend cleanly, sensible weights, and bone names that match your platform
- **Facial expressions:** emotions, blinking and mouth shapes for speech
- **Textures and materials:** fabric, leather, wood, metal, skin, stone and glass that can be told apart at first glance
- **Exports:** clean files with the right scale, pivot, names and normals

## How it works

### 1. It starts with a reference
Before modeling, Claude asks whether you want to send a photo, or offers to research the subject online. If you already sent one, or you say "you decide", it does not ask.

### 2. It works in three stages
1. **Blockout:** simple shapes only, to get size and proportion right
2. **Detail:** edges, folds, joints and small parts
3. **Texture:** UVs, color, roughness and fine surface detail

Mistakes are caught early, while they are still easy to fix.

### 3. It keeps going while you are away
After the first question, Claude does not stop at every stage to ask for approval. It takes screenshots, fixes what it sees, saves a separate file for each stage and continues. You can always go back to an earlier version.

### 4. It checks its own work
The included script, `scripts/check.py`, runs inside Blender and looks for:

- unapplied or negative scale, and unapplied rotation
- flipped or mixed normals
- intersecting parts
- loose vertices, zero-area faces and open edges
- misplaced pivots
- missing UVs and materials
- vertices without weights, or with too many bones

The script only reports. It never changes your model.

### 5. It learns from your project
When a setting works well, or you correct something, Claude writes a short note to `.blender-game/NOTES.md` in your home folder and reads it before the next job. The notes stay on your computer and survive updates.

### 6. It reads only what it needs
The rules are split into 17 topic files. Claude opens only the ones that fit the task, so modeling a chair does not load the rules for faces and fur. This saves tokens and keeps Claude focused.

## Supported platforms

| Platform | Covered |
|---|---|
| Unreal Engine | Units, normal maps, bone names, retargeting |
| Unity | Smoothness, render pipelines, Humanoid setup |
| Godot | glTF, materials, bone mapping |
| Roblox | R15 parts, facial poses, mesh limits |
| HTML / JavaScript | Three.js, Babylon.js, PlayCanvas, file size, compression |
| CSS games | Rendered images and sprite sheets |
| Java | jMonkeyEngine, libGDX, LWJGL, Minecraft mods |
| 2D engines | GameMaker, Construct, RPG Maker, Pygame |

Using something else? Claude is told to check that platform's documentation instead of guessing.

## Requirements

- [Blender](https://www.blender.org/)
- Claude Code, or another Claude app that supports skills
- A connection that lets Claude run Python in Blender, such as a Blender MCP server
- [Node.js](https://nodejs.org/) 22.20 or later, only for the `npx` installation

## Installation

Pick your system. The `npx` command is the same everywhere. The other steps differ.

| | Skills folder |
|---|---|
| Windows | `%USERPROFILE%\.claude\skills\` |
| macOS | `~/.claude/skills/` |
| Linux | `~/.claude/skills/` |

### Windows

**With npx (recommended).** Open PowerShell and run:

```powershell
npx skills add cgrgurz/blender-game -g -a claude-code
```

If PowerShell says that running scripts is disabled, use `npx.cmd` instead:

```powershell
npx.cmd skills add cgrgurz/blender-game -g -a claude-code
```

**With Git.** In PowerShell:

```powershell
git clone https://github.com/cgrgurz/blender-game.git "$HOME\blender-game-repo"
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse -Force "$HOME\blender-game-repo\blender-game" "$HOME\.claude\skills\"
```

### macOS

**With npx (recommended).** Open Terminal and run:

```bash
npx skills add cgrgurz/blender-game -g -a claude-code
```

**With Git.** In Terminal:

```bash
git clone https://github.com/cgrgurz/blender-game.git ~/blender-game-repo
mkdir -p ~/.claude/skills
cp -R ~/blender-game-repo/blender-game ~/.claude/skills/
```

The `.claude` folder is hidden. Press `Cmd + Shift + .` in Finder to see it.

### Linux

**With npx (recommended).** Open a terminal and run:

```bash
npx skills add cgrgurz/blender-game -g -a claude-code
```

**With Git.** In a terminal:

```bash
git clone https://github.com/cgrgurz/blender-game.git ~/blender-game-repo
mkdir -p ~/.claude/skills
cp -r ~/blender-game-repo/blender-game ~/.claude/skills/
```

### Without a terminal (all systems)

1. Click **Code**, then **Download ZIP** on this page.
2. Extract the ZIP.
3. Copy the inner `blender-game` folder, the one that contains `SKILL.md`, into the skills folder for your system from the table above. Create the folder if it does not exist.

### After installing

Restart Claude Code. To check the installation, ask: "Do you have the blender-game skill?"

- `-g` makes the skill available in all your projects. Leave it out to install only in the current project.
- To see what is in the repository without installing anything, run `npx skills add cgrgurz/blender-game --list`.

### Updating

Run the same `npx` command again. Your notes are kept, because they live outside the skill folder.

## Usage

Describe what you want. Claude picks up the skill when you ask for a Blender game asset. To be sure, name it: "use the blender-game skill".

- "Make a wooden chair for my Godot game. Look up references yourself."
- "Model the lamp in this photo for Unreal."
- "Make a mid-poly villager with a rig that is ready for walking animations."
- "Design a four-legged creature with wings. It should look heavy but friendly."
- "This character's elbow collapses when it bends. Find out why and fix it."
- "Check this model and fix the errors before export."

**Tips for better results**

- Send a photo, ideally from the front, side and back.
- Name your platform and style: low-poly, mid-poly or realistic.
- Start with a small prop before trying a full character.

You can write in your own language. The skill is in English, but Claude answers in yours.

## What is inside

```text
blender-game/
├── SKILL.md                    Workflow and the guide to all topics
├── scripts/
│   └── check.py                Model checker for Blender
└── topics/
    ├── anatomy.md              Creatures, wings, tails, balance
    ├── bone-names.md           Bone names and ready-made animations
    ├── clothing.md             Fabric and wrinkles
    ├── export.md               File formats, naming, export checklist
    ├── facial-expressions.md   Emotions and speech
    ├── hair-and-fur.md         Hair, beards, fur
    ├── joints.md               Topology, weights, bend tests
    ├── materials-and-light.md  Roughness, metal, lighting
    ├── platforms.md            Rules for each platform
    ├── polygon-budget.md       How many triangles, and where
    ├── props.md                Furniture and objects
    ├── scale-and-pivot.md      Real size and rotation points
    ├── self-check.md           Finding and fixing errors
    ├── skin.md                 Realistic skin
    ├── style.md                Low-poly, mid-poly, realistic
    ├── textures.md             Vivid, detailed textures
    └── uv-and-baking.md        UVs, tiling, atlases, baking
```

## Good to know

- The check script was tested in Blender 5.3.1. Other versions may behave differently.
- The modeling rules are guidelines and starting values. They improve the odds of a good result but do not guarantee one.
- Realistic humans are still the hardest thing to make this way. Props and stylized characters are a better place to start.
- Skills can lead Claude to run commands and scripts. As with any skill, look through the files before you install it.

## Contributing

Found a rule that is wrong, or a setting that works better? Open an issue or a pull request. Before-and-after images, your Blender version and your target platform help a lot.

If the skill helps you, consider giving the repository a star so others can find it.
