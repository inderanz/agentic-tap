# Document precedence and migration
| v0.1 document / concern | v0.2 authority | Treatment |
|---|---|---|
| Business requirements and operating model | [Transformation](../01-business/transformation-v2.md) | BR-01–10 inherited; new BR-11–15 extend them |
| Product requirements, backlog and onboarding | [PRD](../03-product/product-v2.md), [catalogue](../03-product/service-catalogue/README.md), SPEC-015 | FR/NFR inherited unless tightened |
| Target architecture and agent design | [HLD](../04-architecture/target-v2.md), [roles](../../specs/agents/roles-v2.md) | Previous topology is reference only; v2 defines authority and orchestration |
| GEAP mapping, deployment and network | [GEAP qualification](../04-architecture/geap-qualification-v2.md), [deployment](../04-architecture/deployment-v2.md) | v2 includes additional services and stricter qualification |
| IDE, data and evidence | [Client integration](../04-architecture/ide-integration-v2.md), [evidence](../../specs/assurance/evidence-v2.md) | v2 contracts required; no implicit v1 PASS compatibility |
| Evaluation and rollout | [Benchmarks](../../benchmarks/README.md), [delivery](../07-delivery/delivery-v2.md) | v2 adds autonomy and staffing exit gates |
| SPEC-001–007 and original AT-01–20 | [Feature index](../../specs/features/README.md) | Inherited functional intent, extended by SPEC-008–022; stronger v2 controls win |
| Original sources, AS-IS, inventory | [Evidence](../00-evidence/sources.md) | Historical, no blanket endorsement |

Earlier Git tags are not included in this standalone distribution. Consult the supporting specifications retained in this snapshot. A v1 contract consumer must migrate explicitly and remain shadow-only until compatible; do not accept a legacy decision token for enforcement. Old illustrative samples are unsigned. No assumption may be promoted to verified fact by copying it forward.

## v0.3 precedence
[Target v3](../04-architecture/target-v3.md), [outcome service](../03-product/outcome-driven-quality-service.md), [native governance](../04-architecture/geap-native-governance.md), [v3 contracts](../../contracts/v3/README.md), [evidence v3](../../specs/assurance/evidence-v3.md), [tester persona](../01-business/human-tester-persona-and-roi.md) and SPEC-023–034 strengthen v2. Historical v1/v2 validators remain baseline checks, not production gates. No production-qualified claims or automatic upgrade of earlier decisions.

## v0.3 native-first design amendment (proposed, pending approval)
[ADR-015](../04-architecture/adrs/ADR-015.md) and [native-first adoption](../04-architecture/native-first-adoption.md) clarify technology selection, regional substitutes, migration and ROI gates. On approval they govern conflicting product-selection assumptions; existing evidence, oracle, autonomy and release controls are not weakened. No earlier specification is deleted.
