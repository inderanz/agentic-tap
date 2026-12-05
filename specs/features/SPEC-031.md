# SPEC-031 — Bank portability
Draft, owner PO + architecture + relevant control owner. Trace: BR-21; NFR-16; AT-44. Depends on constitution and relevant v2 foundations.

## Requirement
Separate customer deployments and versioned config packs.

## Acceptance
AT-44: Same core works with two qualified banks; cross-bank replay denied.

## Implementation constraints
Fail closed; no bank data or live deployment before approval. Immutable versions and evidence; approved least privilege; preserve existing release authority. Independent reviewer must record execution evidence, limitations and rollback; no assumed pass.

## Evidence status
Not production-qualified. Local reference tests are illustrative only. See v3 traceability and qualification plan.
