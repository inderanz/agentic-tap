# Federated operating model and accountability
Central product provides paved road (GEAP agents, adapter SDK, security, evidence and standards). Domain squads own specs, code, tests, release risk and data; platform team does not become a release approver. Quality engineering specialists curate domain oracles, test patterns and assess novel risks; independent control assurance remains independent.

| Activity | Accountable | Responsible | Consulted |
|---|---|---|---|
| Acceptance criteria/business rules | Domain PO | BA + domain engineer | QE, risk |
| Test strategy/risk tier | Domain engineering lead | QE/quality champion + ATAP plan | Risk, PO |
| Test code maintenance | Domain engineering lead | Developer, assisted by ATAP | QE |
| Platform capability/reliability | ATAP PO | Platform engineering/SRE/FDE | Domain teams |
| Security control design/independent testing | Control owner | Independent qualified security assessor | Engineering |
| Test execution | Domain engineering lead | Approved CI runner / developer | ATAP |
| Exception/risk acceptance | Named bank risk/change authority | Change owner | Independent reviewer |
| Production release | Existing release authority | Existing CD/change system | SRE, domain PO |
| Incident and remediation | Service owner | SRE and developers | ATAP |

## Agile change
Refinement: PO/BA + developer and QE champion define executable rules; ATAP suggests missing cases. Planning: squad commits spec and risk; implementation: dev invokes ATAP, fixes failures, reviews test changes. CI: ATAP runs existing suites, produces reproducible evidence; reviewers inspect exceptions rather than manually re-key results. Demo: PO validates outcomes and UAT when required. Retrospective: review escaped defects, flaky tests, cost and missing oracles. Specialists remain for exploratory, accessibility, security, resilience, complex cross-product and regulatory assurance until specific work can be proven safely automatable.

Role transition gates: shadow → assist → supervised execution → policy-authorised routine straight-through. Change staffing only after sustained control equivalence, domain consent, support capacity and HR process. Never interpret `no dedicated tester` as `no accountable quality owner`.
