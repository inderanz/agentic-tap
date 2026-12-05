# SPEC-020 — Governed evaluation and learning
Status: draft | Priority: P1 | Owner: Independent assurance | Requirements: BR-15;FR-26;NFR-13 | Acceptance: AT-33

## Intent and boundaries
Deliver governed evaluation and learning as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
frozen holdout, traces, approved candidate skill/model. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Run offline agent and application-quality evaluations separately; monitor sampled live agent traces; cluster errors; generate candidate instruction/skill changes via approved optimiser; compare holdout and safety; sign canary release and rollback.

## Contracts and evidence
Use benchmark manifest, evaluation report. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-33
Candidate that reads hidden answers or weakens controls rejected; lower cost but poorer critical detection rejected; failed canary rolls back. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
