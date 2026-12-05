# SPEC-018 — Exploration and specialist journeys
Status: draft | Priority: P1 | Owner: QE and specialist leads | Requirements: BR-14;FR-24;NFR-13 | Acceptance: AT-31

## Intent and boundaries
Deliver exploration and specialist journeys as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
journey graph, charter, accounts, isolated target, approved thresholds. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Select UI/API/legacy/performance/resilience/security skill; timebox and constrain allowed targets; capture action trace and telemetry; reproduce finding using deterministic runner; require independent specialist approval where relevant.

## Contracts and evidence
Use exploration report, runner receipt. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-31
Browser agent notices transfer state discrepancy, but only deterministic replay proves defect; out-of-scope navigation stops; load/fault test aborts at limit; end-to-end journey reconciles actual downstream effects. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
