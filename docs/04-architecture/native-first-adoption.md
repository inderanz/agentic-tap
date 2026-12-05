# Native-first adoption, regional alternatives and migration — v0.3 design amendment (draft)

**Goal:** deliver Agentic Testing as a Platform (ATAP), not a new data platform or a collection of AI products. Use Google Gemini Enterprise Agent Platform (GEAP) as the agent foundation, complement it with Google Cloud services or existing bank systems only when needed, and remove routine tester dependencies through independently measured outcomes. Current scope: requirements, design, acceptance criteria and qualification planning; no cloud implementation or bank approval implied.

## Decision and deployment profiles

- **Preferred native target:** use qualified GEAP agent development, runtime, models, identity/governance, skills, evaluation, retrieval and learning where relevant. Evaluate newer Knowledge Catalog/Studio features and Google's GraphRAG reference pattern in supported environments; do not delete them from the product vision because Australia is currently constrained.
- **Approved synthetic pilot:** explicitly approved projects, allowed regions and non-sensitive synthetic data only (including source, prompts, traces, metadata and embeddings). Use preferred native services to learn their real behavior and cost. Preview requires separate documented risk acceptance; availability and pricing are not implied. No real customer or bank-confidential data merely because the environment is non-prod.
- **Bank-regional profile:** use Melbourne as a candidate for infrastructure, not proof of end-to-end residency. Native providers that meet data, security, availability, support and cost requirements are preferred. Select one qualified alternative per missing capability, or disable it where nonessential. No automatic overseas/global fallback.
- **Future adoption:** GA is a trigger for reassessment, not authorisation. Local region, processing guarantees, CMEK, perimeter/identity, audit, retention, quotas, support and benchmark must all pass. No assumption of a future GA date or automatic API compatibility.

## Capability selection and alternatives

| Capability / preferred Google approach | Current constraint or selection rule | Smallest candidate substitute (qualify before use) | Migration when native provider qualifies |
|---|---|---|---|
| GEAP ADK, Agent Runtime and Gemini | Core; pin models/SDK and validate processing, private access and identity | Approved existing deterministic CI for documented continuity only; pause agent work if no approved model/runtime | Deploy verified ADK version; re-run authorization and quality tests; never fail open |
| Agent Registry, Gateway, Identity, UAP, Model Armor | Use supported paths; no assumption of universal coverage | Existing approved ingress, IAM and deterministic domain policy for uncovered routes | Validate native enforcement, denial and bypass tests; retire only redundant controls |
| RAG Engine | Preferred document retrieval when warranted; no Sydney/Melbourne in current list; residency and AXT unsupported [NF01] | Exact Git/source API lookup first; if semantic retrieval needed, candidate regional Spanner vector search (or reuse approved bank search). Qualify embedding inference, index ACL and storage separately | Reingest permitted versioned source documents into qualified RAG corpus, compare results/ACL and delete old index per retention; do not assume vector/index export compatibility |
| Spanner Graph + optional GraphRAG | Google reference architecture [NF03]; relationship queries required, dedicated graph/vector stack not required for first slice | Existing service catalogue plus versioned dependency edges in existing approved store; candidate regional Spanner relational/graph projection when traversal needs grow [NF04,NF05] | Backfill verified edges using canonical IDs; compare paths, mandatory coverage, freshness and cost. Keep graph if it still adds value; RAG is not a replacement for deterministic dependency joins |
| Knowledge Catalog and context sets | Conditional for data semantics, lineage and data-centric testing; check resource and API location separately [NF06] | Existing bank catalogue, Git-reviewed glossary/schema references; use approved regional Knowledge Catalog features where supported | Map canonical definitions to qualified entries/context sets; verify ACL, version and conflict resolution; retain original authority |
| Knowledge Studio | Preview; documented limits on DRZ, CMEK, VPC-SC, AXT/Access Approval, Assured Workloads and console-only task management [NF02] | Git PR candidate enrichment from GEAP evaluation and approved traces; optionally use local Data Agent Kit/OKF authoring when appropriate; no automatic publication | Qualify supported trace types, review workflow, security controls and cost; import approved context as supported; disable auto-publication initially; retain owner approval |
| GEAP Sessions and Memory Bank | Sessions for conversation; Memory Bank not supported in Melbourne [NF07]; optional non-authoritative context only | Approved regional application-owned store for short-lived, redacted investigation hints, or disable persistence; durable job state separate | Recreate only permitted reviewed hints using documented API; test expiration/deletion, tenancy and retrieval; never import raw chat indiscriminately |
| Skill Registry | Preferred native distribution when launch stage, region and policy qualify | Protected Git + immutable approved artifacts; no second skill registry by default | Publish digest-pinned approved skills through supported API, compare resolved versions/permissions and rollback |
| GEAP Sandboxes / Computer Use | Qualify per workload, network, image, evidence and cost | Existing CI, Tosca DEX, Selenium Grid, Playwright or bank-approved GKE runners | Qualify runner/attestation and negative evidence tests; keep existing runners where superior |
| GEAP Evaluation / Online Monitors / Optimizer | Evaluation core from day one; native optimisation candidate-only; regional trace processing separately approved | Offline deterministic tests and frozen evaluation datasets in approved bank environment; reviewed Git changes | Shadow native evaluation with matched holdouts, compare quality/cost and promote only reviewed improvements |

Alternatives are candidate designs, not verified deployable configurations. Do not deploy all listed options together. Reuse an existing database/search/catalogue when fit, and avoid an extra store until there is a measured need. Google Cloud complementary services are not misrepresented as native GEAP features.

## Minimal provider boundary (design, not new API implementation)

One context resolver with a narrow task-oriented retrieval interface: request contains authenticated bank/application scope, objective, source/snapshot references, data classification and limits; response contains only allowed items, source IDs, versions, freshness, provider/version and completeness. Provider choice is configured by approved deployment profile, never invented by the agent. Dependency traversal and protected oracles remain deterministic and independent; retrieved prose cannot override controls. Store canonical knowledge in approved sources, not in provider-specific embeddings. Apply existing job/audit/tenant contracts; do not create a separate orchestration platform for each provider.

## Migration gate (one repeatable procedure)

1. Record triggering Google release, actual region, support stage and control evidence; confirm bank approval and target business benefit. If unavailable or unsuitable, retain approved substitute.
2. Map source identities, ACL, schemas, versions, retention and deletion into candidate provider. Rebuild derived indexes only from authorised sources, not opaque export assumptions. Reserve budget and confirm lawful data movement.
3. Shadow the new provider on same approved tasks and frozen datasets, including access denial, stale context, missing edges, conflicting rules, critical faults, rollback, data deletion and cost. Never double-approve release decisions.
4. Require independent coverage/quality non-inferiority and no mandatory-control regression, plus agreed cost/latency or operational benefit. Obtain owner, architecture and security approval through PR/ADR; pin version and routing config.
5. Canary, observe, roll back to previously qualified provider if metrics/control fail. Retire redundant infrastructure only after retention and audit sign-off; preserve decision provenance.

## Acceptance and ROI

- A developer invokes one quality outcome; the platform handles obligations, execution and evidence without requiring selection of retrieval/graph services. Developer technical exception time is measured.
- The same approved task can be evaluated with an available native provider and a qualified alternative without changing core outcome contracts. Unavailable provider cannot silently route to another geography. Missing required context broadens tests or returns REVIEW/BLOCK.
- Initial pilot is one eligible application and one existing test framework plus GEAP orchestration, deterministic execution and independent evidence. Extend only when the incremental capability improves coverage, false-pass/critical detection, actionable feedback time, human effort or cost per accepted change. Do not make advanced context a prerequisite for all workloads.
- Record baseline and candidate total cost (including blocked runs, developer review, model, runner, licences, infrastructure, migration and operations), quality and scope. No tester withdrawal before independently approved cohort results and fallback; no claim that GA or citations establish bank compliance.

## Official sources rechecked 2026-12-05

| ID | Source | Scope |
|---|---|---|
| NF01 | [RAG Engine overview and supported regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) | Region list, security limitations; access allowlist for some regions |
| NF02 | [Knowledge Studio overview](https://docs.cloud.google.com/knowledge-catalog/docs/knowledge-studio) | Preview limitations and programmatic context alternatives |
| NF03 | [Google GraphRAG reference architecture](https://docs.cloud.google.com/architecture/gen-ai-graphrag-spanner) | Combined graph and semantic retrieval pattern, not turnkey testing |
| NF04 | [Spanner regional configurations](https://docs.cloud.google.com/spanner/docs/instance-configurations) | Melbourne configuration listed; verify chosen edition/features |
| NF05 | [Spanner Graph vector search](https://docs.cloud.google.com/spanner/docs/graph/perform-vector-similarity-search) | Candidate retrieval mechanism; embedding location separately qualified |
| NF06 | [Knowledge Catalog locations](https://docs.cloud.google.com/knowledge-catalog/docs/locations) | Metadata location scope, not Studio guarantees |
| NF07 | [Agent infrastructure locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) | Melbourne infrastructure and Memory Bank exception |
| NF08 | [Agent Platform release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) | Recheck launch stage and API changes at qualification |

These references substantiate product capabilities and constraints, not the effectiveness of ATAP or bank approval. See [source registers](../00-evidence/sources-v3.md), [target design](target-v3.md), [Australian profile](australian-deployment-profile.md) and [delivery plan](../07-delivery/v3-implementation-and-qualification.md).
