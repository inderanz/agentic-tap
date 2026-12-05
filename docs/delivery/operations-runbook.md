# Operations and SRE runbook — proposed
Service owner: ATAP platform. Domain teams own application failures and runners; QE maintains oracles; security manages control incidents. Support hours and severity thresholds agreed before onboarding.

| Signal | Initial response | Recovery |
|---|---|---|
| API error budget burn / queue age | Check health, quota, dependency and tenant saturation | Throttle, restore prior version, reconcile jobs |
| Runner timeout | Mark infrastructure failure; stop new jobs if persistent | Recover runner, issue new attempt under approved budget; no pass |
| Model outage/quota | Mark blocked, do not silently route outside approved model/region | Use existing approved deterministic test path or retry after recovery |
| Evidence signature mismatch | Block gate and alert security | Quarantine receipt, verify runner/key, reissue only from valid run |
| Cross-tenant or prompt attack | Kill tenant/tool route, preserve audit | Incident response, key revoke, investigation and risk approval |
| False pass / regression | Disable enforcement and suspect agent version | Re-evaluate, replay affected decisions, notify change owners |
| Budget breach | Reject new nonessential work; report costs | Review per-tenant quotas, model choice and runaway tools |

Telemetry: job ID, tenant, stage, trace ID, model/prompt version, elapsed, token counts, tool outcome, runner cost, evidence/decision refs; no raw secrets, source or customer data in default trace. Dashboards: availability, ack p95, backlog/age, completion/error rates, gate reasons, denied actions, flaky cases, shadow divergence, cost per accepted change and adoption. Alert owners on fast/slow error budget burn; thresholds ratified in pilot. Key rotation, restore and kill switch exercises quarterly or as policy requires. RTO/RPO proposals in PRD; no current SLA asserted.
