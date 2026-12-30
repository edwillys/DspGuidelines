# DspGuidelines

[![CI](https://github.com/edwillys/DspGuidelines/actions/workflows/ci.yml/badge.svg)](https://github.com/edwillys/DspGuidelines/actions/workflows/ci.yml)

Shared guidelines, tool settings, and scripts for audio DSP and plugin repositories. People and coding agents follow the same files.

## Content

| Path | Purpose | Used by |
| --- | --- | --- |
| [general](instructions/shared/general.instructions.md) | Working rules, documentation, scripts, tests, and CI | every repository |
| [C and C++](instructions/shared/c-cpp-guidelines.instructions.md) | Code organization, naming, and formatting | every repository |
| [real-time audio](instructions/shared/realtime-audio.instructions.md) | Reusable DSP and audio callbacks | every repository |
| [VST plugins](instructions/plugin/vst-plugin.instructions.md) | Layout, integration, and GUI | plugin repositories |
| [review-local](skills/review-local/SKILL.md) | Agent skill that reviews local changes | every repository |
| `cpp/` | `.clang-format`, `.clang-tidy`, and a CMake function that runs clang-tidy in parallel | every repository |
| `scripts/format_cpp.py` | Formatting and the file length limit | every repository |
| `pyproject.toml` | Pinned tool versions; the `cpp` group is for other repositories | every repository |

## Use it in a repository

1. Add the submodule:

   ```sh
   git submodule add https://github.com/edwillys/DspGuidelines.git deps/DspGuidelines
   ```

2. Install the pinned tools and check the formatting. This needs pip 25.1 or later. The script and the CMake function use the settings in `cpp/`, so the repository needs no copies.

   ```sh
   python -m pip install --group deps/DspGuidelines/pyproject.toml:cpp
   python deps/DspGuidelines/scripts/format_cpp.py --check src test
   ```

   Editors look for these files only above each source file, so give them the path. For the VS Code C/C++ extension:

   ```json
   "C_Cpp.clang_format_style": "file:${workspaceFolder}/deps/DspGuidelines/cpp/.clang-format",
   "C_Cpp.codeAnalysis.clangTidy.args": ["--config-file=${workspaceFolder}/deps/DspGuidelines/cpp/.clang-tidy"]
   ```

3. Write a short `AGENTS.md` that links to the guidelines that apply and adds the repository's own rules.
4. Claude Code: import `AGENTS.md` and the guidelines in `CLAUDE.md`, one per line, such as `@deps/DspGuidelines/instructions/shared/general.instructions.md`. Add a skill in `.claude/skills/` that points to the shared one.
5. VS Code: add `deps/DspGuidelines/instructions/shared`, and `instructions/plugin` for plugins, to `chat.instructionsFilesLocations` and `deps/DspGuidelines/skills` to `chat.agentSkillsLocations`.

## Development

Needs Python 3.12 or later.

```sh
python -m venv .venv
# Activate the environment, then:
python -m pip install --group dev
python -m pytest
```

## License

[MIT](LICENSE)
