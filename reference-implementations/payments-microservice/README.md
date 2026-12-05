# Executable local reference: payment quality outcome
**Synthetic, isolated offline spike; not production and not a GEAP deployment.**
This slice demonstrates end-to-end objective → independent manifest → actual deterministic execution → signed receipts → independent verification → structured outcome → one-time local consumption. No LLM, network, MCP server, bank access, real credentials or deployed controls. The orchestration is deliberately deterministic; it is not evidence of agent autonomy. It is an executable acceptance harness to wire to approved ADK/GEAP capabilities after sign-off. Source, protected oracle and runner/verifier share one local process; a malicious process could forge evidence, so the trust separation is logical only. HMAC ephemeral keys are a demo, not production signing or workload attestation. Actual cryptographic tag checks are performed, but not production-grade trust or artifact supply chain validation.

## Approved-for-example specification (synthetic only)
PAY-01: positive integer amount, at most 500000 cents of committed transfers per account UTC day; rejected transfer does not change balance. PAY-02: same idempotency key + same amount returns original outcome, no additional debit; conflicting amount rejects. PAY-03: concurrent transfers cannot exceed limit. PAY-04: balance and ledger sum conserve cents. No real bank policy is implied. Protected oracle is `cases.py`, application implementation `payment.py`; a mutation modifies behavior rather than expected outcomes. Case manifest is generated from fixed named cases in `cases.py`, not accepted from caller. Local artifact digest covers application bytes and mode; this is not a built container digest.

## Run from repository root (Python 3.10+, stdlib)
```sh
python3 reference-implementations/payments-microservice/demo.py --mode good
python3 reference-implementations/payments-microservice/demo.py --mode duplicate
python3 reference-implementations/payments-microservice/demo.py --mode limit
python3 -m unittest discover -s tests -p 'test_v3*.py' -v
```
Expected: good PASS, two mutants BLOCK. All outcomes JSON; nonzero CLI exit on BLOCK. Each run uses ephemeral in-memory evidence and keys; output is a local summary, not an actual bank release token. Actual concurrency cases use threads; oracle asserts committed total and outcomes. No external libraries required for demo. For schema validation install approved jsonschema dependency. Legacy and AI reference plans are separate, not executed.

## Production wiring (pending)
ADK orchestrator calls protected manifest service, broker and approved runner via MCP, consumes structured output and replans within policy. Use GEAP native Agent Runtime/Gateway/Registry/Identity, qualified sandbox or existing runner, independent evidence attestation and regional state. Replace in-memory job/receipt stores with durable trusted ledgers; use asymmetric KMS/HSM signatures, issuer allowlist, artifact digest and promotion-time transaction. Implement distributed cancellation, replay protection, identity and ACLs. Test with real client/CI and matched human benchmark; never deploy this sample as gate. See [FDE plan](../../docs/07-delivery/v3-implementation-and-qualification.md).
