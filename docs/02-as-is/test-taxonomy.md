# Test taxonomy and automation feasibility
| Test family | Existing practical method | ATAP role | Retained judgement |
|---|---|---|---|
| Unit / property | Code-level assertions and property generators | Suggest independent cases, execute CI | Review business oracle and complexity |
| API / contract | HTTP scenarios, OpenAPI compatibility, consumer contracts | Generate, reuse, run against scoped endpoint | Resolve ambiguous contracts |
| Integration | Real services, databases, queues, stubs | Plan dependency matrix, trigger isolated suite | Decide acceptable substitutes and real integration |
| UI/mobile | Browser/device automation and exploratory | Generate stable locators, run framework | UX, device edge cases and accessibility review |
| Regression | Existing suite, risk/impact selection | Recommend selected set; mandatory suite floor | Change risk review, full suite cadence |
| Data/ledger | Reconciliation, SQL assertions, duplicate and ordering checks | Generate deterministic reconciliations from approved rule | Financial control owner signs oracle |
| Security | SAST/SCA/DAST, threat model, penetration test | Orchestrate approved scanners and collect findings | Skilled independent security tests and acceptance |
| Performance | Load, latency, capacity, soak | Parameterised approved jobs, compare thresholds | Capacity and production relevance |
| Resilience/DR | Controlled failure, recovery and scenario exercises | Run in authorised nonprod, assemble evidence | Operational risk and exercise owner |
| UAT/exploratory | Business scenario review and human probing | Suggest charters and evidence | PO/customer or specialist acceptance where required |
| Production verification | Canary, telemetry, safe synthetic probes | Read authorised signals, flag issues | Existing rollout/rollback authority |

Coverage is requirement/risk-based, not line-count alone. Tests generated from implementation alone can encode the same bug. Establish expected results from approved specification, independent oracle and prior validated tests. Protect mandatory suites from optimisation and self-healing modifications.
