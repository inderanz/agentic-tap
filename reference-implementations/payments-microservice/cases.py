"""Independent synthetic oracle: expected results are fixed, never learned from app output."""
from concurrent.futures import ThreadPoolExecutor
from payment import Payment

def boundary(p):
    return p.transfer('a',500000)=='OK' and p.transfer('b',1)=='REJECT' and p.total==500000 and len(p.ledger)==1

def duplicate(p):
    return p.transfer('a',2500)=='OK' and p.transfer('a',2500)=='OK' and p.total==2500 and len(p.ledger)==1

def conflict(p):
    return p.transfer('a',2500)=='OK' and p.transfer('a',3000)=='CONFLICT' and p.total==2500

def concurrent(p):
    with ThreadPoolExecutor(max_workers=2) as pool:
        results=list(pool.map(lambda k:p.transfer(k,300000),['a','b']))
    return sorted(results)==['OK','REJECT'] and p.total==300000 and sum(a for _,a in p.ledger)==300000

def invalid(p):
    return all(p.transfer(str(i),a)=='REJECT' for i,a in enumerate([0,-1,True,1.5])) and p.total==0

CASES={'PAY-01-boundary':boundary,'PAY-02-duplicate':duplicate,'PAY-02-conflict':conflict,'PAY-03-concurrent':concurrent,'PAY-04-invalid':invalid}
def execute(mode):
    return [{'case_id':k,'outcome':'PASS' if f(Payment(mode)) else 'FAIL'} for k,f in CASES.items()]
