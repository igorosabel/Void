#!/usr/bin/env python3
"""Independent design arithmetic and publication metadata checks. No ApiVoid."""
import collections, hashlib, itertools, json, re, sys
from fractions import Fraction as F
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
DOCS = ROOT/'docs'

def check():
    prices = [1,49,50,1234,10000]
    assert [p*2//100 for p in prices] == [0,0,1,24,200]
    assert (2**63-1)*2//100 == 184467440737095516
    assert [10*x < 100*10**6 for x in [0,9999999,10000000,10000001,100000000]] == [True,True,False,False,False]
    assert int(7*F(125,100)*F(120,100)*F(110,100)) == 11
    assert int(int(int(7*F(125,100))*F(120,100))*F(110,100)) == 9
    assert [100<=x*x+y*y<=900 for x,y in [(9,0),(6,8),(30,0),(30,1)]] == [False,True,True,False]
    assert (max(0,12-4-5),max(0,12-4),max(0,12-9)) == (3,8,3)
    from math import ceil, floor
    assert ceil(45*F(120,100)*(1-F(11,100))) == 49
    assert floor(45*F(80,100)*(1+F(11,100))) == 39
    def sha(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
    items=[('goodId',12),('quantity','100'),('revision','16')]
    assert len({sha(dict(p)) for p in itertools.permutations(items)}) == 1
    assert sha(dict(items)) != sha(dict(items,quantity='101'))
    assert sha({'items':[1,2]}) != sha({'items':[2,1]})
    assert sha({'id':None}) != sha({})
    def strict(pairs):
        out={}
        for k,v in pairs:
            if k in out: raise ValueError('duplicate key')
            out[k]=v
        return out
    for s in ['{"quantity":"100","quantity":"500"}',r'{"quantity":"100","\u0071uantity":"500"}','{"x":{"a":1,"a":2}}']:
        try: json.loads(s,object_pairs_hook=strict)
        except ValueError: pass
        else: raise AssertionError('duplicate accepted')
    print('Reference arithmetic/canonical examples OK (not a general PHP parser test)')

def repo():
    c=json.loads((DOCS/'catalogs/components.json').read_text())
    a=json.loads((DOCS/'catalogs/equipment-art-phase-c.json').read_text())
    original=(DOCS/'consolidation/validation/r01-4-6/components-v0.38.0.json').read_bytes()
    assert hashlib.sha1(f'blob {len(original)}\0'.encode()+original).hexdigest()=='3def9a35d08afc9db92003b7053e17043109de68'
    old=json.loads(original)
    ix={x['code']:x for x in c['components']};before={x['code']:x for x in old['components']}
    assert len(ix)==len(before)==len(c['components'])==93 and ix.keys()==before.keys()
    cells=[x for s in a['sheets'] for x in s['cells']]; codes={x['code'] for x in cells}
    assert len(cells)==len(codes)==len({x['path'] for x in cells})==58 and len(a['sheets'])==12
    assert a['status']=='published' and a['pending_assets']==0 and a['existing_assets']==a['target_assets']==388 and a['baseline_assets']==330 and a['published_phase_assets']==58
    assert all(s['status']=='published' for s in a['sheets'])
    assert collections.Counter(x['component_type_code'] for x in (ix[k] for k in codes))=={'pulse_engine':15,'warp_engine':18,'veltrio_tank':5,'astralio_tank':5,'storage':5,'mineral_extractor':5,'gas_extractor':5}
    for x in cells:
        k=x['code'];m=ix[k];p=ROOT/x['path'];assert m['tier']==x['tier'] and m['art_status']=='published' and m['image_path']==x['path'] and m['planned_image_path'] is None
        assert before[k]['planned_image_path']==x['path'] and before[k]['art_status']=='pending'
        assert p.is_file() and p.stat().st_size>0, str(p)
    for k in ix:
        if k not in codes: assert ix[k]==before[k]
    restored=json.loads(json.dumps(c));restored['type_codes_note']=old['type_codes_note']
    for x in restored['components']:
        if x['code'] in codes:
            for k in ('art_status','image_path','planned_image_path'):x[k]=before[x['code']][k]
    assert restored==old,'Business catalog changed'
    registry=(DOCS/'technical/testing/validation-registry.md').read_text();rows=re.findall(r'^\| ((?:TESTENV|UNIT|DBINT|RESTINT)-\d\d) \|.*\| Aprobado / previsto \|$',registry,re.M)
    assert len(rows)==len(set(rows))==72 and collections.Counter(x.split('-')[0] for x in rows)=={'TESTENV':12,'UNIT':16,'DBINT':20,'RESTINT':24}
    rules=re.findall(r'^\| ([A-Z]+-\d\d) \| ([^|]+) \|',(DOCS/'technical/calculation-rules-current.md').read_text(),re.M)
    assert len(rules)==len({x[0] for x in rules})==119 and len({x[0].split('-')[0] for x in rules})==16
    assert collections.Counter(s.strip() for _,s in rules)=={'A':65,'A/D':38,'D':9,'D/E':5,'E':2}
    print('Catalog metadata 93/93, phase C 58/12, rules 119/16, T13 72/72 OK; no production tests')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Do not use python -O')
    check()
    if '--standalone' not in sys.argv:repo()
