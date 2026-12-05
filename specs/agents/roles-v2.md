# Logical agent roles — ADK orchestration
Roles may share one runtime or be separate bounded workers after measured need; no requirement for eight independently deployed services. Orchestrator reads trusted job context and proposes DAG; deterministic scheduler validates actions. Each role receives minimal ACL-filtered input; output structured, versioned and traceable. Model never signs evidence or decides release. Independent critic challenges coverage but is not the deterministic verifier.

| Role | Inputs | Output / stopping rule | Allowed tools |
|---|---|---|---|
| Requirements | Spec + approved rule IDs | Gap report, criteria; unresolved ambiguity REVIEW | Exact spec/read-only rules |
| Risk and impact | Change, graph snapshot, controls | Impact paths, mandatory selection, unknowns; no exclusions on unknown | ACL graph, catalogue |
| Test engineering | Approved plan, framework, skill/oracle refs | Reviewable patch, asset metadata; no oracle edit | Read source, propose patch, lint/mutation sandbox |
| Execution coordinator | Approved plan, budget, readiness | Runner and lease requests; no direct shell to bank | Typed data/env/runner broker |
| Exploratory | Charter and isolated target | Suspected finding + reproducible trace; timebox | Qualified computer-use/browser tools |
| Defect resolution | Verified failure + redacted traces | Classification/repro/proposed fix; ≤2 targeted rechecks | Read evidence, scoped issue proposal |
| Quality intelligence | Sanitized defects and coverage | Candidate regression/skill updates | ACL query, candidate PR |
| Independent critic | Plan, evidence summaries, protected rule refs | Missing coverage/conflicts; cannot modify author assets | Read only, flag issues |

ADK deterministic sequential/parallel/loop patterns where practical. Parallel only independent branches and policy-approved tools. On tool denial, ambiguity, missing context, cost/deadline, injection suspicion or no progress, stop and escalate. Agent Runtime session is conversational context, not authoritative durable job. Configure identity, gateway, model/prompt versions, timeout and telemetry per role; no static secrets. Evaluations include injection, tool misuse, incorrect reasoning, missing negative tests, hidden-oracle leakage, tenant crossover and bounded termination. Independent runner and verifier are services, not LLM agents.
