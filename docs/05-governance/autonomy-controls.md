# Policy-bound autonomy and independent assurance
| Level | Capability | Admission conditions |
|---|---|---|
| L0 | Manual | Existing bank process |
| L1 | Assisted | Approved data/model, human verifies all outputs |
| L2 | Orchestrated | Typed tools, isolated runs, verified receipts, human gate |
| L3 | Supervised autonomous | Event-driven workflow, human review at specified checkpoints |
| L4 | Policy-bound autonomous | Eligible cohort passes benchmark, approved policy and independent evidence, stop/rollback |
| L5 | Adaptive quality engineering | Governed feedback and candidate learning; no self-approval or policy/oracle edits |

Eligibility is computed deterministically from registered application, change type, criticality, data, environment, dependencies, oracle completeness, runner qualification and current approvals. Unknown or expired eligibility => REVIEW; risk changes trigger downgrade. L4 permits routine test asset proposal or narrowly scoped approved write via protected PR bot, no direct merge or release permission. Financial rule changes, novel cross-domain impacts, regulatory controls, unapproved production signals, specialist security and resilience testing require named human owners. APRA CPS 234 requires appropriately skilled functionally independent information security test specialists; CPS 230 operational risk/control obligations remain. Consult applicable versions and jurisdictional legal/risk owners; this is not compliance certification.

Control matrix: identity and tenant ACL at ingress and action; registry and skill allowlist; policy outside LLM; quota, time, concurrency, egress and tool restrictions; synthetic data; independent oracle/reviewer and signing key; immutable evidence; no prod write; revocation and kill switches; audit and incident runbook. Deny unknown scope; no emergency AI override. Existing bank authorised exception process may allow release outside ATAP; ATAP records REVIEW/BLOCK, never fabricates PASS. No automated staffing decision. Approvers: app owner, business control owner, independent risk, security, platform SRE. Reassess cohort after material app/model/skill/policy/dependency change; suspend if critical escape, safety incident, false pass or telemetry missing. Fallback to existing tested process, not blanket approval.
