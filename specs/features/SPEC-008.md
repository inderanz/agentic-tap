# SPEC-008 — Event-driven autonomy
Status: draft | Priority: P0 | Owner: Orchestration lead | Requirements: BR-11;FR-14;NFR-09 | Acceptance: AT-21

## Intent and boundaries
Deliver event-driven autonomy as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
PR/spec/artifact/deployment events, trusted app registry, event ID and revision. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Authenticate producer; persist event and dedup key before ack; resolve affected app and risk; coalesce superseded revisions without dropping mandatory work; build DAG; schedule bounded jobs with lease and fencing; reconcile missed events from SCM/CI.

## Contracts and evidence
Use event-envelope, job state machine. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-21
A signed webhook repeated 100 times yields one workflow; out-of-order revision never authorises newer artifact with older evidence. Kill switch stops new leases; in-flight late results are quarantined. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
