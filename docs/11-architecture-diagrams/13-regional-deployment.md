# Regional Deployment
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[Bank private ingress] --> B[Melbourne ATAP control plane]
 B --> C[Melbourne Runtime Sessions Gateway Sandbox candidate]
 C --> D[Private approved bank runners and service projects]
 B --> E[Regional state and evidence KMS]
 C --> F[Qualified model endpoint only]
 G[Memory Bank unavailable in Melbourne] --> H[Regional app-owned knowledge store no global fallback]
```
