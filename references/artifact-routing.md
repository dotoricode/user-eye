# Artifact Routing

Maps the target artifact type to its default checks and whether Playwright MCP applies. Pick the row that matches the actual target before selecting rules — do not default to "executable web UI" behavior for a document.

Method legend: `S` static source review, `V` rendering/screenshot review, `P` Playwright live flow, `E` build/API/test execution, `J` user-perspective judgment.

| Target | Default checks | Playwright MCP | Additional checks |
| --- | --- | --- | --- |
| Markdown / PDF / raw manual | Content, terminology, structure, gaps | Not used | Links, code samples, doc rendering |
| Static HTML manual | Content, information architecture, responsiveness | Conditional | Links, search, nav, mobile layout |
| Screenshot / design mock | Visual hierarchy, copy, state representation | Not used | Accessibility, cross-screen consistency |
| Executable web UI | Real user flow | Used | State transitions, errors, keyboard, responsive |
| Admin console | Policy configuration and response flow | Used | Permissions, audit log, exception handling |
| App SDK / sample project | Install, build, run | Not used | Build, tests, logs, device verification |
| API spec / server SDK | Contract, failure, operational flow | Usually not used | Request execution, schema, error/retry |
| Native app | App's own execution environment | Not via this MCP | App-specific test tools, screenshots, logs |

## Why Playwright is conditional, not default

Playwright MCP reads the accessibility tree, which gives a structured, reliable view of page state and real interaction — strong for verifying semantic structure and behavior. It cannot judge visual hierarchy, truncation, color, or spacing; those need a separate screenshot review. This is a design judgment based on the tool's documented behavior, not a limitation to work around by skipping visual review.

When Playwright is used, follow `references/playwright-protocol.md`: role/text-based locators and auto-waiting/retrying assertions. Never rely on fixed coordinates or blind `sleep`.

## Routing decision

1. Identify the artifact type from the row above.
2. If the row's Playwright column is "Not used", do not invoke Playwright MCP even if a live version of the product exists elsewhere — verify against the artifact actually provided.
3. If "Conditional", invoke it only when a real, navigable instance of the HTML is reachable; otherwise treat as static and mark P-required rules `NOT VERIFIED`.
4. If "Used", Playwright is expected; skipping it because "the static content looks fine" is not acceptable — rules requiring `P` stay `NOT VERIFIED` until actually run.
5. For "Usually not used" (API spec/server SDK), prefer direct HTTP/API execution (`E`) over browser automation.
