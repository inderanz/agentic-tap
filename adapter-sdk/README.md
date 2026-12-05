# Adapter SDK — stable SPI v3
All adapters expose discover capabilities, validate scope, prepare lease, submit immutable run, poll, cancel, fetch evidence and teardown. Read-only discovery separate from execution. Idempotency by tenant + job + step + attempt; reject request digest conflict; use fenced leases and authenticated workload identity. Report unsupported operations, never fabricate success. Return version, environment, immutable runner/image and artifact, complete test inventory, per-case result, raw artifact references and execution attempt IDs. Only independent attestation service signs trusted receipt; adapter-provided PASS is not authoritative. Adapter registry pins approved versions and data classes; no dynamic install from prompt. Errors: UNAUTHORISED, UNSUPPORTED, INVALID_SCOPE, ENV_NOT_READY, CAPACITY, TIMEOUT, CANCELLED, EVIDENCE_MISSING; retry only safe idempotent operations. Contract suite must test denied scope, duplicate submission, cancellation race, missing result, unexpected fail, malformed output, timeouts, version drift, cleanup, cross-tenant leakage and license capacity. Adapter manifests are protected signed assets. Real implementation requires bank access and vendor terms.

| Adapter | Integration plan | Evidence | Limitation |
|---|---|---|---|
| Tosca | Licensed Execution API / configured DEX TestEvents, poll status; qTest when present | Case IDs, TestEvent status, logs, workspace revision | No assumed native authoring API; supported authoring workflow/SME if needed; Windows/licence |
| Selenium | Existing test runner + approved Grid / RemoteWebDriver | JUnit XML, screenshots/logs, browser/driver versions | WebDriver alone is not test runner |
| Playwright | Existing package scripts or qualified container, pinned projects | JSON/JUnit, traces, project/version | No unapproved downloads; protected assertions |
| Legacy | Restricted batch submit and poll through approved gateway | Job output, reconciliation totals and batch ID | No arbitrary mainframe shell |
| SCM / CI | GitHub/GitLab/Jenkins/Flux adapters | PR, artifact digest, deployment receipts | No direct deploy/merge authority |
| AI eval | GEAP Evaluation with qualified SDK | dataset, traces, metric results | probabilistic; independent holdout |

See [persona](../docs/01-business/human-tester-persona-and-roi.md) and [reference](../reference-implementations/payments-microservice/README.md).
