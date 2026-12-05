# Human tester today → autonomous quality engineering tomorrow
**Primary business deliverable | BA + PO | v0.3 draft | 5 December 2026**

## Executive proposition
The customer buys a quality outcome, not a chatbot, test scripts or a new test-management UI. The long-run objective is zero dedicated routine tester dependency in qualified engineering squads, with developers owning application quality and acting as the routine human-in-the-loop (HITL). Business owners retain interpretation and acceptance; independent security, risk and specialist assurance remain where required. a leading AU Bank is the first reference customer, subject to contract and discovery. No headcount saving or job elimination has been proven. Existing tools are already automated; incremental ROI comes from reducing orchestration, analysis, maintenance, data/environment coordination and rework, not claiming automation already achieved.

## Persona A — functional / manual quality engineer
Embedded in a payments squad; works with PO, BA, developers, upstream and downstream teams. Reads Jira stories, Confluence rules, design documents and prior defects. Asks about boundary values, rounding, concurrency, duplicate transactions, failures and recovery. Develops test cases and expected results; books SIT/UAT, requests test accounts, checks dependencies, runs UI/API and reconciliation checks, captures evidence, raises defects and retests. Explores ambiguous journeys, reports coverage and outstanding risk. Artifacts: test plans, requirements links, cases, data requests, logs, defect tickets and sign-off recommendation. Bottlenecks: late handovers, stale specs, environment contention, hard-to-find domain knowledge. Cannot independently invent business policy.

## Persona B — Tosca model-based automation engineer
Uses Tosca Commander in a shared workspace; checks out objects according to repository rules. Scans the application with XScan or applicable engine, creates Modules representing technical controls, creates TestCases with business sequence and values, uses parameterisation/TestCase-Design or Test Data Service where deployed, and maintains shared Modules when screens change. Runs trial executions, groups cases into ExecutionLists; where Distributed Execution (DEX) is configured, groups lists into TestEvents and submits to suitable agents. Reviews actual logs/status, links defects and qTest results where integrated. For CI, current vendor documentation describes Execution API integration; exact installation, version, licence and token support must be verified (DEX is not enabled by default in 2026.1). Tosca is already a model-based automation system; ATAP must not assume existing cases are plain source files. No direct workspace database edits, unsupported reverse engineering or bypassing licensing. References T01–T05 in [v3 sources](../00-evidence/sources-v3.md).

## Persona C — Selenium automation engineer
Maintains WebDriver code, e.g. Java/JUnit or TestNG, page objects, locator strategy, explicit waits, test data and framework configuration. Runs a smoke suite locally then CI; uses RemoteWebDriver and Selenium Grid for browser/OS combinations. Inspects assertions, stack traces, screenshots, driver/browser versions, grid capacity and network errors; fixes locator changes while protecting expected behavior. Selenium provides browser automation; test runner, reporting and CI integration are separate choices. References T06–T08. ATAP reuses the existing suite and runners; the local coding agent can propose a page-object diff, but a protected assertion remains immutable unless approved.

## Persona D — Playwright quality engineer / developer in test
Writes TypeScript tests (other bindings possible), sets fixtures, test isolation, user-facing locators, web-first assertions, projects for browsers, parallelism and CI. For a failure examines trace viewer, DOM snapshots, network and logs; distinguishes environment, product, test defect and flake. Retries are diagnostic, never an automatic conversion of an unexplained fail to pass. References T09–T12. ATAP can generate PRs and run existing Playwright projects on qualified CI or container/sandbox; Computer Use explores novel paths but does not certify correctness by visually declaring success.

## Persona E — test lead / specialist
Coordinates release scope, dependency testing, non-functional testing, coverage, defect prioritisation, risk and evidence across squads; consults performance, accessibility, resilience, fraud, security and business owners. Plans release windows and exception escalations; does not necessarily own production approval. ATAP absorbs routine scheduling and evidence assembly. Specialist independent assurance, external network certification, physical device/assistive-technology assessment and new financial rules are not silently delegated to the application developer or an LLM.

## A real sprint walkthrough (illustrative bank, not verified a leading AU Bank procedure)
| Stage | Existing work | Future ATAP behavior | Human decision |
|---|---|---|---|
| Refinement | BA + tester read acceptance criteria, clarify $5k limit | Spec assurance agent retrieves approved limits, identifies timezone and reversals, creates criterion IDs | PO approves semantics |
| Planning | Tester checks affected APIs, channels and dependencies, estimates test effort | Quality graph + risk agent compiles obligations and test plan, reserves cost/leases | Developer resolves technical unknowns; owner approves exceptional scope |
| Development | Developer writes code; tester writes Tosca/Selenium/Playwright cases | IDE calls ensure_quality or PR event triggers it; testing skills propose assets; independent oracles fixed | Developer reviews code and routine test PRs |
| PR / CI | Build, unit tests, lint, review; tester triggers automation | Immutable artifact and change context admitted; runner executes selected tests plus mandatory suite | Existing branch approvals |
| DEV | Smoke / service tests; investigate build, fixtures and config | ATAP deploy request via authorised CD, provisions synthetic fixtures, runs smoke; records digest | Developer resolves genuine defects |
| QA/SIT | Tester reserves accounts and environments, executes cross-system and E2E tests | Environment/data services lease isolated resources; orchestration calls Tosca DEX or Selenium Grid / Playwright; validates ledger and events | Cross-domain owner only for unavailable/conflicting contracts |
| UAT/preprod | Tester prepares evidence, coordinates business and specialist signoffs | ATAP compiles verified coverage, residual risk, release-readiness decision; repeats against target environment | Business acceptance, specialist approvals where required |
| Prod | Authorised release and post-release validation | CD promotes same artifact; passive monitoring and approved synthetic canaries only; feedback to candidate skills | Existing release authority and incident owner |

### Concrete example: daily transfer limit
Approved rule for synthetic example: max 500000 cents per account per UTC day, only committed debits count, duplicate idempotency key with same payload returns original outcome, conflicting payload rejected. Real bank rules must be sourced and approved. Existing tester builds Tosca Modules for transfer form and confirmation plus TestCases for limit boundaries; Selenium page objects for customer workflow and explicit wait for confirmation; Playwright isolated fixtures and browser projects for repeatable CI. API/ledger probes verify actual balance and unique transaction ID. Three tools are alternative or complementary execution engines, not a requirement to run duplicate tests in all three. ATAP ingests inventory, chooses by risk and policy, generates reviewable assets, runs tools, verifies independent expected state, detects concurrent overspend, returns BLOCK and structured evidence to coding agent. Developer fixes code, re-submits a new immutable artifact. ATAP independently reruns; previous failure remains in history. See local [reference slice](../../reference-implementations/payments-microservice/README.md) for executed synthetic cases; no live Tosca/Selenium/Playwright or bank integration is claimed.

## How native Google capabilities absorb the work
| Work | Native GEAP | ATAP / retained deterministic capability |
|---|---|---|
| Understand spec and context | Gemini, ADK, Agent Runtime, retrieval | Protected specs, quality graph, business oracles |
| Plan / compose | ADK orchestrator, versioned skills via Skill Registry where approved | Durable workflow, explicit obligations and budgets |
| Automate existing tools | Agent Registry, Gateway, IAM UAP, approved MCP | Tosca Execution API, Selenium Grid, Playwright CI adapters |
| Explore / generate | Shell and Computer Use sandboxes, Gemini | Restricted runner; protected expected results |
| Resolve failures | Gemini + traces, agent tools | Defect ticket / patch PR, rerun and verification |
| Improve continuously | Agent Evaluation, Optimizer, Observability | Holdout datasets, promotion gate, cost and effectiveness monitoring |
| Trust decisions | Agent identity, Gateway, Model Armor complement | Independent signed evidence, deterministic policy, existing bank CD |

## Human-in-the-loop model (developer as default)
L0 manual; L1 assisted; L2 orchestrated; L3 supervised; L4 policy-bound autonomous; L5 adaptive candidate learning. For L4 eligible changes, ATAP chooses and coordinates all routine work. Developer reviews proposed code/test changes, answers technical questions and handles product defects; does not manually select tests, book environments or produce reports. A developer cannot approve their own independent oracle, waive a mandatory failure or approve security controls requiring functional independence. PO/domain owner answers business semantics, risk owner grants authorised exceptions, specialists retain independent obligations. Escalation carries owner, reason, evidence, proposed action, deadline; no response means REVIEW/BLOCK, never PASS. Stop when remaining uncertainty or budget exceeds policy. Transition only after matched evidence demonstrates no material loss of quality and no hidden transfer of work.

## ROI — measured outcome, not theoretical workforce reduction
Unit: one accepted change, stratified by application type, risk, testability and release complexity. Baseline human effort includes manual test activities, maintenance, waiting coordination and reviews; elapsed wait is not automatically labour cost. Future effort includes developer HITL, shared specialist reviews, platform operations and exception rework. Measure all accepted AND blocked workflows to prevent cherry-picking. Cost per outcome = (human labour + model/token + runners + data/env + retained tooling + platform allocation + rework) / accepted changes. Compare matched quality and risk cohorts. Quantify cycle time separately; no double counting with labour. One-off migration cost includes adapters, skill/oracle creation, data readiness, training and security qualification.

Illustrative AUD scenario, NOT a leading AU Bank actuals, rates or forecast:
| Per accepted change | Today | Target hypothesis |
|---|---:|---:|
| Dedicated routine tester hours at $100/h | 12 = $1,200 | 0 = $0 |
| Developer testing/review at $130/h | 2 = $260 | 3 = $390 |
| Shared specialist at $150/h | 1 = $150 | 1 = $150 |
| Existing tool/runner allocation | $90 | $70 |
| Incremental GEAP/model/ATAP runner allocation | $0 | $120 |
| ATAP operations and exception allocation | $0 | $100 |
| Total cost | $1,700 | $830 |
Gross saving $870 per accepted change (51.2%); human hours 15 → 4 (73.3%), developer hours +1 (explicitly counted). At 1,000 eligible accepted changes/year and $600k one-off investment, illustrative annual recurring benefit $870k, year-one net benefit $270k, simple payback 8.3 months under uniform ramp-free volume, year-one ROI 45%. If only 500 changes qualify, annual benefit $435k, year-one net -$165k and payback 16.6 months. Retained licence obligations, transition overlap, model pricing, ramp and risks can materially change results. No double counting of tester salaries if capacity is redeployed rather than removed; distinguish cash savings vs capacity release vs cycle-time opportunity.

## Proof before withdrawing routine tester capacity
1. Capture four or more weeks of actual task-level effort, risk and quality baselines (duration subject to sufficient sample sizes).
2. Shadow same changes, independent seeded critical defects and holdout cases, no gate enforcement; record disagreements and human effort including developer workload.
3. Pre-register non-inferiority margin for escaped defects/false passes, minimum detection for critical faults, confidence intervals, exposure denominator and sample plan with independent risk owner. Zero observed critical misses is not proof of zero true risk.
4. L3 assisted then L4 limited cohort with rollback, exception queue, protected control evidence and staffed fallback. Track service reliability and cost per accepted change.
5. Remove dedicated routine testing dependency only when each applicable task has proven coverage, skill/adapter qualification, fallback owner and sustained quality. Revert on severe escape, control failure, model/adapter drift or unacceptable developer burden. Redeployment/staffing decisions remain with bank leadership.

Related: [responsibility matrix](../08-testing-role-replacement/responsibility-matrix.md), [benchmark](../../benchmarks/README.md), [outcome service](../03-product/outcome-driven-quality-service.md).
