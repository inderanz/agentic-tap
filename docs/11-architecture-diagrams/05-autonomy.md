# Autonomy
Logical design, editable Mermaid; not deployed topology.

```mermaid
flowchart TD
 A[IDE request or authenticated event] --> B[Admit dedupe]
 B --> C[Discover obligations and plan]
 C --> D[Reserve and execute]
 D --> E[Verify evidence]
 E --> F{Remaining uncertainty or failure?}
 F -->|Bounded replan| C
 F -->|Exception| G[Wait for developer or authorised owner]
 G --> C
 F -->|Complete| H[PASS BLOCK REVIEW]
 H --> I[Existing CD authority]
```
