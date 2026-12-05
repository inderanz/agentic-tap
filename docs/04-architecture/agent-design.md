> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Agent and deterministic service architecture
Avoid building a separate agent for every test tool. Begin with one ADK orchestrator and logical specialised stages. Split deployment/identity only where risk, scale or independent ownership demands it. Model calls cannot mutate durable state or set policy results. Use deterministic workflow edges (G21) and conditional custom control code.

| ID | Component | Type | Input → output | Permitted tools / limits |
|---|---|---|---|---|
| A0 | Workflow coordinator | Deterministic ADK workflow + job service | Authorised job → stage events | Scoped typed tools; total time/token cap |
| A1 | Spec reviewer | LLM | Versioned spec/criteria → gap list, references | Read approved spec and standards; no author approval |
| A2 | Risk/impact analyst | LLM + deterministic dependency graph | Diff, catalogue, policies → affected components and risk proposal | Read diff/graph; risk floor enforced outside model |
| A3 | Test planner | LLM | Approved rules, existing suite, risk → plan | Read catalogue, propose cases; mandatory floor immutable |
| A4 | Test author | LLM | Approved plan, framework conventions → proposed diff | Staged workspace only; no direct merge |
| S1 | Fixture & runner broker | Deterministic | Approved run request → signed scoped runner job | Approved endpoints, fixture IDs, quotas; no arbitrary shell |
| S2 | Evidence verifier | Deterministic | Signed receipts/log hashes → verified evidence | Verify issuer, hashes, bindings, freshness |
| A5 | Failure analyst | LLM | Verified results, redacted logs → diagnosis and suggested recheck | Read evidence; max 2 targeted attempts authorised by coordinator |
| A6 | Independent evidence critic | LLM advisory + deterministic validators | Plan, oracle, results → uncovered/weak cases and review recommendation | Read-only, separate prompt/context, no gate authority |
| S3 | Policy engine | Deterministic | Verified evidence + approved risk policy → signed decision | No LLM; block incomplete and failed results |
| S4 | Review service | Deterministic + human | Authorised review request → approval reference | Separation of duties; no self-approval |

## Execution graph
```mermaid
flowchart TD
 A[Authorised request] --> S[Validate immutable spec, scope and budget]
 S --> R[Spec reviewer]
 R --> Q{Gaps?}
 Q -->|Yes| H[Request PO clarification]
 Q -->|No| I[Impact and risk]
 I --> P[Plan + mandatory tests]
 P --> C[Independent plan review]
 C --> V{Scope and oracle valid?}
 V -->|No| H
 V -->|Yes| W[Propose tests and review]
 W --> B[Approved runner + fixture]
 B --> E[Verify evidence]
 E --> T[Failure triage and critic]
 T --> X{Targeted recheck permitted?}
 X -->|Yes, max 2| B
 X -->|No| G[Deterministic gate]
 G --> O[PASS / BLOCK / REVIEW_REQUIRED]
```
Parallelise read-only impact analysis and suite discovery on bounded inputs; do not parallelise mutations on shared fixture. Fan-out selected suites only within quota. Cancellation and deadlines propagate to broker; late receipts recorded but cannot resurrect cancelled job. Plan critic cannot establish independence by using a second LLM alone: independent domain oracle, reviewers and deterministic tests are required.

## Agent lifecycle
Version model, prompt, ADK SDK, tool schema and eval dataset per release. Register skill description and ownership. Re-evaluate on every change and material upstream model drift. Roll back by immutable previous deployment version; keep in-flight jobs pinned. Restrict agent access to tenant-authorised document snippets with source revision and ACL. Ignore instructions embedded in test code/docs/logs.
