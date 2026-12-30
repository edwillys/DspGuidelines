---
name: General guidelines
description: Working rules, documentation, scripts, tests, and automation for every repository.
applyTo: "**/*"
---

# General guidelines

## Working rules

- Before editing C or C++, read the [C and C++](c-cpp-guidelines.instructions.md) and [real-time audio](realtime-audio.instructions.md) guidelines if their full contents are not already in context. A filename or an `applyTo` match is not a substitute for reading them.
- Before finishing C or C++ work, audit the changed lines with the C and C++ checklist, run the `Check C++ Quality` VS Code task, and run focused behavioral tests. Treat findings on changed lines as required fixes unless there is a specific justified exception. Report anything that could not be verified.
- Prefer the repository's VS Code tasks for formatting, building, and testing. If a task is missing or its scope is unclear, inspect the task definitions and project documentation before choosing a command.
- Keep changes focused, preserve existing behavior unless the task calls for a change, and add or update behavioral tests for changed features.
- For bug fixes, add a regression unit test and run it against the unfixed code first. Verify that it fails for the expected reason, then fix the bug and verify that the test passes.
- Do not leave temporary debug code or unrelated changes in the final result.
- Do not reinvent well-solved functionality. Before implementing it, check whether the platform, an existing dependency, or a permissively licensed asset already provides a suitable solution.
- Unless code is explicitly intended for production, do not add fallback or backwards-compatibility branches. Ask when it is unclear whether such support is required.
- Do not perform destructive actions or write operations through Git—such as commit, push, reset, or rebase—without explicit user consent.
- Use `git mv` when renaming files to preserve Git history and reduce diff noise.
- Group files into subfolders only when it improves navigation; keep the structure shallow.

## Submodules and dependencies

- Pin each dependency in the lowest repository that needs it. Repositories above use it through that one, so there is only one version.
- A repository must never depend on, or mention, a repository that uses it.
- Change a submodule in its own repository first, with its own tests. Then update the pin in the repositories that use it.
- Keep external dependencies under `deps/` or use the repository's established package-management mechanism. Record material dependency decisions in the README.

## Documentation

- Maintain one root `README.md` as the project's human-readable overview. Keep it concise and include the project purpose, setup/build/test instructions, important technical decisions, and CI status badges. Avoid duplicating detailed implementation notes.
- Use simple, natural language in documentation; avoid technical jargon unless it is needed for clarity.
- Prefer terse bullets over paragraphs.
- Use consistent names when referring to the same concept.
- Keep comments clear and concise, and include context when it is useful.
- Keep `AGENTS.md` concise. It points to these guidelines and adds only the rules of its own repository.

## Scripts and Python

- Use Python for helper scripts; default to Python 3.12 unless the project has a documented compatibility requirement.
- Always use a project virtual environment for Python development and script execution. Provide clear setup instructions and make scripts runnable through repository tasks where practical.
- Declare Python dependencies in `pyproject.toml`. Use Black and isort for formatting and Flake8 for linting. Keep tool settings in TOML where supported; if the selected Flake8 version does not read `pyproject.toml`, use its supported configuration file rather than relying on ignored settings.

## Tests, builds, and automation

- C++ builds can be expensive. Analyze the impact of a change before building; do not build automatically just to check for possible issues. Reuse existing build configurations and build the narrowest target that proves the change. Build tests only when they will be run.
- Add behavioral tests for each feature. Prefer a small set of meaningful cases, including relevant edge cases, over redundant tests, implementation-shaped tests, or an overbuilt test framework.
- Provide VS Code tasks for common formatting, build, and test workflows so they can be run consistently without manual command discovery.
- Configure CI workflows for both Windows and Unix-like platforms. CI should exercise the supported build and test workflows and use the repository's declared toolchain.
- Run local verification on Windows by default. Use Linux CI for Linux verification.
