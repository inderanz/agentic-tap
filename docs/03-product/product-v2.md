# Product requirements — v0.2 delta
Personas: developer/coding agent, PO/BA, domain QE specialist, CI identity, release authority, tenant admin, risk reviewer, platform SRE. Entry: registered tenant and approved service context. Output: test plans, reviewable PRs, managed execution, evidence and explicit gate decision. The service—not a chat session—owns durable jobs, event intake and recovery. Existing FR-01–13 and NFR-01–08 continue subject to stricter controls.

| ID | Requirement | Owner |
|---|---|---|
| FR-14 | Event-driven bounded test workflows with durable state, replay and cancellation | Orchestration lead |
| FR-15 | Versioned quality graph and conservative impact selection with lineage/ACL | Knowledge lead |
| FR-16 | Protected business rule/oracle catalogue, traceable independent verifier | Domain owner |
| FR-17 | Synthetic data leases with validation, TTL and teardown | Data owner |
| FR-18 | Environment readiness, reservation, ephemeral provisioning and teardown | Platform lead |
| FR-19 | Versioned service virtualisation and provider contract verification | Integration lead |
| FR-20 | Governed skill selection, publishing, rollout and rollback | QE lead |
| FR-21 | Self-service catalogue, tenant isolation, entitlement and onboarding | Platform PO |
| FR-22 | Continuous test asset ownership, maintenance, deduplication and retirement | App owner |
| FR-23 | Defect triage, bounded remediation handoff and independent reruns | Engineering lead |
| FR-24 | Isolated exploratory and cross-domain journey tests with replay | QE lead |
| FR-25 | Production read-only quality signals, sanitized feedback | SRE lead |
| FR-26 | Offline/online agent evaluation, candidate optimisation and protected holdouts | Independent assurance |
| FR-27 | Per-tenant capacity, quotas, showback and cost controls | FinOps/SRE |
| FR-28 | Signed evidence, semantic checks and deterministic policy gating | Assurance lead |
| FR-29 | Standard service interfaces and client qualification across IDEs and CI | Integration lead |
| NFR-09 | Event loss detection, replay isolation, dead letter and reconciliation | SRE |
| NFR-10 | No unauthorized cross-tenant information flows across all stores and tools | Security |
| NFR-11 | Reproducible decisions pinned to oracle, runner, skill and policy versions | Assurance |
| NFR-12 | Workload-specific SLOs and budgets, auditable cost allocation | SRE/FinOps |
| NFR-13 | Non-inferiority on eligible cohorts before L4; critical safety blocks | Risk |
| NFR-14 | Portable adapter and versioned API contracts; export and exit drill | Architecture |

## Release scope
R1: nonprod synthetic payments, one CI, one IDE + MCP, policy and evidence, L2/L3 shadow. R2: event orchestration, basic graph, data/environment leases, skills, second client, controlled L4 only for independently qualified low-risk cohorts. R3: cross-domain, legacy/mainframe, multi-cloud, specialised testing and broader rollout; regulated or high-impact changes require appropriate humans. R4: governed L5 learning loop; no self-modification of policy. Each release depends on bank access and GEAP qualification. Service catalogue is target scope, not all R1.
