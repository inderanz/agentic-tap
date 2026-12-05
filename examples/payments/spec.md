# Synthetic pilot — transfer idempotency (PAY-SPEC-001)
Draft illustrative domain spec; no real a leading AU Bank API, data or policy. Owner: pilot PO/domain SME to approve. Goal: prevent duplicate debit when a payment request is retried. Risk: high financial integrity; nonprod only, human release review retained.

API example `POST /transfers`, idempotency key + source/destination + amount (integer cents) + currency AUD. Initial synthetic source balance 10000 cents, destination 0. Transfer 2500 cents. Atomic ledger posting; no external payment network. Scope per authenticated customer/tenant and key; identical payload returns original transaction ID/result, conflicting payload returns 409 without posting. Test fixture resets per case, never customer data. Key lifetime/expiry, insufficient funds error semantics, downstream event schema and concurrency locking must be approved before real implementation; synthetic demo assumes key valid throughout run.

| Criteria | Given / When / Then | Required case |
|---|---|---|
| PAY-AC01 | Given valid request and funds, when first transfer, then one debit/credit and accepted transaction ID; balances 7500/2500 | PAY-T01 |
| PAY-AC02 | Given original success, when same key/payload replayed, then same ID and no further posting | PAY-T02 |
| PAY-AC03 | Given used key, when different amount sent with same key, then 409 and no posting | PAY-T03 |
| PAY-AC04 | Given two concurrent identical requests, when both complete or retry per approved API semantics, then one logical transfer and ledger conservation | PAY-T04 |
| PAY-AC05 | Given timeout after commit but before response, when identical request retried, then original ID and exactly one posting | PAY-T05 |

Independent oracle: count ledger postings by logical transfer/key, assert balances and sum conserved, compare ID and conflicting response; do not derive expected results from implementation output. Use controlled test hook for timeout in synthetic fixture only; no uncontrolled fault injection. Additional real-bank checks: cross-customer key isolation, authorisation, currency/limits, insufficient funds, rollback, event duplication, reconciliation, audit, security and resilience. These are outside five-case demonstration, not optional for actual payment release.

## Demo flow
1. Developer opens approved spec and invokes ATAP review_spec. Missing expiry or conflict rule for real system should be flagged; synthetic assumptions explicit.
2. plan_tests returns five required cases; propose_tests creates reviewable diff. Domain owner reviews financial oracle; dev reviews code.
3. CI builds once, sends commit/artifact and plan to ATAP; approved synthetic runner executes in dev/QA. Receipt includes each criterion, case result and immutable bindings.
4. Introduce seeded fault (duplicate debit under concurrent retries). PAY-T04 fails, evidence gate BLOCK; developer fixes, new commit/digest and new run. Old failed receipt remains.
5. Correct candidate yields five passing cases; high-risk policy returns REVIEW_REQUIRED until authorised human review. Technical pass never releases production. Present time-to-feedback, human touch time, caught fault and traceability; do not present simulated values as observed metrics.

Sample JSON is deliberately illustrative; signatures are placeholders. No actual test has run, and no sample receipt should be accepted by a real verifier.
