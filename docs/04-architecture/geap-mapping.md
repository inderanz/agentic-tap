> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# GEAP capability mapping and Google FDE verification matrix
Access-date: 2026-12-04. Refer to G01–G25 in source register. Google documentation describes capability, not bank approval or availability in a chosen region. Use current release notes and actual provisioned sandbox proof. Do not assume every GA/preview feature shares region or SLA.

| Need | Google-native selection | Implementation / caveat | Source |
|---|---|---|---|
| Agent development | Google ADK | Python deterministic workflow and typed tools; exact supported package versions pinned by spike; do not mandate an unverified ADK major | G02,G21 |
| Reasoning | Gemini models via GEAP | Select lowest cost capable approved model for routine tasks, stronger model for complex review if evaluated; pin model ID and region | G01,G13,G25 |
| Hosting | Agent Runtime | Managed agent deployment; one orchestrator with bounded specialists initially; regional and network compatibility test | G02,G12 |
| Discovery | Agent Registry | Register approved ATAP agents/tools/skills; query via registry MCP or API; registry is catalogue, not universal invocation/auth proxy | G03–05 |
| Identity | Agent Identity + IAM | Unique per agent/workload; distinct service identity for facade/runner; never infer user delegation from agent identity | G09–10 |
| Traffic governance | Agent Gateway | Managed runtime egress; supported ingress paths and runtime-specific policies verified; evaluate IAP/IAM and network path | G06–07 |
| Content safety | Model Armor | Prompt injection/data filtering on supported routes; complement with access controls and structured sanitisation; not a complete DLP or policy engine | G08 |
| Developer tools | Agent Endpoint where applicable | Evaluate for governed model/MCP access; not assume all four IDEs use it natively; facade remains stable ATAP contract | G11 |
| Knowledge | RAG Engine / Agent Search | Curated, versioned approved standards; filter ACL and cite source; direct exact spec retrieval via SCM API | G17,G25 |
| Conversation state | Runtime Sessions; Memory Bank optional | Sessions for bounded interactions only; disable persistent memory by default for bank data, enable only approved non-authoritative preferences | G01,G12 |
| Agent evaluation | GEAP agent evaluation | Trajectory, groundedness and rubric scores; deterministic test gates independent | G14 |
| Telemetry | GEAP Observability, Cloud Trace/Logging/Monitoring | OTel correlation, metrics; suppress sensitive payloads and verify new defaults | G15–16,G18 |
| UI | Gemini Enterprise application optional | Register ADK/A2A agents only where app/runtime regions and approved auth compatible | G19–20 |
| Tool exposure | Custom MCP on approved Cloud Run or GKE, register in Agent Registry | Thin facade for ATAP product operations; ingress/auth choices tested; Cloud Run gateway support may be limited preview depending on path | G05–07,C04–05 |
| Async jobs | Cloud Tasks/Pub/Sub + durable state, Cloud Run service | Google Cloud infrastructure complementary to GEAP, not built-in testing orchestration | Proposed; verify design in spike |
| Execution | Existing CI/test runners; GKE Jobs/Cloud Build optional | Sandboxed, deterministic, budgeted execution. No force-migration of existing tools | BK07–08 |
| Evidence | Cloud Storage, Cloud KMS signing, metadata DB, Cloud Audit Logs | Custom normalisation, signature verification and policy; retention and residency controls approved | Proposed Google Cloud building blocks |

## Verification checklist for architecture board
For each row record API enabled, service/region, model version, GA/preview, support/quotas, IAM role list, VPC-SC/PSC/private connectivity as applicable, CMEK/data residency, retention, audit logs, fallback, and evidence link. G12 documents at-rest residency for agent infrastructure; this alone does not guarantee model inference/telemetry residency or downstream tool behaviour. G13/G25 verify separately. Never assume `global` satisfies AU residency. Pilot may use approved global endpoint with synthetic data only if bank approves; prefer tested Australian regional composition for sensitive use. If feature unavailable, use approved compensating control or defer (no silent fallback outside approved boundary).

## Mandatory spikes
1. Deploy ADK hello workflow from G02; pin exact SDK dependencies; validate agent identity principal and least privilege. 2. Register MCP, test approved and denied tool calls with G05–10, confirm logs and Model Armor. 3. Test managed Gateway ingress/egress for actual runtime and transport; if unsupported deploy approved facade ingress and document. 4. Validate all client types OAuth audience, network, tenant claims, no secret persistence. 5. Verify regional model/runtime/registry/gateway/telemetry/data path. 6. Run evaluation and trace redaction tests. Exit requires recorded evidence, not a screenshot of an enabled API.
