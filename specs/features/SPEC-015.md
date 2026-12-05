# SPEC-015 — Tenant and self-service control plane
Status: draft | Priority: P0 | Owner: Platform PO | Requirements: BR-13;FR-21;NFR-10;NFR-14 | Acceptance: AT-28

## Intent and boundaries
Deliver tenant and self-service control plane as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
application inventory, owners, identity, environment, risk, data class and budget. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Register tenant/application; prove IAM and network; expose eligible service catalogue; enforce per-operation resource ACL; issue service account bindings; onboarding smoke/negative tests; offboard with retention and access revocation.

## Contracts and evidence
Use tenant registration, service catalogue. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-28
Unknown app or spoofed tenant rejected; revocation prevents new calls and queued execution; tenant export excludes other tenants. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
