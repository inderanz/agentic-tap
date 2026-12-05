---
name: accessibility
description: Test accessibility with approved tools and human specialist review.
---
# Accessibility
Status: DRAFT, not executable or registered. Owner: domain QE lead. Version proposal 0.2.0.

## When to select
Test accessibility with approved tools and human specialist review. Select only if approved plan, application capability and risk profile permit. Inputs: exact spec, approved oracle/criteria, source/artifact digest, environment/fixture lease and framework version. If missing, return REVIEW.

## Procedure
Run approved automated checks and keyboard flows; record rule violations and manual-review gaps against approved standard. Return structured proposed cases or evidence references with criterion IDs, versions, expected outcome source, execution mode and limitations. Use only registered tools and approved runners; record budget and bounded termination. Tool failures or conflicting facts escalate; no fabricated result.

## Guardrails
Automated scan alone does not certify accessibility. No privilege escalation, unapproved data or production writes. Mandatory checks cannot be dropped. Independent verifier owns final decision.

## Qualification
Test positive, negative, stale context, injection, cross-tenant denial, budget and rollback. Evaluate on hidden seeded faults; record measured effectiveness and exact package digest before registry publication. See [SPEC-014](../../features/SPEC-014.md).
