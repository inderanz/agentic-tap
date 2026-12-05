# FDE delivery plan — gated releases, no staffing promise
Indicative sequence, not contractual schedule. G0 discovery and business baseline: BA validates app/tool inventory and existing AI testing platforms capabilities; PO selects synthetic payments pilot, identifies owners and controls; risk approves data/location. G1 spec approval: BR/FR/NFR, oracle, catalogue, feature and acceptance contracts; EA approves trust boundaries and ADRs. G2 Google qualification: FDE uses official docs to deploy minimal ADK runtime, registry/MCP, identities/gateway, sandbox, skills and eval in approved nonprod; exact SDK/model/region pinned; positive and denial evidence required. G3 vertical slice: deterministic runner and verifier first, then MCP/REST and agent reasoning; demonstrate seeded defect and blocked promotion; integrate one existing CI. G4 shadow: benchmark matched human and agent workflows; test rollback/recovery and chargeback. G5 controlled R2: event/graph/lease/skills services and second IDE, L4 only qualified routine cohort. G6 R3/R4: multi-cloud, mainframe, specialised domains, continuous improvement after separate approvals.

| Workstream | Accountable lead | Definition of done |
|---|---|---|
| Discovery | BA/a leading AU Bank SMEs | Signed current-state map, actual baseline and gap list |
| Product | PO | Approved catalogue, SLOs, backlog, cohort eligibility |
| Architecture | EA | Approved deployment, threat model, ADRs and exit plan |
| Native platform | Principal FDE | Per-capability qualification with denied action evidence |
| Execution | QE/platform | Reproducible tests, data/env leases, adapter conformance |
| Assurance | Independent control owner | Signed verifier, negative tests, benchmark and rollback |
| Rollout | App owners/SRE | Tenant onboarding, telemetry, support, fallback and risk approval |

Brownfield: inventory existing AI testing platforms and existing framework assets by team; assess overlap, access and licensing; integrate supported interfaces rather than rip-and-replace; dual-run and compare evidence; migrate only qualified capabilities and retain fallback until approved decommission. No assumption that existing AI testing platforms expose needed APIs. Keep existing production release process. Expansion by risk cohort, not headcount target. Stop on unsupported region or critical safety fail. Implementation placeholders in repository intentionally not deployable.
