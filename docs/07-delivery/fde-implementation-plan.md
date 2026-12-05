> v0.1 reference. Read v0.2 README and supersession register for current authority. Inherited requirements apply only where consistent; not a production-approved design.

# Principal FDE delivery plan — spec first, implementation second
Indicative 12–16 week pilot after access and scope approval; not a contracted estimate. Parallelise independent spikes, not decisions requiring approval. No production or a leading AU Bank environment access has been used for this baseline.

| Phase | Indicative | Activities / owners | Exit evidence |
|---|---|---|---|
| P0 discovery | weeks 1–2 | BA/PO: walkthroughs, inventory, metrics; EA: controls; existing AI testing platforms owners | Ratified as-is, scope, business oracle, baseline and decision register |
| P1 spec/design | weeks 2–4 | PO/EA/security/FDE: approve FR/NFR, ADRs, interface, threat model, region and data classification | Approved spec tag, identity/network spikes, region matrix |
| P2 foundation | weeks 4–6 | FDE + platform: service projects, IaC, identity, minimal ADK Runtime, registry, gateway, trace, facade | Scoped tool call, deny and trace proof, no prod route |
| P3 vertical slice | weeks 6–9 | FDE + domain dev: spec/review/plan, existing CI runner, fixture, signed receipt, deterministic gate | End-to-end synthetic payments scenario, seeded defect blocked |
| P4 qualify | weeks 9–12 | QE, security, FDE: holdout eval, load, fault, private clients, shadow integration | AT-01–20 as applicable, shadow divergences resolved, scorecard |
| P5 controlled adoption | weeks 12–16 | Domain PO, change/risk, SRE: limited nonprod enforcement, enable approved clients, train and support | Risk and domain approval, monitored SLO, rollback and exit tested |

## FDE engineering sequence after approved spec
1. Use Google Developer Knowledge MCP (G22) to check live API docs; store source/version proofs and select pinned SDK/runtime. Validate G12/G13/G25 regional capabilities and quota. No customer data in spike.
2. Set up IaC with approved provider, service identities, storage, logs, keys, queue/state and nonprod network. Plan review; apply only under existing approval. Keep Terraform state encrypted and restricted.
3. Follow G02 quickstart in sandbox using approved project/location and model; prove ADK execution with one read-only typed tool. Pin identical local/runtime dependencies. Test Gateway and Registry configuration G05–10. Capture denied access and Model Armor route evidence. No hard-coded service role names assumed until verified.
4. Implement facade contracts and auth first; then coordinator state machine with idempotency/cancel; then spec reader, plan and author stages. Add runner adapter to existing CI; never allow arbitrary model shell. Run synthetic fixture.
5. Implement evidence normaliser and verifier using trusted runner identities and approved KMS key; deterministic policy service independently deployed. Compare signature, tenant, SHA, environment, config, suite, policy and expiry. Return signed decisions; CI consumer verifies independently.
6. Implement triage and evidence critic after deterministic gate; limit reruns; integrate with PR via proposed diff and approved comment. Agent and tool eval with G14; OTel redaction G15–16. Build CI release check for contracts, evaluation and security.
7. Qualify Antigravity first, then Claude Code/Codex/Devin one by one. Verify managed client settings, approved data path, OAuth and private route. Evaluate existing AI testing platforms integration with owners. Do not advertise unqualified clients as supported.

## Staffing — indicative capacity, not commercial bid
PO 1; BA 1; EA 0.5–1; Google principal FDE 1; ADK/backend engineers 2–3; platform/SRE 1–2; QE/domain engineers 1–2; security/risk and data specialists shared; domain PO/engineers provide oracle and access. Avoid building a platform with no testing expertise. Use existing domain squads and architecture/security forums.

## Scope gate
Phase 0 must confirm deal terms, actual current tools and programme ownership. Every subsequent gate records named approver, evidence and rejected alternatives in Git. Schedule depends on access, data and network approvals, existing tool APIs and regional capability; onboarding delays explicitly recorded. No delivery estimate for enterprise-wide replacement until representative pilot results and domain inventory.
