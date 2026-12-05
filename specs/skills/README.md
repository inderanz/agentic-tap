# Testing skill library
Draft SKILL.md packages, not published to GEAP. SPEC-014 governs packaging, approved version digest, owner, review, dependency allowlist, evaluation, rollback. Each skill requires actual framework and runtime qualification. Only approved tools are callable; skill text cannot grant access.

- [payments-invariants](payments-invariants/SKILL.md): Check monetary conservation, idempotency, concurrency and ledger reconciliation.

- [api-contract](api-contract/SKILL.md): Design HTTP/API contract and negative tests.

- [kafka-events](kafka-events/SKILL.md): Test asynchronous event contracts and consumer behavior.

- [spanner-transactions](spanner-transactions/SKILL.md): Test transactional invariants for approved database workloads.

- [playwright-ui](playwright-ui/SKILL.md): Create deterministic browser journey tests.

- [junit-pytest](junit-pytest/SKILL.md): Generate maintainable unit/component tests.

- [exploratory-computer-use](exploratory-computer-use/SKILL.md): Explore unknown UI failure paths in isolated sandbox.

- [performance-resilience](performance-resilience/SKILL.md): Validate capacity and recovery in approved nonprod.

- [security-assurance](security-assurance/SKILL.md): Coordinate approved security test evidence.

- [legacy-mainframe](legacy-mainframe/SKILL.md): Coordinate legacy and batch verification.

- [accessibility](accessibility/SKILL.md): Test accessibility with approved tools and human specialist review.

- [test-data-synthetic](test-data-synthetic/SKILL.md): Generate isolated, deterministic test fixtures.
