# SPEC-002 — MCP and HTTP job lifecycle
Status: draft | Version: 0.1 | Owner: ATAP PO / engineering lead | Approval PR: TBD

## Outcome and scope
All approved IDEs and CI share the same versioned interface and job status. Links: FR-09, NFR-01, NFR-02, NFR-04, NFR-05. See PRD and traceability matrix. Pilot: authorised nonprod synthetic data only. No production changes, risk exceptions or unapproved external providers.

## Interface
Job request schema → job ID/state; get, evidence and cancel using scoped job ID. Normative schema proposals under `contracts/`; validate exact approved version. All requests are tenant-scoped and audited.

## Required behaviour
Canonicalise request; idempotency scoped to actor and tenant; reject changed payload for existing key. Acknowledge asynchronously. Store monotonic state and event sequence; deduplicate runner callbacks. Cancel atomically prevents gate PASS. No client-provided role elevation or external callback URL.

## Acceptance and oracle
AT-09, AT-14, AT-15, AT-16, AT-19 — see `docs/06-assurance/acceptance-tests.md` for Given/When/Then. Expected results must be authored/reviewed by independent domain or control owners, not inferred from the implementation under test. Same request returns same ID; unauthorised poll denies; timeout yields explicit blocked state.

## NFR and evidence
Apply PRD NFRs and SEC-01–12 as relevant. Record job/trace IDs, source/spec/policy and tool version, deterministic test receipts and reviewer references. No secrets or raw PII in outputs. Validate budgets and failure states.

## Rollback and open decisions
Disable facade and route approved users to existing test process; no silent gate pass. Actual bank IAM, data retention, risk thresholds, tool versions and approvals remain discovery/spike deliverables.

## Approval
PO, EA, applicable domain/control owner, security/risk: TBD via approved Git PR; implementation must not start before approval.
