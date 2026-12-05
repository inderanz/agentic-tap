# SPEC-006 — Triage and limited recheck
Status: draft | Version: 0.1 | Owner: ATAP PO / engineering lead | Approval PR: TBD

## Outcome and scope
Developers see evidence-based classification and corrective suggestions. Links: FR-07, NFR-05. See PRD and traceability matrix. Pilot: authorised nonprod synthetic data only. No production changes, risk exceptions or unapproved external providers.

## Interface
Verified failure artifacts and approved plan → diagnosis, confidence/unknown and proposed recheck. Normative schema proposals under `contracts/`; validate exact approved version. All requests are tenant-scoped and audited.

## Required behaviour
Classify product/test/environment/unknown with evidence references. Recheck only for explicit authorised reason and max two targeted retries, with same immutable scope; different code/fixture requires new job. Do not weaken assertions or delete failures. Flaky result requires review per policy.

## Acceptance and oracle
AT-07, AT-15, AT-17 — see `docs/06-assurance/acceptance-tests.md` for Given/When/Then. Expected results must be authored/reviewed by independent domain or control owners, not inferred from the implementation under test. Unknown stays unknown; retry pass does not erase initial failure; cancelled job cannot be restarted.

## NFR and evidence
Apply PRD NFRs and SEC-01–12 as relevant. Record job/trace IDs, source/spec/policy and tool version, deterministic test receipts and reviewer references. No secrets or raw PII in outputs. Validate budgets and failure states.

## Rollback and open decisions
Disable triage or retry; existing CI findings still available. Actual bank IAM, data retention, risk thresholds, tool versions and approvals remain discovery/spike deliverables.

## Approval
PO, EA, applicable domain/control owner, security/risk: TBD via approved Git PR; implementation must not start before approval.
