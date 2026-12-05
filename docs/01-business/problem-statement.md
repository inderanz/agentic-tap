# Business problem statement
## Context
The bank needs to deliver safe change at scale across heterogeneous technologies. In a typical squad, the same business intent is transcribed into acceptance criteria, test cases, framework code, test data and evidence by multiple people. Execution may already be automated but planning, maintenance, triage and sign-off still consume capacity. Public a leading AU Bank accounts show prior investments in existing AI testing platforms and continuous testing (AUB03–08). Actual current manual effort and fragmentation are not measured here.

## Problem
Quality engineering is not consistently exposed as an on-demand, governed capability across the SDLC. Inconsistent specifications and traceability, fragmented test frameworks and environment dependencies can delay feedback and create repetitive manual handoffs. AI-generated code increases change throughput and may outrun traditional quality capacity; testing cannot be allowed to become either the bottleneck or a rubber stamp.

## Objective
Make the majority of routine, repeatable testing work callable from developer tools and pipelines through one reusable platform. Move accountability for product quality to delivery teams, while keeping risk, independent assurance and production change authority with accountable humans. Enable reassignment of capacity after measured equivalence of controls, not a blanket workforce removal before proof.

## Value hypothesis
If a test plan is derived from an approved versioned spec and checked against independent business oracles, and deterministic runners execute it against immutable artifacts with policy-gated evidence, then developers can get earlier feedback with less manual intervention and fewer repeated handoffs. Validate against matched changes, not agent output volume.

## Success / failure
Success: more accepted changes without human test execution; no material degradation in defect escape, control compliance or change stability; lower cost per accepted change and faster feedback. Failure: green-looking dashboards unsupported by evidence; uncontrolled external code transfer; unapproved release; replacing one proprietary tool with another silo; shifting hidden review/maintenance toil to developers.
