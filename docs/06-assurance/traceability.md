# Traceability and approval ledger
`traceability.csv` maps all 10 BR, 13 FR and 8 NFR to seven feature specs and acceptance cases. Current status is draft/not executed. When implemented, expand to one row per criterion/test with source commit, implementation PR, suite revision, run/evidence ID and signed decision reference. Never populate evidence with a plan or model output. Required approval record lives in reviewed Git PR, named role/date and exact version.

Check integrity via `python3 scripts/validate_repo.py`. The script validates static cross-reference coverage and sample schema shape, not real execution, correctness of policy or compliance. Every production-relevant requirement needs separately observed evidence; untested requirements remain blocked.

## v0.2 delta
`traceability-v2.csv` maps 5 new BR, 16 new FR and 6 new NFR to 15 features and AT-21–35. Combined total: 58 requirements, 22 feature specifications, 35 acceptance IDs. These mappings are coarse feature-level traceability; implementation must expand to individual criterion/test/receipt rows. Run `python3 scripts/validate_v2.py` for structural and negative offline reference checks. Critique remediation remains open until executed evidence is independently accepted.
