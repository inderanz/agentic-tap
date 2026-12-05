# GEAP-first capability and enforcement architecture
Evidence date 5 December 2026; [official sources](../00-evidence/sources-v3.md). Use ADK and Agent Runtime as default; model chosen by evaluated performance, risk and regional policy, not hard-coded latest. Register approved agents/tools/skills; use managed Agent Gateway for supported runtime egress, IAM Unified Access Policies to constrain agent-to-destination access, Model Armor for eligible content, native identity and audit; explicitly test actual routes and bypass denial. Gateway cross-cloud mode is a separate deployment profile for approved external Kubernetes agents, not automatic governance of all third-party IDE traffic. IDE ingress remains ATAP OAuth/SSO with bank-approved identity and token audience, tenant resolved server-side; don't pass IDE bearer tokens into runners. Delegation intersection = authenticated user entitlement ∩ agent identity ∩ app policy ∩ environment/action lease. Events use approved workload identity and owner-bound policy; no fabricated user attribution. Semantic/token policies qualified if supported, never substitute business obligation verification. Native IAM cannot decide monetary correctness. Disable direct outbound routes where bank requires mediated calls.

| Capability | Disposition | Required proof |
|---|---|---|
| ADK, Runtime, Gemini | Primary | Pinned SDK/API, model endpoint, scale, cancellation |
| Agent Registry, Gateway, IAM UAP, Agent Identity | Primary where supported | Registered destination only, deny bypass, trace actor/workload; newer Identity API Preview separate |
| Model Armor | Defense-in-depth | Prompt injection, sensitive content, false-positive handling; no raw secret logging |
| Skill Registry | Preferred distribution, Preview per release notes | Approved publication, digest resolution, rollback; protected Git/artifact fallback |
| Sessions | Conversational state | ACL, expiry, regional location; durable jobs separate |
| Memory Bank | Optional | Not in Melbourne infrastructure matrix; no global routing by default |
| Shell/Computer Use sandboxes | Qualified execution option (GA documented) | Network identity, log completeness, cancellation, isolation |
| Custom container | Optional | Launch state/region, digest-pinned image, resource limits |
| Managed Agents API | Optional Preview | Compare against ADK, no critical-path dependency by default |
| Agent Evaluation / Online monitors / Optimizer | Native evaluation and candidates | Dataset governance, trace redaction, independent holdout, no self-promotion |
| Feedback / Topology | Evaluate, Feedback Preview | OTel trace relationship ingest, ACL, provenance; no claim of full business graph |
| CodeMender | Optional specialist evaluation | Preview per current docs; security scanning, fix evidence, source handling approval |
| RAG Engine / Agent Search | Approved retrieval | Corpus ACL, region, citations; authoritative oracles separately protected |
| Cloud Observability | Native telemetry | Redaction, retention, trace correlation, budgets, alerting |

Bank-specific work remains: outcome orchestration, durable state, adapter SDK, test data/env control, domain ontology, independent oracles and signed evidence, promotion integration. Use approved Cloud Run/GKE, Pub/Sub, Spanner/approved DB, Cloud Storage, KMS, Artifact Registry where fit; these are complementary Google Cloud services, not GEAP features. No custom gateway duplication for routes already enforced natively. All status is architectural disposition, not deployed capability. [FDE qualification](../07-delivery/v3-implementation-and-qualification.md).
