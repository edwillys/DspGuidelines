---
name: C and C++ guidelines
description: Coding, naming, formatting, and maintainability rules for C and C++ source.
applyTo: "**/*.{c,cc,cpp,cxx,h,hh,hpp,hxx}"
---

# C and C++ guidelines

Apply these rules to new and modified C/C++ code. Preserve established local conventions when they do not conflict with correctness or these requirements.

## Code organization and maintainability

- Keep each source file focused on one functionality or cohesive responsibility. Split unrelated functionality; do not split code into tiny files without a clear benefit.
- Keep each file at or below 1,000 lines. Prefer substantially smaller files when that improves navigation.
- Eliminate dead code, unused declarations, obsolete commented-out code, and temporary debug code before committing.
- Maximize reuse where it clarifies intent. Avoid duplicated behavior, but do not introduce abstractions that make simple code harder to understand.
- Keep test-framework headers and test-only helpers in test sources under the corresponding `test/` directory. Scope test include paths, dependencies, and compile definitions to test targets; production code and targets must not depend on them.
- Keep control flow direct and readable. Avoid `if` statements inside loops where a clear precomputation, filtering step, or algorithm removes them; do not distort a straightforward algorithm merely to avoid a branch.
- Prefer lookup tables for data-driven mappings when they are clearer and easier to extend than long conditional chains. Use `switch` when it is the clearest way to express a small, exhaustive set of cases.
- Avoid magic numbers. Give meaningful constants names and include units in names or nearby documentation when relevant. Do not name self-explanatory values that are intrinsic to the operation solely to satisfy this rule.
- This includes UI colors, sizes, offsets, opacity, stroke widths, timing, parameter limits, and serialized flags. Prefer one source of truth for shared values; group related geometry as named bounds rather than naming each coordinate separately. Do not use blanket diagnostic suppressions or anonymous `constexpr` tables to hide unexplained values.
- Use modern C++ features when they make code safer or clearer. Prefer readable, unsurprising code over cleverness.
- Do not compare `float` or `double` values directly with `==` or `!=`. Use a named, domain-specific tolerance when approximate equality is intended.
- Keep cyclomatic complexity modest: target at most 10 per function where the chosen metric supports it. Refactor complex control flow into cohesive helpers; document and justify exceptions. Cognitive complexity is a related but distinct metric, so do not report it as cyclomatic complexity.
- Do not add defensive checks for impossible states or ordinary edge cases without a real contract or failure mode. Specify expected inputs and cover meaningful edge cases in tests. Keep checks for untrusted input, public API boundaries, and actual safety requirements.
- Comments should explain intent, constraints, or non-obvious decisions. Keep them concise and human-friendly; do not narrate obvious code.

## Naming

Use the following project convention consistently. The prefixes are intentionally explicit; do not add multiple prefixes to the same name.

| Kind | Convention | Example |
| --- | --- | --- |
| Macro or named constant (`const`/`constexpr`) | `UPPER_SNAKE_CASE` | `MAX_BLOCK_SIZE` |
| Function | `lowerCamelCase` | `processBlock()` |
| Data member | `m` + `UpperCamelCase` | `mSampleRate` |
| Struct | `s` + `UpperCamelCase` | `sFilterState` |
| Enum type | `e` + `UpperCamelCase` | `eFilterMode` |
| Type alias / other named type | `t` + `UpperCamelCase` | `tSampleBuffer` |
| Class | `C` + `UpperCamelCase` | `CFilter` |
| Namespace | `N` + `UpperCamelCase` | `NAudio` |
| Global variable | `g` + `UpperCamelCase` | `gInstanceCount` |
| Local variable / parameter | `lowerCamelCase` | `blockSize` |

Prefer constants over mutable globals; avoid globals unless the design genuinely requires them. Use the same convention for enum values as for other constants. Do not use the class/struct/type prefixes for template parameters unless the codebase explicitly establishes that convention.

## Formatting and static analysis

- Use `.clang-format` for formatting and `.clang-tidy` for static-analysis configuration. `clang-tidy` is not a formatter.
- Run the repository's configured formatting and analysis tasks on changed code. Fix findings introduced by the change; do not silence diagnostics without a narrow, documented reason.
- Configure and use a complexity check when the selected tool supports the desired metric. Keep its threshold and any exceptions in the relevant tool configuration; do not treat a cognitive-complexity threshold as a cyclomatic-complexity threshold.

## Before finishing a C or C++ change

- Scan added and modified code, including tests and headers, for unnamed policy or design values, naming mismatches, missing direct includes, dead code, file size, and avoidable control-flow complexity.
- For audio or state changes, check bounded work, real-time constraints, sample-rate handling, precision boundaries, and state compatibility against the [real-time audio guidelines](realtime-audio.instructions.md).
- Run formatting, static analysis, and focused behavioral tests as applicable. Inspect the results, fix regressions, and state any unchecked requirement. Passing tooling does not replace the manual checks.
