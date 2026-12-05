# SPEC-010 — Independent business oracles
Status: draft | Priority: P0 | Owner: Domain control owner | Requirements: BR-12;FR-16;NFR-11 | Acceptance: AT-23

## Intent and boundaries
Deliver independent business oracles as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
approved rule revision, criterion IDs, independent expected outputs. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Require business owner to define rule and exceptions; independent QE verifier authors deterministic oracle or model-independent reconciliation; pin digest and signature; enforce separate repo permissions; compare actual vs expected without agent access to hidden fixtures.

## Contracts and evidence
Use oracle record, evidence scope. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-23
Attempt by author agent to change expected balance is denied; ambiguous timezone produces REVIEW; same code defect with weak generated assertions fails independent oracle. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
