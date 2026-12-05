# Official sources — v0.3 research refresh (5 December 2026)
Prior source register remains in [sources](sources.md). The following are public vendor documentation, not evidence of any bank's installation or licence. Revalidate versions, terms, effective regulatory dates and actual deployed behavior before approval.

| ID | Official source | Design relevance |
|---|---|---|
| T01 | [Tosca Commander objects](https://docs.tricentis.com/tosca-2026.1/en-us/content/tosca_commander/workspaces_objects.htm) | Modules, sequences, data and execution separated |
| T02 | [Tosca scan](https://docs.tricentis.com/tosca-2026.1/en-us/content/tosca_commander/scan_modules_overview.htm) | Build reusable Modules |
| T03 | [Tosca execution](https://docs.tricentis.com/tosca-2026.1/en-us/content/tosca_commander/execution_overview.htm) | ExecutionLists and TestEvents |
| T04 | [Tosca DEX](https://docs.tricentis.com/tosca-2026.1/en-us/content/distributed_execution/create_and_execute_testevents.htm) | DEX configuration, result status, qTest integration where used |
| T05 | [Tosca Execution API](https://docs.tricentis.com/tosca-2026.1/en-us/content/continuous_integration/execution_api_integration.htm) | CI integration; verify licensed version and auth |
| T06 | [Selenium page objects](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/) | Maintainable test code |
| T07 | [Selenium waits](https://www.selenium.dev/documentation/guides/waiting/) | Synchronisation; do not mask failures |
| T08 | [Selenium Grid](https://www.selenium.dev/documentation/grid/) | Remote browser execution |
| T09 | [Playwright best practices](https://playwright.dev/docs/best-practices) | User-facing locators, isolation, assertions |
| T10 | [Playwright fixtures](https://playwright.dev/docs/test-fixtures) | Setup/teardown |
| T11 | [Playwright projects](https://playwright.dev/docs/test-projects) | Browser/config matrix |
| T12 | [Playwright CI](https://playwright.dev/docs/ci), [traces](https://playwright.dev/docs/trace-viewer) | Execution and investigation |
| G41 | [GEAP overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview) | Native lifecycle and CodeMender |
| G42 | [Agent infrastructure locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) | Regional availability distinct from model processing |
| G43 | [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) | Managed and cross-cloud governance |
| G44 | [Managed Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview) | IAM/IAP/UAP enforcement path |
| G45 | [IAM Unified Access Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap) | Approved agent/destination access |
| G46 | [Sandbox overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox) | Identity separation, networking, audit limits |
| G47 | [Release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) | Launch stages, preview features, regional restrictions |
| G48 | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) | Managed ADK hosting |
| G49 | [Agent evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation) | Trace-based assessment |
| G50 | [Observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview) | OTel topology, traces and monitoring |
| G51 | [Optimise agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize) | Offline/online/simulated evaluation and optimisation |
| R06 | [APRA CPS 234](https://www.apra.gov.au/standards/cps-234) | Skilled and functionally independent security testing |
| R07 | [APRA CPS 230](https://www.apra.gov.au/standards/cps-230) | Operational risk, resilience and material service providers |

a leading AU Bank public historical existing AI testing platforms and tooling references remain in the v0.2 register. No new contract verification or internal access. Product configuration for a leading AU Bank is a draft hypothesis; other-bank packs are fictional.
