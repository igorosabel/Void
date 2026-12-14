"""Isolated model tests: no database, no actual PHP or concurrency."""
import hashlib,itertools,json

def canonical(value):
    # For the typed canonical domain, not an arbitrary HTTP body.
    def validate(v):
        if isinstance(v,dict):
            for k,x in v.items():
                assert isinstance(k,str) and k.isascii()
                validate(x)
        elif isinstance(v,list):
            for x in v:validate(x)
        elif isinstance(v,str):v.encode('utf-8','strict')
        elif v is None or type(v) in (int,bool):pass
        else:raise ValueError('unsupported canonical value')
    validate(value)
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')

def strict_load(s):
    def pairs(xs):
        d={}
        for k,v in xs:
            if k in d:raise ValueError('duplicate key')
            d[k]=v
        return d
    def reject(s):raise ValueError('not canonical number')
    v=json.loads(s,object_pairs_hook=pairs,parse_float=reject,parse_constant=reject)
    canonical(v)
    return v

def main():
    count=0
    for stock,a,b in itertools.product(range(40),repeat=3):
        for x,y in ((a,b),(b,a)):
            r1=min(stock,x);r2=min(stock-r1,y)
            assert r1>=0 and r2>=0 and r1+r2<=stock
            assert stock-r1-r2>=0 and r1+r2==min(stock,a+b)
            count+=1
    obj={'contract':'v1','action':'example','path':{'id':'9007199254740993'},'query':{},'body':{'amount':'15.000000'}}
    digest=hashlib.sha256(canonical(obj)).hexdigest()
    hashes={hashlib.sha256(canonical(dict(p))).hexdigest() for p in itertools.permutations(obj.items())}
    assert hashes=={digest}
    invalid=['{"x":1,"x":2}',r'{"quantity":1,"\u0071uantity":2}','{"a":{"x":1,"x":2}}','{"x":NaN}','{"x":1.25}',r'{"x":"\ud800"}']
    for s in invalid:
        try:strict_load(s)
        except (ValueError,UnicodeError,AssertionError):pass
        else:raise AssertionError(s)
    targets=[(4,0,57),(4,0,24),(10,0,2),(3,1,7)]
    assert len({tuple(sorted(p)) for p in itertools.permutations(targets)})==1
    assert canonical([1,2])!=canonical([2,1])
    assert canonical({'x':None})!=canonical({})
    assert canonical({})!=canonical([])
    maxid=2**63-1;dt='2026-12-14T12:06:00.000Z'
    keys=[f'ev1:trade:{maxid}:{dt}',f'ev1:bazaar:{maxid}:{dt}',f'ev1:mission:{maxid}:{dt}',f'ev1:nul:{maxid}:{maxid}',f'ev1:resource:{maxid}:2026-12-14',f'ev1:market:{maxid}:2026-12-14',f'ev1:epoch:{maxid}:{maxid}']
    assert all(len(k.encode('ascii'))<=128 for k in keys)
    effect='m1:'+hashlib.sha256(canonical(['operation',str(maxid),'extraction','inventory'])).hexdigest()
    assert len(effect)==67
    return {'reservation_cases':count,'canonical_permutations':120,'lock_permutations':24,'invalid_json_cases':len(invalid),'canonical_example':canonical(obj).decode(),'sha256':digest,'longest_event_key_sample':max(map(len,keys)),'hashed_effect_length':len(effect)}
if __name__=='__main__':print(json.dumps(main(),sort_keys=True,indent=2))
