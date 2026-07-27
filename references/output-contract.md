# Output Contract

The final report goes to the user in Korean (unless the user has been writing in English), regardless of the language of this skill's internal reference files.

## Structure

1. **대상과 판단한 역할** — What was reviewed, which role(s) were applied, and whether the role was stated by the user or inferred (say so explicitly if inferred).
2. **결과 요약** (no single score):
   - Critical gate: P0 `FAIL` 존재 여부
   - 검증 커버리지: `(PASS + FAIL) / 적용 가능한 전체 규칙`
   - 확인된 통과율: `PASS / (PASS + FAIL)`
   - 미검증 목록 건수: `NOT VERIFIED + BLOCKED`
3. **규칙별 판정표** — ID, 판정(PASS/FAIL/NOT VERIFIED/BLOCKED/N/A), 증거 등급(E0–E4), 근거(무엇을 어떻게 확인/왜 확인 못 했는지).
4. **치명적 실패 (P0 FAIL)** — 각각에 대해 실제 사용자 영향과 재현 방법.
5. **미검증/차단 항목** — 왜 확인하지 못했는지, 확인하려면 무엇이 필요한지.
6. **역할별 개선 제안** — 우선순위 순. 역할이 둘 이상이면 역할별로 구분해서 제시 (두 역할의 우선순위가 다르게 나오는 것이 정상).

## Rules for writing the report

- Never state a `PASS` for a rule whose evidence grade doesn't match its required method (see `evidence-and-severity.md`).
- Never summarize "전체적으로 접근성이 좋습니다" or similar on automated-check evidence alone; name what was actually checked.
- Keep technical terms the role needs; explain unfamiliar official terms briefly on first use rather than deleting them.
- When a role was inferred, put the inference and its basis in section 1, not buried in a footnote.
- If two roles were both applied, keep sections 3–6 separated by role rather than merging findings into one undifferentiated list.
- Do not turn this report into an implementation task. If the user wants the underlying artifact fixed, say so is a separate next step and wait for confirmation.

## Expected outcomes for scenarios without a runnable fixture

Three scenarios have runnable fixtures under `tests/fixtures/scenarios/` and are exercised directly (see `SKILL.md` verification and the plan's test plan): a non-developer manual, an OpenAPI spec, and a login-blocked console. The remaining five scenarios from the original design brief are documented here as expected-outcome checklists instead of fixtures, so a reviewer can still sanity-check behavior against them by construction:

- **Android SDK integration manual + sample app** — role = app-developer; UE-A07 (code actually runs) and UE-A08 (compatibility scope) require real build/run (`E`), not just reading the manual; a manual with plausible-looking code samples that were never compiled should get `NOT VERIFIED` on UE-A07, not `PASS`.
- **Security-manager admin console** — Playwright drives policy change → detection confirmation → log → response, per `playwright-protocol.md`; a console that only shows a settings screen without confirming downstream detection effect should get `NOT VERIFIED` on UE-M04/UE-M09, not `PASS`.
- **UI that only passed an automated accessibility check** — per `evidence-and-severity.md`, an automated pass is `E2` at best and does not license "fully accessible"; UE-C11 stays `NOT VERIFIED` or `PASS` only for the specific checks the automated tool actually covers, never a blanket accessibility `PASS`.
- **UI that looks good but has an incomplete accessibility tree** — visual review (`V`) and accessibility-tree review (`P`) are reported as separate evidence per `playwright-protocol.md`; a good screenshot does not offset a broken tree, and vice versa.
- **One manual serving multiple user roles** — compare each role's entry point and how much is behind progressive disclosure (UE-C01, UE-C05); different roles are expected to get different top improvements, not a single shared list.
