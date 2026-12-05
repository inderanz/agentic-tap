# SPEC-007 — Evaluation, operations and rollout
Status: draft | Version: 0.1 | Owner: ATAP PO / engineering lead | Approval PR: TBD

## Outcome and scope
Platform evolves safely and shows business value. Links: FR-10, FR-11, FR-13, NFR-01, NFR-07, NFR-08. See PRD and traceability matrix. Pilot: authorised nonprod synthetic data only. No production changes, risk exceptions or unapproved external providers.

## Interface
Versioned agent/model/prompt/tool and eval dataset, usage metrics → scorecard and release recommendation. Normative schema proposals under `contracts/`; validate exact approved version. All requests are tenant-scoped and audited.

## Required behaviour
Run deterministic acceptance and GEAP agent trajectory evaluation; independent holdout labels and seeded faults. Record latency/cost and security denies without raw sensitive logs. Compare shadow outcomes against current gate; qualify clients/tenants individually; controlled migration ADR. No rollout on critical regression.

## Acceptance and oracle
AT-10, AT-11, AT-13, AT-14, AT-16, AT-19, AT-20 — see `docs/06-assurance/acceptance-tests.md` for Given/When/Then. Expected results must be authored/reviewed by independent domain or control owners, not inferred from the implementation under test. Critical mutant missed or unauthorised action succeeds → suspend release. Restore/reconcile and prove prior version.

## NFR and evidence
Apply PRD NFRs and SEC-01–12 as relevant. Record job/trace IDs, source/spec/policy and tool version, deterministic test receipts and reviewer references. No secrets or raw PII in outputs. Validate budgets and failure states.

## Rollback and open decisions
Rollback previous pinned agent/facade version, disable enforcement and use approved existing process. Actual bank IAM, data retention, risk thresholds, tool versions and approvals remain discovery/spike deliverables.

## Approval
PO, EA, applicable domain/control owner, security/risk: TBD via approved Git PR; implementation must not start before approval.
