# Business case and outcome measurement
## Instrument before automating
Unit of work = change request at a fixed risk tier, linked to spec and deployment. Accepted outcome = change that satisfies evidence/policy gates and authorised release decision; include failed and abandoned attempts in cost. Track review and maintenance time, not just generated tests.

| KPI | Calculation | Proposed pilot target (not committed) |
|---|---|---|
| Touch time | Median human QE + developer test effort per matched change | ≥40% reduction |
| Time to feedback | p50/p90 from submitted revision to actionable result | ≥30% reduction p50; no p90 regression |
| Routine straight-through | eligible changes with no manual test execution / eligible changes | ≥60% by pilot exit |
| Traceability | mandatory criteria with valid run-linked evidence / mandatory criteria | 100% before gate passes |
| Escaped defects | severity-weighted production defects per deployed change, 30-day follow-up | No material regression vs matched baseline; zero known critical escape in pilot |
| Change stability | failed changes / deployments; recovery time | No material degradation |
| Quality sensitivity | seeded non-equivalent faults killed / seeded faults | ≥90% on critical pilot set; 100% critical financial invariants |
| Flakiness | inconsistent outcomes for same artifact/env/data / repeated tests | ≤2% target; never silently ignore |
| Cost per accepted change | (model + runners + storage + platform labour + reviewer time + failed attempts) / accepted changes | ≥20% reduction proposal |

Measure paired changes or matched cohorts controlling for size, risk and domain. Collect baseline for 4 weeks or enough comparable samples; agree confidence intervals and non-inferiority margins with risk owners before testing. No claim of statistical safety from a small sample. If defect volume is low, use seeded-fault sensitivity and extended shadow period.

Illustrative economics only: 1,000 eligible changes/month × 3 hours saved × $100 loaded hourly cost = $300k capacity value/month. If platform incremental model/runner/support cost is $80k, theoretical net capacity value is $220k/month, not cash savings. Validate labour redeployment, contract costs and adoption. Do not multiply historical tester headcount by salary and claim savings. Include coexistence, data, security, observability, incident and switching costs. Finance signs realised benefits.
