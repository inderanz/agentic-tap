# Regulatory alignment (Australia) — design mapping, not compliance certification
Sources R01–04: APRA CPS 230 operational risk management, CPS 234 information security and practice guidance. Applicable legal entities, effective versions, internal control IDs and NZ/other jurisdiction obligations must be assessed by bank compliance. APRA requires appropriate control effectiveness/testing; this document does not assert that every change needs the same human approval or that regulators prescribe these tools.

| Obligation area | ATAP design response | Evidence and accountable owner |
|---|---|---|
| CPS 230 operational/change risk | Risk tier, approved change control, no bypass, resilience exercise and fallback | Change records, policy versions, service owner and operational risk |
| CPS 230 service provider risk | Inventory Google/third-party clients and subprocessors, assess criticality, contract/exit and continuity | Vendor due diligence, exit plan, procurement/risk |
| CPS 230 operational resilience | RTO/RPO, dependency failure handling, scenario testing and reporting | Restore and outage exercise, operational resilience owner |
| CPS 234 information security capability | IAM, data classification, secure development, egress, monitoring | Threat model, access review, audit evidence, security owner |
| CPS 234 systematic control testing | Independent appropriately skilled specialists for required control testing; ATAP can gather artifacts but not replace independence | Control test plan, qualified reviewer, independent report |
| CPS 234 third-party control effectiveness | Assess platform and provider controls, materiality, assurance scope | Control evidence and exceptions, security risk |
| CPG 234 guidance | Secure change lifecycle, nonfunctional and security testing, segregation | CI attestations, sandbox boundary and change review |

Keep first-line engineering ownership, second-line challenge and independent audit roles separate. Policy maps to actual control IDs only after bank risk/control owner signs. No production release or workforce removal is justified solely by a model evaluation score.
