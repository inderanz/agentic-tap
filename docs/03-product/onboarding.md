> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Tenant onboarding and lifecycle
1. Domain owner registers service ID, ownership, risk tier, approved repos, target environments, dependency map, existing test frameworks, data classification and cost centre. Review by platform and security.
2. Bind user groups and CI workload identities; configure least-privilege connectors, tenant-specific evidence path, runner service identity, quotas and allowed endpoint list. Deny defaults; no shared global token.
3. Import suite catalogue and requirement mappings with read-only access; designate mandatory cases and independent oracle owner. Preserve native test IDs.
4. Validate adapters against a test fixture and controlled failure. Run tenant isolation, auth, egress, duplicate delivery, cancellation and report provenance checks.
5. Enable shadow mode; compare existing gate with ATAP independently. Record divergence and root cause; never replace existing gate during shadow.
6. Approve limited enforcement per scope and risk tier. Publish support contact, SLO, cost tags and escalation. Review quarterly or on material change.
7. Offboard: disable invocation and runner credentials, drain/cancel jobs, revoke tool access, retain evidence under policy and archive mappings. Legal holds override deletion.

Service catalogue record is managed by trusted administrators, not supplied as authoritative caller text. App repo may reference the record but cannot escalate allowed scope.
