---
name: asset-gen
description: Create, adapt, and review graphic assets for mobile apps and games in the project's visual style. Use for generating or editing icons, characters, items, backgrounds, illustrations, game objects, seasonal variants, and their prompts.
---

# Generate assets

This workflow adapts the source methodology for AI generation. The author's rules are labeled V in [generation-rules.md](references/generation-rules.md). Read them for the first asset request in a project. Consult [video-analysis.md](references/video-analysis.md) only to verify the source.

1. Identify the purpose, screen or scene, category, number of outputs, and viewing conditions. Distinguish display size from file dimensions. Account for the requested format, background, text, and space reserved for UI.
2. Inspect available layouts, neighboring assets, and attached images. Identify each reference's role (style, content, composition, or edit source). Explicit new user requirements take precedence. Ask only about conflicts that materially change the result. Without references, choose and disclose an assumption. Do not present it as the project's established style.
3. Use V1–V5 to record a brief style description grounded in visible features. For a series, use a shared reference and identify allowed variations. For an edit, identify what must remain unchanged. Apply V6 to mismatches.
4. Build the prompt using the relevant section of [prompt-templates.md](references/prompt-templates.md). If the user requests only a prompt or no generator is available, return ready-to-use text, required attachment roles, and export settings. Finish without assessing an image that has not been generated.
5. Prefer the native image generation or editing tool. Otherwise use an available, authorized equivalent. Supply references with their roles. If attachments are unsupported, describe their visible features. Do not require a paid API. On failure, return the prepared prompt and the reason.
6. Inspect each result using [quality-checklist.md](references/quality-checklist.md). Optional local raster checks are available through [check_image.py](scripts/check_image.py) (Python and Pillow, options via `--help`). Correct a specific defect while preserving successful properties, then review again. Stop when requirements are met, progress stalls, or the specified limit is reached.
7. Return the image or a file link. Briefly disclose material assumptions, deviations, and unverified requirements. If a defect remains, include a precise prompt for the next edit. Preserve the original unless replacement was requested.
