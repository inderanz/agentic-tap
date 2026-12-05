> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# TO-BE high-level architecture (HLD)
**Design decision:** Google-native GEAP for agent control, model inference, registry, governance, runtime, evaluation and observability. Custom thin product services are required for stable multi-client contracts, durable jobs, test execution brokering, evidence and deterministic policy. GEAP is not itself a bank test framework, CI/CD replacement or change approver.

```mermaid
flowchart TB
 subgraph Consumers[Bank-approved AI-SDLC consumers]
  IDE[Antigravity / Claude Code / Codex / Devin]
  PIPE[Existing CI and CD pipelines]
  GE[Optional Gemini Enterprise UI]
 end
 subgraph Access[Bank trust boundary — scoped ingress]
  MCP[ATAP MCP facade / REST API]
  AUTH[SSO / workload identity + tenant authorisation]
  JOB[Durable job coordinator / state]
 end
 subgraph Control[GEAP agent control plane]
  ORCH[ADK Orchestrator on Agent Runtime]
  SPEC[Spec and risk/impact agents]
  PLAN[Plan and test proposal agents]
  TRI[Failure triage and evidence critic]
  REG[Agent Registry: agents / tools / skills]
  GW[Agent Gateway + Agent Identity + Model Armor]
  EVAL[Agent evaluation / Cloud Observability]
 end
 subgraph Tools[Approved tool and execution plane]
  CTX[SCM / Jira / Confluence / existing QE adapters]
  RAG[Versioned standards retrieval]
  BROKER[Execution and fixture broker]
  RUN[Existing CI / sandboxed GKE runners]
  ENV[Scoped dev / QA services]
 end
 subgraph Assurance[Independent assurance plane]
  LED[Verified evidence ledger / artifact store]
  GATE[Deterministic policy decision service]
  HUMAN[Authorised release / independent control review]
 end
 IDE --> MCP
 PIPE --> MCP
 GE --> ORCH
 MCP --> AUTH --> JOB --> ORCH
 ORCH --> SPEC --> PLAN
 PLAN --> TRI
 ORCH -.discovery.-> REG
 ORCH --> GW
 GW --> CTX
 GW --> RAG
 GW --> BROKER --> RUN --> ENV
 RUN --> LED
 CTX --> LED
 TRI --> LED
 LED --> GATE --> PIPE
 GATE --> HUMAN
 ORCH -.telemetry.-> EVAL
 JOB --> LED
```
Diagram is logical; Gateway is configured for supported ingress/egress paths, not assumed to secure every edge. Optional GE UI must go through identical tenant authorisation, e.g. agent tool calls through job API; no bypass. Runners and policy service enforce their own identities. Runner result receipts arrive directly, not through model-generated text.

## Runtime sequence
```mermaid
sequenceDiagram
 participant C as IDE / CI
 participant F as ATAP facade
 participant O as ADK workflow
 participant B as Broker
 participant R as Runner
 participant L as Evidence ledger
 participant P as Policy engine
 C->>F: submit(spec ref, commit, digest, scope, idempotency)
 F->>F: Validate identity, tenant, immutable refs, budgets
 F-->>C: Job ID + accepted state
 F->>O: Authorised bounded job
 O->>O: Spec review; risk, plan, independent oracle checks
 alt gap or approval required
 O-->>F: BLOCKED or REVIEW_REQUIRED
 else approved scope
 O->>B: allowlisted suite + fixture reference
 B->>R: Signed scoped job
 R->>R: Execute deterministic tests
 R->>L: Signed receipts and hashed artifacts
 O->>L: Retrieve evidence and propose findings
 L->>P: Verified bound inputs
 P-->>F: Signed gate decision (not release approval)
 end
 C->>F: poll job / retrieve evidence
 F-->>C: Status + citations + decision reference
```

## Boundaries and decisions
- Product control plane: ATAP tenant policy and job API, separate from GEAP platform IAM. GEAP orchestrates bounded reasoning; deterministic state machine owns transitions, retries and policy.
- Data plane: existing CI engines and nonprod services remain domain-owned. Generated tests execute in ephemeral containers/approved runners with network deny-by-default and capped credentials. No agent arbitrary shell, arbitrary URL or cluster admin.
- Evidence plane: Cloud Storage with approved retention/lock configuration, signed manifests; Firestore or Cloud SQL for operational state (choose via ADR); BigQuery optional for de-identified analytics. Never store a test pass in agent memory as authority.
- Release plane: existing CI/CD verifies signature, artifact digest, stage and policy version before proceeding. Production release requires separate authority under bank policy. No LLM-generated Boolean may override policy.
- Cross-cloud: GEAP is central logical plane; deploy approved adapters/runners near AWS, on-prem and GCP workloads via approved private connectivity. No data copy solely for AI. Where private connectivity cannot be proven, use existing CI callback with minimal redacted evidence; deny unsupported flows.

Pilot: single synthetic service, nonprod, no real customer data or production access. Region selected only after feature/residency spike. Production designs require independent threat model, landing-zone/security review and observed control testing.
