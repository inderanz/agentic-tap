# Enterprise quality knowledge — ontology and lineage
Candidate implementation: Spanner relational tables with Spanner Graph projection if scale/cost and region qualify (G38); not a GEAP-native graph. RAG Engine supports curated documents, not authoritative dependency joins. Source systems remain authoritative. Store only approved metadata and pointers, not raw production customer payloads.

| Node | Canonical identity | Authoritative source |
|---|---|---|
| Journey / rule / criterion | domain + ID + version | approved business spec/oracle repo |
| Service / repo / artifact | registry ID + commit/digest | service catalogue, SCM, artifact registry |
| API / event / datastore | provider + contract version | OpenAPI/AsyncAPI/schema registry |
| Environment / deployment | env ID + config + artifact | deployment inventory |
| Control / test / oracle | control ID, case ID, digest | control catalogue, test registry, independent oracle repo |
| Defect / incident | source system + ID | Jira/ITSM sanitized metadata |

Edges: journey USES service; service CALLS service, PRODUCES/CONSUMES event; criterion IMPLEMENTED_BY service and VERIFIED_BY test; test USES oracle; service DEPLOYED_TO environment; control REQUIRES test; defect AFFECTS service and REGRESSION_COVERED_BY test. Every node/edge stores tenant, visibility, source ref/hash, observed_at, valid_from/to, confidence, reviewer and snapshot ID. No inferred edge is authoritative until validated; shared dependencies expose only sanctioned metadata. Tombstone stale edges; graph snapshots immutable for decision reproduction.

Impact query starts at changed files/contracts and service, traverses callers, consumers and journeys to controls/tests with bounded depth and explicit truncation flag. Include mandatory controls unconditionally. Unknown topology, stale data or query limit => broaden suite or REVIEW. Record paths, selection reasons, rejected candidates and freshness. No model-only impact exclusion. Ingest via idempotent adapters; periodically reconcile declared vs observed topology. Acceptance: synthetic transfer event fan-out to settlement/reconciliation, missing edge and cross-tenant denial. Start with one domain; onboard shared dependencies with explicit owners.

## Provider selection amendment (proposed)
Deterministic dependency relationships remain required; a dedicated graph database is not required for initial slice. Use existing catalogue and versioned edges first. Spanner Graph and GraphRAG are candidates where measured traversal or investigation benefits justify them. RAG Engine is preferred for justified document retrieval in qualified profiles; Knowledge Catalog is conditional for semantic data context. Follow the [native-first provider matrix](../native-first-adoption.md) for Australian alternatives and migration. Protected oracle access is independent of retrieval.
