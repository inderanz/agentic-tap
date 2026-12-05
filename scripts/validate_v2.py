#!/usr/bin/env python3
"""Offline specification checks; no signatures, live APIs, bank data, or actual testing agents."""
from pathlib import Path
import csv,json,copy,re
from datetime import datetime,timezone
from jsonschema import Draft202012Validator,FormatChecker
from evidence_reference import check_receipts,check_decision
r=Path(__file__).resolve().parents[1]
def load(p):return json.loads((r/p).read_text())
rows=list(csv.DictReader((r/'docs/06-assurance/traceability-v2.csv').open()))
covered=set(); cases=set()
for row in rows:
    covered.update(row['business_requirements'].split(';'));covered.update(row['product_requirements'].split(';'));cases.update(row['acceptance_tests'].split(';'))
    spec=r/'specs/features'/f"{row['feature_spec']}.md"
    assert spec.exists() and row['acceptance_tests'] in spec.read_text()
    assert row['status']=='draft-not-executed' and not row['evidence_ref']
assert covered==({f'BR-{i:02}' for i in range(11,16)}|{f'FR-{i:02}' for i in range(14,30)}|{f'NFR-{i:02}' for i in range(9,15)})
assert cases=={f'AT-{i:02}' for i in range(21,36)}
for p in r.glob('contracts/**/*.schema.json'):
    Draft202012Validator.check_schema(json.loads(p.read_text()))
# Structural checks of proposed OpenAPI local refs (not full OAS conformance)
api=load('contracts/openapi/atap-v2.openapi.json')
def refs(obj):
    if isinstance(obj,dict):
        for k,v in obj.items():
            if k=='$ref' and v.startswith('#/'):
                node=api
                for p in v[2:].split('/'):node=node[p]
            else:refs(v)
    elif isinstance(obj,list):
        for v in obj:refs(v)
refs(api)
# Construct synthetic in-memory shapes; signature is an explicit fake placeholder.
rec=load('examples/payments/runner-receipt-illustrative.json');gate=load('examples/payments/gate-decision-illustrative.json')
for item in (rec,gate):
    del item['signature_ref'];item.update(schema_version='2.0',oracle_digest='sha256:'+'1'*64,skill_manifest_digest='sha256:'+'2'*64,case_manifest_digest='sha256:'+'3'*64,signature={'key_version':'FAKE-NOT-TRUSTED','algorithm':'ES256','value':'NOT-A-SIGNATURE','payload_digest':'sha256:'+'4'*64})
# Positive semantic shape control only, valid_ids is a simulated external trust result.
for x in rec['results']:x['outcome']='PASS'
gate['decision']='PASS';gate['reasons']=['synthetic shape control, not real decision']
rv=Draft202012Validator(load('contracts/v2/runner-receipt.schema.json'),format_checker=FormatChecker());gv=Draft202012Validator(load('contracts/v2/gate-decision.schema.json'),format_checker=FormatChecker())
rv.validate(rec);gv.validate(gate)
now=datetime(2026,12,4,0,2,tzinfo=timezone.utc)
expected={k:rec[k] for k in ['tenant_id','service_id','repo_id','spec_id','spec_sha','commit_sha','environment','policy_version','artifact_digest','config_digest','suite_revision','fixture_id','fixture_digest','job_id','oracle_digest','skill_manifest_digest','case_manifest_digest']}
mandatory={x['case_id']:x['criterion_ids'] for x in rec['results']};valid={rec['evidence_id']}
assert not check_receipts([rec],expected,mandatory,now,valid)
assert not check_decision(gate,expected,now,valid,True)
checks=0
def must(label, condition):
    global checks
    assert condition,label
    checks+=1;print('PASS negative:',label)
bad=copy.deepcopy(gate);bad['evidence_ids']=[]
must('empty PASS schema rejected',not gv.is_valid(bad))
must('empty PASS semantic rejection', 'invalid_pass_evidence' in check_decision(bad,expected,now,valid,True))
bad=copy.deepcopy(rec);dup=copy.deepcopy(bad['results'][0]);dup['outcome']='FAIL';bad['results'].append(dup)
must('contradictory duplicate case ID','duplicate_case_attempt' in check_receipts([bad],expected,mandatory,now,valid))
bad=copy.deepcopy(rec);bad['results'].pop()
must('missing mandatory case','missing_pass' in check_receipts([bad],expected,mandatory,now,valid))
bad=copy.deepcopy(rec);bad['artifact_digest']='sha256:'+'9'*64
must('wrong artifact','scope_mismatch' in check_receipts([bad],expected,mandatory,now,valid))
must('unverified receipt','unverified_signature_or_digest' in check_receipts([rec],expected,mandatory,now,set()))
must('cancelled job','cancelled' in check_receipts([rec],expected,mandatory,now,valid,cancelled=True))
bad=copy.deepcopy(rec);bad['finished_at']='2026-12-04T00:03:00Z'
must('future receipt','receipt_time_invalid' in check_receipts([bad],expected,mandatory,now,valid))
must('stale receipt','receipt_time_invalid' in check_receipts([rec],expected,mandatory,datetime(2026,12,4,1,tzinfo=timezone.utc),valid))
bad=copy.deepcopy(rec);bad['results'][0]['outcome']='FAIL';bad['evidence_id']='earlier';bad['attempt']=1
retry=copy.deepcopy(rec);retry['attempt']=2
must('earlier failure cannot be laundered','mandatory_nonpass' in check_receipts([bad,retry],expected,mandatory,now,valid|{'earlier'}))
must('expired decision','decision_time_invalid' in check_decision(gate,expected,datetime(2026,12,4,1,tzinfo=timezone.utc),valid,True))
must('unverified decision','unverified_decision_signature' in check_decision(gate,expected,now,valid,False))
must('duplicate receipt','duplicate_receipt' in check_receipts([rec,rec],expected,mandatory,now,valid))
print(f'PASS v2: {len(covered)} delta requirements, {len(cases)} delta acceptance IDs, {len(rows)} feature mappings, {checks} negative reference checks. Simulated trust only; no real signatures or execution.')

inputs=load('contracts/v2/service-input.schema.json');iv=Draft202012Validator(inputs)
for variant in inputs['oneOf']:
    sample={}
    for k,s in variant['properties'].items():
        if 'const' in s:sample[k]=s['const']
        elif s['type']=='array':sample[k]=['synthetic-ref']
        elif s['type']=='integer':sample[k]=1
        elif 'pattern' in s:sample[k]='sha256:'+'a'*64
        else:sample[k]='synthetic-ref'
    iv.validate(sample)
    bad=dict(sample);del bad[variant['required'][-1]]
    assert not iv.is_valid(bad),variant['title']
for tool in load('contracts/v2/mcp-tools.draft.json')['tools']:
    Draft202012Validator.check_schema(tool['inputSchema']);Draft202012Validator.check_schema(tool['outputSchema'])
print(f'PASS: {len(inputs["oneOf"])} service input positive and missing-field shape checks; 8 MCP draft tool schema checks.')
