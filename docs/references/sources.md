# Source register — reviewed 2026-12-04
Public evidence only. Dates are publication dates where identified; living documentation is access-dated. Claims are scoped to the source population and time, not bank-wide deployment. Vendor outcomes are reported, not independently measured.

| ID | Source and date | What it supports / caveat |
|---|---|---|
| AUB01 | Customer-specific evidence withheld | Internal validation required |
| AUB02 | Customer-specific evidence withheld | Internal validation required |
| AUB03 | Customer-specific evidence withheld | Internal validation required |
| AUB04 | Customer-specific evidence withheld | Internal validation required |
| AUB05 | Customer-specific evidence withheld | Internal validation required |
| AUB06 | Customer-specific evidence withheld | Internal validation required |
| AUB07 | Customer-specific evidence withheld | Internal validation required |
| AUB08 | Customer-specific evidence withheld | Internal validation required |
| AUB09 | Customer-specific evidence withheld | Internal validation required |
| AUB10 | Customer-specific evidence withheld | Internal validation required |
| AUB11 | Customer-specific evidence withheld | Internal validation required |
| AUB12 | Customer-specific evidence withheld | Internal validation required |
| BK01 | [ING official E2E test engineer](https://careers.ing.com/en/job/makati-city/test-engineer-end-to-end/3121/47285921728) (living) | Manual and automated testing, collaboration, Playwright. |
| BK02 | [Google Cloud — TBC Bank case study](https://cloud.google.com/customers/tbcbank) (living) | Banking reference for IaC environments and automated CI/CD; vendor-reported. |
| BK03 | [DORA test automation](https://dora.dev/capabilities/test-automation/) | Developer-maintained test suites, pipeline feedback. |
| BK04 | [DORA continuous delivery](https://dora.dev/capabilities/continuous-delivery/) | Continuous testing, architecture/process and skills. |
| BK05 | [DORA deployment automation](https://dora.dev/capabilities/deployment-automation/) | Repeatable deployment processes across environments. |
| BK06 | [Flux repository structure](https://fluxcd.io/flux/guides/repository-structure/) | GitOps environment layouts, reconciliation pattern; not evidence of a leading AU Bank use. |
| BK07 | [Cloud Deploy promotion](https://docs.cloud.google.com/deploy/docs/promote-release) | Example immutable release promotion/approval mechanisms. |
| BK08 | [Google shift-left security](https://docs.cloud.google.com/architecture/framework/security/implement-shift-left-security) | Attestation and security gates. |
| R01 | [APRA CPS 230](https://www.apra.gov.au/standards/cps-230) | Operational and change risk, resilience testing, controls; validate applicable effective version. |
| R02 | [APRA CPS 234](https://www.apra.gov.au/standards/cps-234) | Security controls, systematic testing and independent skilled specialists. |
| R03 | [APRA CPG 234](https://www.apra.gov.au/practice-guides/cpg-234) | Guidance on secure delivery, control testing and change management. |
| R04 | [APRA CPG 230](https://www.apra.gov.au/practice-guides/cpg-230) | Guidance on operational risk. |
| G01 | [GEAP overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview) | Build, scale, govern, optimise. |
| G02 | [ADK runtime quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk) | Supported deployment path; pin exact SDK versions after spike. |
| G03 | [Agent Registry overview](https://docs.cloud.google.com/agent-registry/overview) | Catalogue agents, MCP, endpoints and skills. |
| G04 | [Registry MCP discovery](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp) | Discovery and IAM-authenticated tools; not universal agent execution facade. |
| G05 | [Register MCP servers](https://docs.cloud.google.com/agent-registry/register-mcp-servers) | Registration and tool specifications. |
| G06 | [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) | Supported runtime-specific traffic governance. |
| G07 | [Managed gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview) | Managed runtime security/egress and IAM checks. |
| G08 | [Model Armor on gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor) | Content inspection; not complete policy enforcement. |
| G09 | [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity) | Unique runtime identity; delegation separately designed. |
| G10 | [Authenticate toolsets](https://docs.cloud.google.com/agent-registry/authenticate-toolsets) | Tool-specific access and agent permissions. |
| G11 | [Agent Endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-endpoint) | Governed model/MCP connectivity for supported clients; compatibility spike. |
| G12 | [GEAP locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) | Feature-by-location residency and availability. |
| G13 | [Model endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations) | Model-specific regional availability. |
| G14 | [Agent evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation) | Agent quality and trajectory evaluation. |
| G15 | [Observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview) | Monitoring, topology, MCP metrics. |
| G16 | [Runtime tracing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing) | OTel tracing configuration. |
| G17 | [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) | Managed retrieval; regional and permission checks. |
| G18 | [Release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) | Changing GA/preview, defaults and APIs. |
| G19 | [Gemini Enterprise ADK agents](https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-adk-agent) | Optional UI; compatible runtime/app locations. |
| G20 | [Gemini Enterprise A2A agents](https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent) | Optional A2A registration and delegated auth considerations. |
| G21 | [Google ADK workflow source](https://github.com/google/adk-docs/blob/main/docs/agents/workflow-agents/index.md) | Sequential, parallel, loop deterministic orchestration patterns. |
| G22 | [Google Developer Knowledge MCP](https://developers.google.com/knowledge/mcp) | Fresh official docs and client configurations. |
| G23 | [Antigravity MCP](https://antigravity.google/docs/ide-mcp) | IDE custom MCP and OAuth configuration. |
| G24 | [Antigravity CLI MCP](https://antigravity.google/docs/cli/mcp/) | CLI configuration, verify installed version. |
| G25 | [GEAP supported capabilities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities) | Model/feature compatibility checks. |
| C01 | [Anthropic remote MCP](https://claude.com/resources/articles/claude-code-remote-mcp) | Claude Code supports remote MCP. |
| C02 | [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) | Codex client configuration, OAuth. |
| C03 | [Cognition Devin MCP](https://cognition.com/blog/mcp-marketplace) | Devin MCP support; enterprise private access unverified. |
| C04 | [MCP transport specification](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-11-25/basic/transports.mdx) | Streamable HTTP; negotiate supported version. |
| C05 | [MCP authorisation](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-06-18/basic/authorization.mdx) | HTTP auth design; pin version compatibility. |

For every feature spike save actual documentation snapshot/version, API availability, region, quota, encryption/data residency, IAM and integration test results; release notes can supersede this baseline. No private links or confidential artifacts belong in this public-evidence repo.

## v0.2 supplementary official sources — checked 2026-12-05
| ID | Source | Use and caveat |
|---|---|---|
| G26 | [Skill Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry) | Private reusable skills; publish approved versions, verify lifecycle and runtime integration |
| G27 | [Create skills](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage) | REST-based management, no invented SDK commands |
| G28 | [Sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox) | Isolation, egress and audit boundaries; internal process logs need extra instrumentation |
| G29 | [Shell quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/shell-sandbox-quickstart) | Managed Linux sandbox; prove resource, lifecycle and dependency constraints |
| G30 | [Computer Use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use) | Browser exploratory workload, not independent pass oracle |
| G31 | [Custom container](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers) | Artifact Registry image and sandbox requirements |
| G32 | [Sandbox VPC-SC and PSC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc) | Prove actual private path, not blanket connectivity |
| G33 | [Managed Agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents) | Config-driven agent alternative; Preview per Build documentation, optional only |
| G34 | [Managed Agents sandbox](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment) | Separate sandbox model, scoped mounts; not interchangeable with runtime sandbox API |
| G35 | [Online monitors](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online) | Continuous agent evaluation of traces, not release approval |
| G36 | [Agent evaluation and Optimizer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents) | Candidate instruction/tool optimisation |
| G37 | [AlphaEvolve and Harbor](https://cloud.google.com/blog/topics/developers-practitioners/how-to-build-an-agent-skill-optimizer-with-alphaevolve-and-harbor) | Optional reference approach, not a turnkey bank QE product |
| G38 | [Spanner Graph schema](https://docs.cloud.google.com/spanner/docs/graph/schema-overview) | Candidate graph persistence, complementary Google Cloud service |
| G39 | [Agent Registry release notes](https://docs.cloud.google.com/agent-registry/release-notes) | Standalone skills governance and cross-project boundary evolution; check launch stage |
| G40 | [Agent Platform APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis) | Pin actual client/API version |
| R05 | [CPS 230 amendments](https://www.apra.gov.au/news-and-publications/apra-finalises-targeted-amendments-cps-230-operational-risk-management) | Confirm effective version with risk/legal |

Use release notes G18 for individual dated launch states. Shell and Computer Use GA is documented; does not establish target-region availability. Managed Agents API is marked Preview in current build documentation. Do not infer support for all products, SLAs, compliance or client paths from GA status. Recheck source and deployed behavior at each approval.
