"""Offline specification model only. No cryptographic or storage verification.
Never deploy or treat this as bank release authorisation. A trusted verifier must
supply independently established receipt validity, expected scope and manifest.
"""
from datetime import datetime, timezone

def ts(s):
    return datetime.fromisoformat(s.replace('Z','+00:00'))

def check_receipts(receipts, expected, mandatory, now, valid_ids, max_age=300, cancelled=False):
    errors=[]; seen=set(); attempts=set(); passed=set()
    if cancelled: errors.append('cancelled')
    if not receipts: errors.append('no_receipts')
    if not mandatory: errors.append('empty_manifest')
    for rec in receipts:
        rid=rec.get('evidence_id')
        if rid in seen: errors.append('duplicate_receipt')
        seen.add(rid)
        if rid not in valid_ids: errors.append('unverified_signature_or_digest')
        if any(rec.get(k)!=v for k,v in expected.items()): errors.append('scope_mismatch')
        try:
            start,end=ts(rec['started_at']),ts(rec['finished_at'])
            if start>end or end>now or (now-end).total_seconds()>max_age: errors.append('receipt_time_invalid')
        except (KeyError,ValueError,TypeError): errors.append('receipt_time_invalid')
        case_ids=set()
        for result in rec.get('results',[]):
            cid=result['case_id']; attempt=(cid,rec.get('attempt'))
            if cid in case_ids or attempt in attempts: errors.append('duplicate_case_attempt')
            case_ids.add(cid); attempts.add(attempt)
            if cid not in mandatory: continue
            if set(result['criterion_ids'])!=set(mandatory[cid]): errors.append('criterion_mismatch')
            if result['outcome']!='PASS': errors.append('mandatory_nonpass')
            else: passed.add(cid)
    if set(mandatory)-passed: errors.append('missing_pass')
    return sorted(set(errors))

def check_decision(decision, expected, now, verified_evidence, verified_decision=False, cancelled=False):
    errors=[]
    if cancelled: errors.append('cancelled')
    if not verified_decision: errors.append('unverified_decision_signature')
    if any(decision.get(k)!=v for k,v in expected.items()): errors.append('scope_mismatch')
    try:
        issued,expiry=ts(decision['issued_at']),ts(decision['expires_at'])
        if not issued<=now<expiry or issued>=expiry: errors.append('decision_time_invalid')
    except (KeyError,ValueError,TypeError): errors.append('decision_time_invalid')
    if decision.get('decision')=='PASS':
        ids=decision.get('evidence_ids',[])
        if not ids or len(set(ids))!=len(ids) or not set(ids)<=set(verified_evidence): errors.append('invalid_pass_evidence')
    return sorted(set(errors))
