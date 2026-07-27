# Audience Model

Four user roles. They are not a difficulty ladder — they are different concerns over the same artifact. The same SDK doc can be read by an app developer (how do I integrate this) and a security manager (what does this collect) at the same time, with different top findings.

The role-to-standard mapping below is a design model applied to four roles defined for this skill, not a mapping those standards define themselves.

## Role concerns

| Role | Wants to know first | Cares about | Avoid producing |
| --- | --- | --- | --- |
| Non-developer | What can I do, and what should I do right now | Purpose, state, next action, result, recovery, trust | Internal architecture explanations, unexplained error codes, excessive choices |
| App developer | How do I integrate this and what does it affect | Install, build, OS compatibility, app lifecycle, permissions, performance, errors | Incomplete code samples, missing version conditions, docs that only explain internal SDK structure |
| Server developer | What's the contract and how do I handle failure | API contract, auth, errors, retries, idempotency, limits, observability | Happy-path-only examples, vague errors, hidden limits |
| Security manager | What is detected/controlled, and what's the evidence and response | Scope, risk, policy, detection accuracy, logs, audit, response, exceptions | Unsupported "it's safe" claims, hidden detection gaps |

## Basis (design rationale, not a direct classification)

- Non-developer rules draw on needs-first content design and general usability heuristics: GOV.UK's guidance to identify the user, their goal, and the information they need before writing; Nielsen's heuristics on system status visibility, real-world match, user control, and error prevention/recovery. See `references/research-basis.md`.
- App/server developer rules apply the three axes of developer experience: feedback loops, cognitive load, and flow — accuracy alone is not enough if a developer can't quickly get a result and diagnose a problem.
- Security manager rules draw on identify/protect/detect/respond/recover plus the governance function added in CSF 2.0.

## Role selection when unspecified

1. Infer the most likely role from the artifact and the stated task.
2. State the inference explicitly in the report — never silently assume a role.
3. If two roles are both load-bearing for the same artifact, apply common rules plus both role rule sets together.
4. Only ask the user when the result would materially differ between the plausible roles.
