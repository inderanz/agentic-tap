# Quality Graph
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[Business journeys rules controls] --> G[Quality graph provenance ACL]
 B[Applications APIs events] --> G
 C[SCM tests and CI] --> G
 D[APM and Agent Topology] --> G
 E[ITSM defects data lineage] --> G
 F[Environments and owners] --> G
 G --> H[Obligations and impact analysis]
```
