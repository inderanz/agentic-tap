> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Product requirements (PRD) — ATAP v0.1
## Product vision
A developer or approved coding agent submits a versioned feature specification and candidate commit; ATAP returns actionable quality feedback, reusable test changes and independently verifiable run evidence. CI consumes the same contract as IDEs. The platform is headless-first; Gemini Enterprise UI is optional for humans, not a dependency for IDE integration.

## Scope and product journeys
- Developer: discover ATAP capability, review spec, generate/inspect plan, propose tests, run, diagnose, submit code/test PR and receive gate result.
- PO/BA: inspect uncovered criteria, approve business oracle/version, confirm UAT where mandated.
- QE specialist: curate reusable cases, review risk and unusual failures, maintain independent test goldens and perform exploratory assurance.
- CI service: submit commit + artifact digest and target scope, poll run, enforce signed decision via existing pipeline.
- Risk/release: inspect immutable evidence, verify required independent approvals, grant or decline authorised exception separately.

## Functional requirements
| ID | Capability | Acceptance summary | BR |
|---|---|---|---|
| FR-01 | Authenticate and authorise every request | Tenant/repo/env and caller type validated; deny cross-tenant or unauthorised action | BR-06,10 |
| FR-02 | Spec intake and gap analysis | Approved immutable spec ID/version and criteria; return gaps without silently inventing rules | BR-01,02 |
| FR-03 | Risk/impact based test planning | Mandatory cases + dependency impact, reuse and independent oracle, risk classification validated | BR-01,03,04 |
| FR-04 | Generate test proposal | Reviewable diff, framework standard, trace criterion IDs; no protected branch write | BR-01,04 |
| FR-05 | Test data and scoped execution | Approved synthetic/masked fixture, isolated runner, allowlisted env, bounded run | BR-04,06 |
| FR-06 | Normalise evidence | Signed runner receipts, source/digest/env/spec/suite/policy bindings, results and logs | BR-02,03 |
| FR-07 | Diagnose failures and propose remediation | Classify product/test/env/unknown with evidence; maximum two targeted reruns, no assertion weakening | BR-01,03 |
| FR-08 | Independent deterministic gate | BLOCK/PASS/REVIEW_REQUIRED; missing/failing/stale evidence blocks; human release remains separate | BR-02,03 |
| FR-09 | Multi-client API/MCP | Same versioned operations available to IDE and CI; polling, idempotency, cancellation | BR-07,10 |
| FR-10 | Observe and evaluate platform | Trace/cost/latency, agent regression datasets, shadow gate comparisons | BR-05,07,08 |
| FR-11 | Domain onboarding and asset reuse | Tenant registry, adapter/runner/data policy, import existing suites, offboarding | BR-04,07 |
| FR-12 | Human review and exception flow | Authorised decision reference and separation of duties; no model grants override | BR-03,09 |
| FR-13 | Coexistence with prior AI QE | Inventory, map capabilities; approved integrations or migration plan, no duplicate evidence | BR-04,08 |

## Non-functional requirements — proposed targets to ratify
| ID | Requirement | Verification |
|---|---|---|
| NFR-01 | 99.9% monthly API availability excluding agreed maintenance; no exclusions for dependency without separate reporting | Synthetic probes, error budget |
| NFR-02 | p95 job acknowledgement ≤5 seconds; spec review p95 ≤120s for bounded inputs; asynchronous run durations by suite | Load/latency and queue tests |
| NFR-03 | Tenant isolation, no unauthorised access/egress, no long-lived static credentials | Negative IAM/network tests |
| NFR-04 | Idempotent submission, retry-safe events, immutable auditable evidence | Replay/duplicate/tamper test |
| NFR-05 | Per-tenant quota/cost/time limits; cancellation and kill switches | Budget and fault injection |
| NFR-06 | Regional/data policy approved per component; retention per bank schedule/legal holds | Data lineage and control review |
| NFR-07 | Recover control plane with proposed RTO 4h/RPO 15m, evidence never fabricated | Restore exercise and reconciliation |
| NFR-08 | Versioned compatibility and reproducible results; supported SDK/model/prompt pinning | Contract and regression checks |

MVP: GCP nonprod synthetic payments, existing GitHub and one CI adapter, REST/API + unit + contract, MCP + CI, evidence and shadow gate. UI automation and broader clients follow after security/connectivity. High-risk payments use human release review even if technical tests pass. Full enterprise/production rollout is a gated roadmap, not MVP scope.
