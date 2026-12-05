# Event-driven workflow and state machine
Event types: spec.changed, pull_request.updated, artifact.built, deployment.completed, defect.confirmed, scheduled.regression, manual.requested. Producer authentication and signature checked before persisting; use tenant + producer + event_id dedup, persist payload digest, reject reused ID with different digest. Reconcile against source cursors; dead-letter with owner, replay under current authorization. Only spec/code review can start before artifact exists; execution requires immutable artifact and environment configuration.

```mermaid
stateDiagram-v2
  [*] --> ACCEPTED
  ACCEPTED --> PLANNING
  PLANNING --> WAITING_REVIEW
  WAITING_REVIEW --> PLANNING
  PLANNING --> QUEUED
  QUEUED --> RUNNING
  RUNNING --> VERIFYING
  VERIFYING --> SUCCEEDED
  VERIFYING --> FAILED
  RUNNING --> FAILED
  QUEUED --> CANCEL_REQUESTED
  RUNNING --> CANCEL_REQUESTED
  CANCEL_REQUESTED --> CANCELLED
  CANCEL_REQUESTED --> CLEANUP_PENDING
  CLEANUP_PENDING --> CANCELLED
  FAILED --> CLEANUP_PENDING
```
States are normative with transition table in job contract; SUCCEEDED means workflow completed, not tests passed. Separate technical decision PASS/BLOCK/REVIEW_REQUIRED. State mutation via compare-and-swap revision and fencing token. Check budget, risk and entitlement at admission, lease and each action. A deadline/kill/revocation cancels from any nonterminal active state; no late receipt may produce PASS. Cleanup reconciles resource leases; keep terminal records immutable. Retry only transient infrastructure failure under same scope; no retry erases failed attempts. Change to source/spec/artifact creates new job and evidence scope. Outbox publishes transitions transactionally; consumer dedup. Restore queue from authoritative store and reconcile runners; never regenerate evidence from model text.
