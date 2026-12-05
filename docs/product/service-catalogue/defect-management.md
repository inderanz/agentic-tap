# SVC-12 — Defect Management
Status: draft; release R2; accountable owner: App owner. Linked feature [SPEC-017](../../../specs/features/SPEC-017.md).

**Consumer outcome:** deduplicated defect, owner, suggested patch, rerun evidence. **Inputs:** verified failure, trace and repro. Admission resolves tenant/app/operation from trusted registration, validates versions, entitlements, classification and budget; service request is idempotent and returns a job reference. The worker follows the linked feature's preconditions, pins dependencies, records cost and produces typed result and evidence. On error, persist failure reason and cleanup leases; never fabricate success.

**Proposed SLO:** p95 5min triage. Measure p95 over accepted workload by size/risk, report failures and queue separately; availability inherited from catalogue. Budget: tenant-defined token, compute/time and concurrency ceilings reserved before dispatch; reconcile actual usage, stop on hard limit. Price/showback = metered variable usage plus allocated fixed cost; no pricing commitment.

**Guardrail:** Agent cannot close defect without verified fix. Escalate to App owner via approved work queue when blocked. Auth is tenant-scoped and resource-specific; service does not grant a release privilege. Version API, skill, policy and result schema; backward compatibility verified before rollout. Support owner publishes incident, retry and fallback path; existing bank process remains authoritative when ATAP unavailable.

**Acceptance:** positive request returns expected outcome with lineage; denied tenant request causes no downstream action; budget exhaustion/cancellation returns terminal state or cleanup pending; stale prerequisite cannot pass. Feature-specific cases in linked spec; evidence and SLO validation required before service activation.
