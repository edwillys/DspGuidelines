---
name: review-local
description: Review changes in this repository against the shared DSP guidelines.
---

# Local repository review

Review the requested change set. Accept one optional argument:

- `staged`: review the Git index (`git diff --cached`).
- `unstaged`: review tracked working-tree changes (`git diff`) and relevant untracked files.
- `both`: review staged and unstaged changes, including relevant untracked files. This is the default.

Keep staged and unstaged changes distinct when their contents or intent differ. Do not include unrelated pre-existing changes.

Read and apply:

- [General guidelines](../../instructions/shared/general.instructions.md)
- [C and C++ guidelines](../../instructions/shared/c-cpp-guidelines.instructions.md)
- [Real-time audio guidelines](../../instructions/shared/realtime-audio.instructions.md)
- [VST plugin guidelines](../../instructions/plugin/vst-plugin.instructions.md), only in a repository that contains plugins
- The rules in the `AGENTS.md` of the repository under review

## Review process

1. Establish the exact change set using the requested argument and inspect relevant code, tests, and directly related documentation.
2. Use the linked guidelines as the source of truth and apply every provision relevant to the change. Do not duplicate their detailed rules in this skill.
3. Apply the C/C++ completion checklist to changed C/C++ code and relevant tests. Check applicable formatting and static-analysis results.
4. Report only actionable, evidence-based issues in these categories: correctness, maintainability, scalability, performance, readability, and completeness. For performance, evaluate CPU and memory cost and identify practical optimization opportunities. Consider each category separately; say "None" when there are no issues, and do not force a finding into a category. For completeness, assess whether all necessary tests, documentation/comments, and planned code changes are included.
5. For every issue, identify the changed file and line, explain its impact, assess risk and effort, and propose a detailed fix. Risk is `Critical`, `High`, `Medium`, or `Low`; effort is `S`, `M`, or `L`. Use `N/A` when a category has no applicable changes to assess.
6. For each category, also note what was done well and give a quality rating from 1 to 5 (5 is strongest). Base the rating on the reviewed change, not the repository as a whole; briefly justify it.
7. End with a summary table of all issues, with columns for risk, effort, category, and a one-line fix proposal. If there are no issues, state that explicitly and use an empty-issues row or equivalent.

## Guideline coverage

Use the linked guidelines directly for the detailed criteria; do not restate their rules here. Apply relevant requirements under correctness, maintainability, scalability, readability, and completeness. For Python changes, use the Python provisions in the general guidelines.

For algorithm changes, run a parallel, independent investigation of the selected algorithm. Compare plausible alternatives against the change's goals and constraints to decide whether the choice is appropriate or a better option exists; use reliable technical sources for non-obvious tradeoffs. If an explicit implementation constraint requires the selected algorithm, assess compliance with that constraint rather than recommending incompatible alternatives. Report the rationale and any actionable concern under correctness.

Use this report structure:

## Correctness — Rating: N/5
- **Issues:** [each issue with file/line, impact, risk, effort, and detailed fix; or None]
- **Done well:** [specific positive observations]

Repeat the same format for **Maintainability**, **Scalability**, **Performance**, **Readability**, and **Completeness**.

## Issue summary
| Risk | Effort | Category | Fix |
| --- | --- | --- | --- |

Mention important validation that was not run. Do not treat every guideline as an unconditional reason to reject a change: apply requirements in context, distinguish functional risks from preferences, and do not invent findings for unchanged code.
