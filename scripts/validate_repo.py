#!/usr/bin/env python3
"""Offline repository checks only. Does not invoke GEAP, CI or validate signatures."""
import csv, json, re, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
# Validate ATAP specification assets, not generated/dependency/IDE files.
validation_roots = ('docs','specs','contracts','config','examples','deployment','tests/eval/benchmarks','scripts')
def baseline_files(pattern):
    for path in root.glob(pattern):
        if path.is_file(): yield path
    for name in validation_roots:
        for path in (root/name).rglob(pattern):
            if path.is_file() and not any(part in {'.venv','__pycache__','.git'} for part in path.relative_to(root).parts):
                yield path


rows=list(csv.DictReader((root/'docs/assurance/traceability.csv').open()))
expected={f'BR-{i:02}' for i in range(1,11)} | {f'FR-{i:02}' for i in range(1,14)} | {f'NFR-{i:02}' for i in range(1,9)}
covered=set(); tests=set(); errors=[]
for row in rows:
    covered.update(row['business_requirements'].split(';')); covered.update(row['product_requirements'].split(';')); tests.update(row['acceptance_tests'].split(';'))
    if not (root/'specs/features'/f"{row['feature_spec']}.md").exists(): errors.append('missing feature '+row['feature_spec'])
    if row['status']!='draft-not-executed' or row['evidence_ref']: errors.append('unexpected evidence claim in inception baseline')
if covered!=expected: errors.append(f'requirement coverage mismatch: missing {expected-covered}, extra {covered-expected}')
if tests!={f'AT-{i:02}' for i in range(1,21)}: errors.append('acceptance coverage mismatch')
for p in baseline_files('*.json'):
    try: json.loads(p.read_text())
    except Exception as e: errors.append(f'{p}: {e}')
for p in baseline_files('*.md'):
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',p.read_text()):
        if '://' in target or target.startswith('#'): continue
        if not (p.parent/target.split('#')[0]).exists(): errors.append(f'{p.relative_to(root)} broken link {target}')
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print('jsonschema unavailable; full JSON Schema validation skipped. Install approved jsonschema version to enable.')
else:
    for schemafile,sample in [('job-request','job-request'),('runner-receipt','runner-receipt-illustrative'),('gate-decision','gate-decision-illustrative')]:
        schema=json.loads((root/'contracts'/f'{schemafile}.schema.json').read_text()); obj=json.loads((root/'examples/payments'/f'{sample}.json').read_text())
        try: Draft202012Validator.check_schema(schema); Draft202012Validator(schema,format_checker=FormatChecker()).validate(obj)
        except Exception as e: errors.append(f'{schemafile} schema: {e}')
    print('JSON Schema shape checks performed; illustrative signatures not verified.')
receipt=json.loads((root/'examples/payments/runner-receipt-illustrative.json').read_text()); gate=json.loads((root/'examples/payments/gate-decision-illustrative.json').read_text()); req=json.loads((root/'examples/payments/job-request.json').read_text())
for k in ['tenant_id','service_id','repo_id','spec_sha','commit_sha','artifact_digest','config_digest','suite_revision','fixture_digest','environment','policy_version']:
    if len({req[k],receipt[k],gate[k]})!=1: errors.append('sample scope mismatch '+k)
if not any(x['outcome']=='FAIL' for x in receipt['results']) or gate['decision']!='BLOCK': errors.append('sample failure semantics mismatch')
if receipt['signature_ref']!='UNSIGNED_EXAMPLE_NOT_VALID' or gate['signature_ref']!='UNSIGNED_EXAMPLE_NOT_VALID': errors.append('sample must be explicitly unsigned')
if errors:
    print('FAIL:',*errors,sep='\n'); sys.exit(1)
print(f'PASS: {len(expected)} requirements, {len(tests)} acceptance cases, {len(rows)} feature mappings, JSON and Markdown link checks. Static checks only; no live deployment/test evidence.')
