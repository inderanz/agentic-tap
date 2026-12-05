> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Deployment topology and environment separation
Proposed GCP landing zone: distinct `atap-nonprod-control`, `atap-prod-control` projects under bank folders; optional governance project for Registry, central log/security project; tenant-specific runner projects or namespace identities. Names illustrative. No assumption that a leading AU Bank has this project topology. Separate keys, IAM, secrets, storage, budgets and network routes per environment. Synthetic pilot never routes to prod.

```mermaid
flowchart TB
 U[Approved developer network / CI federation] --> I[Bank-approved ingress / OAuth resource]
 I --> F[ATAP facade / durable job service]
 F --> AR[GEAP Agent Runtime]
 AR --> GW[Supported Agent Gateway route]
 GW --> AD[Private tool adapters]
 AD --> J[Scoped nonprod runner broker]
 J --> D[Domain test environments: GCP / AWS / on-prem]
 J --> L[Evidence store / KMS]
 L --> P[Policy verifier]
 P --> CI[Existing CI/CD gate consumer]
```
## Infrastructure specifications
- Cloud Run or GKE facade based on existing landing zone and required ingress; authenticated private path, no unauthenticated access. Cloud Run service-to-service auth and user OAuth resource validation are different layers; prove both if used. Agent Gateway features depend on runtime; use supported configuration and document compensating controls.
- Agent Runtime deploy ADK agents from approved build artifact; pin SDK/model, image and policy. Use Registry to catalogue and gateway policies for approved destinations; per-agent identity. Tool adapters implement their own auth and scope validation.
- Shared VPC / private service connectivity, firewall/egress allowlist, VPC-SC/CMEK where supported, service accounts/workload federation, Secret Manager. Confirm supported GEAP network and VPC-SC combinations. No assumed private connectivity for external SaaS agents.
- Runner network: allowlist exact test endpoints, artifact read and evidence write; disable cloud metadata access for untrusted workload, no shared credentials; non-root, ephemeral filesystem, resource limits, image scan, restrict untrusted PRs. Never execute arbitrary commands from a prompt. Untrusted test code needs isolation appropriate to threat; container alone is not a complete security boundary.
- Platform release: build/scan/sign once, deploy to ATAP dev, QA, then prod via existing change controls; separate from application promotion. Evaluate agent and contracts, canary on selected tenants, rollback prior pinned version. No preview capability in production without documented risk approval.

## Required deployment evidence
Region/service compatibility matrix, IAM deny tests, egress denied and approved routes, workload token expiration, encrypted data path, key rotation, logs redaction, restore, kill switch, quota and scaling tests. Terraform modules are not yet implemented; create only after approved architecture and provider feature validation. `docs/architecture/component-design/implementation/infra/README.md` tracks the required modules.
