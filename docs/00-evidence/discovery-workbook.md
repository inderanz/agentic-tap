# Discovery plan and evidence request
Timebox proposal: 2–3 weeks, representative domains before enterprise extrapolation. Start with two GCP service squads, one AWS/digital squad, one legacy/mainframe or package team and QE/central platform. Collect minimally scoped read-only evidence; sample completed changes, not only ideal policies.

| Interview / sample owner | Ask | Evidence to capture | Decision enabled |
|---|---|---|---|
| Sponsor/Commercial | SOW scope, benefits, exclusions, existing platform commitments | Signed scope and baseline benefit model | Target versus staffing claim |
| QE leaders/existing AI testing platforms | Product ownership, active tenants, APIs, frameworks, roadmap, licences | Capability demo, service contract, anonymised metrics | Reuse/integrate/retire |
| PO/BA/QE/developers | Walk one feature from refinement to release; waits and rework | Story, criteria, test artifacts, PR and defect IDs | Actual swimlane |
| CI/CD/platform | Branch protection, stages, artifact immutability, GitOps, change gates | Read-only pipeline YAML and run logs, environment topology | Adapter contract |
| Data owners | Test data sources, masking, refresh, access | Classification, retention, approvals, synthetic fixtures | Data service |
| Security/risk | Mandatory assurance, independent testing, emergency change | Control IDs and approval matrix | Risk tiers and gates |
| SRE/release | Rollback, post-deploy verification, incident attribution | Sanitised release, rollback and incident trail | Operational design |
| Procurement/HR | Staffing activity taxonomy, licence costs, vendor obligations | Aggregated time and cost, no personal data | Business case |

For each sampled change: record domain, risk class, story ready date, spec version, commit/build digest, environments, test counts by type, human touch time, wait time, reruns, false failures, defects caught/escaped, approvals and deployment outcome. Capture 20–30 historical changes per pilot cohort if feasible; report exclusions and selection bias. Ask SMEs to correct this repository via PR with evidence ID and date. Missing information remains unknown, never assumed true.
