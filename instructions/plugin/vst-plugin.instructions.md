---
name: VST plugin guidelines
description: Repository layout, VST integration, and GUI rules for repositories that contain plugins.
applyTo: "**/*"
---

# VST plugin guidelines

Treat these as template defaults. Adapt names and boundaries when a project has a sound technical reason, and record important decisions in the project README.

## Repository layout

- `plugins/<family>/<plugin>/`: plugin source, user interface, tests, resources, and documentation.
- `plugins/common/`: plugin-facing classes and utilities shared by multiple plugins.
- `deps/`: external dependencies, including the shared DSP library.
- `scripts/`: development and CI helper scripts.

Reusable DSP belongs in the shared DSP library, not in a plugin. Move plugin-facing code into `plugins/common/` only when multiple plugins need it.

## Integration

- Use the latest stable JUCE release when creating or updating the VST integration. Pin the selected version or commit so builds remain reproducible, and update it deliberately.
- Check whether JUCE already provides a suitable solution before implementing plugin-facing functionality.
- Do not rebuild JUCE unless it or its configuration changed.
- Instantiate the shared DSP only with `double` in the VST wrapper, including response calculation. Convert float host samples at the processing boundary without a separate float path.
- Keep product-specific defaults and tuning in the plugin.

## User interface

- Keep GUI logic separate from DSP logic.
- Use SVG assets for GUI glyphs. Reuse the project's SVG renderer instead of drawing icon shapes in code.
