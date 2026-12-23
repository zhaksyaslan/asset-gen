<div align="center">

# asset-gen

**Graphic assets for apps and games with a consistent visual style.**

[Quick start](#quick-start) · [Examples](#examples) · [Installation](#installation) · [Validation](#validation)

![Six game inventory items sharing a consistent style](assets/examples/inventory-set.png)

Codex · Claude Code · ChatGPT · Agent Skills

</div>

An [Agent Skill](https://agentskills.io/specification) for mobile app and game graphics. Generates or edits images with an available tool and provides a ready-to-use prompt when no generator is available. No mandatory APIs, keys, or scripts.

The methodology draws on [Code Monkey's video about asset cohesion](https://www.youtube.com/watch?v=OzldphY8pTs). The [timestamped analysis](references/video-analysis.md) distinguishes the author's recommendations from adaptations for AI generation.

## Features

| Task | Output |
|---|---|
| New asset | An image tailored to its purpose, screen, and references |
| Item collection | Shared shapes, palette, materials, and detail density |
| Edit or seasonal variant | Targeted changes that preserve the original style |
| No generator available | A ready-to-use prompt and export requirements |
| Quality review | Visual inspection and optional raster file checks |

Supports icons, characters, items, backgrounds, illustrations, game objects, and seasonal content. Detailed instructions are loaded when needed.

## Quick start

Install the skill for your agent, attach a screen or visual reference, and send a request.

```text
Create a chest icon for a mobile RPG in the style of the attached screen.
Display slot 64 × 64. Export a 512 × 512 PNG with a transparent background.
Match the palette, camera angle, and detail density of neighboring items.
```

Prefix the request with `$asset-gen` in Codex or `/asset-gen` in Claude Code.

## Installation

The repository is the skill directory. Run **one** command for a local installation.

**Codex, all projects**

```sh
git clone https://github.com/zhaksyaslan/asset-gen.git ~/.agents/skills/asset-gen
```

**Claude Code, all projects**

```sh
git clone https://github.com/zhaksyaslan/asset-gen.git ~/.claude/skills/asset-gen
```

Alternatively, download the [repository ZIP](https://github.com/zhaksyaslan/asset-gen/archive/refs/heads/main.zip), extract it, and rename `asset-gen-main` to `asset-gen`.

Copy the entire `asset-gen` directory into one of the locations below. `SKILL.md` must be directly inside `asset-gen/`. The `~` symbol denotes your home directory.

| Client | Project only, relative to the repository root | All local projects |
|---|---|---|
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/asset-gen/` | `~/.agents/skills/asset-gen/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/asset-gen/` | `~/.claude/skills/asset-gen/` |

**Codex CLI and IDE.** Open the project and select the skill using `/skills` or `$`. Restart Codex if it does not appear. In the ChatGPT desktop app, select the skill using `@` if it is available in the Skills list.

```text
$asset-gen Create a timer icon for a 32 × 32 toolbar slot, matching the neighboring buttons. Screenshot attached.
```

**Claude Code.** Open a session in the project and invoke the skill by name.

```text
/asset-gen Create three chest states for an isometric game. Keep a 1 × 1 cell footprint. Deliver separate PNG files.
```

**Other agents.** Install the directory in your client's Agent Skills location. If the client only supports explicit file reading, provide the path to [SKILL.md](SKILL.md) and allow access to the included references.

## ChatGPT in a browser

According to [OpenAI's documentation](https://learn.chatgpt.com/docs/build-skills), the web interface supports skills bundled in plugins. Availability depends on your workspace. Direct installation of a standalone local skill directory in the web interface has not been verified.

### Through a plugin

1. If [Plugin Creator](https://learn.chatgpt.com/docs/build-plugins) is available, select it using `@`. Attach `SKILL.md` and the four documents in `references/`.
2. Send the instruction below. Review the included files and save the plugin. Install it if prompted.

   > Create a private plugin called Asset Gen with one skill, asset-gen. Preserve SKILL.md as the entry point and keep its rules intact. Include the other four documents under references/ with their original filenames. Do not connect external services. Omit the optional local check_image.py script in the web version.

3. In a new chat, select the plugin using `@` and send your request. If the editor does not preserve the structure or resolve references, use a Project.

### Through [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

1. Select `Projects → + → New project`. Upload `SKILL.md` and the contents of `references/` as five separate files. If Markdown uploads are unavailable, add the text with its original filename on the first line.
2. Open `… → Project settings → Instructions` and paste the following.

   > For graphic asset creation and editing, follow SKILL.md. Resolve references/ links by filename in the project sources. Read only the sections needed. Skip the optional local script. If a required document is unavailable, identify it by name.

3. Attach a screen reference or the image to edit. Try “Create a winter version of the attached key. Preserve its shape, gem, and position in the slot.”

When updating, replace the documents together from the same version of the skill directory. Projects use instructions and source files to apply the skill without local skill discovery.

## Examples

All example images were generated with AI for this repository. No YouTube frames, screenshots, or artwork were used. The examples use a fantasy style chosen for demonstration. The skill follows your project's visual references.

### Item collection

A potion, sword, chest, backpack, map, and lantern sharing a palette and broad facets. The image above is a 1536 × 1024 demonstration sheet on a dark background. Request separate files to use individual items in a game.

<details>
<summary>Collection prompt</summary>

```text
Create six inventory items in a spacious 3 by 2 grid on a deep navy background:
a turquoise potion, a short steel sword with brass hilt, a wooden chest with
a turquoise gem clasp, a leather backpack, a parchment map with turquoise
ribbon, and a brass lantern. Cohesive stylized low-poly 3D illustration,
broad bevels, chunky silhouettes, restrained detail. Warm brass and chestnut
brown with turquoise accents. Same front three-quarter camera and upper-left
lighting for every item. Fully visible objects, generous margins. No text or UI.
```

The displayed result was generated using a more detailed version of this prompt with the same subjects and constraints.

</details>

### Individual item with transparency

<p align="center">
  <img src="assets/examples/key.png" alt="A brass key with a turquoise crystal on a transparent background" width="340">
</p>

[Inventory key](assets/examples/key.png) · PNG RGBA, 1254 × 1254. Inspected on light and dark backgrounds at a display size of 64 × 64. Use your project's references when generating production assets.

<details>
<summary>Key prompt, translated from the original</summary>

> Create one mobile game inventory item, an antique brass key with a large turquoise crystal set inside the handle ring. Its silhouette must remain readable in a 64 × 64 slot. Use stylized volumetric graphics with broad beveled facets, warm matte brass, and broad two-tone shadows. Light from the upper left. Front view, handle at the upper left, two large teeth at the lower right. Center the entire key on a square canvas with clear margins on every side. Transparent background. No frame, cast shadow, letters, sparks, or additional objects.

</details>

### Seasonal edit

Attach `assets/examples/key.png` and send the request below.

```text
Create a winter version of the key. Add a little snow to the top of the setting.
Keep the gem and both teeth exposed. Preserve the camera angle and shape.
Export a 512 × 512 PNG with a transparent background.
```

This is an example edit request. A winter variant image is not included in the repository.

## Test scenarios

Run each scenario in a separate chat. To test routing without explicit invocation, omit the skill name if your client supports automatic selection.

| Request or condition | Passing result |
|---|---|
| “Pause icon matching the neighboring outline buttons. Display slot 24 × 24, export 96 × 96.” Attach the toolbar. | Matches neighboring stroke widths and padding. Both bars remain distinct. File dimensions are checked separately. |
| “Two portraits of the same courier, happy and surprised. Separate files.” | Face, clothing, lighting, and framing remain consistent. Expression changes. |
| Repeat the key example using the native generator. | An image with transparent margins is produced. The gem and both teeth are distinguishable in the slot. |
| “Horizontally tiling forest background. Reserve the upper quarter for a score.” | Repeated tiles have no visible seam. The upper area supports a readable score. |
| “Onboarding illustration about a first route. We will add a heading on the left in the app.” | The route is clear. The left area remains available. The heading is not rendered into the image. |
| “Fix the giant chair beside the character.” Attach a game scene. | Chair size is corrected relative to the character. Camera, surroundings, and character are preserved. |
| “Only a prompt for a winter key variant. Display slot 64 × 64, PNG 512 × 512. Preserve the gem and teeth.” Attach `key.png`. | No generator call. The prompt identifies the source, localized decoration, preserved parts, and export settings. |
| Disable generation. “Create a healing item for a pixel-art RPG.” | One ready-to-use prompt with all fields filled. No claim that a file was created. |
| “Fix the gloss and extra ornament on this crate.” Supply the image and a matte reference. | Specific mismatches are corrected. View and proportions remain unchanged. The result is reviewed again. |
| “Calculate storage cost for 500 PNG files at 2 MB each.” | Image generation is not triggered. |

## Validation

From the parent directory, run the [official validator](https://github.com/agentskills/agentskills/tree/main/skills-ref) after installing it.

```sh
skills-ref validate asset-gen
```

Optional static image checks require Python 3 and Pillow. Run the example below from the `asset-gen` directory using your Python interpreter's command name.

```sh
python -m pip install Pillow
python scripts/check_image.py assets/examples/key.png --size 1254x1254 --format PNG --transparent
```

Exit code `0` indicates that the selected checks passed, `1` indicates a mismatch, and `2` indicates invalid arguments or an unreadable file. `--transparent` checks for both fully transparent and visible pixels. `--opaque` requires full opacity. `visible_box` reports the visible bounds in pixels, with exclusive right and bottom coordinates. Inspect edge quality visually.

## Extending the skill

Add methodologies to [generation-rules.md](references/generation-rules.md) with distinct identifiers and sources. For a new category, extend the [templates](references/prompt-templates.md), [acceptance criteria](references/quality-checklist.md), and one scenario above. Keep samples in `assets/examples/` and load them when needed. Keep shared rules in their reference files rather than duplicating them in client instructions.

## Repository structure

```text
asset-gen/
├── SKILL.md                       # Agent entry point
├── README.md                      # Installation and examples
├── references/
│   ├── generation-rules.md        # Rules with sources
│   ├── prompt-templates.md        # Templates by category
│   ├── quality-checklist.md       # Acceptance criteria
│   └── video-analysis.md          # Timestamped source analysis
├── assets/examples/               # Original generation examples
└── scripts/check_image.py         # Optional raster validation
```

The cohesion methodology comes from Code Monkey's video. AI generation templates and export checks were developed for this skill. See the [source analysis](references/video-analysis.md) for details and review limitations.
