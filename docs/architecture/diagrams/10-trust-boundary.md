# Trust Boundary
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[Bank SSO OAuth] --> B[ATAP ingress and policy]
 B --> C[Runtime agent identity]
 C --> D[Gateway UAP registered destination]
 D --> E[Domain tool broker and lease]
 E --> F[Untrusted sandbox or runner]
 F --> G[Stored raw outputs]
 G --> H[Independent verifier KMS and protected ledger]
 H --> I[Existing CD recheck revocation and consume]
```
