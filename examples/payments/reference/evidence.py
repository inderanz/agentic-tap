"""Offline logical trust model. Not production authorisation; no external runner attestation."""
import hashlib,hmac,json

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def digest(x):return 'sha256:'+hashlib.sha256(x if isinstance(x,bytes) else canonical(x)).hexdigest()
def sign(payload,key):return {'payload':payload,'tag':hmac.new(key,canonical(payload),hashlib.sha256).hexdigest()}
def valid(envelope,key):
    try:return hmac.compare_digest(envelope['tag'],sign(envelope['payload'],key)['tag'])
    except (KeyError,TypeError,ValueError):return False

def verify(receipts,scope,mandatory,runner_keys,attempt_ledger,now,raw_by_id,*,cancelled=False,revoked=False,max_age=300):
    errors=[]; seen=set(); observed=set(); passed=set()
    if cancelled or revoked:errors.append('cancelled_or_revoked')
    if not mandatory or not receipts or not attempt_ledger:errors.append('empty_evidence_or_manifest')
    for env in receipts:
        try:
            p=env['payload']; rid=p['receipt_id']; attempt=p['attempt']; runner=p['runner_id']; results=p['results']
            if runner not in runner_keys or not valid(env,runner_keys.get(runner,b'')):errors.append('untrusted_runner_or_signature')
            if p['scope']!=scope:errors.append('scope_mismatch')
            if rid in seen or attempt in observed:errors.append('duplicate_receipt_or_attempt')
            seen.add(rid);observed.add(attempt)
            if not isinstance(attempt,int) or isinstance(attempt,bool) or not 1<=attempt<=3:errors.append('invalid_attempt')
            if not p['started_at']<=p['finished_at']<=now or now-p['finished_at']>max_age:errors.append('invalid_receipt_time')
            raw=raw_by_id.get(rid)
            if raw is None or digest(raw)!=p['raw_digest'] or raw!=results:errors.append('raw_evidence_mismatch')
            case_ids=set()
            for item in results:
                cid=item['case_id']; outcome=item['outcome']
                if cid in case_ids:errors.append('duplicate_case')
                case_ids.add(cid)
                if outcome!='PASS':errors.append('mandatory_or_unexpected_nonpass')
                if cid not in mandatory:errors.append('unexpected_case_requires_review')
                elif outcome=='PASS':passed.add(cid)
            if set(mandatory)-case_ids:errors.append('missing_case_in_attempt')
        except (KeyError,TypeError,ValueError):errors.append('malformed_receipt')
    if observed!=set(attempt_ledger) or set(attempt_ledger)!=set(range(1,len(attempt_ledger)+1)):errors.append('incomplete_attempt_history')
    if set(mandatory)-passed:errors.append('missing_mandatory_pass')
    return sorted(set(errors))

def consume(decision,scope,key,now,consumed,verified_receipt_ids,*,cancelled=False,revoked=False,max_ttl=300):
    try:
        p=decision['payload']; ids=p['receipt_ids']
        if not valid(decision,key) or p['scope']!=scope or p['decision']!='PASS':return False
        if cancelled or revoked or p['decision_id'] in consumed:return False
        if not p['issued_at']<=now<p['expires_at'] or not 0<p['expires_at']-p['issued_at']<=max_ttl:return False
        if not ids or len(ids)!=len(set(ids)) or set(ids)!=set(verified_receipt_ids):return False
        consumed.add(p['decision_id']);return True
    except (KeyError,TypeError,ValueError):return False
