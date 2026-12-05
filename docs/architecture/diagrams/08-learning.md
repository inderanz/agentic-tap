# Learning
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[Execute] --> B[Observe traces defects]
 B --> C[GEAP Evaluation]
 C --> D[Candidate skill or prompt improvement]
 D --> E[Independent holdout and safety evaluation]
 E --> F{Approved?}
 F -->|Yes| G[Signed version and canary]
 F -->|No| H[Reject]
 G --> A
```
