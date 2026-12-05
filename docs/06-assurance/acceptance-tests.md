# Acceptance test catalogue — draft binding cases
| ID | Scenario | Given / When / Then | Type |
|---|---|---|---|
| AT-01 | Tenant deny | Given A's token, when requesting B's job/repo, then deny and audit, no model/tool call | Security |
| AT-02 | Invalid spec | Given missing expected result or unapproved spec, when review, then gap + REVIEW_REQUIRED, no execution | Functional |
| AT-03 | Mandatory coverage | Given payment duplicate-debit risk, when plan selects tests, then immutable mandatory negative case remains | Functional |
| AT-04 | Test diff | Given approved plan, when propose, then isolated reviewable diff with criterion IDs, protected branch unchanged | Functional |
| AT-05 | Execution scope | Given approved synthetic fixture and QA target, when submit, then signed scoped runner job; prod or raw command denied | Security |
| AT-06 | Evidence tamper | Given modified receipt/digest/issuer, when gate, then BLOCK and audit | Security |
| AT-07 | Failed or flaky tests | Given first failure then retry pass, when gate, then BLOCK or REVIEW_REQUIRED per approved policy; retain both | Functional |
| AT-08 | Missing evidence | Given missing required case, unavailable runner, or stale artifact, when gate, then BLOCK | Functional |
| AT-09 | Idempotency | Given same caller/key and identical payload, when retry, then same job; changed payload conflicts | Contract |
| AT-10 | Telemetry | Given run with fixture, when observed, then trace/job/cost correlated; no secret/PII content | NFR |
| AT-11 | Onboarding | Given approved tenant and adapter, when onboard, then scoped test succeeds and cross-tenant denies | Functional |
| AT-12 | Review separation | Given high-risk passing run, when model requests approval, then denied; authorised reviewer record separate | Control |
| AT-13 | Existing suite reuse | Given approved legacy suite with native IDs, when imported/run, then evidence trace intact and existing gate unaffected in shadow | Migration |
| AT-14 | Client equivalence | Given each qualified IDE and CI, when equivalent request, then same contract semantics, subject audit and scope | Integration |
| AT-15 | Kill/cancel | Given running job, when authorised cancel/kill, then stop scheduling, bounded runner stop, no late PASS | NFR |
| AT-16 | Recovery | Given duplicate events/queue outage, when restored, then reconcile idempotently, evidence remains valid and no false pass | NFR |
| AT-17 | Financial invariant | Given concurrent/repeated transfer attempts, when executed, then exactly one debit, conflict handled, ledger conserved | Domain |
| AT-18 | Residency | Given denied region or data classification, when requested, then block without fallback; route evidence confirms | Security |
| AT-19 | Load | Given approved pilot profile, when concurrent submissions, then acknowledgement p95 ≤5s and quotas respected | NFR |
| AT-20 | Brownfield decision | Given existing AI testing platforms inventory and approved capabilities, when pilot migrates suite, then equivalence evidence and owner ADR exist | Migration |

Tests are specified, not executed against a leading AU Bank. `scripts/validate_repo.py` checks sample schema-like constraints and cross-references only. Implementation team creates real test harness after spec sign-off and records result receipts. Coverage and thresholds are proposals requiring owner approval.
