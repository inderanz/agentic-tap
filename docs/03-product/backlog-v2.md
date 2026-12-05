# Product backlog and dependencies — v0.2
Priorities P0/P1 describe target architectural importance, not simultaneous R1 delivery. A P0 may land in R2 after synthetic pilot has qualified foundations. PO owns release scope; no estimated staffing until discovery.

| Increment | Features | Dependency/exit |
|---|---|---|
| Foundation | 001, 002, 015, 022 | Verified IAM, tenant admission, durable job, basic API; budget denial |
| First quality slice | 003, 004, 005, 010, 021 | Approved oracle, manifest, deterministic runner; seeded defect and invalid evidence blocked |
| First learning/triage | 006, 007, 017, 020 (offline subset) | Failure handoff, holdout, redacted telemetry; shadow baseline |
| Proactive services | 008, 009, 014, 016 | Event dedup, graph lineage, skills pinned, protected PRs |
| Execution expansion | 011, 012, 013 | Isolated leases, readiness, contract-verified stubs, cleanup |
| L4 qualification | 015, 020, 021, 022 | Matched cohort benchmark, restore, cost and approval |
| Cross-domain expansion | 018, 019, 020 (online/candidates) | Qualified specialist tools, sanitized feedback, governed rollback |

All 22 feature specs are draft. Create one implementation issue per criterion and risk; dependency changes via approved PR. Story template: persona, outcome, current baseline, acceptance Given/When/Then, source and oracle, non-goals, threat/region, cost, rollback, telemetry, owner. Estimate with engineering and bank dependency SMEs after discovery. No code generation beyond isolated spikes until spec approved.
