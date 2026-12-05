# ATAP MCP tool contract (proposed v1)
Use approved remote Streamable HTTP transport and version negotiation (C04–05). OAuth resource metadata and exact audience validation; enterprise IdP and client interoperability must be proven. Register server and tool specs in Agent Registry (G05); Registry discovery does not replace product authorisation. Tool names are proposed, not Google APIs.

| Tool | Inputs | Output | Side effects / permission |
|---|---|---|---|
| review_spec | Job request, operation review_spec | Accepted job ID | Read exact revision, create bounded job; spec:read |
| plan_tests | Job request, operation plan_tests | Accepted job ID | Create proposed plan; plan:write |
| propose_tests | Job request, operation propose_tests, approved plan ID | Accepted job ID | Isolated patch, no protected branch write; test:propose |
| submit_run | Job request, operation submit_run, approved plan ID | Accepted job ID | Scoped nonprod execution; run:submit |
| get_job | job_id | State, stage, timestamps, redacted findings | job:read; tenant check |
| get_evidence | job_id | Verified receipt/decision refs and hashes; no unapproved raw logs | evidence:read; tenant check |
| cancel_job | job_id, reason | Cancel requested/terminal state | job:cancel; own job or authorised admin |

Job states: ACCEPTED → VALIDATING → PLANNING → AWAITING_REVIEW or EXECUTING → VERIFYING → COMPLETED; terminal BLOCKED, FAILED, CANCELLED. For review/plan/propose operations, may complete without execution or gate. Gate decision is separate. AWAITING_REVIEW can resume only via trusted review service after authorised approval, not MCP caller self-assertion. `COMPLETED` means job processing completed, not PASS. Transitions validated server-side, retry-safe and audited; late event after terminal state cannot change it. Gate expiry and exact artifact/policy binding verified by CI.

MCP annotations are hints, not auth. Every tool call validates identity and scope. Never accept tool-supplied URLs, shell, SQL or secret; adapters resolve known catalogue IDs. No unbounded retries. Return structured errors and correlation ID. Contract compatibility tests cover old clients, version negotiation, OAuth challenge, idempotency, cancellation, payload limits and no raw sensitive content.
