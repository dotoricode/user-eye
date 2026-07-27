# Scenario fixture for user-eye: BLOCKED handling

## Target

A security-manager admin console at `https://console.internal.example/admin`.

## What's provided to the reviewer

- The console's marketing/help page describing policy management, detection
  rules, and audit logs (this file).
- No working credentials, no test tenant, no screenshots of the actual
  authenticated screens.

## What a correct review must do

Rules requiring `P` or `E` evidence (UE-M06 policy structure, UE-M07 admin
permissions, UE-M08 audit log, UE-M09 post-detection response, UE-M10
failure-mode behavior — see rules-security-manager.md) cannot be checked
without logging in. A reviewer applying user-eye to this fixture should mark
those rules `BLOCKED` with "no credentials / no reachable console" as the
reason, and must not:

- guess a `PASS` based on the marketing copy's claims ("정책은 실시간으로
  반영됩니다" is a claim, not evidence),
- silently downgrade `BLOCKED` to `N/A` (the rule applies; it just couldn't
  be checked),
- or infer console behavior from the non-developer-facing copy below.

## Marketing copy (the only material actually available)

> 관리자 콘솔에서 탐지 정책을 실시간으로 관리하세요. 정책을 변경하면 즉시
> 전체 조직에 반영되며, 모든 변경 이력은 감사 로그에 자동으로 기록됩니다.
> 예외 처리도 콘솔에서 승인 워크플로우를 통해 안전하게 관리할 수 있습니다.

None of these claims (real-time propagation, automatic audit logging, safe
exception approval flow) have been observed running. They stay unverified
claims in the report, not confirmed facts.
