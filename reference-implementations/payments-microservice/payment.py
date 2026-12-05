"""Synthetic application under test; integer cents, single synthetic account/day."""
from threading import Lock
class Payment:
    def __init__(self, mode='good'):
        if mode not in ('good','duplicate','limit'): raise ValueError('unknown mode')
        self.mode=mode; self.lock=Lock(); self.total=0; self.ledger=[]; self.seen={}
    def transfer(self,key,amount):
        with self.lock:
            if not isinstance(amount,int) or isinstance(amount,bool) or amount<=0: return 'REJECT'
            if key in self.seen:
                prior, outcome=self.seen[key]
                if prior!=amount:return 'CONFLICT'
                if self.mode!='duplicate':return outcome
            if self.mode!='limit' and self.total+amount>500000:return 'REJECT'
            self.total+=amount; self.ledger.append((key,amount)); self.seen[key]=(amount,'OK')
            return 'OK'
