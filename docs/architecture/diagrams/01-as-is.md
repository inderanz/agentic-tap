# As Is
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[PO and BA: story] --> B[Developer: code and unit tests]
 A --> C[Tester: cases data automation]
 B --> D[PR CI build]; C --> D
 D --> E[DEV smoke] --> F[QA SIT integration regression] --> G[UAT preprod acceptance] --> H[Authorised production CD]
 F --> I[Defect triage] --> B
```
