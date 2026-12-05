# SPEC-028 — Independent specification assurance
Draft, owner PO + architecture + relevant control owner. Trace: BR-19; FR-34; AT-41. Depends on constitution and relevant v2 foundations.

## Requirement
Protect approved oracle from coding agent and optimiser.

## Acceptance
AT-41: Mutation detected; oracle update requires different approval authority.

## Implementation constraints
Fail closed; no bank data or live deployment before approval. Immutable versions and evidence; approved least privilege; preserve existing release authority. Independent reviewer must record execution evidence, limitations and rollback; no assumed pass.

## Evidence status
Not production-qualified. Local reference tests are illustrative only. See v3 traceability and qualification plan.
