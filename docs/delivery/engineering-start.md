# Engineering start — ATAP

Status: specification-first baseline, not a production platform. The first implementation is a single approved synthetic payments quality outcome using qualified Google ADK / Agent Runtime, one runner and independent evidence verification. No customer data or cloud deployment is approved by this guide.

## Read in order
1. [Business problem](../business/problem-statement.md) and [ROI](../business/human-tester-persona-and-roi.md).
2. [Current specification index](../../specs/README.md), [target architecture](../architecture/target-v3.md) and [native-first decision](../architecture/native-first-adoption.md).
3. [Delivery and qualification](v3-implementation-and-qualification.md), [contracts](../../contracts/v3/README.md) and [independent evidence](../../specs/assurance/evidence-v3.md).
4. [Reference payments example](../../examples/payments/reference/README.md) and [evaluation protocol](../../tests/eval/benchmarks/README.md).

## Work packages (proposed; owners must approve)
| Package | Scope | Exit evidence |
| --- | --- | --- |
| Scope | PO/BA/domain owner ratify pilot, business rules and benchmark | Approved requirements and protected oracle |
| Native foundation | FDE and security qualify ADK, Runtime, identity and permitted tool paths | Actual allowed/denied calls, versions, region and costs |
| Outcome contract | Backend engineer implements approved job contract | Scoped authenticated request and durable lifecycle |
| Testing | QE/engineer connects one existing runner and synthetic fixtures | Real runner results and reproducible defects |
| Assurance | Independent owner verifies evidence and mandatory coverage | Fail-closed PASS/BLOCK/REVIEW, no release bypass |
| Evaluation | Independent evaluator measures quality, effort and cost | Matched baseline, seeded defects, false passes and cost per accepted change |

## Scaffold policy
Use [Google Agents CLI](https://github.com/google/agents-cli), [official project structure](https://google.github.io/agents-cli/guide/project-structure/) and [scaffold skill](https://github.com/google/agents-cli/blob/main/skills/google-agents-cli-scaffold/SKILL.md). Generate the prototype outside this repository, review it and import only approved files. Record CLI version and review generated dependencies, default model, region, tools and telemetry. Do not deploy or run live model/tool tests until approvals exist. Independent assurance and deterministic control plane require their own approved trust boundaries, not simply agent code modules.

## Offline checks
Run all three existing validators and the reference unittest suite from the root using the approved Python environment. Do not describe these as live GEAP or bank qualification. The first pilot should show a real agent-driven outcome and independent defect detection, not simply generated code or test counts.
