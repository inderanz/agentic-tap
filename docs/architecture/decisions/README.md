# Architecture decision records — proposed
All ADRs are draft until named approvers record approval in Git. Supersede, do not delete.
| ADR | Decision | Alternatives / trade-off |
|---|---|---|
| ADR-001 | GEAP native agent core; existing CI execution | All custom framework increases governance burden; all managed AI cannot replace deterministic runner |
| ADR-002 | Headless MCP + HTTP facade; Registry discovery | Gemini UI only limits IDEs; direct client calls to every agent fragment controls |
| ADR-003 | Deterministic evidence gate outside LLM | LLM judging pass is unverifiable; rules require curated policy |
| ADR-004 | Brownfield coexistence | Rebuild/retire immediately risks duplicate tools, lost oracles and sunk investment |
| ADR-005 | Regional approval and least privilege | Global by default may breach residency; deferral where unsupported |
| ADR-006 | Durable external job state | Long synchronous MCP calls are unreliable; complexity of queue/state accepted |
| ADR-007 | Human release authority retained | Autonomous deploy violates unverified policy and separation-of-duties expectations |

## v0.2 proposed additions

- [ADR-008 — Skills-first reuse](ADR-008.md)
- [ADR-009 — Conservative quality graph](ADR-009.md)
- [ADR-010 — Hybrid native execution](ADR-010.md)
- [ADR-011 — Bounded event autonomy](ADR-011.md)
- [ADR-012 — Independent oracle and learning](ADR-012.md)
- [ADR-013 — Cohort-specific role transition](ADR-013.md)
- [ADR-014 — Evidence version migration](ADR-014.md)

- [ADR-015 — Native-first capability selection and migration](ADR-015.md) (proposed)
