# Acceptance scenarios v0.2
Inherit AT-01–20; additional scenarios below are specification tests, not execution results.

## AT-21 — Event-driven autonomy
Given approved synthetic fixtures and pinned versions, when the event-driven autonomy workflow is exercised, then: A signed webhook repeated 100 times yields one workflow; out-of-order revision never authorises newer artifact with older evidence. Kill switch stops new leases; in-flight late results are quarantined. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-008](../../specs/features/SPEC-008.md).

## AT-22 — Quality knowledge and impact
Given approved synthetic fixtures and pinned versions, when the quality knowledge and impact workflow is exercised, then: A changed transfer event selects settlement and reconciliation; stale/missing dependency forces broader suite or REVIEW, never narrower coverage. Tenant A cannot query tenant B private graph. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-009](../../specs/features/SPEC-009.md).

## AT-23 — Independent business oracles
Given approved synthetic fixtures and pinned versions, when the independent business oracles workflow is exercised, then: Attempt by author agent to change expected balance is denied; ambiguous timezone produces REVIEW; same code defect with weak generated assertions fails independent oracle. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-010](../../specs/features/SPEC-010.md).

## AT-24 — Test data lifecycle
Given approved synthetic fixtures and pinned versions, when the test data lifecycle workflow is exercised, then: Two tenants get disjoint accounts; prohibited customer field blocks before model call; cancellation cleans all seeded records or alerts cleanup pending. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-011](../../specs/features/SPEC-011.md).

## AT-25 — Test environment lifecycle
Given approved synthetic fixtures and pinned versions, when the test environment lifecycle workflow is exercised, then: Mismatched artifact or failed readiness blocks run; lost worker cannot reuse lease after fencing; cleanup on cancel is visible. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-012](../../specs/features/SPEC-012.md).

## AT-26 — Dependency virtualisation
Given approved synthetic fixtures and pinned versions, when the dependency virtualisation workflow is exercised, then: Breaking provider schema fails contract check; simulated success cannot satisfy mandatory real SIT case; teardown on lease expiry. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-013](../../specs/features/SPEC-013.md).

## AT-27 — Skills lifecycle
Given approved synthetic fixtures and pinned versions, when the skills lifecycle workflow is exercised, then: Malicious skill or unapproved update rejected; every job records exact skill digests; rollback restores prior version without mutating old evidence. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-014](../../specs/features/SPEC-014.md).

## AT-28 — Tenant and self-service control plane
Given approved synthetic fixtures and pinned versions, when the tenant and self-service control plane workflow is exercised, then: Unknown app or spoofed tenant rejected; revocation prevents new calls and queued execution; tenant export excludes other tenants. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-015](../../specs/features/SPEC-015.md).

## AT-29 — Test asset lifecycle
Given approved synthetic fixtures and pinned versions, when the test asset lifecycle workflow is exercised, then: Agent cannot delete failing mandatory test or change protected oracle; retired redundant test leaves evidence and coverage mapping; flaky results do not become PASS. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-016](../../specs/features/SPEC-016.md).

## AT-30 — Defect resolution workflow
Given approved synthetic fixtures and pinned versions, when the defect resolution workflow workflow is exercised, then: Environment failure is not product PASS; fix that hides assertion fails; duplicate delivery updates same defect; unresolved issue escalates. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-017](../../specs/features/SPEC-017.md).

## AT-31 — Exploration and specialist journeys
Given approved synthetic fixtures and pinned versions, when the exploration and specialist journeys workflow is exercised, then: Browser agent notices transfer state discrepancy, but only deterministic replay proves defect; out-of-scope navigation stops; load/fault test aborts at limit; end-to-end journey reconciles actual downstream effects. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-018](../../specs/features/SPEC-018.md).

## AT-32 — Production quality feedback
Given approved synthetic fixtures and pinned versions, when the production quality feedback workflow is exercised, then: Sensitive payload is quarantined; production incident yields reviewable synthetic regression not direct model access; duplicate signal idempotent. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-019](../../specs/features/SPEC-019.md).

## AT-33 — Governed evaluation and learning
Given approved synthetic fixtures and pinned versions, when the governed evaluation and learning workflow is exercised, then: Candidate that reads hidden answers or weakens controls rejected; lower cost but poorer critical detection rejected; failed canary rolls back. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-020](../../specs/features/SPEC-020.md).

## AT-34 — Evidence and deterministic gate
Given approved synthetic fixtures and pinned versions, when the evidence and deterministic gate workflow is exercised, then: Empty PASS, duplicate case, stale receipt, wrong artifact, missing mandatory case, bad signature, cancelled job and failed earlier attempt all prevent PASS. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-021](../../specs/features/SPEC-021.md).

## AT-35 — Service API, capacity and cost
Given approved synthetic fixtures and pinned versions, when the service api, capacity and cost workflow is exercised, then: Two concurrent jobs cannot overspend reserved budget; incompatible client denied; repeated identical request yields same job, conflicting payload 409; one tenant saturation does not starve others. Evidence: signed runner output, audit trace, policy result and owner review. Status: NOT EXECUTED. See [SPEC-022](../../specs/features/SPEC-022.md).
