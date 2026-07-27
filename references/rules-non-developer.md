# Non-Developer Rules

Applied when the role is `non-developer`. Combine with `rules-common.md`.

| ID | Priority | Check Item | Method | Pass Criteria |
| --- | --- | --- | --- | --- |
| UE-N01 | P0 | Task-first entry point | S+V | "What you can do" appears before feature names |
| UE-N02 | P0 | Jargon burden | S+J | Technical terms requiring unexplained prior knowledge don't block the core flow |
| UE-N03 | P1 | Per-step cognitive load | S+V+P | No single step demands excessive judgment or input |
| UE-N04 | P1 | Concrete examples | S | Abstract explanations are backed by real input/output/screen examples |
| UE-N05 | P0 | Predictable consequences | S+V+P | Before acting, the user can tell what will change and whether it's reversible |
| UE-N06 | P0 | Permission/privacy explained | S+V+P | Why access is needed and what happens on refusal are both explained |
| UE-N07 | P0 | Completion confirmation | V+P | The user can tell whether the task succeeded and what to do next |
| UE-N08 | P1 | Help and support path | S+V+P | Docs, contact, or retry paths are easy to find when stuck |

## Applying this to technical content

Prefer showing purpose and impact before mechanism. For example, instead of "the rooting detection module runs at the native layer," say "we check whether the device environment has been tampered with; if the check fails, app use may be restricted." Don't delete the technical detail — move it behind an expandable section or a separate note.

## Basis

- GOV.UK Content Design — user needs: https://www.gov.uk/guidance/content-design/user-needs
- Nielsen Norman Group — 10 usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
