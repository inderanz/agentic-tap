# SPEC-021 — Evidence and deterministic gate
Status: draft | Priority: P0 | Owner: Independent assurance | Requirements: BR-14;FR-28;NFR-11 | Acceptance: AT-34

## Intent and boundaries
Deliver evidence and deterministic gate as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
trusted expected scope, mandatory case manifest, signed runner receipts, policy and time. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Verify signature/issuer/digest and replay; compare all scope fields; check chronology/TTL, uniqueness, mandatory case outcomes, approvals and attempts; persist append-only evidence; sign decision separately; consumer revalidates before promotion.

## Contracts and evidence
Use v2 receipt/gate schemas, semantic rules. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-34
Empty PASS, duplicate case, stale receipt, wrong artifact, missing mandatory case, bad signature, cancelled job and failed earlier attempt all prevent PASS. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
