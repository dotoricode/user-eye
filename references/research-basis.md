# Research Basis

Standards and sources cited across `references/*.md`, with the version/scope actually relied on and the date each was last checked against this skill's rule wording. Update this table whenever a rule table is edited to cite a different or newer source.

| Source | Version / scope used | Checked | Applies to |
| --- | --- | --- | --- |
| GOV.UK Content Design — user needs | Current guidance page | 2026-07 | `audience-model.md`, `rules-non-developer.md` |
| Nielsen Norman Group — 10 usability heuristics | Canonical 10-heuristic list | 2026-07 | `rules-common.md`, `rules-non-developer.md` |
| Digital.gov — plain language guidelines | Current guidance page | 2026-07 | `rules-common.md` |
| Diátaxis documentation framework | Current framework (tutorials/how-to/reference/explanation) | 2026-07 | `rules-common.md` |
| W3C WCAG 2.2 — Understanding docs | WCAG 2.2 | 2026-07 | `rules-common.md` (UE-C11, UE-C12) |
| W3C — limits of automated ACT rules | Current guidance | 2026-07 | `evidence-and-severity.md` |
| Google Play SDK Index | Current index criteria | 2026-07 | `rules-app-developer.md` |
| Android — preparing a library release | Current AGP guidance | 2026-07 | `rules-app-developer.md` (UE-A03) |
| Android — declaring data use / Data Safety | Current Play policy | 2026-07 | `rules-app-developer.md` (UE-A11) |
| Google AIP-155 | Request IDs / idempotency | 2026-07 | `rules-server-developer.md` (UE-S05) |
| Microsoft — REST API design guidance | Azure Architecture Center, current | 2026-07 | `rules-server-developer.md` |
| OWASP API Security Top 10 | 2023 edition | 2026-07 | `rules-server-developer.md` (UE-S12) |
| NIST Cybersecurity Framework | CSF 2.0 | 2026-07 | `audience-model.md`, `rules-security-manager.md` |
| NIST SP 800-92 | Log management guide | 2026-07 | `rules-security-manager.md` (UE-M08) |
| NIST SP 800-30 rev.1 | Risk assessment | 2026-07 | `rules-security-manager.md` (severity framing) |
| Playwright MCP | Current README | 2026-07 | `playwright-protocol.md` |
| Playwright — best practices | Current docs | 2026-07 | `playwright-protocol.md` |
| ACM Queue — developer experience research | "Developer Experience" (feedback loops, cognitive load, flow) | 2026-07 | `audience-model.md` (app/server developer framing) |

## Maintenance

- When a source updates its edition (e.g. OWASP API Security Top 10 moves past 2023, WCAG moves past 2.2), update the affected rule's pass criteria if the substance changed, and update this table's "Version / scope used" and "Checked" columns.
- Do not cite a source here that no rule actually depends on — keep this table in sync with real usage, not aspirational reading.
