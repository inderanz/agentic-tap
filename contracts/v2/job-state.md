# Job state transitions
| From | Allowed to | Condition |
|---|---|---|
| ACCEPTED | PLANNING | Durable admission and budget |
| PLANNING | WAITING_REVIEW, QUEUED | Ambiguous / approved executable plan |
| WAITING_REVIEW | PLANNING | New approved resolution; revalidate scope |
| QUEUED | RUNNING | Fenced worker lease, recheck policy |
| RUNNING | VERIFYING | Receipts finalised |
| VERIFYING | SUCCEEDED, FAILED | Workflow completion or invalid/incomplete processing; decision separate |
| any active state | CANCEL_REQUESTED, FAILED | Authorized cancel/kill/deadline or irrecoverable failure |
| CANCEL_REQUESTED | CANCELLED, CLEANUP_PENDING | Confirm cleanup or pending |
| FAILED | CLEANUP_PENDING | Resource reconciliation needed; preserve failure outcome |
| CLEANUP_PENDING | CANCELLED, FAILED | Cleanup completes; retain original terminal outcome |

No transition from SUCCEEDED/CANCELLED; FAILED may enter cleanup only, no execution. Use CAS revision/fencing, append immutable transitions; old worker cannot publish trusted result. `SUCCEEDED` is workflow completion, not technical PASS; cancellation or late result must never pass. Budget/cleanup errors recorded separately. Revoke job eligibility if policy or artifact changes; new scope requires new job. Durable state/outbox atomic, periodic lease reconciliation, idempotent recovery. Transition tests required before deployment.
