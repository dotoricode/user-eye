# Evidence and Severity

## Judgment status

| Status | Meaning |
| --- | --- |
| `PASS` | The rule's pass criteria was confirmed using the required method |
| `FAIL` | A reproducible violation or omission was confirmed |
| `NOT VERIFIED` | Insufficient material or environment to confirm |
| `BLOCKED` | Could not check due to login, permissions, environment, or an external dependency |
| `N/A` | The rule does not apply to this artifact |

A rule cannot be marked `PASS` from static reading alone if its method column includes `V`, `P`, or `E`. Example: a UI showing "Success!" in copy is not proof the action succeeded — if it wasn't actually executed, the rule is `NOT VERIFIED`, not `PASS`.

## Evidence grade

| Grade | Evidence |
| --- | --- |
| `E0` | Assumption, or no material available |
| `E1` | Static confirmation of source/original text |
| `E2` | Confirmed via rendering/screenshot |
| `E3` | Reproduced via a real user flow |
| `E4` | Flow cross-checked against code/logs/test results |

Grade must match the method column: a rule requiring `E` (execution) needs at least `E3`; a rule requiring only `S` can be satisfied at `E1`. Do not report a higher grade than what was actually done.

## Result gates

Do not collapse results into one 0–100 score. Report these separately instead:

- **Critical gate**: whether any P0 rule is `FAIL`
- **Verification coverage**: `(PASS + FAIL) / applicable rules`
- **Confirmed pass rate**: `PASS / (PASS + FAIL)`
- **Not-verified list**: `NOT VERIFIED + BLOCKED`, each with why
- **Top improvements per role**

This separation exists specifically so that a large `NOT VERIFIED` count cannot be hidden behind a high aggregate score. A report with 90% confirmed pass rate but only 20% verification coverage is not a strong result — say both numbers.

## Common mistakes to avoid

- Marking `PASS` because the source *claims* success, when the method requires execution.
- Marking a whole category (e.g. "accessibility") `PASS` because one automated check passed.
- Treating `BLOCKED` (couldn't check) the same as `N/A` (doesn't apply) — they have different implications for the requester.
- Reporting an aggregate score instead of the four separated metrics above.
