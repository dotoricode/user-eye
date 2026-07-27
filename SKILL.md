---
name: user-eye
description: Verify a document or product from the perspective of a specific user role (non-developer, app developer, server developer, or security manager) using evidence-graded checks, not a single pass/fail score. Use when the user asks to review a manual, SDK doc, API spec, admin console, or UI from a real user's point of view, wants role-specific findings, or asks "will this actually work for X user", "is this actually verified", "check this like a Y would". Do not use for pure grammar/wording polish (see korean-humanizer or ko-doc-audit) or for generic code review (see code-review).
---

# User Eye

Verify what a document or product actually does for a specific kind of user — not what the source claims it does. The skill exists because two failure modes are common in ad hoc reviews: declaring something "fine" without executing it, and collapsing many unverified findings into one reassuring score. Both are structurally disallowed here.

## Boundary

- Use this skill to answer: `Can the target user, in this role, do the task and trust the result?`
- Use `ko-doc-audit` instead when the only question is whether Korean prose is clear and non-empty.
- Use `plan-audit` instead when the target is a plan/roadmap, not a shippable doc or product.
- Do not turn a verification into implementation. Report findings and role-specific improvements; do not silently rewrite the target unless asked.
- Reports to the user are written in Korean regardless of this file's language, unless the user's own messages are in English.

## Core rules (non-negotiable)

- **No score.** Never collapse findings into one 0–100 number. Report separately: critical gate (any P0 `FAIL`), verification coverage, confirmed pass rate, and the not-verified list. See `references/evidence-and-severity.md`.
- **Static reading is not proof of behavior.** A rule whose pass criteria requires `V`, `P`, or `E` evidence cannot be marked `PASS` from source text alone (`S`) — mark it `NOT VERIFIED` instead.
- **Automated checks are partial.** Passing an automated accessibility/lint check is evidence, not a full-compliance claim. Never say "fully accessible" or "fully compliant" on automated evidence alone.
- **Playwright MCP is conditional**, not default. Only invoke it when the target is an executable web UI or admin console (see `references/artifact-routing.md`). Do not open a browser for Markdown/PDF, static screenshots, SDK docs, or native apps.
- **Terminology is not removed by default.** Keep terms the role actually needs; explain them on first use instead of deleting them.
- **No login = `BLOCKED`, not an estimate.** If access, environment, or a dependency is unavailable, mark `BLOCKED` and say what's missing — never guess the behavior.
- **Role assumptions must be stated.** If a role is inferred rather than given, say so in the report; only ask the user when the inferred role would materially change the findings.

## Procedure

### 1. Identify target and purpose

Determine what the artifact actually is (doc format, live product, SDK, API spec, console) and what the requester wants to know. Read `references/artifact-routing.md` to map the artifact type to its default checks and to decide whether Playwright MCP applies.

### 2. Select the user role(s)

Read `references/audience-model.md`. Pick one of: non-developer, app developer, server developer, security manager.

- If the user names a role, use it.
- If not, infer the most likely role from the target and task, state the inference in the report, and proceed.
- If two roles are both clearly load-bearing (e.g., an SDK doc read by both app developers and security reviewers), apply the common rules plus both role rule sets, and note this in the report.
- Only stop and ask the user when the choice would change which findings are surfaced as top issues.

### 3. Compose the rule set

Combine `references/rules-common.md` (UE-C01–14, always applied) with the selected role file(s):

- `references/rules-non-developer.md` (UE-N01–08)
- `references/rules-app-developer.md` (UE-A01–12)
- `references/rules-server-developer.md` (UE-S01–12)
- `references/rules-security-manager.md` (UE-M01–14)

`scripts/compose_checklist.py` can generate this combined table mechanically:

```bash
python3 scripts/compose_checklist.py --audience <role> [--audience <role2>] --artifact <artifact-type>
```

### 4. Choose verification methods

For each rule, the required method (`S`/`V`/`P`/`E`/`J`) is fixed by the rule table — it is not a matter of convenience. Only run Playwright or execute code/API calls when the artifact type in `references/artifact-routing.md` supports it. Follow `references/playwright-protocol.md` for locator and assertion conventions when Playwright is used: role/text-based locators and auto-retrying assertions, never fixed sleeps or blind coordinates.

### 5. Judge each rule

Apply `references/evidence-and-severity.md`:

- Status: `PASS / FAIL / NOT VERIFIED / BLOCKED / N/A`
- Evidence grade: `E0` (assumption) through `E4` (flow + code/log/test cross-checked)
- A rule cannot be `PASS` unless the evidence grade matches what its method column requires.

### 6. Report

Follow `references/output-contract.md`. The report is evidence-first: it names what was actually checked, what could not be checked and why, and what the user-facing impact is — before any recommendation. No single score. Report in Korean.

## Reference index

| File | Use when |
| --- | --- |
| `references/audience-model.md` | Choosing or confirming the user role |
| `references/artifact-routing.md` | Deciding which methods (S/V/P/E) and whether Playwright applies |
| `references/rules-common.md` | Always loaded |
| `references/rules-non-developer.md` | Role = non-developer |
| `references/rules-app-developer.md` | Role = app developer |
| `references/rules-server-developer.md` | Role = server developer |
| `references/rules-security-manager.md` | Role = security manager |
| `references/playwright-protocol.md` | Any Playwright MCP step |
| `references/evidence-and-severity.md` | Every judgment and the final result gate |
| `references/output-contract.md` | Writing the final report |
| `references/research-basis.md` | Citing why a rule exists |

## Scripts

- `scripts/validate_rule_tables.py` — validates the rule tables under `references/` (unique IDs, required columns, valid method tokens, non-empty pass criteria). Run after editing any `rules-*.md` file.
- `scripts/compose_checklist.py` — generates a combined checklist for a given role + artifact type.
- `scripts/install.sh` — copies this skill to the configured agent skill directories (including `~/.claude/skills`, the one Claude Code itself reads) and verifies identical sha256 across copies. `--dry-run` by default.
