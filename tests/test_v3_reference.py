import sys,unittest,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reference-implementations/payments-microservice'))
from demo import prepare,run
from evidence import verify,sign,consume,digest
class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self.c=prepare(now=1000);self.key=self.c.pop('gate_key');self.p=self.c['receipts'][0]['payload'];self.runner=self.c['runner_keys']['local-approved-runner']
    def resign(self):self.c['receipts'][0]=sign(self.p,self.runner)
    def check(self,error):self.assertIn(error,verify(**self.c))
    def gate(self):return {'decision_id':'d','scope':self.c['scope'],'decision':'PASS','issued_at':1000,'expires_at':1300,'receipt_ids':list(self.c['raw_by_id'])}
    def test_good(self):self.assertEqual(run()['decision'],'PASS');self.assertEqual(verify(**self.c),[])
    def test_duplicate_mutant(self):self.assertEqual(run('duplicate')['decision'],'BLOCK')
    def test_limit_mutant(self):self.assertEqual(run('limit')['decision'],'BLOCK')
    def test_unapproved_runner(self):self.p['runner_id']='unknown';self.resign();self.check('untrusted_runner_or_signature')
    def test_unexpected_fail(self):
        self.p['results'].append({'case_id':'new','outcome':'FAIL'});self.p['raw_digest']=digest(self.p['results']);self.resign();self.check('mandatory_or_unexpected_nonpass')
    def test_missing_attempt(self):self.p['attempt']=3;self.c['attempt_ledger']=[1,2,3];self.resign();self.check('incomplete_attempt_history')
    def test_excessive_ttl(self):
        p=self.gate();p['expires_at']=1000+365*86400;self.assertFalse(consume(sign(p,self.key),self.c['scope'],self.key,1000,set(),p['receipt_ids']))
    def test_tampered_signature(self):self.p['finished_at']=999;self.check('untrusted_runner_or_signature')
    def test_raw_tamper(self):self.c['raw_by_id'][self.p['receipt_id']]=[];self.check('raw_evidence_mismatch')
    def test_cross_bank(self):self.c['scope']=dict(self.c['scope'],bank_id='another');self.check('scope_mismatch')
    def test_stale(self):self.c['now']=1400;self.check('invalid_receipt_time')
    def test_missing_case(self):self.p['results'].pop();self.p['raw_digest']=digest(self.p['results']);self.resign();self.check('missing_case_in_attempt')
    def test_cancelled(self):self.c['cancelled']=True;self.check('cancelled_or_revoked')
    def test_revoked(self):self.c['revoked']=True;self.check('cancelled_or_revoked')
    def test_replay(self):
        p=self.gate();e=sign(p,self.key);seen=set();self.assertTrue(consume(e,self.c['scope'],self.key,1000,seen,p['receipt_ids']));self.assertFalse(consume(e,self.c['scope'],self.key,1000,seen,p['receipt_ids']))
    def test_empty_pass(self):
        p=self.gate();p['receipt_ids']=[];self.assertFalse(consume(sign(p,self.key),self.c['scope'],self.key,1000,set(),[]))
    def test_duplicate_case(self):self.p['results'].append(copy.deepcopy(self.p['results'][0]));self.p['raw_digest']=digest(self.p['results']);self.resign();self.check('duplicate_case')
if __name__=='__main__':unittest.main()
