# Contribution and version control
- Use `feature/ATAP-xxx-description`; commit spec changes before implementation; separate reviewable commits for requirements, tests and code. PR must contain requirement IDs, risk tier, acceptance criteria, evidence, security impact, rollback and dependency changes.
- Protect main; require independent reviewers from applicable CODEOWNERS, passing checks, signed commits/attestations where bank policy requires. Prevent author self-approval and bypass by automation. Enforce on the server; this repository does not configure an actual bank GitHub organisation.
- Change a normative contract via ADR and compatibility review. Major version for breaking contract, minor for additive, patch for corrections. Archive superseded specs, never rewrite signed evidence.
- Update `docs/06-assurance/traceability.csv`, sources/claims and acceptance criteria together. Capture baseline tag and approved PR reference. Release notes link the deployment digest, agent/model/prompt versions and evaluation run.
- Review responsibilities in the operating model; CODEOWNERS template must be mapped to actual teams before enabling protections.
