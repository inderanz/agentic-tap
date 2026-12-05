# SPEC-017 — Defect resolution workflow
Status: draft | Priority: P1 | Owner: Engineering lead | Requirements: BR-11;FR-23;NFR-11 | Acceptance: AT-30

## Intent and boundaries
Deliver defect resolution workflow as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
failed receipt, logs, trace, spec and artifact. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Classify product/test/env/data/unknown; deduplicate with evidence fingerprint; create/update approved issue; hand off minimal repro to coding agent; independently rerun changed artifact and required regression; cap targeted rechecks at two.

## Contracts and evidence
Use defect record, job event. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-30
Environment failure is not product PASS; fix that hides assertion fails; duplicate delivery updates same defect; unresolved issue escalates. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
