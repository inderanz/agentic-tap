# SPEC-004 — Test proposal and scoped execution
Status: draft | Version: 0.1 | Owner: ATAP PO / engineering lead | Approval PR: TBD

## Outcome and scope
Reuse existing CI tests and propose new tests without unsafe writes. Links: FR-04, FR-05, FR-13. See PRD and traceability matrix. Pilot: authorised nonprod synthetic data only. No production changes, risk exceptions or unapproved external providers.

## Interface
Approved plan, suite revision, fixture, digest, target → test diff or signed runner job. Normative schema proposals under `contracts/`; validate exact approved version. All requests are tenant-scoped and audited.

## Required behaviour
Generate diff in isolated workspace; no merge or expected result change without independent review. Execute only approved suite commands from trusted catalogue, not model text. Fixture synthetic/masked, short-lived. Broker authorises scoped job; sandbox resource/time/network caps. Existing CI sends signed result receipt.

## Acceptance and oracle
AT-04, AT-05, AT-13, AT-17, AT-20 — see `docs/06-assurance/acceptance-tests.md` for Given/When/Then. Expected results must be authored/reviewed by independent domain or control owners, not inferred from the implementation under test. Reject raw shell, arbitrary target, prod, unapproved fixture or suite; teardown and retain evidence.

## NFR and evidence
Apply PRD NFRs and SEC-01–12 as relevant. Record job/trace IDs, source/spec/policy and tool version, deterministic test receipts and reviewer references. No secrets or raw PII in outputs. Validate budgets and failure states.

## Rollback and open decisions
Cancel runner, revoke scoped access, discard unapproved patch; restore prior suite revision. Actual bank IAM, data retention, risk thresholds, tool versions and approvals remain discovery/spike deliverables.

## Approval
PO, EA, applicable domain/control owner, security/risk: TBD via approved Git PR; implementation must not start before approval.
