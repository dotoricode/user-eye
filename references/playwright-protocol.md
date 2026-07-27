# Playwright Protocol

Use only when `references/artifact-routing.md` says Playwright applies for the current target. This file governs *how* to use it once that decision is made — it does not re-argue *whether* to use it.

## When to invoke

- Executable web UI: yes, to verify real user flows.
- Admin console: yes, to verify policy → detection → log → response flows.
- Static HTML manual: conditional — only if a real, navigable instance is reachable.
- Everything else in `artifact-routing.md` (Markdown/PDF, screenshots, SDK/sample projects, API specs, native apps): no.

## How to interact

- Prefer role- and text-based locators (`getByRole`, `getByText`, accessible name) over CSS selectors tied to implementation details, and never raw pixel coordinates.
- Use auto-waiting, auto-retrying assertions instead of fixed `sleep`. If a state transition is slow, wait on the specific condition, not a timer.
- Take a snapshot (accessibility tree) before deciding an element is missing — the tree confirms semantic structure, not visual layout.
- Take a screenshot in addition to the snapshot whenever the rule under test also has a `V` (rendering) requirement — the two are not substitutes for each other. The accessibility tree cannot judge visual hierarchy, truncation, color, or spacing; a screenshot cannot confirm semantic roles or actual keyboard/focus behavior. A rule needing both `V` and `P` evidence needs both artifacts.
- Reproduce error and empty/loading states explicitly — do not infer them from the happy path.
- For admin consoles: change a setting, then verify its effect downstream (detection behavior, log entry) in the same session, not by re-reading the setting screen.

## What a Playwright pass proves — and doesn't

- A successful Playwright run proves the state, action, or transition it directly exercised.
- It does not prove full WCAG conformance, full cross-browser support, or correctness of states it did not exercise. Say specifically what was run; don't generalize from it.

## Basis

- Playwright MCP (accessibility-tree based interaction): https://github.com/microsoft/playwright-mcp
- Playwright — best practices (locators, auto-retrying assertions): https://playwright.dev/docs/best-practices
