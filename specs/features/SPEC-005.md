# SPEC-005 — Verified evidence and deterministic gate
Status: draft | Version: 0.1 | Owner: ATAP PO / engineering lead | Approval PR: TBD

## Outcome and scope
A technical pass is reproducible and cannot be invented by an agent. Links: FR-06, FR-08, FR-12, NFR-04. See PRD and traceability matrix. Pilot: authorised nonprod synthetic data only. No production changes, risk exceptions or unapproved external providers.

## Interface
Trusted signed receipts, immutable job scope, policy version → signed technical decision. Normative schema proposals under `contracts/`; validate exact approved version. All requests are tenant-scoped and audited.

## Required behaviour
Verify issuer, signature, digest, env/config, spec, suite, fixture, timestamps, attempts and completeness. Missing or failed required cases BLOCK; flaky/contradictory evidence never silently pass. REVIEW_REQUIRED for valid complete evidence with required approval outstanding. Distinct release authority. Sign decision with separate key; CI independently verifies exact bindings and validity.

## Acceptance and oracle
AT-06, AT-07, AT-08, AT-12, AT-17 — see `docs/06-assurance/acceptance-tests.md` for Given/When/Then. Expected results must be authored/reviewed by independent domain or control owners, not inferred from the implementation under test. Forged, expired, stale, failed, cancelled or missing evidence blocks; model cannot change decision.

## NFR and evidence
Apply PRD NFRs and SEC-01–12 as relevant. Record job/trace IDs, source/spec/policy and tool version, deterministic test receipts and reviewer references. No secrets or raw PII in outputs. Validate budgets and failure states.

## Rollback and open decisions
Disable enforcement under approved change, existing authorised gate remains; retain all receipts. Actual bank IAM, data retention, risk thresholds, tool versions and approvals remain discovery/spike deliverables.

## Approval
PO, EA, applicable domain/control owner, security/risk: TBD via approved Git PR; implementation must not start before approval.
