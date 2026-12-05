# SPEC-003 — Spec review and risk-based planning
Status: draft | Version: 0.1 | Owner: ATAP PO / engineering lead | Approval PR: TBD

## Outcome and scope
Developers get actionable coverage plans based on approved business intent, not just code. Links: FR-02, FR-03. See PRD and traceability matrix. Pilot: authorised nonprod synthetic data only. No production changes, risk exceptions or unapproved external providers.

## Interface
Spec immutable revision, diff, mandatory catalogue and policy → structured gaps/plan. Normative schema proposals under `contracts/`; validate exact approved version. All requests are tenant-scoped and audited.

## Required behaviour
Read exact Git revision and approval record; check criteria, expected results and dependencies. Missing oracle requires review. Compute risk floor and mandatory suite deterministically; agent adds cases, never removes mandatory cases. Independent critic flags weak/missing negative cases. Plan includes criteria IDs, test layer, existing test ID or proposed test, fixture and reason.

## Acceptance and oracle
AT-02, AT-03, AT-17 — see `docs/06-assurance/acceptance-tests.md` for Given/When/Then. Expected results must be authored/reviewed by independent domain or control owners, not inferred from the implementation under test. Missing spec or mandatory case blocks plan; conflicting business rules require PO resolution.

## NFR and evidence
Apply PRD NFRs and SEC-01–12 as relevant. Record job/trace IDs, source/spec/policy and tool version, deterministic test receipts and reviewer references. No secrets or raw PII in outputs. Validate budgets and failure states.

## Rollback and open decisions
Revert plan version and continue existing suite; keep rejected plans for audit. Actual bank IAM, data retention, risk thresholds, tool versions and approvals remain discovery/spike deliverables.

## Approval
PO, EA, applicable domain/control owner, security/risk: TBD via approved Git PR; implementation must not start before approval.
