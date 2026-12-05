# AS-IS — environment promotion reference
AUB05 documented an aspiration for continuous automated testing and progressively integrated environments. BK05–08 support the reference promotion pattern; CL10 is a stakeholder-supplied GCP domain hypothesis. Actual bank environment names, controls, approvals and artifact mechanics must be discovered.

| Stage | How code arrives | Testing focus | Gate / evidence |
|---|---|---|---|
| Local / ephemeral | Feature branch, local or isolated build | Unit, lint, contract, small fixtures | Developer feedback; not release evidence by itself |
| PR CI | Reviewed change, build candidate | Unit, SAST/SCA/secrets, API contracts, changed-component integration | Protected merge checks, test and scan artifacts |
| Dev | CD/GitOps deploys approved artifact digest | Component, smoke, API, config/migration | Deployment status, health, test receipts |
| QA/SIT | Promote same digest, environment-specific config | Cross-service integration, E2E, negative cases, regression | Suite results, data lineage, defects, required coverage |
| UAT/preprod (if required) | Same digest, controlled realistic configuration | Business acceptance, performance, resilience, security specialists | Authorised acceptance, controls, rollback readiness |
| Production | Existing approved CD/change path | Non-destructive smoke, canary and monitoring | Change ID, approvals, rollout metrics, rollback thresholds |

```mermaid
sequenceDiagram
 participant Dev as Developer
 participant Git as Git/PR
 participant CI as CI runner
 participant Art as Artifact registry
 participant CD as Existing CD/GitOps
 participant QE as QE / policy checks
 participant RA as Release authority
 Dev->>Git: Commit code & tests
 Git->>CI: Trigger validated build
 CI->>Art: Publish digest + provenance
 CI->>QE: Checks + evidence
 CD->>Art: Resolve approved digest
 CD->>QE: Deploy dev then QA; request evidence per stage
 alt evidence fails or missing
 QE-->>Dev: Defect or blocked result
 else evidence passes
 QE-->>RA: Release readiness evidence
 RA->>CD: Authorised change approval
 CD->>CD: Promote same digest; verify / rollback
 end
```
GCP domain example to verify: service project per domain/environment; shared VPC; GKE namespaces and Flux reconciliation; PR changes to environment manifests with reviewers; shared Kafka/Spanner dependencies. Flux reads approved config; CI does not need direct cluster writes. GitOps PR approval is separate from evidence policy. If application code changes after QA, evidence is invalid for the new digest; rebuild and retest. Configuration and schema migration changes need their own reviewed digest and tests. For non-GitOps domains map existing orchestrator to the same contract. Emergency process is existing bank break-glass, never ATAP bypass.
