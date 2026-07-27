# Common Rules

Applied to every review regardless of role. Combines plain-language writing, user-needs research, usability heuristics, Diátaxis documentation structure, and WCAG 2.2.

Method legend: `S` static source review, `V` rendering/screenshot review, `P` Playwright live flow, `E` build/API/test execution, `J` user-perspective judgment.

| ID | Priority | Check Item | Method | Pass Criteria |
| --- | --- | --- | --- | --- |
| UE-C01 | P0 | User and core task defined | S+J | The target user, the task they're trying to do, and what success looks like are identifiable |
| UE-C02 | P0 | Role assumptions stated | S+J | Skill level, permissions, and environment are not asserted without basis |
| UE-C03 | P1 | User's own language | S+J | Uses terms the user recognizes instead of internal/system terminology |
| UE-C04 | P1 | Accurate, explained terminology | S+J | Necessary formal terms are kept and explained on first use |
| UE-C05 | P1 | Progressive disclosure | S+V | Core actions and detailed technical information are visually/structurally separated |
| UE-C06 | P1 | Findability | S+V+P | Needed information is reachable via headings, TOC, search, or links alone |
| UE-C07 | P0 | System status visibility | V+P | Processing/success/failure/waiting states and the next action are shown |
| UE-C08 | P0 | User control | V+P | Cancel, back, edit, retry, or a safe exit path exists |
| UE-C09 | P0 | Error prevention and recovery | S+V+P | Prevention exists, and on error the cause, impact, and fix are provided |
| UE-C10 | P1 | State completeness | S+V+P | Normal, loading, empty, error, no-permission, and network-failure states are covered |
| UE-C11 | P0 | Baseline accessibility | V+P | Keyboard, focus, labels, alt text, contrast, and zoom are reviewed |
| UE-C12 | P1 | Responsive coverage | V+P | No truncation or lost functionality on major mobile/desktop screen sizes |
| UE-C13 | P1 | Consistency | S+V+P | The same concept, action, and state use the same name and pattern everywhere |
| UE-C14 | P0 | Claim matches evidence | S+P+E | Nothing unverified by execution, source, or logs is declared passing |

## Basis

- GOV.UK Content Design — user needs: https://www.gov.uk/guidance/content-design/user-needs
- Nielsen Norman Group — 10 usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
- Digital.gov — plain language guidelines: https://digital.gov/guides/plain-language
- Diátaxis documentation framework: https://diataxis.fr/
- W3C — WCAG 2.2 Understanding docs: https://www.w3.org/WAI/WCAG22/Understanding/
- W3C — limits of automated ACT rules (automated pass ≠ full WCAG compliance): https://www.w3.org/WAI/WCAG22/Understanding/understanding-act-rules
