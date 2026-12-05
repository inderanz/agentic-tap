# AS-IS tooling and brownfield inventory
Public evidence columns distinguish use in a dated source from industry examples. Inventory must capture versions, licence, owner, active workloads, API auth, data classification, environment access and current usage.

| Category | a leading AU Bank evidence | Industry / candidates to inventory | Adapter plan |
|---|---|---|---|
| Requirements | Jira, Confluence (AUB03–05) | Azure Boards, DOORS | Read-only requirements connector; version snapshots |
| SCM | GitHub (AUB03–04); Bitbucket in role ads (AUB11) | GitLab | Git/PR adapter by approved tenant |
| Test management | Tosca/qTest historically (AUB05) | Xray, Zephyr, TestRail, ALM | Import cases/results, preserve native IDs |
| UI automation | Playwright via existing test acceleration platform (AUB03) | Selenium, Cypress, Appium, Tosca | Existing runner adapters |
| API automation | Supertest via existing test acceleration platform (AUB03) | REST Assured, Postman/Newman, Karate | JUnit/JSON normalisation |
| Unit and contract | No confirmed bank-wide list | JUnit, pytest, Jest, Pact | Existing CI result ingestion |
| CI/CD | Jenkins/Codefresh role signals (AUB10–11) | GitHub Actions, GitLab CI, Azure DevOps | Webhook/API adapter; no forced migration |
| GitOps | CL10 hypothesis | Flux, Argo CD | Read reconciliation and release digest |
| Security | Unknown | SAST/SCA/DAST, secret scan, image/IaC scan | Consume existing signed findings; not replace specialist |
| Performance/resilience | Unknown | k6/JMeter, fault injection, DR exercises | Approved scoped job, specialist review |
| Data | Unknown | synthetic fixture, masking, service virtualisation | Broker with explicit data policy |
| Change/ITSM | Unknown | ServiceNow or equivalent | Read evidence, submit proposed record only if authorised |
| AI QE | existing AI testing platforms, existing test optimisation initiative plan (AUB03–07) | Existing internal coding agents | Reuse via approved API; no duplicate stack |

## Inventory template
Use `inventory.csv` per application/service. Do not assume commercial tools can be replaced until regression equivalence, licences and specialist controls are checked. Test assets often embody undocumented business rules; migration must preserve these and retain historical evidence.
