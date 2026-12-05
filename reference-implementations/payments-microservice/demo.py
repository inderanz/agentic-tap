"""Run a synthetic outcome workflow; no model, remote tool, or production release."""
import argparse,json,secrets,time,uuid
from pathlib import Path
from cases import CASES,execute
from evidence import digest,sign,verify,consume

def prepare(mode='good',bank='reference-bank',tenant='demo',now=None):
    now=int(time.time()) if now is None else now
    base=Path(__file__).parent
    scope={'bank_id':bank,'tenant_id':tenant,'app_id':'payments-demo','job_id':uuid.uuid4().hex,'artifact_digest':digest((base/'payment.py').read_bytes()+b'\x00'+mode.encode()),'oracle_digest':digest((base/'cases.py').read_bytes()),'manifest_digest':digest(sorted(CASES)),'policy_version':'synthetic-v3','environment':'local'}
    keys={'local-approved-runner':secrets.token_bytes(32)}; gate_key=secrets.token_bytes(32)
    results=execute(mode); rid=uuid.uuid4().hex
    payload={'receipt_id':rid,'scope':scope,'runner_id':'local-approved-runner','attempt':1,'started_at':now,'finished_at':now,'results':results,'raw_digest':digest(results)}
    receipts=[sign(payload,keys['local-approved-runner'])]
    return dict(scope=scope,mandatory=set(CASES),runner_keys=keys,attempt_ledger=[1],now=now,raw_by_id={rid:results},receipts=receipts,gate_key=gate_key)

def run(mode='good'):
    ctx=prepare(mode); args={k:v for k,v in ctx.items() if k!='gate_key'}; errors=verify(**args); scope=ctx['scope']; now=ctx['now']; results=ctx['receipts'][0]['payload']['results']; ids=list(ctx['raw_by_id'])
    decision=sign({'decision_id':uuid.uuid4().hex,'scope':scope,'decision':'BLOCK' if errors else 'PASS','issued_at':now,'expires_at':now+300,'receipt_ids':ids},ctx['gate_key'])
    accepted=not errors and consume(decision,scope,ctx['gate_key'],now,set(),ids)
    return {'assessment_id':scope['job_id'],'artifact_digest':scope['artifact_digest'],'decision':'PASS' if accepted else 'BLOCK','assessment_complete':True,'risk_level':'HIGH','requirements_coverage':{'mandatory':len(CASES),'verified':sum(x['outcome']=='PASS' for x in results)},'findings':[{'type':'SEEDED_RULE_FAILURE','severity':'CRITICAL','criterion_id':x['case_id'],'evidence_ref':ids[0]} for x in results if x['outcome']!='PASS'],'next_action':'READY_FOR_EXISTING_GATE' if accepted else 'REMEDIATE_AND_RETEST','human_review_required':not accepted,'evidence_refs':ids}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=['good','duplicate','limit'],default='good');a=p.parse_args();out=run(a.mode);print(json.dumps(out,indent=2));raise SystemExit(0 if out['decision']=='PASS' else 1)
