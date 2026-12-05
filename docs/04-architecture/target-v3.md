# Target architecture v0.3 — normative draft
Retains v2 governance and introduces outcome service, distinct customer portability, application readiness, AI assurance and stronger trust boundary. GEAP is agent platform, not generic test runner, job DB, or bank release authority. No requirement to force deterministic code through a model. See [diagram atlas](../11-architecture-diagrams/README.md).

| Layer | Logical ownership | State / boundary |
|---|---|---|
| AI-SDLC | Developer tools + CI/events | Authenticated MCP/REST, optional A2A; no ambient access |
| Outcome service | ATAP quality lifecycle | Objective, scope, residual risk and completion |
| Control plane | ATAP deterministic services | Tenant/policy, admission, jobs, outbox, budgets, leases, cancel |
| GEAP intelligence | ADK Runtime, Gemini, Registry, Gateway, Identity | Plans only, scoped tool calls; sessions not workflow authority |
| Quality intelligence | Graph + retrieval, skills and oracles | Versioned provenance, ACL, independently protected expected behavior |
| Managed services | SVC-01–16 | Test/data/env/AI services via adapters |
| Execution | GEAP sandbox or existing CI/DEX/Grid/legacy | Untrusted test code; independent verifier outside runner |
| Assurance | Independent trusted evidence and policy service | Attestation, protected manifests, revocation and release gate |
| Learning | GEAP eval/optimizer + offline benchmark | Candidate-only changes, human/independent approval |

Data paths: IDE → authenticated ingress → ATAP; event receiver validates signature and dedupes; coordinator resolves profile/policy from trusted stores; ADK receives least necessary context; gateway controls supported destinations; broker checks domain action; runner receives scoped lease and immutable artifacts; verifier independently fetches actual stored result and validates; existing CD consumes short-lived decision only at promotion boundary. No direct prod write. Failure of GEAP, policy store, evidence or oracle → stop/review; jobs remain recoverable, cancelled resources reaped. Model outage fallback conventional pipeline only under approved bank procedure, not automatic fail-open. Agent and verifier identities separate; cost quotas outside model.

Native component qualifications in [governance](geap-native-governance.md), [sandbox](sandbox-trust-boundaries.md), [AU profile](australian-deployment-profile.md).

## Native-first delivery amendment (proposed)
[ADR-015](adrs/ADR-015.md) and the [native-first adoption specification](native-first-adoption.md) refine the target: keep preferred Google capabilities, use them in approved environments, choose the smallest qualified substitute for regional/security constraints, and migrate only through evidence-based approval. The quality intelligence layer is a capability boundary, not a fixed set of products. A single initial ADK deployment may implement multiple logical roles; deterministic coordination stays outside LLM reasoning. The 16 catalogue entries are logical capabilities, with SVC-15 the primary outcome service. Initial slice needs one qualified framework, core context and independent verification, not every advanced service.
