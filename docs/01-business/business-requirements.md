# Business requirements (BRD) — draft
Sponsor: bank engineering transformation; proposed product owner: enterprise quality platform. Stakeholders: domain product, engineering, QE, risk/security, platform, operations and procurement. No contract or customer signoff provided.

| ID | Business requirement | Outcome / acceptance | Priority |
|---|---|---|---|
| BR-01 | Self-service testing for squads and coding agents | Authorised developer can request spec review, plan, execute and obtain results without a dedicated tester for routine pilot changes | Must |
| BR-02 | Traceable, consistent quality evidence | Every release-relevant result links approved criteria, immutable artifact, run, environment, policy and decision | Must |
| BR-03 | Retain and improve control effectiveness | No agent self-approves high-risk change; failures/unknowns block release; independent assurance retained | Must |
| BR-04 | Reuse heterogeneous existing test investment | Execute supported existing suites without forced framework rewrite; document existing AI testing platforms decisions | Must |
| BR-05 | Accelerate feedback and reduce avoidable toil | Compare matched pre/post cohorts; meet approved cycle-time and effort thresholds | Must |
| BR-06 | Protect sensitive data and code | Tenant isolation and auditable least privilege; no unapproved egress; synthetic/masked nonprod data | Must |
| BR-07 | Enterprise scale and operability | Onboard domain through repeatable contract, quota, support and SLO; no central manual queue | Must |
| BR-08 | Cost transparency and rationalisation | Attribute model, runner and human review cost to change/outcome; evidence before licence retirement | Should |
| BR-09 | Improve tester role model responsibly | Measure activities automated vs retained; train engineers and independent specialists; staged transition | Must |
| BR-10 | Vendor-neutral consumer experience with GEAP core | Common interface works with approved IDE/coding agent and CI, not only Gemini UI | Must |

Out of scope for pilot: unattended production deployment, offensive security testing without authorisation, uncontrolled customer data, full mainframe automation, replacing independent security/audit obligations, workforce decisions. Dependencies: approved bank identity/network, code read access, test environments and adapters, approved Gemini model location and tenancy. Sign-off: PO, sponsor, architecture, QE and security/risk control owners.
