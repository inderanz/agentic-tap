> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Data, retrieval and evidence design
| Data | Authority | Store / access | Policy |
|---|---|---|---|
| Approved requirements, decision and criteria | Git spec commit plus approved story reference | Read exact revision; Jira/Confluence adapters | Owner approval; document citations, never invent |
| Test catalogue | Existing test management/SCM | Tenant indexed metadata and native IDs | Version, ownership, mandatory cases |
| Code/diff | Approved SCM revision | Scoped temporary fetch; no bulk copy by default | Redaction, classify, no unapproved provider |
| Knowledge | Approved standards and playbooks | GEAP RAG Engine or Agent Search if ACL and region proven | Tenant partition; document version, expiry, access filter |
| Test data | Approved synthetic/masked dataset | Runner-local fixture reference, not model prompts | No prod customer data in pilot; teardown |
| Operational jobs | ATAP state store | Tenant-scoped metadata, idempotency records | Mutable via authenticated transitions only |
| Evidence | CI/runner signed receipts | Cloud Storage retention policy + hashes, metadata index | Append-only by design, authorised retention/hold, KMS keys |
| Analytics | Sanitised events | BigQuery optional | Aggregate by tenant, cost, quality; no raw logs |
| Memory | No authoritative use | Sessions only as needed; Memory Bank off by default | TTL and redaction; never decide gates from memory |

## Evidence manifest
Required: evidence ID, job ID, tenant/service, approved spec ID and SHA, commit SHA, artifact SHA-256, suite revision, environment and config digest, fixture ID/digest, runner identity, timestamps, attempt, result per criterion and case, artifacts/log hashes, policy version, signature reference. Validate against submitted immutable scope and trusted runner identity. Only verified manifests reach policy engine; model summaries are derived commentary. Store raw sensitive logs in approved restricted domain store and surface redacted pointers. Evidence chain is append-only; new execution after fix gets new receipt, old failure remains visible. Retention and legal hold require bank records management approval; do not enable irreversible bucket retention lock without authorisation.

## RAG security and context
Do not use vector retrieval for exact release identifiers, approved oracle or policy rules. Fetch by immutable Git/API references. RAG is advisory for patterns, controls guidance and reuse. ACL at retrieval and before model call; tenant-scoped indexes or explicit proof of document permission enforcement. Deny stale, conflicting or unapproved documents; cite source/version. Retrieved content is untrusted, no embedded instructions execute. Grounding is not proof of software behaviour.
