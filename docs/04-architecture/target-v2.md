# Target architecture v0.2 — managed autonomous quality engineering
Design decision: one common service control plane, federated app ownership and evidence boundaries. Use GEAP for agent reasoning, discovery, skills, supported sandbox and evaluation. Google Cloud infrastructure and existing bank tools provide durable orchestration, business test execution and independent controls. No universal replacement of runners. Use ADK Runtime as baseline; Managed Agents is an optional qualification, not a dependency.

```mermaid
flowchart TD
  IDE[Antigravity Claude Codex Devin] --> IN[ATAP API and MCP ingress]
  SCM[SCM CI CD Jira events] --> EVT[Authenticated event ingestion]
  IN --> CTRL[Entitlement budget policy and job store]
  EVT --> CTRL
  CTRL --> ORCH[Durable orchestration and ADK Runtime]
  ORCH --> SK[GEAP Skill Registry and RAG]
  ORCH --> KG[Quality graph and trusted oracles]
  ORCH --> BROKER[Typed tool broker and policy]
  BROKER --> RUN[Native sandbox or existing CI runners]
  BROKER --> RES[Data environment and virtualisation leases]
  RUN --> EV[Independent evidence ingestion and verification]
  RES --> EV
  EV --> GATE[Deterministic gate and signed decision]
  GATE --> CD[Existing release authority and CD]
  EV --> LEARN[Redacted evaluation and improvement candidates]
  LEARN --> REVIEW[Independent review and holdout]
  REVIEW --> SK
```

## Component and trust boundaries
| Component | Authority and data | Failure behavior |
|---|---|---|
| API/MCP ingress and events | Authenticated subject, tenant, repo, service operation; no model grants | Reject/429, durable event reconciliation |
| Control plane | Authoritative app registration, policy, entitlements, job state and budget reservations | Fail closed; durable queue and fenced leases |
| GEAP runtime | Bounded plans, skill selection, questions, tool requests | Timeout/replan bounded; escalate missing facts |
| Quality intelligence | ACL-filtered graph, authoritative rule refs, retrieved standards | Unknown impact broadens tests or review |
| Tool broker | Typed operations, scope-bound credential, policy rechecked per action | Deny and record; never bypass on outage |
| Execution fabric | Isolated worker, artifact, environment/data leases, deterministic outputs | Cancel/cleanup; no partial pass |
| Verifier and gate | Separate trust domain, protected oracle/manifest, signing key | Invalid/stale/unknown blocks; review exceptions |
| Bank CD | Immutable promotion and authorised release decision | Existing change process, no ATAP prod write |
| Learning | Redacted traces, frozen holdout, candidate updates | No automatic policy/oracle edits; rollback |

## Sequence and lifecycle
1. PR/webhook or IDE request identifies scope; control plane reserves budget and verifies entitlement. 2. Read exact spec and code refs, graph snapshot, mandatory rule and risk. 3. ADK plans and chooses approved skills. 4. Deterministic DAG validates plan, leases data/env, selects runner; agent cannot expand scope. 5. Runner executes pinned tests and emits signed receipt through independent collector. 6. Verifier checks expected manifest, chronology, signatures, attempts and completeness; gate signs short-lived decision. 7. CD revalidates decision for exact artifact/config/target and independently approves release. 8. Feedback creates candidates, never mutates evidence. If unavailable, hold promotion or invoke existing approved bank fallback; fallback cannot reuse ATAP PASS.

## Architecture alternatives
Single orchestrator with logical roles first, not swarm; independent verifier outside authoring trust domain. Durable DB/queue instead of Runtime session as workflow source of truth. API facade rather than exposing privileged tools directly to IDE. Spanner Graph candidate when topology scale warrants; start relational edge model if cheaper and sufficient. Native sandbox first for qualified workloads, existing CI for specialist/private workloads. All choices need ADR and capacity/region evidence.
