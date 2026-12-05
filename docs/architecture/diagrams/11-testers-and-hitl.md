# Testers And Hitl
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[Traditional squad PO BA developer manual and automation testers] --> B[AI-native squad PO BA AI-enabled developer]
 B --> C[ATAP owns routine quality lifecycle]
 C --> D{Exception?}
 D -->|Technical| E[Developer HITL]
 D -->|Business| F[PO domain owner]
 D -->|Independent control| G[Risk specialist]
 D -->|None| H[Verified outcome]
```
