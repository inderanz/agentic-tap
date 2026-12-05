# Security architecture and control requirements
Threat model assumes malicious PR, compromised agent, prompt injection in docs, spoofed receipt, cross-tenant access, unsafe test execution, excessive cost and compromised SaaS client. Agent Gateway and Model Armor provide defence in depth, not a substitute for deterministic security checks.

| Control | Threat | Required implementation and evidence |
|---|---|---|
| SEC-01 | Impersonation | Validate issuer, audience, expiry, token signature and subject; tenant derived from authorised registry mapping; short-lived user/CI tokens; reject unknown issuers |
| SEC-02 | Confused deputy | Bind original caller, tenant, repo, environment and action to signed job context; evaluate tool scope server side; explicit delegated token where supported/approved, otherwise scoped service workload identity with audit and policy; no blind token forwarding |
| SEC-03 | Cross-tenant disclosure | Tenant-specific access controls, evidence paths and fixture quotas; negative tests for object IDs, retrieval and jobs |
| SEC-04 | Prompt injection | Treat retrieved text/logs/code as data; Model Armor where supported; strict typed schemas, no raw shell or arbitrary URL, allowlisted actions; adversarial tests |
| SEC-05 | Supply chain | Pin dependency versions/images, scan/SBOM/sign, verify provenance and trusted CI event; require independent PR review |
| SEC-06 | Unsafe code execution | Sandboxed ephemeral runner, nonroot/no privileged host access, egress allowlist, secrets isolated, bounded job, no prod route, teardown; security review for untrusted code |
| SEC-07 | Evidence forgery | Signed receipt and digest verification, trusted issuer and key rotation, retention controls and audit; replay rejection |
| SEC-08 | Data leakage | No real customer data pilot, redact secrets/PII, classification and policy checks before prompts/logs/export; deny unapproved provider/region |
| SEC-09 | Unauthorised release | Technical gate separate from release approval; protected branches, CI cannot self-approve, exceptions separately authorised; no prod credentials for ATAP |
| SEC-10 | Cost/runaway | Max tool calls, time, attempts and tokens; per-tenant concurrency and quotas; kill switch independently enforced at facade, broker and gateway where supported |
| SEC-11 | Logging leak | Redact before trace/log/export; restrict viewer roles, retention, no raw prompt by default; audit identity, policy outcome and trace ID |
| SEC-12 | Drift and compromised model | Versioned prompts/model/tools, regression/trajectory eval, canary/rollback; alert on denied actions and novel tool calls |

## Authorisation flow
Human SSO → OAuth access token for ATAP resource (validate exact audience and issuer; use approved enterprise IdP). CI uses federated workload identity; scope constrained to repository/environment and approved pipeline. Facade maps subject to tenant/action using trusted catalogue; caller-provided tenant fields are hints only. Signed internal job token contains allowed action, immutable refs, expiry, nonce and correlation ID; never reuse user token as tool credential. Runtime uses Agent Identity where supported, with tool-specific IAM and gateway policy. Adapter checks job capability and target independently. When acting on behalf of user, use supported delegated 3LO where bank-approved and enforce actual user permissions; otherwise service identity must not exceed pre-authorised tenant scope and is logged as service, not impersonated user. No long-lived PAT/API key in IDE.

## Gate separation
Agent can propose a plan or finding but not issue signed PASS, change policy, approve its own diff, grant risk exception, promote code or disable controls. Policy engine identity is separate from runner and orchestrator; approval record is signed/verified by authority. A platform admin cannot silently rewrite evidence or policy history. Emergency break-glass belongs to bank incident/change process with post-review, not agent tool.
