# Server Developer Rules

Applied when the role is `server-developer`. Combine with `rules-common.md`. Looks beyond an understandable API contract to idempotency, retries, limits, versioning, and operability.

| ID | Priority | Check Item | Method | Pass Criteria |
| --- | --- | --- | --- | --- |
| UE-S01 | P0 | First-request path | S+E | A runnable example exists from auth to the first successful response |
| UE-S02 | P0 | API contract completeness | S+E | Method, path, headers, schema, required fields, and status codes are consistent |
| UE-S03 | P0 | Auth/authorization | S+E | Credentials, scopes, permission-failure behavior, rotation, and expiry handling exist |
| UE-S04 | P0 | Error model | S+E | Machine-readable code, user message, request ID, and recovery path exist |
| UE-S05 | P0 | Timeout/retry/idempotency | S+E | Retryable conditions and duplicate-side-effect prevention are clearly specified |
| UE-S06 | P1 | Rate limit/pagination | S+E | Limit values, headers, backoff, and page gap/duplicate conditions are explained |
| UE-S07 | P1 | Concurrency and consistency | S+E | Conflict, ordering, transaction, ETag, or concurrent-edit policy exist |
| UE-S08 | P1 | Events/webhooks | S+E | Signature, dedup, ordering, redelivery, and failure-storage policy exist |
| UE-S09 | P0 | Versioning/deprecation policy | S | Compatibility scope, breaking changes, EOL, and migration window exist |
| UE-S10 | P1 | Observability | S+E | Logs, metrics, traces, health checks, and correlation IDs exist |
| UE-S11 | P1 | Test environment | S+E | Sandbox, mocks, test data, and production differences are explained |
| UE-S12 | P0 | API security/data lifecycle | S+E | Access control, input validation, resource limits, retention/deletion, and sensitive-data handling exist |

## Basis

- Google AIP-155 — request IDs for safe retries: https://google.aip.dev/155
- Microsoft — REST API design guidance: https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design
- OWASP API Security Top 10 (2023) — object/property/function-level access control, auth, resource consumption, inventory, third-party trust: https://owasp.org/API-Security/editions/2023/en/0x11-t10/
