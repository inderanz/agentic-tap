# Reference Flow
Logical design, editable Mermaid; not deployed topology.

```mermaid
sequenceDiagram
 participant D as Developer or CI
 participant O as ATAP outcome
 participant R as Runner
 participant V as Independent verifier
 D->>O: ensure quality for artifact
 O->>R: approved manifest and scope
 R->>V: signed results and raw digest
 V->>V: verify scope history TTL policy
 V-->>D: BLOCK or PASS for existing gate
 D->>O: new artifact after fix
```
