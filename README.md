# ATAP — Agentic Testing as a Platform

### From Testing Workforce to Autonomous Quality Engineering.

**Developer-owned. Agent-executed. Policy-governed. Continuously evolving.**

Powered by **Google Gemini Enterprise Agent Platform (GEAP)**, ATAP is designed to transform enterprise testing from a people-intensive delivery function into a scalable, intelligent platform service embedded throughout the AI-native Software Development Lifecycle (AI-SDLC).

The ambition is not simply to make testers more productive. It is to make dedicated routine testing roles unnecessary for qualified engineering teams: ATAP owns the routine testing lifecycle, developers own application quality, and accountable people intervene when genuine exceptions require their expertise.

> **Status:** v0.3 enterprise specification baseline. A synthetic payments reference implementation and offline validation are available. Live GEAP deployment, bank integrations, independent assurance and production qualification remain to be completed. All target capabilities and ROI figures are design objectives, not verified production outcomes.

## Contents

- [Why ATAP?](#why-atap)
- [Target operating model and business impact](#target-operating-model-and-business-impact)
- [Target architecture](#target-architecture)
- [How ATAP works](#how-atap-works)
- [Managed quality engineering capabilities](#managed-quality-engineering-capabilities)
- [Google-native platform design](#google-native-platform-design)
- [Enterprise context and quality knowledge](#enterprise-context-and-quality-knowledge)
- [Governed learning and continuous improvement](#governed-learning-and-continuous-improvement)
- [Spec-driven development](#spec-driven-development)
- [Cross-bank portability](#cross-bank-portability)
- [Repository structure](#repository-structure)
- [Start here](#start-here)
- [Run the local reference implementation](#run-the-local-reference-implementation)
- [Roadmap and success measures](#roadmap-and-success-measures)
- [Governance and contribution](#governance-and-contribution)
- [Evidence, citations and factual integrity](#evidence-citations-and-factual-integrity)
- [Complete knowledge-source register](#complete-knowledge-source-register)

## Why ATAP?

### Transform the economics of enterprise software quality

**AI-native development needs an equally AI-native quality engineering model.** Increasing coding capacity alone does not remove the work required to interpret specifications, determine testing obligations, prepare data, execute tests, investigate defects and establish release readiness.

ATAP is designed to make that routine lifecycle a shared, outcome-driven platform capability. Powered by **Google Gemini Enterprise Agent Platform (GEAP)**, it combines agentic reasoning with existing deterministic testing frameworks and independent assurance. The strategic objective is to remove the dependency on dedicated routine testers in qualified engineering squads — without transferring their workload to developers or weakening banking controls.

![Why ATAP — traditional tester-coordinated delivery versus ATAP-enabled delivery, independent assurance and measurable business outcomes](docs/11-architecture-diagrams/images/why-atap.png)

*Target operating model, not measured production results. An independently verified PASS satisfies only the applicable testing gate; existing bank release controls still apply. BLOCK prevents promotion; REVIEW requires an authorised decision and does not itself satisfy the gate.*

### What changes for the enterprise?

| Dimension | Traditional delivery | ATAP target outcome |
| --- | --- | --- |
| Operating model | Routine testing is coordinated by dedicated people across squads. | Shared autonomous quality engineering; human intervention by exception. |
| Developer experience | Engineers hand off changes, wait for results and coordinate rework. | Developers, coding agents and CI/CD request a quality outcome through common interfaces. |
| Testing investment | Existing suites require ongoing coordination and maintenance. | Reuse Tosca, Selenium, Playwright and other qualified runners; maintain reviewable test assets. |
| Institutional knowledge | Specifications, defects and test knowledge are fragmented across tools and people. | Governed, reusable context, skills and testing assets; improvements are evaluated and approved. |
| Assurance | Evidence is assembled across workflows and tools. | Independently verified evidence, protected business rules and deterministic decisions. |
| Economics | Testing capacity and coordination effort can grow with delivery demand. | Scale eligible quality outcomes within approved budgets and measure the total cost per accepted change. |

### What success looks like

| Outcome | How we will measure it |
| --- | --- |
| **Lower cost per accepted change** | Fully loaded human effort, model and runner costs, platform operations, rework and retained assurance. |
| **Less routine testing effort** | Autonomous completion rate, tester hours and developer intervention minutes; no hidden workload transfer. |
| **Faster actionable feedback** | Elapsed time from submitted change to verified outcome or actionable defect evidence. |
| **Maintain or improve quality** | Critical defect detection, false-pass and escaped-defect rates, mandatory coverage and independent non-inferiority assessment. |

**Quality is a hard constraint, not a trade-off for cost savings.** Benefits must be demonstrated through matched pilot comparisons before any staffing or scaling decision. The [illustrative ROI model](docs/01-business/human-tester-persona-and-roi.md) is a hypothesis, not a realised saving.

ATAP does not replace Product Owner accountability, mandated independent specialist assurance or the bank's existing release authority. Developers remain accountable for application quality and technical decisions; they are not substitute manual testers. Applicable obligations must be assessed against [APRA CPS 234](https://www.apra.gov.au/standards/cps-234) (R02/R06) and [APRA CPS 230](https://www.apra.gov.au/standards/cps-230) (R01/R07); neither standard certifies the design.

**Evidence and discovery:** [DORA test automation](https://dora.dev/capabilities/test-automation/) (BK03), the official [Tosca Execution API](https://docs.tricentis.com/tosca-2026.1/en-us/content/continuous_integration/execution_api_integration.htm) (T05), [Selenium page objects](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/) (T06) and [Playwright best practices](https://playwright.dev/docs/best-practices) (T09) support the framework and industry context. Customer-specific sources are withheld; bank workflows, tool inventories and costs require internal validation. These references do not establish ATAP effectiveness.

**Explore the design:** [Problem statement](docs/01-business/problem-statement.md) · [Current-state discovery](docs/02-as-is/current-state.md) · [Tester personas and ROI](docs/01-business/human-tester-persona-and-roi.md) · [Tester responsibility replacement matrix](docs/08-testing-role-replacement/responsibility-matrix.md) · [Independent benchmark protocol](benchmarks/README.md)

## Target operating model and business impact

**Can a bank eventually operate qualified engineering squads without dedicated routine testers?** That is the strategic objective of ATAP, subject to independent quality, safety and economic qualification.

![Illustrative operating model: a traditional squad with embedded manual testers, automation testers and a test lead evolves into an AI-enabled squad consuming shared ATAP capabilities, supported by shared specialists and independent assurance](docs/11-architecture-diagrams/images/atap-operating-model.png)

*Operating model illustration — role composition and icon counts are illustrative, not a customer staffing model, a headcount reduction target or an approved workforce plan. The improvement indicators are intended outcomes, not measured results.*

The Product Owner retains business accountability; the Business Analyst clarifies business requirements; developers own application quality and intervene for genuine technical exceptions. ATAP takes responsibility for coordinating routine testing activities. Shared specialist expertise and functionally independent assurance remain available and are engaged wherever required by policy, risk or regulation. Existing bank release controls remain in force.

The shared platform makes testing capacity available across qualified squads without requiring each squad to operate its own testing function. The objective is lower **cost per accepted software change**, less routine human testing effort and faster actionable feedback, while maintaining or improving independently measured quality. These benefits must be established through matched human-versus-ATAP benchmarks, including developer effort, retained specialist effort, platform costs and escaped defects. Do not treat illustrative role counts as a financial saving or staffing commitment.

See [tester responsibility mapping](docs/08-testing-role-replacement/responsibility-matrix.md), [ROI analysis](docs/01-business/human-tester-persona-and-roi.md) and [independent benchmark protocol](benchmarks/README.md).

## Target architecture

![ATAP target architecture: AI-SDLC clients, autonomous quality outcome service, control plane, Google Gemini Enterprise Agent Platform, adaptive quality intelligence, quality engineering capabilities, distributed execution, independent assurance, release authority and governed continuous improvement](docs/11-architecture-diagrams/images/atap-target-architecture.png)

*Figure 1 — Logical target architecture, not a deployed topology. Layer 6 groups testing capabilities into four plain-language activities: understand and plan, prepare for execution, execute and discover, and investigate and assure. These are logical responsibilities, not a prescribed number of services or agents. Google-native and optional knowledge capabilities are adopted where relevant and qualified. Only a valid independent PASS may satisfy the applicable testing gate. BLOCK prevents promotion; REVIEW routes the case to its authorised owner. Existing bank change controls still apply.*

| Layer | Architectural responsibility |
| --- | --- |
| 1. Universal AI-SDLC experience | Antigravity, Claude Code, Codex, Devin, approved IDEs and CI/CD consume common MCP/REST interfaces. Git events and schedules initiate proactive testing. Client integrations require qualification. |
| 2. Autonomous quality outcome service | Owns an assessment from change discovery to verified completion, composing managed services rather than requiring developers to coordinate individual test commands. |
| 3. Enterprise testing control plane | Deterministically enforces tenancy, authorisation, job lifecycle, idempotency, budgets, resource leases, cancellation and recovery. |
| 4. GEAP agentic intelligence | ADK Quality Orchestrator and Gemini-powered specialist roles reason about requirements, impact, testing, exploration and failure resolution. Native Registry, Gateway, Identity, IAM Unified Access Policies, Model Armor and skills are used where qualified. |
| 5. Quality intelligence | Approved source context and deterministic dependency traversal; qualified Knowledge Catalog, Spanner Graph/GraphRAG and document retrieval only where needed; protected rules/oracles. See the [expanded context architecture](#enterprise-context-and-quality-knowledge). |
| 6. Quality engineering capabilities | Understand and plan; prepare for execution; execute and discover; investigate and assure. ATAP composes the relevant testing capabilities through the single outcome service. The detailed [capability catalogue](#managed-quality-engineering-capabilities) defines scope and traceability, not deployment boundaries. |
| 7. Distributed execution fabric | Uses qualified GEAP Sandboxes, existing CI runners, Tosca, Selenium, Playwright and legacy adapters. Execution may remain in approved GCP, AWS, Azure, on-premises or mainframe environments. |
| 8. Independent assurance | Verifies artifact identity, runner provenance, protected oracles, complete execution history and policy obligations. Agent-generated conclusions alone cannot establish a PASS. |
| 9. Existing bank release authority | Existing CI/CD and change controls determine whether the independently assessed artifact may be promoted. ATAP does not autonomously deploy to production. |
| Cross-cutting learning | GEAP Evaluation, Topology, Online Monitors, Optimizer and production feedback help identify candidate improvements. Changes to skills, agents and tests require controlled validation and promotion. |

### Agent design — Core intelligence of ATAP

ATAP uses Google ADK and Gemini Enterprise Agent Platform (GEAP) to coordinate specialised agent roles across the quality engineering lifecycle.

| Agent | Core responsibility | Key inputs | Expected outputs |
| --- | --- | --- | --- |
| **Requirements Agent** | Understand requirements and identify specification gaps. | Business requirements, specifications, acceptance criteria. | Clarifications, requirement gaps and proposed testing obligations. |
| **Risk & Impact Agent** | Assess change impact and recommend risk-based testing. | Code changes, dependencies, historical defects and policies. | Impact assessment and recommended testing coverage. |
| **Test Engineering Agent** | Design, generate, maintain and reuse tests. | Approved requirements, existing tests and skills. | Test plans, test cases, automation assets and coverage mappings. |
| **Execution Coordinator** | Coordinate test execution, data and environments. | Test plans, runners, environments and resource policies. | Execution results and evidence references. |
| **Exploratory Agent** | Discover unexpected application behaviours. | Application context, user journeys and risk boundaries. | Reproducible findings, edge cases and proposed regression tests. |
| **Defect Resolution Agent** | Investigate failures and recommend remediation. | Failed tests, logs, traces and code changes. | Defect classification, probable root causes and retest requests. |
| **Quality Intelligence Agent** | Maintain quality knowledge and identify improvements. | Testing history, approved knowledge, evaluations and feedback. | Quality insights, coverage gaps and candidate improvements. |
| **Independent Critic** | Challenge reasoning, assumptions and testing completeness. | Agent outputs, test plans, evidence and mandatory obligations. | Evidence gaps, inconsistencies and reassessment requests. |

#### ADK Quality Orchestrator

The orchestrator selects appropriate agent roles, skills and deterministic tools based on the testing objective, application risk and approved policy.

These are **logical responsibilities, not mandatory independent deployments**. Not every agent is required for every testing request.

#### Independent assurance boundary

The Independent Critic challenges reasoning and coverage but cannot authorise releases. A separate deterministic verifier validates execution evidence, protected business oracles and mandatory obligations before returning **PASS, BLOCK or REVIEW**.

Existing bank release authorities retain deployment control.

#### Implementation principles

- Prefer qualified Google-native capabilities.
- Use agents for reasoning and deterministic software for predictable execution.
- Keep human intervention focused on exceptions and independent assurance.
- Govern continuous learning through evaluation, human approval and version-controlled promotion.
- Introduce additional complexity only when justified by measurable business value.

See [agent specifications](specs/agents/), [reusable skills](specs/skills/) and [independent evidence](specs/assurance/evidence-v3.md).

**Design sources:** [Normative v0.3 architecture](docs/04-architecture/target-v3.md) · [Editable Mermaid diagram atlas](docs/11-architecture-diagrams/README.md) · [GEAP governance](docs/04-architecture/geap-native-governance.md) · [Sandbox trust boundaries](docs/04-architecture/sandbox-trust-boundaries.md) · [Australian deployment profile](docs/04-architecture/australian-deployment-profile.md)

## How ATAP works

![How ATAP works: developer and event entry points, autonomous quality engineering, grouped testing capabilities, execution fabric, independent assurance and learning](docs/11-architecture-diagrams/images/how-atap-works.png)

*Figure 2 — One outcome service composes fifteen supporting catalogue capabilities. Risk and impact analysis in the picture is a cross-cutting planning activity, not an additional numbered service. The flow is the proposed target; only independently verified PASS can satisfy a testing gate, and deployment remains with the existing bank release authority.*

Consider a developer changing the daily transfer limit in a banking application using a spec-driven coding agent. The developer requests an end-to-end quality outcome, or an approved Git event triggers the assessment automatically.

1. **Understand the change.** Resolve tenant, application, specification version, commit, immutable artifact and requested environment. Detect ambiguity in limits, timezones, reversals or concurrent transactions.
2. **Determine testing obligations.** Discover impacted APIs, services, events and downstream dependencies. Derive mandatory tests from authorised policy and protected domain rules; missing context broadens coverage or requires review.
3. **Plan and provision.** Select approved skills and services, reserve budget, request synthetic test data and environment leases, and generate reviewable test assets where necessary.
4. **Execute.** Run the required suites through qualified deterministic runners. The execution fabric may use existing Tosca, Selenium or Playwright assets rather than regenerate them.
5. **Investigate and resolve.** If concurrent transfers exceed the approved limit, return actionable defect evidence to the coding agent. The developer reviews or implements a fix and submits a new immutable artifact. Previous failures remain in the audit trail.
6. **Independently verify.** Compare actual behavior with protected expected results, validate provenance and all mandatory coverage, and enforce decision expiry and replay protection.
7. **Return a quality outcome.** PASS satisfies the applicable testing gate; BLOCK prevents promotion; REVIEW requests a named authorised decision. Existing bank controls own deployment.
8. **Learn safely.** Feed validated defects and observed testing gaps into candidate regression assets and skill improvements without allowing agents to rewrite their own controls.

The proposed outcome interface exposes `assess_change`, `ensure_quality`, `get_quality_status` and `explain_residual_risk`. These are draft contracts, not deployed endpoints. A successful API call does not mean a successful test outcome. Durable job state and resource limits are enforced outside the model; conversation sessions are not the authoritative workflow store.

See the [outcome-driven quality service](docs/03-product/outcome-driven-quality-service.md), [IDE integration](docs/04-architecture/ide-integration-v2.md) and [v3 service contracts](contracts/v3/README.md).

## Managed quality engineering capabilities

**One quality outcome, multiple capabilities.** The number 16 is a proposed ATAP product catalogue, not a Google product list, agent count or microservice count. The default consumer-facing entry point is SVC-15 (Autonomous Quality Engineering). It composes the other 15 capabilities according to independently derived obligations, application maturity, risk, policy and budget. An authorised expert may consume an individual operation, but ordinary developers should not coordinate them manually. In the architecture image, the outcome service above GEAP and SVC-15 in the catalogue describe the same logical product responsibility; they are not two independent orchestrators.

```text
Developer / IDE coding agent / Git event
    -> assess_change / ensure_quality (SVC-15)
    -> ATAP admission and durable job state
    -> GEAP ADK orchestrator selects approved capabilities, skills and tools
    -> Qualified execution fabric produces evidence
    -> Independent verifier and policy gate
    -> PASS / BLOCK / REVIEW + findings, evidence and next action
    -> Existing bank release authority
```

| ID | Managed capability | Practical responsibility |
| --- | --- | --- |
| SVC-01 | [Specification assurance](docs/03-product/service-catalogue/specification-assurance.md) | Challenge ambiguous requirements and identify missing acceptance criteria. |
| SVC-02 | [Test design](docs/03-product/service-catalogue/test-design.md) | Determine mandatory coverage, risk and test strategy. |
| SVC-03 | [Test generation](docs/03-product/service-catalogue/test-generation.md) | Create or maintain reviewable framework-compatible test assets. |
| SVC-04 | [Test data](docs/03-product/service-catalogue/test-data.md) | Request approved synthetic or masked fixtures with lifecycle controls. |
| SVC-05 | [Test environments](docs/03-product/service-catalogue/test-environment.md) | Reserve and verify configured environments; release resources. |
| SVC-06 | [Service virtualisation](docs/03-product/service-catalogue/service-virtualisation.md) | Simulate unavailable dependencies without pretending mocks prove real integration. |
| SVC-07 | [Regression](docs/03-product/service-catalogue/regression.md) | Run impact-selected plus mandatory regression suites. |
| SVC-08 | [Exploratory testing](docs/03-product/service-catalogue/exploratory-testing.md) | Explore approved UI/API paths and turn reproducible findings into regression assets. |
| SVC-09 | [Performance testing](docs/03-product/service-catalogue/performance-testing.md) | Verify approved latency, throughput and capacity objectives. |
| SVC-10 | [Resilience testing](docs/03-product/service-catalogue/resilience-testing.md) | Exercise controlled failures and recovery in authorised environments. |
| SVC-11 | [Security testing](docs/03-product/service-catalogue/security-testing.md) | Coordinate approved scanners and specialist assurance, without replacing required independence. |
| SVC-12 | [Defect management](docs/03-product/service-catalogue/defect-management.md) | Classify failures, provide evidence and verify remediation against a new artifact. |
| SVC-13 | [Release assurance](docs/03-product/service-catalogue/release-assurance.md) | Evaluate independently verified evidence against deterministic promotion criteria. |
| SVC-14 | [Continuous quality intelligence](docs/03-product/service-catalogue/continuous-quality-intelligence.md) | Maintain governed historical quality knowledge and candidate improvements. |
| **SVC-15** | **[Autonomous quality engineering](docs/03-product/service-catalogue/autonomous-quality-engineering.md)** | **Own the outcome end to end; compose appropriate supporting capabilities.** |
| SVC-16 | [AI and agent assurance](docs/03-product/service-catalogue/ai-agent-assurance.md) | Assess grounding, tool use, safety, trajectories and behavioural regressions. |

### Example: a payment-limit change

The coding agent submits a versioned specification and artifact reference. ATAP selects specification assurance, test design, test data, regression and defect management as needed, then obtains independent release assurance. A performance-sensitive change may additionally require performance tests; an AI agent change may require AI assurance. Mandatory policy obligations cannot be removed by an agent to save time or cost. For a missing oracle or unresolved business rule, the platform requests the appropriate accountable human decision instead of inventing the answer.

### Capability, agent, skill and tool are not interchangeable

| Abstraction | Example | Responsibility |
| --- | --- | --- |
| Product capability | SVC-07 Regression | Versioned outcome, admission policy, ownership, measures and evidence contract. |
| Agent role | Test Engineering Agent | Reason about coverage, choose approved skills/tools and coordinate work. |
| Skill | `playwright-ui` | Reusable instructions and qualified assets for a testing technique. |
| Tool / adapter | Playwright runner, Tosca Execution API | Perform authorised deterministic execution and return actual results. |
| Independent verifier | Evidence and policy engine | Verify authenticity, coverage and decision validity outside model reasoning. |

The service catalogue is a draft domain design, not a claim of a vendor-supplied turnkey platform. Deployment boundaries follow isolation, scaling, resilience and security needs; do not implement 16 microservices simply because there are 16 capability IDs. Native GEAP provides agent infrastructure and evaluation; ATAP supplies testing-domain orchestration, integrations and independent quality decisions. See [service catalogue](docs/03-product/service-catalogue/README.md), [outcome service](docs/03-product/outcome-driven-quality-service.md), [skills](specs/skills/), [v3 contracts](contracts/v3/README.md) and [AI assurance](specs/ai-agent-assurance/).

## Google-native platform design

GEAP is the primary agent platform, not a replacement for every enterprise engineering component. ATAP uses native capabilities first wherever they satisfy security, availability, regional, operational and functional requirements. Custom components address the remaining testing-domain requirements.

| Native Google capability | ATAP design use |
| --- | --- |
| ADK, Agent Runtime and Gemini | Managed agent reasoning, planning and tool orchestration |
| Agent Registry, Agent Gateway, Agent Identity and IAM Unified Access Policies | Approved discovery, identity and enforcement for supported traffic paths |
| Model Armor | Defense-in-depth for eligible model and tool content; does not replace application authorisation |
| Skill Registry | Preferred distribution of approved, versioned testing skills, subject to launch-stage and regional qualification; protected Git/artifact fallback |
| Knowledge Catalog / context sets / Knowledge Studio | Conditional for data-centric testing. Studio Preview has documented security restrictions; approved synthetic experimentation or reviewed Git enrichment as substitute. |
| Spanner Graph and GraphRAG | Candidate operational quality dependency graph, with vector retrieval and graph traversal where relationships matter. |
| RAG Engine / Agent Search | Targeted document retrieval and ranking where appropriate; not the sole knowledge architecture or an authority for test oracles. |
| Sessions / optional Memory Bank | Conversational or approved contextual state; not authoritative job or evidence state |
| Agent Sandboxes / Computer Use | Qualified isolated execution and exploration, with additional independent evidence capture |
| Evaluation, Online Monitors, Optimizer, Topology and observability | Agent quality assessment, monitored behavior, candidate optimisation and operational visibility |

**Native capability sources:** [GEAP overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview) (G01/G41), [ADK Runtime quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk) (G02), [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) (G06/G43), [Skill Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry) (G26), [Sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox) (G28/G46), [Agent evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation) (G14/G49), [locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) (G12/G42) and [release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) (G18/G47). See the full register below for identity, UAP, MCP, model endpoints, evaluation and related sources.

**ATAP-specific responsibilities:** outcome service, durable workflow state, tenant policy, adapter SDK, test data/environment lifecycle, business knowledge graph, independent oracle and evidence verification, and release-gate integration. Complementary Google Cloud services such as Cloud Run/GKE, Pub/Sub, Spanner, Cloud Storage, KMS and Artifact Registry may be selected after qualification.

The design does not claim that every Google feature is GA, available in Melbourne or approved by a bank. Preview dependencies remain optional unless explicitly approved. Verify model processing location, residency, private connectivity, access controls, launch stages, quotas and pinned SDK versions before deploying.

**References:** [Official Google Agent Platform documentation](https://docs.cloud.google.com/gemini-enterprise-agent-platform) · [Repository source register](docs/00-evidence/sources-v3.md) · [Native capability qualification](docs/04-architecture/geap-native-governance.md) · [FDE qualification plan](docs/07-delivery/v3-implementation-and-qualification.md)

## Enterprise context and quality knowledge

**Native-first, not native-only or all-at-once.** Use the preferred Google capability where approved; retain a minimal regional substitute and documented migration path when availability or controls are missing. See the [native-first adoption specification](docs/04-architecture/native-first-adoption.md) and proposed [ADR-015](docs/04-architecture/adrs/ADR-015.md).

**Design principle: from document retrieval to governed enterprise context engineering.** ATAP needs to understand the application estate, approved business semantics, dependencies, test obligations and the provenance of each assertion. Vector retrieval alone is not sufficient for determining mandatory regression coverage or the meaning of a financial result.

Google's current approach includes [Knowledge Catalog](https://docs.cloud.google.com/knowledge-catalog/docs/introduction) (K01), [Knowledge Studio](https://docs.cloud.google.com/knowledge-catalog/docs/knowledge-studio) (K02), and [context sets](https://docs.cloud.google.com/knowledge-catalog/docs/context-sets) (K03). Its [borderless context architecture](https://cloud.google.com/blog/products/data-analytics/from-borderless-data-to-borderless-context) (K04) explains how business semantics can accompany cross-cloud data access. Google's [GraphRAG reference architecture](https://docs.cloud.google.com/architecture/gen-ai-graphrag-spanner) (K05) separately demonstrates graph traversal combined with vector similarity, Gemini and Agent Runtime. These are complementary patterns, not a single turnkey testing product.

### Knowledge architecture at a glance

```mermaid
flowchart TB
  A[GEAP ADK Quality Orchestrator] <-->|Scoped request| R[ATAP context resolver]
  R --> C[Core: approved Git specs, contracts and source APIs]
  R --> D[Core: existing catalogue and versioned dependency edges]
  R -.-> N[Conditional: qualified RAG Engine or regional retrieval]
  R -.-> G[Conditional: Spanner Graph and GraphRAG]
  R -.-> K[Conditional: Knowledge Catalog and context sets]
  R -.-> M[Optional: Memory Bank or regional hints]
  C --> B[Versioned authorised context bundle]
  D --> B
  N -.-> B
  G -.-> B
  K -.-> B
  M -.-> B
  B --> P[Plan and execute]
  P --> V[Independent verifier]
  O[Protected rules and oracles] --> V
  classDef core fill:#e8f1ff,stroke:#3978c5,color:#17345b
  classDef optional fill:#f3f4f6,stroke:#8896a8,stroke-dasharray: 5 4,color:#263548
  classDef guard fill:#eaf5ee,stroke:#43845b,color:#18462a
  class A,R,C,D,B,P core
  class N,G,K,M optional
  class O,V guard
```

*Figure 3 — Native-first context architecture. Solid paths are core capabilities; dashed paths are conditional providers selected only as needed. The catalogue is not the authoritative application/test dependency graph; the graph is not an oracle. The independent verifier resolves protected rules directly, not through a generated answer.*

| Knowledge need | Preferred Google capability / ATAP design | Practical testing use |
| --- | --- | --- |
| Meaning of enterprise data | Knowledge Catalog, business glossaries, lineage, context sets (K01–K04) | Discover approved semantics for ledger entries, status codes, account balances and data quality. |
| Engineering relationships | Existing catalogue and versioned edges first; candidate Spanner Graph and Google GraphRAG pattern (K05–K06) | Traverse service callers, event consumers, journeys, controls and tests affected by a commit. |
| Narrative knowledge | GEAP RAG Engine or existing approved document search (K07) | Retrieve relevant requirements, procedures, historical incidents and test guidance with citations. |
| Actual live data | Approved read-only source APIs, or federated data queries where supported (K04/K08) | Inspect approved synthetic test datasets or authorised analytical evidence; preserve source access controls. |
| Short-lived working context | GEAP Sessions; durable ATAP job state separately | Resume an investigation without allowing conversation history to determine job finality. |
| Long-term non-authoritative memory | Optional GEAP Memory Bank or approved regional store (K09/K10) | Recall useful investigation hints; never treat memories as accepted rules, evidence or policy. |
| Expected business behavior | Protected, versioned oracle and rule repository | Verify transfer limits, rounding, idempotency and reconciliation independently of the coding and testing models. |

**Do not create redundant vector stores by default.** For linked engineering entities, evaluate graph traversal and Spanner vector search together as in Google's reference design. Use RAG Engine when a separately governed document corpus is justified. Reuse existing bank-approved catalogues and search platforms; choose by retrieval quality, identity, residency, latency and cost, not by product count. Google’s GraphRAG architecture is a reference implementation, not an automatic feature of RAG Engine. Google's separately named Enterprise Knowledge Graph product is not assumed to provide the ATAP dependency model.

### A practical example: what changes when a developer modifies payment limits?

```mermaid
flowchart LR
  C[Commit changes payment limit] --> S[Payments service]
  S --> A[Mobile banking API]
  S --> E[Transfer event]
  E --> L[Ledger consumer]
  E --> R[Reconciliation consumer]
  S --> O[Approved limit rule]
  O --> T[Boundary and concurrency tests]
  L --> I[Conservation and posting tests]
  R --> J[Reconciliation tests]
  T --> M[Mandatory test manifest]
  I --> M
  J --> M
  A --> M
```

*Figure 4 — Illustrative graph traversal, not confirmed a leading AU Bank topology. The graph connects changed components to testing obligations; independent policy also adds mandatory tests that cannot be excluded by relevance ranking.*

The agent resolves the application and immutable change, obtains relevant definitions from approved sources (context sets if qualified), traverses the versioned dependency model, retrieves related approved documents when needed, and assembles a context bundle containing source references, versions, validity, access scope and freshness. Test planning records why each obligation was included. For an unknown dependency, conflicting definition or stale relationship, broaden coverage or return REVIEW; do not assume an absent graph edge proves no dependency.

### Knowledge lifecycle and security

- Source systems remain authoritative. Import only permitted metadata and redacted knowledge; preserve tenant, application, classification, source reference, version, observation time, effective dates and reviewer. Inferred edges enter a candidate state until approved or deterministically validated against a trusted source.
- Consume narrowly scoped context sets via supported Knowledge Catalog APIs or MCP (K03/K11), with delegated or explicitly approved service identity. Context-set membership is not a substitute for source authorisation. Enforce ACLs at retrieval and traversal, including shared dependencies; never mix customer banks.
- Evaluate Data Agent Kit and Open Knowledge Format (OKF) for Git-versioned context curation (K12). Keep approved context, oracle, skill and policy versions traceable to a reviewed commit and immutable deployment manifest. Not all source metadata should be copied into Git.
- Pin retrieval snapshots for reproducibility; record source versions, graph revision, applied constraints, query/trace reference and returned evidence references. Redact before indexing or learning; apply retention, deletion, and revocation to derived artefacts and memories.
- Knowledge Studio is documented as **Preview** in Knowledge Catalog release notes (K13). Treat enrichment, self-learning, APIs, connectors, supported regions and controls as separate qualification items. Use reviewed Git-curated context and deterministic ingestion in the interim. No production dependency on Preview without explicit approval.
- Check Melbourne deployment and model processing separately. GEAP's region list does not establish availability of every context, retrieval, memory or evaluation feature; do not route bank data globally as a silent fallback (K10). Validate IAM, encryption, private connectivity and trace storage as part of deployment qualification.

**Specification status:** Proposed design amendment aligned with [ADR-015](docs/04-architecture/adrs/ADR-015.md), [quality ontology](docs/04-architecture/quality-intelligence/ontology.md) and [target architecture](docs/04-architecture/target-v3.md). Approval and practical qualification remain outstanding.

### Native capability adoption and migration

| Preferred capability | Approved synthetic pilot | Candidate regional substitute if unavailable or restricted |
| --- | --- | --- |
| RAG Engine | Use in supported, explicitly approved region if semantic retrieval is needed | Git/source lookup first; existing approved search or regional Spanner vector search if justified |
| Knowledge Catalog / Studio | Use relevant qualified catalogue features; Studio experiments on approved synthetic context | Existing catalogue, reviewed Git glossary and enrichment PRs |
| Memory Bank | Optional approved non-authoritative hints | Regional app-owned hints or disabled |
| Skill Registry | Qualified native skill publication | Protected Git + immutable artifacts |
| GEAP Sandboxes | Qualified isolation and evidence | Existing CI / Tosca / Selenium / Playwright runners |
| GEAP evaluation and optimisation | Native evaluation with frozen independent benchmarks | Offline evaluation and reviewed Git candidates where native processing is restricted |

RAG Engine's official documentation lists no Australian region and no residency/AXT support ([NF01](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview)). Knowledge Studio Preview lacks residency, CMEK, VPC-SC, AXT/Access Approval and Assured Workloads support; task management is console-first ([NF02](https://docs.cloud.google.com/knowledge-catalog/docs/knowledge-studio)). Melbourne is listed for agent infrastructure but not Memory Bank ([NF07](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations)). These do not prevent native use in approved synthetic environments, and do not authorise sensitive data movement. No global fallback.

```mermaid
flowchart LR
  P[Preferred native provider] --> Q{Qualified for workload and region?}
  Q -->|Yes| N[Use native provider]
  Q -->|No| F[Approved minimal substitute or disable optional feature]
  F --> T[Reassess release, region and security]
  T --> S[Shadow compare quality and cost]
  S --> H{Independent approval?}
  H -->|Yes| C[Canary switch with rollback]
  H -->|No| F
  C -->|Regression| F
  C -->|Stable| N
```

GA is a review trigger, not an automatic migration. Rebuild indexes from approved sources; preserve identity, evidence and rollback. The [full selection and migration matrix](docs/04-architecture/native-first-adoption.md) defines qualification and conformance requirements. Avoid parallel providers except during a bounded migration or explicit benchmark.

## Governed learning and continuous improvement

**ATAP gets better through evaluated changes to knowledge, tests and skills — not through unrestricted self-modification.** Google's Knowledge Catalog enrichment can use interaction traces to identify missing semantic context and propose changes (K14–K16). GEAP's evaluation workflow supports assessing agent behavior and using failure data to refine instructions or tool descriptions (K17). Google's AlphaEvolve/Harbor skill-optimisation example is an optional research/engineering pattern (K18), not proof of autonomous production improvement.

### One governed improvement pipeline with three candidate types

```mermaid
flowchart TB
  S[Redacted traces, test results, defects and developer feedback]
  S --> A[Context gap analysis]
  S --> B[Agent and skill evaluation]
  S --> C[Escaped defect and coverage analysis]
  A --> D[Candidate metadata or graph update]
  B --> E[Candidate skill or prompt revision]
  C --> F[Candidate regression test]
  D --> V[Independent evaluation and frozen holdouts]
  E --> V
  F --> V
  V --> Q{All required checks pass?}
  Q -->|No| X[Reject or revise candidate]
  Q -->|Yes| H[Named human owner reviews and approves]
  H --> P[Versioned Git PR and controlled publication]
  P --> Z[Shadow or canary and monitoring]
  Z -->|Regression| RB[Rollback]
  Z -->|Qualified| N[Approved runtime version]
  N --> S
  classDef core fill:#e8f1ff,stroke:#3978c5,color:#17345b
  classDef guard fill:#eaf5ee,stroke:#43845b,color:#18462a
  class A,B,C,D,E,F core
  class V,H,P,Z,RB guard
```

*Figure 5 — Proposed human-reviewed improvement pipeline using Knowledge Catalog enrichment and GEAP evaluation/optimisation where qualified. An optimisation score does not authorise promotion.*

| Learning loop | Example | Native mechanism to evaluate | Required approval |
| --- | --- | --- | --- |
| Knowledge and context | Agent cannot interpret a payment status; propose a definition grounded in the approved schema and owner documentation. | Knowledge Studio enrichment, context-set evaluation, reviewed proposals and optional trace-based self-learning. | Data/domain steward; developer for delegated technical metadata. |
| Agent behaviour and skills | Agent chooses an ineffective Playwright locator or misses an available tool; propose a revised skill or instruction. | GEAP Agent Evaluation, online monitors, Optimizer, Skill Registry; optional isolated AlphaEvolve/Harbor experiment. | Skill/platform owner and independent benchmark reviewer. |
| Test effectiveness | An escaped concurrency bug was not covered; add an independent regression case that fails on the defective implementation. | ATAP defect pipeline and deterministic runners; GEAP assists candidate generation and agent evaluation. | Developer for technical changes; domain owner for financial expected behavior. |

### What agents may and may not learn

| May propose and improve | Must never independently change |
| --- | --- |
| Additional context, source links and dependency candidates | Approved business rules, financial invariants or oracle answer keys |
| More robust test implementation and regression cases | Mandatory coverage, release criteria or severity to obtain a PASS |
| Skill instructions, tool selection and safe cost/latency optimisations | Access permissions, tenant boundaries, retention or risk eligibility |
| Redacted, scoped hints for future investigation | Independent benchmark holdouts, trusted runner allowlists or prior evidence |

The developer is the default human-in-the-loop for technical feedback, code/test reviews and remediation; the platform should turn routine feedback into actionable candidate changes rather than send developers a continuous queue of manual testing tasks. Business-semantic changes require the business owner, sensitive metadata requires the relevant steward, and independent assurance retains separation of duties. Start with **auto-publish disabled** for context enrichment. Only enable tightly scoped automated publication after policy approval, reproducible evidence and a rollback exercise; protected rules, policy and oracle changes always follow independent approval.

### How we measure real learning

Use an independently maintained benchmark with frozen holdouts, seeded critical defects, known graph paths and negative authorisation tests. Evaluate baseline versus candidate on the same tasks and risk cohort: obligation recall, false-pass rate, critical defect detection, source citation correctness, stale-context handling, tool correctness, tenant isolation, cost and human-review time. Record sample size, uncertainty and version details. Zero accepted unauthorised actions is a mandatory test criterion, not proof of absolute safety. A change with a safety regression or missed critical obligation is rejected even if its average score improves. Canary, observe and roll back on breaches. Model weights are not assumed to change from runtime memories or context updates.

**Before higher-autonomy approval:** demonstrate context-set access controls and regional processing, known-path graph traversal, stale/missing edge handling, conflicting source resolution, no cross-tenant retrieval, poisoned knowledge rejection, candidate-vs-baseline evaluation, owner approval, immutable version promotion and rollback. Measure human review overhead to ensure developer involvement does not simply transfer the tester workload.

See [governed improvement loop](docs/04-architecture/learning-flywheel/design.md), [benchmarks](benchmarks/README.md) and [independent oracles](specs/independent-oracles/). The richer Knowledge Studio integration is a conditional native capability governed by proposed ADR-015 and practical qualification; it is not implemented by the local payments demonstration.

## Spec-driven development

Spec-driven development is the engineering method for building **ATAP itself** and a consumption pattern for the software teams that use it. Requirements and approved expected behavior precede implementation; testing is involved before code is written and continues through release and operational feedback.

### Building ATAP

```mermaid
flowchart TD
  A[Discover AS-IS and business need] --> B[BR, FR and NFR]
  B --> C[Clarify and approve feature spec]
  C --> D[Architecture, contracts and plan]
  D --> E[Independent oracles and acceptance tests]
  E --> F[Implement in reviewed branch]
  F --> G[Execute and verify evidence]
  G --> H{Independent review passes?}
  H -->|No| C
  H -->|Yes| I[Controlled release]
  I --> J[Evaluate and propose improvements]
  J --> C
```

Every feature must maintain traceability:

`Business requirement -> functional/non-functional requirement -> feature spec -> contract -> acceptance scenario -> implementation/test -> evidence -> decision -> release`

The spec-driven method and traceability chain are **ATAP engineering policy**, not a claimed Google-mandated methodology. Reference practices include [DORA continuous delivery](https://dora.dev/capabilities/continuous-delivery/) (BK04), [ADK workflow agents](https://github.com/google/adk-docs/blob/main/docs/agents/workflow-agents/index.md) (G21) and [MCP transport specification](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-11-25/basic/transports.mdx) (C04).

The [constitution](specs/constitution.md) and [AGENTS.md](AGENTS.md) govern human and AI contributors. A coding agent must establish the authoritative specification, record unresolved decisions, check current vendor documentation, obtain required approvals and then implement against acceptance criteria. Architecture deviations require an ADR. Local experiments must be isolated and labelled; they do not constitute production approval.

### Consuming ATAP in an AI-native SDLC

```mermaid
sequenceDiagram
  participant D as Developer or coding agent
  participant A as ATAP outcome service
  participant Q as Independent assurance
  participant R as Bank CI/CD
  D->>A: Versioned spec and change reference
  A-->>D: Clarify missing requirements if necessary
  D->>A: Approved spec and immutable artifact
  A->>A: Plan, provision, run and investigate
  A->>Q: Execution evidence and manifest
  alt Verified PASS
    Q-->>D: Scoped quality decision
    D->>R: Submit via approved release process
  else BLOCK or REVIEW
    Q-->>D: Findings and required next action
    D->>A: Remediate or resolve and reassess
  end
```

| Stage | Developer / coding agent | ATAP responsibility |
| --- | --- | --- |
| Specify | Propose business and technical spec | Challenge ambiguity, establish testability and traceability |
| Plan | Design implementation | Determine risk, obligations, dependencies and mandatory coverage |
| Implement | Produce code and review proposed test changes | Prepare and maintain tests using approved skills and protected oracles |
| Verify | Request quality assessment or push change event | Provision, run, investigate and independently verify results |
| Promote | Submit through existing release process | Return scoped, time-bound evidence-backed decision |
| Learn | Address defects and exceptions | Propose governed regression and skill improvements |

The developer is the primary technical human-in-the-loop; business owners approve business semantics and independent specialists retain responsibilities requiring separation of duties. Test expectations cannot be weakened simply to make an implementation pass.

See [feature specification index](specs/features/README.md), [specification templates](specs/templates/), [independent oracles](specs/independent-oracles/) and [v3 evidence contract](specs/assurance/evidence-v3.md).

## Cross-bank portability

```mermaid
flowchart TD
  CORE[Common ATAP product core]
  CORE --> A[a leading AU Bank configuration pack]
  CORE --> B[Reference bank configuration pack]
  A --> DA[Isolated bank deployment A]
  B --> DB[Isolated bank deployment B]
  DA --> PA[Bank A identity, policies, runners and data]
  DB --> PB[Bank B identity, policies, runners and data]
  classDef core fill:#e8f1ff,stroke:#3978c5,color:#17345b
  class CORE core
```

*Common versioned product; independent customer trust boundaries. No shared bank data or evidence across deployments.*

ATAP is designed as one reusable product core with independently isolated bank deployments. Customer policy, identity, networks, regional profiles, tool adapters and domain rules are configuration/extension concerns rather than reasons to fork core orchestration.

| Product core | Bank-specific configuration |
| --- | --- |
| Outcome service, contracts and job orchestration | Identity federation, tenant and environment policy |
| Agent roles, skill framework and quality intelligence | Approved models, region, network and data residency |
| Execution SDK and evidence verification | Tool endpoints, runner trust roots and approved integrations |
| Evaluation and autonomy framework | Domain oracles, risk tiers and release controls |

Draft reference-bank and a leading AU Bank profiles are supplied; they are not actual production configurations or approved bank deployments. Application testability and adapter conformance determine eligibility for higher autonomy. Separate customer keys, trust roots, data and deployments are required; there is no automatic cross-bank data sharing.

See [multi-bank product strategy](docs/03-product/multi-bank-product-strategy.md), [bank packs](bank-packs/README.md), [application testability model](docs/03-product/application-testability-model.md) and [adapter SDK](adapter-sdk/README.md).

## Repository structure

```text
agentic-tap/
├── README.md                      # Product and architecture entry point
├── AGENTS.md                      # Instructions for AI coding agents
├── CONTRIBUTING.md                # Review and contribution rules
├── CHANGELOG.md                   # Specification evolution
├── .github/                       # PR / ownership governance templates
├── docs/
│   ├── 00-critique/               # Independent reviews, remediation, precedence
│   ├── 00-evidence/               # Public sources and discovery workbook
│   ├── 01-business/               # Problem, requirements, tester personas, ROI
│   ├── 02-as-is/                  # Current-state Agile, tooling and promotion
│   ├── 03-product/                # Product requirements, outcomes, service catalogue
│   ├── 04-architecture/           # Target design, GEAP, deployment and ADRs
│   ├── 05-governance/             # Security, risk, regulation and autonomy
│   ├── 06-assurance/              # Acceptance, traceability and validation
│   ├── 07-delivery/               # FDE plan, migration and operations
│   ├── 08-testing-role-replacement/ # Task-by-task responsibility matrix
│   └── 11-architecture-diagrams/ # Editable diagrams and README image
├── specs/                         # Constitution and feature-level specifications
│   ├── agents/                    # Agent responsibilities
│   ├── features/                  # 34 feature specs across consolidated baseline
│   ├── skills/                    # Reusable testing skill definitions
│   ├── domain-packs/              # Banking domain expertise
│   ├── assurance/                 # Independent evidence and assurance
│   ├── independent-oracles/        # Protected expected behavior
│   ├── ai-agent-assurance/         # Probabilistic application testing
│   ├── tenancy/                   # Tenant lifecycle requirements
│   └── templates/                 # Spec-first delivery templates
├── contracts/                     # Versioned JSON Schemas, MCP, events, OpenAPI
├── product-core/                  # Logical reusable product module boundaries
├── bank-packs/                    # Draft isolated bank configuration profiles
├── adapter-sdk/                   # Adapter interface and qualification design
├── implementation/                # Planned production component workstreams
├── infrastructure/                # Planned deployment and infrastructure work
├── reference-implementations/     # Executable local payments; legacy and AI plans
├── examples/                      # Illustrative use cases and payloads
├── benchmarks/                    # Independent evaluation protocols
├── tests/                         # Local reference tests and negative checks
├── scripts/                       # Repository and specification validators
└── requirements-dev.txt           # Local validation dependencies
```

`product-core/`, `implementation/` and `infrastructure/` primarily define boundaries and planned implementation work, not a completed production codebase. Prior design documents are retained for traceability in the current snapshot; the v0.3 specifications take precedence over conflicting earlier material. See [document precedence](docs/00-critique/supersession.md) and [consolidation index](docs/00-critique/consolidation-index.md).

## Start here

| Order | Document | Primary audience |
| --- | --- | --- |
| 1 | [Business problem](docs/01-business/problem-statement.md) and [human tester personas / ROI](docs/01-business/human-tester-persona-and-roi.md) | Sponsor / BA |
| 2 | [AS-IS](docs/02-as-is/current-state.md) and [discovery workbook](docs/00-evidence/discovery-workbook.md) | BA / bank SMEs |
| 3 | [Responsibility matrix](docs/08-testing-role-replacement/responsibility-matrix.md) and [quality outcome service](docs/03-product/outcome-driven-quality-service.md) | Product Owner / QE lead |
| 4 | [Target v0.3](docs/04-architecture/target-v3.md) and [multi-bank strategy](docs/03-product/multi-bank-product-strategy.md) | Enterprise Architect |
| 5 | [GEAP governance](docs/04-architecture/geap-native-governance.md) and [Australian deployment](docs/04-architecture/australian-deployment-profile.md) | Google FDE / security architect |
| 6 | [Constitution](specs/constitution.md), [features](specs/features/README.md) and [contracts](contracts/v3/README.md) | Engineering team |
| 7 | [Independent evidence](specs/assurance/evidence-v3.md) and [benchmarks](benchmarks/README.md) | Assurance / risk |
| 8 | [FDE implementation and qualification](docs/07-delivery/v3-implementation-and-qualification.md) | Delivery team |

## Run the local reference implementation

From the root of the repository, use an approved Python 3 environment and package index:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt

python scripts/validate_repo.py
python scripts/validate_v2.py
python scripts/validate_v3.py
python -m unittest discover -s tests -p 'test_v3*.py' -v
```

Run the deterministic synthetic payments example:

```bash
python reference-implementations/payments-microservice/demo.py --mode good
python reference-implementations/payments-microservice/demo.py --mode duplicate
python reference-implementations/payments-microservice/demo.py --mode limit
```

| Mode | Expected outcome |
| --- | --- |
| `good` | PASS — correct behavior |
| `duplicate` | BLOCK — duplicate-payment defect; expected non-zero exit |
| `limit` | BLOCK — daily transfer-limit defect; expected non-zero exit |

The baseline validation record reports three successful specification validators, three executed synthetic outcomes and 17 local tests, including evidence integrity negatives. The local example uses ephemeral HMAC-based integrity checks, not production runner attestation or a live GEAP deployment. No cloud project, bank account or vendor licence is required for these offline checks.

See [reference implementation](reference-implementations/payments-microservice/README.md) and [validation record](docs/06-assurance/validation-v3.md).

## Roadmap and success measures

**Start small, prove results, then scale.** First deliver one eligible application and one existing test framework with real GEAP orchestration, authenticated outcome API/MCP, scoped context and independent evidence. Add data, graph, retrieval and optimisation capabilities only when the workload and measured ROI justify them. Do not require all 16 capabilities or eight separate agent deployments for the first slice.

| Milestone | Exit condition |
| --- | --- |
| Enterprise inception | Internal AS-IS, business requirements, task ownership and risk cohort validated and approved |
| GEAP foundation | Native features, identity, private networking, region and deny paths qualified |
| End-to-end vertical slice | Real ADK Runtime orchestration, authenticated MCP/REST, qualified runners and independent evidence demonstrated |
| Shadow evaluation | Same-change comparisons against existing testing; independently seeded defects and cost/quality benchmarks |
| Policy-bound autonomy | Approved cohorts meet quality, reliability and developer-effort criteria with rollback and exception routing |
| Scaled adoption | Additional application types and bank profiles pass qualification; staffing decisions follow demonstrated task coverage |

Track **cost per accepted change**, critical defect detection, false-pass and escaped-defect rates, mandatory coverage, time to actionable feedback, autonomous completion, developer intervention minutes and retained assurance effort. Count blocked runs and platform/rework costs in the economics; do not equate released capacity with cash savings.

The [human tester and ROI analysis](docs/01-business/human-tester-persona-and-roi.md) includes an illustrative AUD scenario ($1,700 to $830 per accepted change, about 51% lower cost), not a measured saving or a workforce reduction commitment. Independent benchmark results and approved application readiness must precede removal of routine tester capacity.

See [delivery and qualification](docs/07-delivery/v3-implementation-and-qualification.md), [benchmarks](benchmarks/README.md) and [autonomy controls](docs/05-governance/autonomy-controls.md).

## Governance and contribution

- Read [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md) and the [constitution](specs/constitution.md) before modifying specifications or implementation.
- Keep requirements, specifications, contracts, tests and architecture decisions version controlled. Use reviewable pull requests and approved ownership; preserve independent oracle and evidence authority.
- Never use customer data, bank credentials, confidential internal records or unapproved cloud endpoints in the local reference. Obtain organisation approval before storing or sharing customer-related materials.
- Treat missing, stale or contradictory evidence as BLOCK/REVIEW. Do not let agents grant themselves permissions, weaken mandatory tests or override release policy.
- Publicly sourced a leading AU Bank context is an evidence-backed discovery baseline, not a complete verified view of a leading AU Bank's internal environment. Product IP ownership, contract scope and customer deployment approvals must be established separately.

## Evidence, citations and factual integrity

**Our target is 100% traceability of material external factual claims and 100% qualification of the native capabilities actually used before production approval — not an unsupported claim that all content is correct, all integrations work or all GEAP capabilities are compliant.** A citation shows where a claim comes from; it does not prove that the claim is current, applies to a particular bank or has been implemented. Treat the specification as an evidence-backed design proposal until tested and approved.

### Evidence classification

| Class | Meaning | Required handling |
| --- | --- | --- |
| V | Public firsthand or official product documentation | Record source ID, scope, version and review date; distinguish vendor capability from deployed behavior. |
| R | Secondary reporting or vendor-reported result | Attribute accurately; do not generalise to a leading AU Bank or claim independently measured benefit. |
| I | Industry reference or practice | Use as a reference pattern, not proof of current internal bank processes. |
| H | Hypothesis | Record accountable internal validation owner; block claims of confirmed current state. |
| U | User/stakeholder brief | Validate commercial scope and permissions; not independently verified public fact. |
| P | ATAP proposed design or target | Trace to approved requirements, ADRs and acceptance criteria; do not cite Google as if it offers the complete ATAP product. |

See the existing [claim ledger](docs/00-evidence/claims.md), [discovery workbook](docs/00-evidence/discovery-workbook.md), [original source register](docs/00-evidence/sources.md) and [v0.3 source refresh](docs/00-evidence/sources-v3.md). These are the underlying repository evidence records. The README collates them without silently changing their original dates or classifications.

### Claim-to-source navigation

| Claim or architectural topic | Supporting references | What remains to prove |
| --- | --- | --- |
| a leading AU Bank Agile roles, historical testing and delivery estate | AUB01–12; CL01–12 | Actual team/tool inventory, deployment workflows, existing AI testing platforms scope, contract and SOW. |
| Banking CI/CD and environment promotion | BK01–08; CL09–10 | Current bank-specific pipeline and promotion controls. |
| Tosca, Selenium, Playwright workflows | T01–12, X04–05 | Installed versions, licences, runner credentials and supported adapter capabilities. |
| GEAP agent development and runtime | G01–02, G21, G40–41, G48, X01, X03 | Actual APIs, pinned SDK, execution and scalability. |
| Native discovery, governance, identity and content protection | G03–11, G39, G43–45 | Authentication, delegated permissions, network enforcement and deny/bypass tests. |
| Skills, sandbox, managed agents and retrieval | G17, G26–34, G46 | Feature launch stage, resource isolation, private connectivity, skill packaging and retrieval ACLs. |
| Evaluation, telemetry and optimisation | G14–16, G35–37, G49–51 | Dataset quality, independent holdouts, traces, monitors, candidate validation and approved upgrades. |
| Regional availability and launch status | G12–13, G18, G25, G42, G47 | Exact deployment region, model processing location, API support and data-residency approvals. |
| IDEs, MCP and A2A | G04–05, G11, G19–24, C01–05 | Private connectivity, actual client version, protocol negotiation and least privilege. |
| Quality knowledge graph and context engineering | G38; K01–K13 | Knowledge Catalog access, context-set semantics, actual dependency completeness, graph traversal, regional controls and retrieval conformance. |
| Governed learning | K09–K10, K14–K18 | Trace ingestion, candidate review, frozen evaluation, approval, canary and rollback; no automatic change to protected controls. |
| Australian regulatory assurance | R01–07 | Legal/risk interpretation, control mapping, independent tests and approvals. |
| JSON contracts | X02 | Semantic checks, signatures, runtime conformance and replay protection. |
| Service catalogue, 16 capability IDs, agent roles, ROI and autonomy | ATAP specifications (P), not vendor facts | Live execution, independent benchmarks, developer effort, cost and cohort approval. |

### Mandatory evidence gate for humans and coding agents

1. Identify every material external factual claim in a proposed document or code change. Link it to a stable source ID and the exact official page/section; record source publisher, version/date, retrieval date and applicable scope. Capture an approved evidence record where policy permits; do not copy confidential or copyrighted material unnecessarily.
2. Prefer first-party documentation. Verify release notes, feature availability, API/SDK signatures, installed/licensed versions, limits and supported regions. If sources conflict or no source supports the claim, label it UNKNOWN or HYPOTHESIS and escalate. Never invent a capability, citation, API or result.
3. Use the [Google Developer Knowledge MCP](https://developers.google.com/knowledge/mcp) (G22) or official Google documentation during specification and implementation reviews; use the actual installed SDK and official API reference for interface verification. Search/retrieval is not a substitute for deployment tests.
4. Trace proposed architecture to requirements, ADRs, acceptance criteria and bank-specific approval. Distinguish native GEAP, complementary Google Cloud services, third-party integrations and ATAP-owned components. Do not attribute ATAP's 16 capabilities or ROI targets to Google.
5. Require a reproducible qualification record for each claimed implemented integration: component/version, region, principal, scope, test case, expected versus observed behavior, redacted artifact, reviewer and date. Test both success and denial paths; absence of evidence blocks production-readiness assertions.
6. Review changed claims and source IDs in every PR. Stale references, unsupported claims or source conflicts are open findings until resolved. A local validator PASS proves only the checks it ran; it does not establish factual accuracy, regulatory compliance or GEAP runtime conformance.

**Release gate:** every material external factual claim must be either supported within its stated scope, explicitly classified as a hypothesis/proposal/unknown, or removed. Every production-critical native dependency must have a passing, independently reviewed qualification record. The README is not an assertion that this gate has already been satisfied.

## Complete knowledge-source register

Additional official sources for the native-first refinement (NF01–NF08) and exact constraints are recorded in the [adoption matrix](docs/04-architecture/native-first-adoption.md#official-sources-rechecked-2026-12-05). These were rechecked for this amendment; the inherited bibliography is retained below.

This register preserves **all 95 existing reference IDs** from the two source registers, the five earlier supplementary references (X01–X05), and **18 new knowledge/learning reference IDs (K01–K18)**. The earlier register contained 91 distinct URLs; some new IDs point to previously cited sources. The same official document may retain multiple IDs to preserve traceability. The non-routable example MCP URL is intentionally excluded from the bibliography; it is a placeholder, not a source. All explicit external reference URLs found in the supplied v0.3 standalone snapshot are represented here. This is link inventory coverage, not a claim that every sentence in the repository has been independently fact-checked.

**Review legend (5 December 2026):** “Topic rechecked” means the official topic was retrieved again during this README refresh; “Inherited; revalidate” means the reference is carried forward from the repository or added as a technical reference but was not individually rechecked during this refresh. The original source registers retain their date and scope notes. Some sources are secondary or historical, and some references may move or change. No live GEAP deployment or internal bank verification was performed during this update.

<details>
<summary>Banking context and engineering practice — 20 reference IDs</summary>

| ID | Source | Relevance / scope | Review |
| --- | --- | --- | --- |
| AUB01 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB02 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB03 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB04 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB05 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB06 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB07 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB08 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB09 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB10 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB11 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| AUB12 | Customer-specific evidence withheld | Internal validation required | Internal validation required |
| BK01 | [ING official E2E test engineer](https://careers.ing.com/en/job/makati-city/test-engineer-end-to-end/3121/47285921728) (living) | Manual and automated testing, collaboration, Playwright. | Inherited; revalidate |
| BK02 | [Google Cloud — TBC Bank case study](https://cloud.google.com/customers/tbcbank) (living) | Banking reference for IaC environments and automated CI/CD; vendor-reported. | Inherited; revalidate |
| BK03 | [DORA test automation](https://dora.dev/capabilities/test-automation/) | Developer-maintained test suites, pipeline feedback. | Inherited; revalidate |
| BK04 | [DORA continuous delivery](https://dora.dev/capabilities/continuous-delivery/) | Continuous testing, architecture/process and skills. | Inherited; revalidate |
| BK05 | [DORA deployment automation](https://dora.dev/capabilities/deployment-automation/) | Repeatable deployment processes across environments. | Inherited; revalidate |
| BK06 | [Flux repository structure](https://fluxcd.io/flux/guides/repository-structure/) | GitOps environment layouts, reconciliation pattern; not evidence of a leading AU Bank use. | Inherited; revalidate |
| BK07 | [Cloud Deploy promotion](https://docs.cloud.google.com/deploy/docs/promote-release) | Example immutable release promotion/approval mechanisms. | Inherited; revalidate |
| BK08 | [Google shift-left security](https://docs.cloud.google.com/architecture/framework/security/implement-shift-left-security) | Attestation and security gates. | Inherited; revalidate |

</details>

<details>
<summary>Regulatory and prudential sources — 7 reference IDs</summary>

| ID | Source | Relevance / scope | Review |
| --- | --- | --- | --- |
| R01 | [APRA CPS 230](https://www.apra.gov.au/standards/cps-230) | Operational and change risk, resilience testing, controls; validate applicable effective version. | Inherited; revalidate |
| R02 | [APRA CPS 234](https://www.apra.gov.au/standards/cps-234) | Security controls, systematic testing and independent skilled specialists. | Topic rechecked |
| R03 | [APRA CPG 234](https://www.apra.gov.au/practice-guides/cpg-234) | Guidance on secure delivery, control testing and change management. | Inherited; revalidate |
| R04 | [APRA CPG 230](https://www.apra.gov.au/practice-guides/cpg-230) | Guidance on operational risk. | Inherited; revalidate |
| R05 | [CPS 230 amendments](https://www.apra.gov.au/news-and-publications/apra-finalises-targeted-amendments-cps-230-operational-risk-management) | Confirm effective version with risk/legal | Inherited; revalidate |
| R06 | [APRA CPS 234](https://www.apra.gov.au/standards/cps-234) | Skilled and functionally independent security testing | Topic rechecked |
| R07 | [APRA CPS 230](https://www.apra.gov.au/standards/cps-230) | Operational risk, resilience and material service providers | Inherited; revalidate |

</details>

<details>
<summary>Google Cloud and GEAP — 51 reference IDs</summary>

| ID | Source | Relevance / scope | Review |
| --- | --- | --- | --- |
| G01 | [GEAP overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview) | Build, scale, govern, optimise. | Topic rechecked |
| G02 | [ADK runtime quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk) | Supported deployment path; pin exact SDK versions after spike. | Inherited; revalidate |
| G03 | [Agent Registry overview](https://docs.cloud.google.com/agent-registry/overview) | Catalogue agents, MCP, endpoints and skills. | Inherited; revalidate |
| G04 | [Registry MCP discovery](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp) | Discovery and IAM-authenticated tools; not universal agent execution facade. | Inherited; revalidate |
| G05 | [Register MCP servers](https://docs.cloud.google.com/agent-registry/register-mcp-servers) | Registration and tool specifications. | Inherited; revalidate |
| G06 | [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) | Supported runtime-specific traffic governance. | Topic rechecked |
| G07 | [Managed gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview) | Managed runtime security/egress and IAM checks. | Topic rechecked |
| G08 | [Model Armor on gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor) | Content inspection; not complete policy enforcement. | Inherited; revalidate |
| G09 | [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity) | Unique runtime identity; delegation separately designed. | Inherited; revalidate |
| G10 | [Authenticate toolsets](https://docs.cloud.google.com/agent-registry/authenticate-toolsets) | Tool-specific access and agent permissions. | Inherited; revalidate |
| G11 | [Agent Endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-endpoint) | Governed model/MCP connectivity for supported clients; compatibility spike. | Inherited; revalidate |
| G12 | [GEAP locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) | Feature-by-location residency and availability. | Inherited; revalidate |
| G13 | [Model endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations) | Model-specific regional availability. | Inherited; revalidate |
| G14 | [Agent evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation) | Agent quality and trajectory evaluation. | Inherited; revalidate |
| G15 | [Observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview) | Monitoring, topology, MCP metrics. | Inherited; revalidate |
| G16 | [Runtime tracing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing) | OTel tracing configuration. | Inherited; revalidate |
| G17 | [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) | Managed retrieval; regional and permission checks. | Inherited; revalidate |
| G18 | [Release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) | Changing GA/preview, defaults and APIs. | Topic rechecked |
| G19 | [Gemini Enterprise ADK agents](https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-adk-agent) | Optional UI; compatible runtime/app locations. | Inherited; revalidate |
| G20 | [Gemini Enterprise A2A agents](https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent) | Optional A2A registration and delegated auth considerations. | Inherited; revalidate |
| G21 | [Google ADK workflow source](https://github.com/google/adk-docs/blob/main/docs/agents/workflow-agents/index.md) | Sequential, parallel, loop deterministic orchestration patterns. | Inherited; revalidate |
| G22 | [Google Developer Knowledge MCP](https://developers.google.com/knowledge/mcp) | Fresh official docs and client configurations. | Inherited; revalidate |
| G23 | [Antigravity MCP](https://antigravity.google/docs/ide-mcp) | IDE custom MCP and OAuth configuration. | Inherited; revalidate |
| G24 | [Antigravity CLI MCP](https://antigravity.google/docs/cli/mcp/) | CLI configuration, verify installed version. | Inherited; revalidate |
| G25 | [GEAP supported capabilities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities) | Model/feature compatibility checks. | Inherited; revalidate |
| G26 | [Skill Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry) | Private reusable skills; publish approved versions, verify lifecycle and runtime integration | Inherited; revalidate |
| G27 | [Create skills](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage) | REST-based management, no invented SDK commands | Inherited; revalidate |
| G28 | [Sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox) | Isolation, egress and audit boundaries; internal process logs need extra instrumentation | Inherited; revalidate |
| G29 | [Shell quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/shell-sandbox-quickstart) | Managed Linux sandbox; prove resource, lifecycle and dependency constraints | Inherited; revalidate |
| G30 | [Computer Use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use) | Browser exploratory workload, not independent pass oracle | Inherited; revalidate |
| G31 | [Custom container](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers) | Artifact Registry image and sandbox requirements | Inherited; revalidate |
| G32 | [Sandbox VPC-SC and PSC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc) | Prove actual private path, not blanket connectivity | Inherited; revalidate |
| G33 | [Managed Agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents) | Config-driven agent alternative; Preview per Build documentation, optional only | Inherited; revalidate |
| G34 | [Managed Agents sandbox](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment) | Separate sandbox model, scoped mounts; not interchangeable with runtime sandbox API | Topic rechecked |
| G35 | [Online monitors](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online) | Continuous agent evaluation of traces, not release approval | Inherited; revalidate |
| G36 | [Agent evaluation and Optimizer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents) | Candidate instruction/tool optimisation | Inherited; revalidate |
| G37 | [AlphaEvolve and Harbor](https://cloud.google.com/blog/topics/developers-practitioners/how-to-build-an-agent-skill-optimizer-with-alphaevolve-and-harbor) | Optional reference approach, not a turnkey bank QE product | Inherited; revalidate |
| G38 | [Spanner Graph schema](https://docs.cloud.google.com/spanner/docs/graph/schema-overview) | Candidate graph persistence, complementary Google Cloud service | Inherited; revalidate |
| G39 | [Agent Registry release notes](https://docs.cloud.google.com/agent-registry/release-notes) | Standalone skills governance and cross-project boundary evolution; check launch stage | Topic rechecked |
| G40 | [Agent Platform APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis) | Pin actual client/API version | Inherited; revalidate |
| G41 | [GEAP overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview) | Native lifecycle and CodeMender | Topic rechecked |
| G42 | [Agent infrastructure locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) | Regional availability distinct from model processing | Inherited; revalidate |
| G43 | [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) | Managed and cross-cloud governance | Topic rechecked |
| G44 | [Managed Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview) | IAM/IAP/UAP enforcement path | Topic rechecked |
| G45 | [IAM Unified Access Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap) | Approved agent/destination access | Inherited; revalidate |
| G46 | [Sandbox overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox) | Identity separation, networking, audit limits | Inherited; revalidate |
| G47 | [Release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) | Launch stages, preview features, regional restrictions | Topic rechecked |
| G48 | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) | Managed ADK hosting | Inherited; revalidate |
| G49 | [Agent evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation) | Trace-based assessment | Inherited; revalidate |
| G50 | [Observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview) | OTel topology, traces and monitoring | Inherited; revalidate |
| G51 | [Optimise agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize) | Offline/online/simulated evaluation and optimisation | Inherited; revalidate |

</details>

<details>
<summary>Developer clients and protocol standards — 5 reference IDs</summary>

| ID | Source | Relevance / scope | Review |
| --- | --- | --- | --- |
| C01 | [Anthropic remote MCP](https://claude.com/resources/articles/claude-code-remote-mcp) | Claude Code supports remote MCP. | Inherited; revalidate |
| C02 | [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) | Codex client configuration, OAuth. | Inherited; revalidate |
| C03 | [Cognition Devin MCP](https://cognition.com/blog/mcp-marketplace) | Devin MCP support; enterprise private access unverified. | Inherited; revalidate |
| C04 | [MCP transport specification](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-11-25/basic/transports.mdx) | Streamable HTTP; negotiate supported version. | Inherited; revalidate |
| C05 | [MCP authorisation](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-06-18/basic/authorization.mdx) | HTTP auth design; pin version compatibility. | Inherited; revalidate |

</details>

<details>
<summary>Testing framework documentation — 12 reference IDs</summary>

| ID | Source | Relevance / scope | Review |
| --- | --- | --- | --- |
| T01 | [Tosca Commander objects](https://docs.tricentis.com/tosca-2026.1/en-us/content/tosca_commander/workspaces_objects.htm) | Modules, sequences, data and execution separated | Inherited; revalidate |
| T02 | [Tosca scan](https://docs.tricentis.com/tosca-2026.1/en-us/content/tosca_commander/scan_modules_overview.htm) | Build reusable Modules | Inherited; revalidate |
| T03 | [Tosca execution](https://docs.tricentis.com/tosca-2026.1/en-us/content/tosca_commander/execution_overview.htm) | ExecutionLists and TestEvents | Topic rechecked |
| T04 | [Tosca DEX](https://docs.tricentis.com/tosca-2026.1/en-us/content/distributed_execution/create_and_execute_testevents.htm) | DEX configuration, result status, qTest integration where used | Topic rechecked |
| T05 | [Tosca Execution API](https://docs.tricentis.com/tosca-2026.1/en-us/content/continuous_integration/execution_api_integration.htm) | CI integration; verify licensed version and auth | Topic rechecked |
| T06 | [Selenium page objects](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/) | Maintainable test code | Topic rechecked |
| T07 | [Selenium waits](https://www.selenium.dev/documentation/guides/waiting/) | Synchronisation; do not mask failures | Inherited; revalidate |
| T08 | [Selenium Grid](https://www.selenium.dev/documentation/grid/) | Remote browser execution | Topic rechecked |
| T09 | [Playwright best practices](https://playwright.dev/docs/best-practices) | User-facing locators, isolation, assertions | Topic rechecked |
| T10 | [Playwright fixtures](https://playwright.dev/docs/test-fixtures) | Setup/teardown | Topic rechecked |
| T11 | [Playwright projects](https://playwright.dev/docs/test-projects) | Browser/config matrix | Inherited; revalidate |
| T12 | [Playwright CI](https://playwright.dev/docs/ci), [traces](https://playwright.dev/docs/trace-viewer) | Execution and investigation | Inherited; revalidate |

</details>

<details>
<summary>Additional technical references — 5 reference IDs</summary>

| ID | Source | Relevance / scope | Review |
| --- | --- | --- | --- |
| X01 | [Agent Runtime setup](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup) | Additional official reference from the FDE delivery plan; confirm actual prerequisites and SDK version. | Inherited; revalidate |
| X02 | [JSON Schema 2020-12 meta-schema](https://json-schema.org/draft/2020-12/schema) | Referenced by machine-readable contracts; structural validation is not semantic or runtime conformance. | Inherited; revalidate |
| X03 | [GEAP documentation landing page](https://docs.cloud.google.com/gemini-enterprise-agent-platform) | README navigation; official product documentation, not evidence of ATAP deployment. | Topic rechecked |
| X04 | [Selenium Grid execution documentation](https://www.selenium.dev/documentation/grid/index) | Current reference rechecked for remote WebDriver execution. | Topic rechecked |
| X05 | [Tosca CI Distributed Execution legacy setup](https://docs.tricentis.com/tosca-2026.1/en-us/content/continuous_integration/set_up_ci_dex.htm) | Current vendor note describes legacy CI feature planned for discontinuation; qualify supported Execution API/client for the installed edition. | Topic rechecked |

</details>


<details>
<summary>Google enterprise context and governed learning — 18 supplementary reference IDs</summary>

| ID | Official source | Scope | Review |
| --- | --- | --- | --- |
| K01 | [Knowledge Catalog overview](https://docs.cloud.google.com/knowledge-catalog/docs/introduction) | Semantic context and metadata governance | Topic rechecked 2026-12-05 |
| K02 | [Knowledge Studio](https://docs.cloud.google.com/knowledge-catalog/docs/knowledge-studio) | Exploration, enrichment and context curation | Topic rechecked 2026-12-05 |
| K03 | [Context sets](https://docs.cloud.google.com/knowledge-catalog/docs/context-sets) | Curated domain knowledge via APIs or MCP | Topic rechecked 2026-12-05 |
| K04 | [From borderless data to borderless context](https://cloud.google.com/blog/products/data-analytics/from-borderless-data-to-borderless-context) | Cross-cloud context reference pattern | Topic rechecked 2026-12-05 |
| K05 | [Google GraphRAG reference architecture](https://docs.cloud.google.com/architecture/gen-ai-graphrag-spanner) | Vector and graph retrieval with Spanner and Agent Runtime | Topic rechecked 2026-12-05 |
| K06 | [Spanner Graph overview](https://docs.cloud.google.com/spanner/docs/graph/overview?hl=en) | Property graph and related query capabilities | Topic rechecked 2026-12-05 |
| K07 | [GEAP RAG Engine overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) | Document grounding | Topic rechecked 2026-12-05 |
| K08 | [Connect to Knowledge Catalog](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-knowledge-catalog?hl=en) | Gemini Enterprise context and read-only discovery; not automatically inherited by custom ADK apps | Topic rechecked 2026-12-05 |
| K09 | [GEAP Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank) | Persistent context and processing caveats | Topic rechecked 2026-12-05 |
| K10 | [Agent infrastructure locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) | Regional infrastructure; separate model processing verification | Topic rechecked 2026-12-05 |
| K11 | [Knowledge Catalog MCP](https://docs.cloud.google.com/knowledge-catalog/docs/mcp-overview) | Metadata and lineage tools | Topic rechecked 2026-12-05 |
| K12 | [Curate context sets with Data Agent Kit](https://docs.cloud.google.com/knowledge-catalog/docs/curate-context-sets-data-agent-kit) | Local context curation | Topic rechecked 2026-12-05 |
| K13 | [Knowledge Catalog release notes](https://docs.cloud.google.com/knowledge-catalog/docs/release-notes?trk=article-ssr-frontend-pulse_little-text-block) | Knowledge Studio Preview and launch stages | Topic rechecked 2026-12-05 |
| K14 | [About enrichment tasks](https://docs.cloud.google.com/knowledge-catalog/docs/about-enrichment-tasks) | Trace-based learning, evaluation and publication controls | Topic rechecked 2026-12-05 |
| K15 | [Manage context sets](https://docs.cloud.google.com/knowledge-catalog/docs/manage-context-sets) | Review proposals and local versioned context | Topic rechecked 2026-12-05 |
| K16 | [Create enrichment tasks](https://docs.cloud.google.com/knowledge-catalog/docs/create-enrichment-tasks) | Configure evaluation and self-learning sources | Topic rechecked 2026-12-05 |
| K17 | [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents) | Quality flywheel and Optimizer | Topic rechecked 2026-12-05 |
| K18 | [Agent skill optimizer with AlphaEvolve and Harbor](https://cloud.google.com/blog/topics/developers-practitioners/how-to-build-an-agent-skill-optimizer-with-alphaevolve-and-harbor) | Optional experimental skill improvement pattern | Topic rechecked 2026-12-05 |

</details>

---

**ATAP | From testing workforce to autonomous quality engineering.**

*The objective is to change the economics and operating model of enterprise software quality — not merely automate individual testing tasks.*
