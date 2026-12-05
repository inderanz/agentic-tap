> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Prioritised backlog and release slices
Every story references a spec and acceptance test; estimates are relative, not commercial commitments. Dependencies ordered to avoid building the agent before identity and evidence boundaries.

| Epic | Story | Priority | Dependency | Demonstrable increment |
|---|---|---|---|---|
| E0 discovery | ATAP-001 Verify as-is, existing AI testing platforms, scope and control inventory | P0 | sponsor/access | Approved BA baseline |
| E1 foundation | ATAP-010 Tenant policy, SSO/CI identities, no production route | P0 | E0 | Denied cross-tenant request |
| E1 foundation | ATAP-011 Deploy minimal ADK agent and registry/gateway proof | P0 | E0 | Authorised scoped tool call and deny trace |
| E2 contract | ATAP-020 MCP and HTTP contract, idempotent job store | P0 | E1 | Same request from IDE and CI |
| E3 spec | ATAP-030 Spec validator and criteria gap agent | P0 | E2 | Ambiguous rule requires review |
| E3 planning | ATAP-031 Impact analysis, mandatory cases, reuse registry | P0 | E3 | Approved plan with negative cases |
| E4 execution | ATAP-040 Test proposal as branch/diff, no direct merge | P0 | E3 | Developer reviews generated tests |
| E4 execution | ATAP-041 CI adapter, synthetic fixtures, sandbox | P0 | E1,E3 | Existing suite runs on candidate digest |
| E5 evidence | ATAP-050 Evidence verifier, ledger and deterministic shadow gate | P0 | E4 | Failed/missing result blocks |
| E5 triage | ATAP-051 Failure diagnosis, bounded rechecks | P1 | E5 | Environment failure correctly classified |
| E6 eval | ATAP-060 Goldens, mutant detection, red team and cost telemetry | P0 | E1–5 | Pilot scorecard and release candidate |
| E7 adoption | ATAP-070 existing AI testing platforms adapter spike + interoperability matrix | P1 | E0–2 | Reuse approved capability or record ADR |
| E7 adoption | ATAP-071 Antigravity, Claude, Codex, Devin client qualification | P1 | E2 | Per-client identity/no-egress evidence |
| E8 expansion | ATAP-080 UI, legacy, multi-domain, signed enforcement | P2 | pilot approval | Incremental risk tier expansion |

Definition of ready: approved business outcome, acceptance oracle, risk/data class, dependencies and owner, versioned contract. Definition of done: traceability, negative and security tests, evidence, observability, rollback, peer review, no control bypass. A task is not done because an agent returned a plausible answer.
