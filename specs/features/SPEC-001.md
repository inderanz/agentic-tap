# SPEC-001 — Identity and tenant isolation
Status: draft | Version: 0.1 | Owner: ATAP PO / engineering lead | Approval PR: TBD

## Outcome and scope
A tenant developer or CI identity can request only its authorised service/repo/environment. Links: FR-01, FR-11, NFR-03, NFR-06. See PRD and traceability matrix. Pilot: authorised nonprod synthetic data only. No production changes, risk exceptions or unapproved external providers.

## Interface
Token, trusted tenant record, action and immutable refs → signed scoped job context or deny. Normative schema proposals under `contracts/`; validate exact approved version. All requests are tenant-scoped and audited.

## Required behaviour
Validate token signature, issuer, audience, expiry and scope; resolve tenant from registry. Check service, repo and environment against authoritative allowlist, never user text. Enforce budget and region before model/tool calls. Separate developer, CI, runner, policy and reviewer identity.

## Acceptance and oracle
AT-01, AT-11, AT-12, AT-18 — see `docs/06-assurance/acceptance-tests.md` for Given/When/Then. Expected results must be authored/reviewed by independent domain or control owners, not inferred from the implementation under test. Cross-tenant read, production target, expired/replayed token and unknown issuer deny; no downstream tool call.

## NFR and evidence
Apply PRD NFRs and SEC-01–12 as relevant. Record job/trace IDs, source/spec/policy and tool version, deterministic test receipts and reviewer references. No secrets or raw PII in outputs. Validate budgets and failure states.

## Rollback and open decisions
Disable tenant and revoke identity; existing pipeline remains under existing policy. Actual bank IAM, data retention, risk thresholds, tool versions and approvals remain discovery/spike deliverables.

## Approval
PO, EA, applicable domain/control owner, security/risk: TBD via approved Git PR; implementation must not start before approval.
