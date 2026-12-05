# GEAP-first implementation and qualification matrix
Source register G01–40. Documentation verified for added features 2026-12-05; all deployment status UNTESTED. Native capability does not imply bank-approved region, SLA, private networking or end-to-end identity. Recheck exact release stage at deployment. Do not equate Gemini Enterprise app with Agent Platform.

| Capability | Selection | Qualification / fallback |
|---|---|---|
| ADK + Agent Runtime | Baseline | Deploy bounded ADK flow using G02; pin package/API/model; verify invocation, identity, session and timeouts; no workflow state in chat |
| Gemini models | Baseline | Evaluate task/risk, cost, region and data terms; pin tested model; no silent global routing |
| Agent Registry | Baseline | Register agent/MCP; verify catalogue/IAM, cross-project boundaries and control limitations; ATAP own service registry if unsupported |
| Agent Gateway | Baseline on supported paths | Verify actual ingress/egress, auth and denial; approved facade/broker compensating control |
| Agent Identity/IAM | Baseline subject to actual API | Prove least privilege, delegation, revocation; distinct workload identities and user context; no implicit on-behalf-of |
| Model Armor | Baseline on supported routes | Inject malicious spec/response; test filters and residual DLP; no sole enforcement |
| Skill Registry | New native preference | G26–27 create immutable release package, test resolution/ACL/rollback; approved Git package fallback |
| Shell sandbox | New qualified option | G28–29 + G18 GA announcement; validate private network, resource limits, artifact and logs; existing CI fallback |
| Computer Use | New exploratory option | G30 + G18 GA announcement; isolate target, screenshot data, egress and replay; existing browser runner fallback |
| Custom containers | Optional | G31 image constraints and launch stage/region check; GKE or CI fallback |
| Managed Agents API | Optional Preview | G33–34; test security, mount scope, supported API and cost; not critical path |
| Agent Endpoint | Optional | G11 validate supported device/client model and MCP routes; do not assume Devin SaaS support |
| RAG Engine / Agent Search | Preferred conditional retrieval | Exact spec via SCM; qualify ACL, region, processing, deletion and freshness; see [native-first matrix](native-first-adoption.md) for substitutes and migration |
| Online/offline evaluation | Baseline | G14,G35; redacted traces and independent test metrics; offline fallback if online unsupported |
| Optimizer | Candidate-only | G36–37 independent holdouts, no autonomous publishing |
| Observability | Baseline | G15–16 instrument OTel, redact, prove audit coverage and tenant filters |
| Gemini Enterprise app/A2A | Optional | G19–20 compatibility, delegated auth, regional support; MCP/REST remain core |

## FDE qualification record (one per capability/environment)
Record source URL and accessed date; exact feature/API/SDK/model/version and launch stage; region of inference, state, telemetry, storage and tools; IAM principals/roles; actual network hops, PSC/VPC-SC, egress denial, CMEK/retention and deletion; quota/SLO, pricing and fallback; positive/negative test IDs, trace and owner approval. No preview on critical path unless bank explicitly approves risk. Verify global pilot synthetic-only approval; Australian production requires separately approved full data path. No region inference from a single service. Gate: fail/unsupported => defer or approved compensating design; no undocumented substitution.

Complementary services: Cloud Run/GKE facade and workers, Pub/Sub/Cloud Tasks and durable DB, Spanner Graph candidate, Cloud Storage/KMS evidence, Artifact Registry, CI/CD and domain runners. They solve product-specific requirements, not GEAP omissions to hide. Avoid rebuilding native registry/sandbox/eval when qualified. Native usage is an architectural decision, not a numerical certification of alignment.
