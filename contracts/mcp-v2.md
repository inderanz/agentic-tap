# MCP product interface v2 — draft
Remote Streamable HTTP subject to client and network qualification. Expose only allowlisted product-level operations, not raw shell or cloud credentials. Use negotiated protocol version and verified OAuth audience/scopes; tool calls map to same REST admission/entitlement as CI. Registry is discovery, not auth bypass. For each tool return structured job/status result and redacted errors; large evidence returned via authorized references, never raw secrets.

| Tool | Input | Output |
|---|---|---|
| submit_service_job | v2 service-job schema | JobStatus |
| review_spec | same request with SVC-01 | JobStatus |
| plan_tests | same request with SVC-02 | JobStatus |
| propose_tests | same request with SVC-03 | JobStatus |
| submit_run | same request with SVC-07 | JobStatus |
| get_job | job_id | JobStatus |
| cancel_job | job_id | JobStatus |
| get_evidence | job_id | authorized evidence/decision references |

MCP aliases must validate correct service ID; expose only entitled tools and recheck on every call. No tool accepts caller-selected policy/role/runner credentials. Async semantics: submit returns immediately after durable admission; polling respects rate limit; no implicit background claim from client; job status remains source of truth. Cancel and replay semantics in job contract. Client-specific auth and full tool schema integration tests required; no claim of live server.

Draft machine-readable declarations: [MCP tools](v2/mcp-tools.draft.json). Product-level output references are defined; full service result payloads and client conformance require implementation.
