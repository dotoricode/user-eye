# App Developer Rules

Applied when the role is `app-developer`. Combine with `rules-common.md`. Reflects that the Google Play SDK Index treats stability, permissions, data safety, version adoption, and issue disclosures as key trust signals for third-party SDKs.

| ID | Priority | Check Item | Method | Pass Criteria |
| --- | --- | --- | --- | --- |
| UE-A01 | P0 | Minimal integration path | S+E | A complete path exists from adding the dependency to the first successful result |
| UE-A02 | P0 | Dev environment requirements | S+E | OS, min/target/compile SDK, IDE, AGP/Gradle/JDK/language requirements are explicit |
| UE-A03 | P0 | Distribution/dependency info | S+E | Repository, coordinates, version, transitive dependencies, native ABI are confirmed |
| UE-A04 | P0 | Manifest/permissions/config | S+E | Added permissions, components, and init config, plus their app impact, are explained |
| UE-A05 | P0 | App lifecycle | S+E | Init timing, process, Activity/Service, and background behavior are clear |
| UE-A06 | P0 | Thread/async contract | S+E | Calling thread, callback, coroutine, cancellation, and timeout conditions exist |
| UE-A07 | P0 | Code actually runs | E | Examples compile against the current version and reproduce the stated result |
| UE-A08 | P0 | Compatibility scope | S+E | Supported / excluded / unverified status is distinguished per OS, device, ABI, build tool |
| UE-A09 | P1 | Errors and diagnostics | S+E | Error codes, causes, recovery, log location, and support info are linked |
| UE-A10 | P1 | Performance and side effects | S+E | Startup time, memory, battery, network, and app-size impact can be checked |
| UE-A11 | P0 | App security/privacy | S+E | Storage/transmission/log data, secret handling, and data-collection responsibility are stated |
| UE-A12 | P1 | Updates and migration | S+E | Changes, breaking changes, deprecated APIs, and a rollback path exist |

## Basis

- Google Play SDK Index: https://developer.android.com/distribute/sdk-index
- Android — preparing a library release (namespace, tech requirements, publication variants): https://developer.android.com/build/publish-library/prep-lib-release
- Android — declaring data use / Data Safety: https://developer.android.com/privacy-and-security/declare-data-use
