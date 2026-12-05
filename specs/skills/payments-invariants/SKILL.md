---
name: payments-invariants
description: Check monetary conservation, idempotency, concurrency and ledger reconciliation.
---
# Payments Invariants
Status: DRAFT, not executable or registered. Owner: domain QE lead. Version proposal 0.2.0.

## When to select
Check monetary conservation, idempotency, concurrency and ledger reconciliation. Select only if approved plan, application capability and risk profile permit. Inputs: exact spec, approved oracle/criteria, source/artifact digest, environment/fixture lease and framework version. If missing, return REVIEW.

## Procedure
Use independently approved expected debit/credit and duplicate semantics; compare account deltas, events and ledger totals; seed deterministic duplicate, timeout and race conditions. Return structured proposed cases or evidence references with criterion IDs, versions, expected outcome source, execution mode and limitations. Use only registered tools and approved runners; record budget and bounded termination. Tool failures or conflicting facts escalate; no fabricated result.

## Guardrails
Never infer a financial rule or change an expected balance. No privilege escalation, unapproved data or production writes. Mandatory checks cannot be dropped. Independent verifier owns final decision.

## Qualification
Test positive, negative, stale context, injection, cross-tenant denial, budget and rollback. Evaluate on hidden seeded faults; record measured effectiveness and exact package digest before registry publication. See [SPEC-014](../../features/SPEC-014.md).
