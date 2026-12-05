# Managed testing service catalogue
Each service is a versioned product operation via ATAP, with common tenant registration, authorisation, immutable request context, async job lifecycle, budget enforcement, evidence and escalation. Service IDs below are proposed logical operations; the v2 generic job API dispatches only enabled catalogue operations. SLOs are proposed pilot targets, not Google SLA or a leading AU Bank commitment. Measure latency after admission, separately report queue, dependencies and excluded demand; report end-to-end latency regardless of failures. Target 99.9% monthly control-plane API availability and p95 admission ≤5s for bounded accepted requests, pending capacity testing. Per-suite execution targets agreed during onboarding.

| ID | Service | Phase | Owner |
|---|---|---|---|
| SVC-01 | [specification-assurance](specification-assurance.md) | R1 | Domain PO |
| SVC-02 | [test-design](test-design.md) | R1 | QE lead |
| SVC-03 | [test-generation](test-generation.md) | R1 | App owner |
| SVC-04 | [test-data](test-data.md) | R2 | Data owner |
| SVC-05 | [test-environment](test-environment.md) | R2 | Platform lead |
| SVC-06 | [service-virtualisation](service-virtualisation.md) | R2 | Integration lead |
| SVC-07 | [regression](regression.md) | R1 | App owner |
| SVC-08 | [exploratory-testing](exploratory-testing.md) | R3 | QE lead |
| SVC-09 | [performance-testing](performance-testing.md) | R3 | Performance lead |
| SVC-10 | [resilience-testing](resilience-testing.md) | R3 | Resilience lead |
| SVC-11 | [security-testing](security-testing.md) | R3 | Security owner |
| SVC-12 | [defect-management](defect-management.md) | R2 | App owner |
| SVC-13 | [release-assurance](release-assurance.md) | R1 | Independent assurance |
| SVC-14 | [continuous-quality-intelligence](continuous-quality-intelligence.md) | R3 | SRE/QE lead |
| SVC-15 | [autonomous-quality-engineering](autonomous-quality-engineering.md) | R1 | Product owner |
| SVC-16 | [ai-agent-assurance](ai-agent-assurance.md) | R3 | AI risk owner |

v3 uses outcome service as the default composition entry point; individual services remain supported expert operations. See [v3 contracts](../../../contracts/v3/README.md).
