# Operations and failure recovery
Service owner/SRE monitors admission availability, p95/p99 latency, queue age, dead letters, runner saturation, lease age, orphan count, evidence verification failures, model cost, false passes and tenant anomalies. Alert thresholds ratified per service. Redacted telemetry correlated by job/event/tenant; no raw prompt or customer data by default. Severity and notification follow bank policy.

| Incident | Containment and recovery |
|---|---|
| GEAP unavailable/model regression | Pause new affected reasoning jobs, retain deterministic runner path if independently authorised; downgrade autonomy, restore prior model/skill; no synthetic success |
| Queue/event loss | Stop affected promotion, reconcile SCM/CI cursor, replay idempotently, verify no stale artifact |
| Stuck runner or data/environment lease | Revoke/fence, cancel, cleanup and audit orphan; manual escalation if cleanup cannot be verified |
| Invalid evidence or key compromise | Quarantine receipts, revoke key and decisions as appropriate, stop gate enforcement, independent incident review |
| Cross-tenant leak/unauthorised action | Kill affected service/tenant, revoke credentials, preserve logs, invoke bank incident/privacy process |
| Budget surge | Throttle and cancel according to tenant policy; reconcile reserved vs billed usage; no hidden fallback |
| Critical escaped defect/false pass | Suspend cohort L4, restore existing review, seed protected regression and independent root-cause analysis |

Restore exercise: recover durable job store, outbox and registry, reconcile in-flight runs and leases, verify signed evidence against immutable refs, prove RTO/RPO and do not reissue prior PASS. Fail closed while unavailable. Bank-authorized emergency release outside ATAP remains separate and explicitly audited. Perform exit/export drill, test key rotation and retention, update runbook on each major release. No production readiness until on-call, access, metrics and recovery exercised.
