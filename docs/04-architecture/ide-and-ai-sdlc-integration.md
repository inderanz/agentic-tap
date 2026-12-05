> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# AI-SDLC integration — consume ATAP from any approved client
## Protocol pattern
MCP is the developer-agent tool interface; versioned HTTP API is the deterministic CI interface. Both call the same job service. A2A is optional for agent-to-agent collaboration when counterparties support it; do not rely on every coding client supporting A2A. Agent Registry MCP provides discovery (G04), not the ATAP business API. Publish ATAP MCP tool descriptions and approved skill instructions in Registry; invoke the approved endpoint via authenticated product facade.

```mermaid
flowchart LR
 A[Human developer / coding agent] --> S[Versioned spec and acceptance criteria]
 S --> M[ATAP MCP: review_spec / plan_tests]
 M --> D[Implement and review test proposal]
 D --> G[Git PR: spec + code + tests]
 G --> C[CI: same ATAP job API]
 C --> R[Runner + verified evidence]
 R --> P[Policy decision + review]
 P --> CD[Existing approved CD]
 R --> A
```
## Client qualification matrix
| Client | Documented capability | Proposed configuration | Qualification gap |
|---|---|---|---|
| Google Antigravity IDE/CLI | Remote MCP and OAuth, G23–24 | Bank-managed remote MCP, developer SSO; IDE config version-specific | Verify OAuth audience/private endpoint and enterprise policy |
| Claude Code | Remote HTTP MCP, C01 | `claude mcp add --transport http atap <approved-url>` (syntax verify installed version) | Approved tenant/hosting and data egress, OAuth |
| Codex CLI/IDE | MCP config, C02 | `codex mcp add atap --url <approved-url>`; verify authentication and installed version | Local vs remote executor, identity and private route |
| Devin | MCP marketplace support, C03 | Admin registers approved custom remote endpoint; restrict to approved workspace | SaaS/remote runner egress, network, OAuth and workload identity not demonstrated |
| CI | HTTP API + workload identity | Call job API with short-lived audience-scoped token | Provider-specific federation and event signature |
| Gemini Enterprise | ADK/A2A registration, G19–20 | Optional front end with same scoped ATAP job API | Region, identity delegation and Gateway settings |

Example URL is `https://atap.example.invalid/mcp`, deliberately non-routable. Do not copy tokens into repository config. Client templates are illustrative, not installed or verified. Do not expose private bank MCP to the internet just to support a SaaS client. Where an external agent cannot authenticate privately, it must not directly call ATAP; use an approved internal CI broker that receives only authorised immutable refs, or defer client support. External LLM access to repo is a separate bank approval, even if ATAP auth is secure.

## Developer skill content (portable)
Before writing code: load approved spec from Git; call `review_spec`; clarify missing oracles; call `plan_tests`; review plan and proposed tests. During implementation: commit changes with criteria IDs, run tests through ATAP. After PR: CI submits exact commit/artifact, polls status and verifies signed gate. Never tell a developer a change passed when job is blocked or running. Only report evidence IDs and proven results. The developer must explicitly review any proposed test diff; passing tests are not authority to release.

## Invocation semantics
`review_spec`, `plan_tests`, `propose_tests`, `submit_run`, `get_job`, `get_evidence`, `cancel_job`. Each tool has least privilege and audit fields. Write operations require separate scope and applicable approvals. Submit returns ID promptly; job may take minutes; clients poll with backoff and respect Retry-After. Job status is not release status. Tools return minimal redacted structured output, not raw source/PII. CI validates signatures with trusted key registry; does not parse agent prose as decision.
