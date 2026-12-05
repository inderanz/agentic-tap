# Synthetic daily transfer limit — end-to-end demo specification
Illustrative rule only, not a leading AU Bank policy: one synthetic account daily outgoing accepted total ≤ AUD 5,000 in a fixed test timezone; define exact timezone, pending/settled treatment, reversals and joint accounts with PO before approval. In demo scope assume UTC calendar day, pending accepted transfers count, rejected transfers do not, no reversals or joint accounts; unsupported scenarios require clarification. Independent oracle computes totals from accepted immutable ledger entries, not application response. Given prior accepted AUD 4,900, two concurrent AUD 75 transfers: at most one succeeds; final total ≤ 5,000; rejected request has no debit/credit. Duplicate retry returns original result without extra accepted amount. Boundary 5,000 allowed, 5,000.01 rejected. Next UTC day resets test window. Unknown topology or missing reconciliation cannot pass.

Flow: spec commit event -> review flags rules -> PO approves synthetic oracle -> graph selects transfer, limits, ledger, event/reconciliation -> choose payment/API/concurrency skills -> lease synthetic account and isolated environment -> build immutable artifact -> run deterministic barrier-controlled concurrent tests, independent ledger and event assertions -> seeded race defect should BLOCK -> developer proposes fix -> new artifact and full mandatory rerun -> verified short-lived decision -> existing bank release authority (demo shadow only). Add regression candidate, protect oracle. Example evidence remains unsigned; do not claim successful execution.

| Case | Oracle expectation |
|---|---|
| LIM-01 | Exact 5,000 accepted if balance and other approved controls allow |
| LIM-02 | Above 5,000 rejected, no ledger delta |
| LIM-03 | Concurrent two 75 from prior 4,900: at most one accepted |
| LIM-04 | Retried successful request has no extra debit/event |
| LIM-05 | UTC boundary resets only defined daily window |
| LIM-06 | Missing downstream reconciliation yields REVIEW/BLOCK, not PASS |

Demo exit: show event dedup, test selection path, typed job and receipt, independent gate rejection of invalid signature/duplicate/stale and seeded defect, fix workflow, cleanup and cost measurement. All NOT RUN. Existing idempotency demo remains separate.
