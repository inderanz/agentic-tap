# SPEC-014 — Skills lifecycle
Status: draft | Priority: P0 | Owner: QE lead | Requirements: BR-12;BR-15;FR-20;NFR-11 | Acceptance: AT-27

## Intent and boundaries
Deliver skills lifecycle as a tenant-scoped service capability. No new prod privilege, no unapproved data or model route, no autonomous release approval. Explicitly validate dependencies and version compatibility before execution. Approval required from PO, owner, architecture and risk/security as applicable.

## Inputs and preconditions
SKILL.md, owner, framework versions, allowed tools, benchmark. Resolve identity and tenant from verified claims and server registration, check service entitlement, approved region, risk tier, budget and immutable versions. If any required input is unknown, return typed BLOCK/REVIEW or reject admission; do not assume a default.

## Normative workflow
Review source and dependencies; scan for injection and unsafe commands; package digest; publish to approved GEAP Skill Registry where qualified; resolve allowlisted immutable version; canary and rollback under independent evaluation.

## Contracts and evidence
Use skill manifest, pinned version. Record correlation ID, spec/source/artifact (where applicable), policy, environment, oracle/skill versions, action outcome and costs; append audit events. Return a typed result and evidence links, not free-form assertions as success. Enforce leases, bounded retries and cancellation outside model. Data stays within approved boundary; redact logs and sanitize retrieved content. Agent decisions are proposals except specifically authorised low-risk actions; deterministic verifier owns pass/fail.

## Acceptance AT-27
Malicious skill or unapproved update rejected; every job records exact skill digests; rollback restores prior version without mutating old evidence. Test positive path, authorization denial, dependency unavailable, cancellation and audit trail. Test against synthetic fixtures first; evidence and owner signoff required before promotion.

## Delivery plan and exit
1. Confirm domain owners, current-state integration, data and risk boundaries. 2. Qualify native GEAP components and adapter; pin exact versions. 3. Implement contract and deterministic acceptance tests before reasoning layer. 4. Run negative and shadow evaluation; document SLO, rollback and runbook. 5. Obtain owner approval with immutable evidence. No actual execution has occurred. Feature flag defaults OFF until qualified.
