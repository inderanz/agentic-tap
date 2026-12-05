# AS-IS — practical sprint and quality engineering workflow
Reference 2-week sprint, not asserted a leading AU Bank cadence. Sources AUB01, AUB03–05, BK01, BK03–05. Observe at least one sprint and inspect actual artifacts before ratifying.

| When | Developer | QE / tester | PO / BA | Output / typical system |
|---|---|---|---|---|
| Refinement | Review feasibility and dependencies | Challenge acceptance criteria, identify boundary/negative tests, estimate data | Clarify rules and expected outcome | Jira story, Confluence decision |
| Planning | Estimate implementation, feature flags | Test scope, regression, dependencies, environment reservations | Prioritise acceptance | Sprint backlog, test plan |
| Development | Unit tests, contract tests, implementation, local runs | Write API/UI test code, exploratory charter, arrange fixtures/stubs | Answer questions | Git branches, test cases, fixtures |
| PR | Review and remediate code | Review criteria coverage, automate cases or run exploratory | Clarify disputed behaviours | PR, CI reports, defect tickets |
| Integration | Fix failures and rebase | Run/monitor integration, regression, investigate data/environment issues | Confirm business impact | QA/SIT run, defect severity, evidence |
| UAT/release | Package and support fixes | Summarise coverage, failures, residual risk; coordinate specialists | Accept business behaviour where required | Test summary, approvals, change record |
| Post-release | Watch telemetry and remediate | Smoke or non-destructive verification; update regression | Confirm outcome | Operational dashboards, incidents |

## Real example — adding transfer idempotency
BA specifies that retrying with same key must not debit twice. QE asks what happens with conflicting payload, concurrent retries and timeout after commit. Dev adds a unique constraint/transaction semantics and unit/contract tests. QE creates two requests against shared nonprod ledger, verifies exactly one debit, and checks error semantics. CI publishes JUnit; QA checks a downstream ledger/event path. If ledger is unavailable, this is environment-blocked, not passed. PO reviews customer experience; risk/change owner reviews required evidence. Code fix produces a new digest; relevant tests rerun. No direct manual production mutation by the tester.

## Human work inventory
Distinguish routine activities (criteria gap suggestions, case drafting, data provisioning, routine execution, result gathering, first-pass triage, traceability) from judgment (ambiguous product rules, exploratory investigation, business acceptance, independent security controls, risk exceptions, production approval). Capture actual minutes and handoffs for each before claiming displacement.
