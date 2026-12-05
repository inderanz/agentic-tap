# Demonstration script (after implementation)
Audience: CIO/CTO, QE and delivery leaders. All artifacts synthetic. Show an actual IDE calling ATAP, not a slide pretending to run.

1. Open spec and show five approved criteria. Run `review_spec` with an intentionally missing rule; show actionable review requirement. Restore approved spec revision and request plan; show cases and source refs.
2. Show proposed patch and developer review. Use existing CI runner against synthetic API; view submitted digest, plan and signed result receipt. Inject known concurrency defect and show BLOCK. No screenshots of fake results.
3. Fix code in new commit, run again and verify all cases. Show high-risk review required, not auto production. Compare old/new digest, receipts and preserved failures. Show trace and scoped access denial from second tenant.
4. In another approved client, request same plan contract. Show client qualification and central governance. Walk gate consumed by existing CD; no actual prod deployment.
5. Report measured touch time, feedback latency, cost, mutation detection and evidence completeness. Distinguish expected vs actual, record gaps and next pilot decision.
