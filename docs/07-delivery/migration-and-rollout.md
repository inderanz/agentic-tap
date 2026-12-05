> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Brownfield migration and enterprise rollout
## Existing product decision matrix
existing test acceleration platform (AUB03–04): Playwright/Supertest and GitHub integration, knowledge assistant; evaluate existing API/runner access and test asset reuse. existing test optimisation initiative roadmap: compare test asset/impact optimisation, confirm launch status and actual interfaces. existing AI-SDLC platform (AUB06–07): compare spec/knowledge/test generation, validate existing AWS service commitments and data restrictions. Do not assume either is deprecated, merge their identity, migrate proprietary models/data or force a cloud switch. Preserve test artifacts, historical IDs, ownership and licensing.

| Choice | When justified | Proof before adoption |
|---|---|---|
| Reuse in place | Existing capability effective and approved API/contract | Auth, scope, evidence provenance and cost |
| Wrap through adapter | Existing tool needed, incompatible interface | Contract mapping and native IDs preserved |
| Consolidate into GEAP | Duplication, measurable governance/operability benefit | Parallel evaluation, migration/rollback, owner signoff |
| Retire | No remaining users/dependencies, equivalent coverage and retention | Exit approval, archived artifacts, cost verified |

## Waves
0 inventory: classify by risk, test maturity, language, dependency and data. 1 shadow: GCP synthetic API; compare against current testing without modifying approvals. 2 assisted production-change workflow (execution remains nonprod): limited lower-risk services, developer owns test changes, existing gate enforced. 3 controlled policy enforcement after approval: technical ATAP gate supplements existing controls; expand UI and integration, approved client surfaces. 4 additional clouds/legacy: adapter qualification, local runners and risk-specific assurance. 5 optimisation: review specialist coverage, capacity and tool licence rationalisation. Every wave has baseline, entry criteria, negative controls, rollback and owner signoff. High-risk critical payments, ledger, identity and regulated workloads require dedicated independent assessment; don't generalise pilot.

Stop conditions: any known false critical pass, unauthorised access/egress, uncontrolled production route, critical escaped defect attributable to ATAP, serious evidence integrity issue, or material cost/SLO breach. Disable new jobs and gate enforcement via approved change; use existing test and release path with normal controls; preserve evidence and investigate. Rollback is not automatic approval. Re-enable only after remediation, re-evaluation and risk/owner approval.
