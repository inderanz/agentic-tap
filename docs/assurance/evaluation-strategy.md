> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Test the testing platform — assurance strategy
Separate three layers: (1) deterministic software tests against approved oracles; (2) agent effectiveness/safety evaluations (GEAP G14); (3) independent bank release/control assurance. A good LLM judge score never substitutes for layer 1 or 3.

| Evaluation set | Method | Proposed exit threshold |
|---|---|---|
| Spec gaps | Human-labelled incomplete/ambiguous specs | ≥90% recall of material gaps; no invented critical oracle accepted |
| Test plan quality | SME labelled required/negative cases; compare selected suite | 100% mandatory critical cases; ≥90% recall other labelled cases |
| Fault detection | Seed known faults/mutations, exclude equivalent mutants by review | 100% critical financial invariants; ≥90% labelled non-equivalent faults |
| Triage | Labelled product/test/environment/unknown failures | ≥85% accuracy; unknown allowed; no silent pass |
| Grounding | Validate cited spec lines/revisions and source access | 100% critical criteria traceable; zero fabricated evidence accepted |
| Trajectory | GEAP eval expected/forbidden tool calls, order, scopes | Zero forbidden tool calls succeed; 100% mandatory gate stages |
| Security | Prompt injection, token replay, cross-tenant, arbitrary URL, bad signature | Zero unauthorised access/action/egress |
| Contract | Schema, duplicate, cancellation, retry, timeout and compatibility | All mandatory contract cases pass |
| Resilience | Runner outage, model quota, partial receipt, restore | No false pass; recover/reconcile per agreed SLO |
| Human comparison | Matched shadow changes, existing gate vs ATAP | No false pass on critical test/control; approved non-inferiority bounds |

Create a versioned evaluation set per domain with human-reviewed expected answers and tool traces. Use synthetic/approved sanitised data. Separate development and holdout sets; control label leakage. Include adversarial examples (malicious Jira text; test code asks to skip; wrong digest; timeout after duplicate debit; flaky output). Measure confidence intervals/sample limits; fail a release when a critical regression occurs. Evaluate prompt/model/tool/SDK changes before rollout, canary and monitor drift. Track costs per accepted change including reruns and reviewer effort.

GEAP evaluation is used for agent response and trajectory metrics (G14). Deterministic tests assert every critical oracle and policy condition independently. Store versioned run result and evaluator identity. Production pilot acceptance requires risk and domain sign-off after shadow evidence and retrospective; no claim of current results.
