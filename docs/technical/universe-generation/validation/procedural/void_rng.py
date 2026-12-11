#!/usr/bin/env python3
"""T05.8B reference, not production code. No external dependencies."""
import hashlib, hmac, re, math, json, sys
from pathlib import Path
M=1<<32
MIN64=-(1<<63); MAX64=(1<<63)-1
SCOPE=re.compile(r'(?:[A-Za-z][A-Za-z0-9_-]*|0|[1-9][0-9]*)(?:\.(?:[A-Za-z][A-Za-z0-9_-]*|0|[1-9][0-9]*))*',re.ASCII)
CODE=re.compile(r'[A-Za-z][A-Za-z0-9_-]*',re.ASCII)
HOMES={'humans':(0,0),'nexari':(400,0),'varkhan':(680,460),'aqualis':(480,800),'elyth':(-60,800),'kryon':(-260,460)}
def coord(s):
    if not isinstance(s,str) or not re.fullmatch(r'0|-?[1-9][0-9]*',s,re.ASCII) or not MIN64<=int(s)<=MAX64: raise ValueError('coordinate')
    return int(s)
def key(s,n):
    if not isinstance(s,str) or not re.fullmatch('[0-9a-f]{%d}'%(n*2),s): raise ValueError('key')
    return bytes.fromhex(s)
def node_seed(master,x,y):
    coord(x);coord(y)
    return hmac.digest(key(master,32),f'void-node-v1|{x}|{y}'.encode('ascii'),'sha256')[:16].hex()
def raw(seed,scope,counter):
    if not isinstance(scope,str) or len(scope)>256 or not SCOPE.fullmatch(scope): raise ValueError('scope')
    if type(counter) is not int or not 0<=counter<M: raise ValueError('counter')
    return int.from_bytes(hmac.digest(key(seed,16),f'void-rng-v1|{scope}|{counter}'.encode('ascii'),'sha256')[:4],'big')
def below(seed,scope,n):
    if type(n) is not int or not 1<=n<=M: raise ValueError('bound')
    limit=M-M%n
    for counter in range(M):
        x=raw(seed,scope,counter)
        if x<limit:return {'value':x%n,'counter':counter,'raw':x}
    raise RuntimeError('counter exhausted')
def integer(seed,scope,lo,hi):
    if type(lo) is not int or type(hi) is not int or not MIN64<=lo<=hi<=MAX64 or hi-lo>=M: raise ValueError('interval')
    return lo+below(seed,scope,hi-lo+1)['value']
def weighted(seed,scope,entries):
    seen=set();total=0
    for c,w in entries:
        if not isinstance(c,str) or not CODE.fullmatch(c) or c in seen or type(w) is not int or not 0<=w<=M: raise ValueError('weights')
        seen.add(c);total+=w
        if total>M:raise ValueError('sum')
    if not total:raise ValueError('sum')
    r=below(seed,scope,total)['value']
    for c,w in sorted(entries):
        if r<w:return c
        r-=w
    raise AssertionError('unreachable')
def shuffle(seed,scope,items):
    key(seed,16)
    if not isinstance(scope,str) or len(scope)>256 or not SCOPE.fullmatch(scope):raise ValueError('scope')
    if len(set(items))!=len(items) or any(not isinstance(c,str) or not CODE.fullmatch(c) for c in items):raise ValueError('items')
    a=sorted(items)
    for i in range(len(a)-1,0,-1):
        j=below(seed,f'{scope}.{i}',i+1)['value'];a[i],a[j]=a[j],a[i]
    return a
def decimal_weights(entries):
    if not entries: raise ValueError('entries')
    seen=set(); products={}; counts=[]
    for c,factors in entries:
        if not isinstance(c,str) or not CODE.fullmatch(c) or c in seen or not 1<=len(factors)<=4:raise ValueError('factors')
        seen.add(c);counts.append(len(factors));p=1
        for f in factors:
            if not isinstance(f,str) or not re.fullmatch(r'(?:0|[1-9][0-9]{0,5})(?:\.[0-9]{1,6})?',f,re.ASCII):raise ValueError('decimal')
            a,_,b=f.partition('.');p*=int(a)*10**6+int(b.ljust(6,'0'))
        products[c]=(p,len(factors))
    nums={c:p*10**(6*(max(counts)-n)) for c,(p,n) in products.items()}
    divisor=math.gcd(*nums.values())
    if divisor==0:raise ValueError('sum')
    result={c:p//divisor for c,p in sorted(nums.items())}
    if sum(result.values())>M:raise ValueError('sum')
    return result

def influence(x,y,smoothing=60000,exponent=2):
    x,y=coord(x),coord(y)
    if type(smoothing) is not int or not 1<=smoothing<=10**9 or type(exponent) is not int or not 1<=exponent<=4:raise ValueError('profile')
    d={c:math.isqrt(((x-hx)**2+(y-hy)**2)*10**6)+smoothing for c,(hx,hy) in HOMES.items()}
    a=min(d.values())**exponent;scale=10**6
    return {c:max(1,(2*scale*a+v**exponent)//(2*v**exponent)) for c,v in sorted(d.items())}
def evaluate(v):
    seed=v.get('seed');scope=v.get('scope');op=v['op']
    if op=='node':return node_seed(v['master'],v['x'],v['y'])
    if op=='raw':return raw(seed,scope,v['counter'])
    if op=='below':return below(seed,scope,v['n'])
    if op=='int':return str(integer(seed,scope,coord(v['lo']),coord(v['hi'])))
    if op=='weighted':return weighted(seed,scope,v['entries'])
    if op=='shuffle':return shuffle(seed,scope,v['items'])
    if op=='decimal_weights':return decimal_weights(v['entries'])
    if op=='influence':return influence(v['x'],v['y'],v.get('smoothing',60000),v.get('exponent',2))
    raise ValueError('op')
def run(path):
    data=json.loads(Path(path).read_text());results=[]
    for v in data['vectors']:
        try: result=evaluate(v)
        except (ValueError,TypeError,OverflowError):result={'error':True}
        if result!=v['expected']:raise AssertionError((v['name'],result,v['expected']))
        results.append(result)
    print(json.dumps(results,separators=(',',':'),ensure_ascii=False))
if __name__=='__main__':run(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('vectors.json'))
