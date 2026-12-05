# SPEC-022 — Service API, capacity and cost
Status: draft | Priority: P0 | Owner: Integration lead and FinOps | Requirements: BR-13;FR-27;FR-29;NFR-12;NFR-14 | Acceptance: AT-35

## Intent and boundaries
Deliver service api, capacity and cost as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
client identity, versioned operation, tenant budget, admission request. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Authenticate and authorize resource context; reserve budget/concurrency atomically; enqueue durable job; return status, cancel and evidence links; meter usage and reconcile; throttle noisy tenants; expose MCP thin adapter with same enforcement.

## Contracts and evidence
Use OpenAPI, MCP and job state. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-35
Two concurrent jobs cannot overspend reserved budget; incompatible client denied; repeated identical request yields same job, conflicting payload 409; one tenant saturation does not starve others. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
