# Independent Oracle
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[Approved business requirement] --> B[Coding agent implementation]
 A --> C[Protected independent oracle]
 B --> D[Actual execution outcome]
 C --> E[Expected behavior]
 D & E --> F[Independent verification]
 F --> G[Verified evidence and deterministic policy]
```
