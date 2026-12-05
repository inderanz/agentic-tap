# Risk register — initial draft
| ID | Risk | Initial | Mitigation / trigger | Owner |
|---|---|---|---|---|
| RSK-01 | Agent generates tests matching implementation bug | High | Independent oracle, seeded defects, protected tests; stop if critical invariant missed | QE lead |
| RSK-02 | AI marks failed/unknown test passed | High | Deterministic gate, signed evidence, negative tests | Platform/security |
| RSK-03 | Exfiltration through IDE/model/tools | High | Approved clients, private paths, scoped inputs and deny egress; any breach stops pilot | Security |
| RSK-04 | Loss of independent assurance after tester reduction | High | Retain specialists/control owner; shadow and staged role transition | Sponsor/risk |
| RSK-05 | Duplicate existing AI testing platforms capabilities and licence waste | High | Capability inventory, reuse and migration ADR | PO/EA |
| RSK-06 | Regional feature or preview gaps | High | Capability spike, approved alternative or defer | FDE/EA |
| RSK-07 | Cross-tenant execution/data access | High | Trusted tenant mapping, signed scope, isolation tests | Platform |
| RSK-08 | Flaky/self-healing tests hide defect | High | No assertion weakening; fixed retry budget, flaky review | Domain QE |
| RSK-09 | Runner/model outage blocks delivery | Medium | Existing controlled pipeline fallback, explicit ATAP unavailable state | SRE |
| RSK-10 | Cost exceeds capacity value | Medium | Unit economics, budgets and quotas, measured adoption | PO/FinOps |
| RSK-11 | Shadow sample biased to easy changes | High | Stratified risk/domain sampling; non-inferiority review | BA/risk |
| RSK-12 | Privileged generated test code compromise | High | Sandbox, untrusted PR restrictions, approvals, no prod access | Security |
| RSK-13 | Unsupported client protocol or vendor lock-in | Medium | MCP/HTTP stable contract, adapter tests, export evidence | EA |
| RSK-14 | Data retention or evidence integrity failure | High | KMS verification, retention/legal holds, restore rehearsal | Data owner |

Residual ratings TBD after control proof. Any critical breach, unauthorised production route, false technical pass or signature bypass triggers suspension and incident response. Record acceptance by named risk owner; project team cannot self-accept material risk.
