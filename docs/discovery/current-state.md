# AS-IS — evidence-led reference architecture
Status: discovery baseline, not verified a leading AU Bank inventory. See CL01–CL12. a leading AU Bank public descriptions support Agile squads, Golden Path direction, existing test acceleration platform and existing AI-SDLC platform; the exact sequence below is a reference pattern assembled from a leading AU Bank signals and DORA/ING/TBC, to be validated by actual completed changes.

```mermaid
flowchart LR
 PO[PO / BA: story & criteria] --> J[Jira / requirements]
 J --> D[Developer: design & code]
 J --> Q[QE: risk, tests, data]
 D --> G[Git / PR]
 Q --> TM[Test management / scripts]
 G --> CI[Build + CI checks]
 TM --> CI
 CI --> A[Artifact registry]
 A --> DEV[Dev / component]
 DEV --> SIT[QA / integration]
 SIT --> UAT[UAT / preprod as required]
 UAT --> CH[Change approval / release authority]
 CH --> PROD[Production + monitoring]
 Q --> E[Evidence, defects and triage]
 SIT --> E
 E --> D
 T[existing AI testing platforms, scope varies] -.assist.-> Q
 T -.assist.-> D
```

## Characteristics to confirm
- Squad-level: PO prioritises, BA clarifies, developer builds, QE plans tests and runs/maintains suites, platform manages environments, security validates relevant controls, release owner reviews evidence. Agile is overlapping, not waterfall; QE often starts during refinement.
- Current automation: existing CI may run unit, API and UI suites automatically. Human activity often remains around scenario coverage, integration data, flaky failures, coordination, evidence and risk sign-off. These are hypotheses, not quantified a leading AU Bank facts.
- Heterogeneous tooling: GitHub standardisation direction does not prove every repository moved. Historic Tosca/qTest not necessarily current; existing test acceleration platform open-source integration does not prove all teams use it.
- Cloud: public a leading AU Bank examples include AWS and Google-based AI systems; previous stakeholder context describes one GCP pattern (CL10). Do not extrapolate to mainframe or enterprise-wide architecture.

## Pain-point hypotheses and evidence needed
| Symptom | Likely cause | Validate |
|---|---|---|
| Long test queue | Shared environments, manual handoffs, data setup | Stage timestamp and wait breakdown |
| Repeated test authoring | Story-to-test transcription, multiple frameworks | Story-to-test sample, duplication |
| Flaky feedback | Shared state, brittle UI, test order | Repeat runs with same digest and fixture |
| Late defects | Missing negative/business oracles or integration dependencies | Escapes mapped to coverage and gate |
| Difficult release evidence | Disconnected test IDs, builds and change ticket | Trace completed release end-to-end |
| Duplicate AI tools | Local assistants and differing contracts | existing AI testing platforms/API overlap and usage |
