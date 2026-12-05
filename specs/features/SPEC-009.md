# SPEC-009 — Quality knowledge and impact
Status: draft | Priority: P0 | Owner: Knowledge lead | Requirements: BR-12;FR-15;NFR-10 | Acceptance: AT-22

## Intent and boundaries
Deliver quality knowledge and impact as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
versioned catalogue, contracts, deployments, controls and test links. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Ingest signed source snapshots with validity intervals and ACL; resolve canonical IDs; traverse changed components to callers, events, business journeys and required controls; select mandatory tests plus risk-based candidates; attach path evidence and missing edges.

## Contracts and evidence
Use graph ontology, impact snapshot. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-22
A changed transfer event selects settlement and reconciliation; stale/missing dependency forces broader suite or REVIEW, never narrower coverage. Tenant A cannot query tenant B private graph. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
