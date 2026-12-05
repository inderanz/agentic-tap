# Tester responsibility replacement matrix

Draft; each task must be measured in internal discovery. All platform capabilities below are target-state, not demonstrated replacement. Roles: developer default routine HITL; domain/risk/specialist where required. 

| Task today | Trigger | ATAP service | Execution / GEAP | Independent completion | Exception owner |
|---|---|---|---|---|---|
| Refine business story | Story created/changed | Spec assurance | Gemini + ADK | Approved criterion and clarification log | PO for ambiguous policy |
| Estimate testing scope | Sprint planning or change event | Risk/impact plan | Graph + Gemini | Obligation manifest | Developer for missing topology |
| Design positive/negative tests | Spec approved | Test design | Skills + independent oracle | Coverage matrix | Domain owner for new oracle |
| Scan Tosca Modules | UI change | Asset maintenance | Tosca approved adapter | Module diff and trial run | Developer review or vendor SME |
| Maintain Selenium page objects | Selector change | Test generation | Shell + Selenium skill | PR and assertion integrity | Developer |
| Maintain Playwright fixtures | Fixture change | Test generation/data | Shell + Playwright skill | Isolated fixture and PR | Developer |
| Reserve test data | Run planned | Test data | Approved data broker | Lease and cleanup receipt | Data owner |
| Reserve environments | Run planned | Environment service | CI/CD and lease broker | Readiness and artifact digest | Platform owner |
| Stub unavailable dependencies | Dependency unavailable | Virtualisation | Approved simulation tool | Contract fidelity and lease | Dependency owner |
| Execute functional/regression | Artifact ready | Regression | CI / DEX / Grid / sandbox | Signed case results | Developer on defect |
| Coordinate SIT journey | Cross-domain change | Outcome orchestration | ADK + durable workflow | Cross-domain obligation evidence | Domain owner |
| Investigate failures | Fail event | Defect management | Gemini + traces | Classification and defect reference | Developer |
| Retest fix | New artifact | Outcome orchestration | Deterministic runner | Fresh result and historical links | Developer |
| Explore unknown paths | Risk trigger | Exploratory | Computer Use | Reproducible finding | Developer or specialist |
| Run performance tests | NFR trigger | Performance | Existing load runner | SLO measurement | Performance specialist for exceptional risk |
| Run resilience tests | Critical change | Resilience | Approved fault harness | Recovery evidence | Resilience authority |
| Run security checks | Security trigger | Security assurance | Scanner / optional CodeMender | Verified findings | Independent security specialist |
| Check accessibility | UI change | Accessibility | Automated checks + skill | Coverage and exceptions | Human specialist for nonautomatable checks |
| Verify data and reconciliation | Data change | Oracle/quality | Independent ledger comparison | Balances and lineage | Domain owner |
| Manage defects | New finding | Defect lifecycle | ITSM adapter | Deduped issue and owner | Developer |
| Report test status | Continuous | Quality status | Evidence ledger | Coverage, risk and ETA | No routine tester |
| Prepare release evidence | Promotion requested | Release assurance | Independent gate | Verified decision | Release authority |
| Coordinate business acceptance | UAT requirement | Spec/release assurance | Evidence pack | PO decision | PO |
| Monitor production escapes | Incident or telemetry event | Continuous intelligence | GEAP eval + APM | Regression candidate | SRE / incident owner |
| Maintain test knowledge | New defect, drift | Skill lifecycle | Registry + evaluation | Qualified version | Shared skill owner |
| External certification/device tests | External mandate | Specialist adapter | Qualified lab/vendor | Certificate or blocked reason | External / specialist authority |
| Test AI agent behavior | AI change | AI assurance | GEAP Agent Evaluation | Trajectory and safety metrics | AI risk owner |

For each application, populate current actor, time per task, frequency, applicable/not applicable with rationale, skill+adapter version, authority, observed autonomy, false passes, fallback owner, date and signed approval. Tasks without qualified completion remain human-supported; workload must not shift unmeasured to developers. See [persona and ROI](../../business/human-tester-persona-and-roi.md).
