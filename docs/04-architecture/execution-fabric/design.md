# Execution fabric — native first, workload-qualified
| Workload | Preferred option | Fallback / qualification |
|---|---|---|
| Unit/static/contract | Existing CI or GEAP Shell sandbox | Pinned image, offline dependency mirror, timeout, deterministic output |
| Browser exploration | GEAP Computer Use sandbox | Existing isolated browser runner, replay with Playwright |
| Framework-specific | GEAP custom container if qualified | GKE/CI jobs with signed images and private routes |
| Private integration | Existing bank-local runner | Native sandbox only after private connectivity and egress proof |
| Load/resilience/mainframe | Approved specialist runner | No forced migration; strict blast radius and independent approval |

Native sandboxes are not automatically privileged bank runners. G28–32: validate supported region, API/SDK, template, lifetime, resources, gVisor limitations, egress/PSC/VPC-SC, image and access controls. Internal processes are not comprehensively captured in API audit logs; collect controlled execution receipts and logs separately. Managed Agents sandbox is a separate execution model (G33–34). Do not trust model-supplied result strings; independent collector captures exit code, stdout digest, case manifest and artifact integrity; agent cannot hold verifier signing key.

Lease sequence: allocate data and environment under tenant quotas; verify artifact/config, readiness, fixtures and dependency versions; issue fenced runner lease; execute signed suite under time/resource limits; collect receipts; revoke access; teardown and verify. Shared environments require reservation and collision policy. Stub mode annotated; real integration evidence required for policy-mandatory cases. Synthetic data only pilot; approved masked datasets require independent privacy approval. On cancel/failure, block new actions, quarantine late results, reconcile and alert orphaned resources. Do not use production credentials or live customer accounts.
