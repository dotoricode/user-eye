# Security Manager Rules

Applied when the role is `security-manager`. Combine with `rules-common.md`.

| ID | Priority | Check Item | Method | Pass Criteria |
| --- | --- | --- | --- | --- |
| UE-M01 | P0 | Protected assets and scope | S+J | Assets, data, components, trust boundaries, and exclusions are explicit |
| UE-M02 | P0 | Risk scenario | S+J | Threat, vulnerable condition, impact, likelihood, and existing controls are linked |
| UE-M03 | P1 | Control-objective mapping | S | Features map to standards/policy/control objectives without overclaiming certification |
| UE-M04 | P0 | Detection/control scope | S+E | What's detected, what's missed, supported conditions, and fallback are disclosed |
| UE-M05 | P0 | Accuracy and uncertainty | S+E | False positive / false negative / indeterminate are distinguished with a handling policy |
| UE-M06 | P0 | Policy structure | S+P | Defaults, inheritance, priority, change impact, and versioning are confirmed |
| UE-M07 | P0 | Admin privileges | S+P | View/change/approve/exception permissions are separated by least privilege |
| UE-M08 | P0 | Evidence and audit log | S+P+E | Who/when/what/result is reproducible |
| UE-M09 | P0 | Post-detection response | S+P | Confirm, classify, block, exception, and escalation flow are connected |
| UE-M10 | P0 | Failure-mode security behavior | S+E | Fail-open/closed, server outage, latency, and disconnect behavior are specified |
| UE-M11 | P1 | Product/vulnerability lifecycle | S | Supported versions, patches, EOL, SBOM/dependency info, and disclosure path exist |
| UE-M12 | P0 | Privacy/regulatory claims | S+J | Collection purpose, retention, transfer, deletion, and compliance-claim basis exist |
| UE-M13 | P1 | Exceptions and tuning | S+P | Exception reason, owner, approval, expiry, and re-review record exist |
| UE-M14 | P1 | Operational integration | S+P+E | Delivery to SIEM/webhook/email/ticket/report and failure states are confirmed |

## Basis

- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework
- NIST SP 800-92 — log management guide: https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-92.pdf
- NIST SP 800-30 — risk assessment (threat × vulnerability × impact × likelihood, not raw difficulty): https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-30r1.pdf
