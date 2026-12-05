# SVC-11 — Security Testing
Status: draft; release R3; accountable owner: Security owner. Linked feature [SPEC-018](../../../specs/features/SPEC-018.md).

**Consumer outcome:** scanner evidence and specialist review reference. **Inputs:** approved scope, scanner config and controls. Admission resolves tenant/app/operation from trusted registration, validates versions, entitlements, classification and budget; service request is idempotent and returns a job reference. The worker follows the linked feature's preconditions, pins dependencies, records cost and produces typed result and evidence. On error, persist failure reason and cleanup leases; never fabricate success.

**Proposed SLO:** per scanner profile. Measure p95 over accepted workload by size/risk, report failures and queue separately; availability inherited from catalogue. Budget: tenant-defined token, compute/time and concurrency ceilings reserved before dispatch; reconcile actual usage, stop on hard limit. Price/showback = metered variable usage plus allocated fixed cost; no pricing commitment.

**Guardrail:** No autonomous sign-off or out-of-scope probing. Escalate to Security owner via approved work queue when blocked. Auth is tenant-scoped and resource-specific; service does not grant a release privilege. Version API, skill, policy and result schema; backward compatibility verified before rollout. Support owner publishes incident, retry and fallback path; existing bank process remains authoritative when ATAP unavailable.

**Acceptance:** positive request returns expected outcome with lineage; denied tenant request causes no downstream action; budget exhaustion/cancellation returns terminal state or cleanup pending; stale prerequisite cannot pass. Feature-specific cases in linked spec; evidence and SLO validation required before service activation.
