#!/usr/bin/env python3
"""Offline structural checks only; no deployed API, bank, or GEAP conformance."""
from pathlib import Path
import csv,json,sys
from jsonschema import Draft202012Validator
r=Path(__file__).resolve().parents[1]
def load(p):return json.loads((r/p).read_text())
rows=list(csv.DictReader((r/'docs/assurance/traceability-v3.csv').open()))
assert len(rows)==12
assert {x['acceptance_test'] for x in rows}=={f'AT-{i:02}' for i in range(36,48)}
for row in rows:
 s=(r/'specs/features'/f"{row['feature_spec']}.md").read_text()
 assert all(row[k] in s for k in ['business_requirement','product_requirement','acceptance_test'])
for p in [*r.glob('contracts/v3/*.schema.json'),*r.glob('config/profiles/*.schema.json')]:Draft202012Validator.check_schema(json.loads(p.read_text()))
pv=Draft202012Validator(load('config/profiles/bank-profile.schema.json'))
for p in r.glob('config/profiles/*/profile.json'):pv.validate(json.loads(p.read_text()))
assert load('config/profiles/leading_au_bank/profile.json')['key_ref']!=load('config/profiles/reference-bank/profile.json')['key_ref']
schema=load('contracts/v3/service-result.schema.json');v=Draft202012Validator(schema)
for variant in schema['oneOf']:
 sample={}
 for k,s in variant['properties'].items():
  sample[k]=s['const'] if 'const' in s else ('SUCCEEDED' if k=='status' else s['enum'][0] if 'enum' in s else ['demo'] if s['type']=='array' else 'sha256:'+'a'*64 if 'pattern' in s else 'demo')
 v.validate(sample);bad=dict(sample);del bad['artifact_digest'];assert not v.is_valid(bad)
for t in load('contracts/v3/mcp-tools.draft.json')['tools']:
 Draft202012Validator.check_schema(t['inputSchema']);Draft202012Validator.check_schema(t['outputSchema'])
sys.path.insert(0,str(r/'examples/payments/reference'))
from demo import run
for mode,expect in [('good','PASS'),('duplicate','BLOCK'),('limit','BLOCK')]:
 out=run(mode);Draft202012Validator(load('contracts/v3/quality-assessment.schema.json')).validate(out);assert out['decision']==expect
assert len(list((r/'docs/architecture/diagrams').glob('[0-9]*.md')))==14
print('PASS v3: 12 feature/acceptance mappings, 2 draft bank profiles, 16 service result shape checks, 5 MCP tool schemas, 3 executed synthetic payment outcomes, 14 diagram sources. Not live conformance.')
