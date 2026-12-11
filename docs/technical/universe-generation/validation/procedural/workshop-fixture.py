#!/usr/bin/env python3
"""Synthetic component pools only: validates T05.6 selection algorithm, not a component catalogue."""
import json, hashlib
from pathlib import Path
from collections import Counter
from simulate import RNG
LIMITS=[(3,8,2,5),(5,12,2,4),(8,16,1,3),(10,20,1,2),(12,25,1,2)]
WEIGHTS=[40,25,18,12,5]
# 19 artificial entries per tier; does not assert 95 production components.
POOLS={i:[f'fixture-{i}-{j:02}' for j in range(1,20)] for i in range(1,6)}
counts=Counter(); products=Counter(); stock=Counter(); coeffs=Counter()
for tier in range(1,6):
    for i in range(1000):
        seed=hashlib.sha256(f'workshop-fixture-{tier}-{i}'.encode()).digest()[:16].hex();rng=RNG(seed);scope='fixture.workshop';lo,hi,qlo,qhi=LIMITS[tier-1];n=rng.i(scope+'.count',lo,hi);pool={c:POOLS[c].copy() for c in range(1,tier+1)};selected=[]
        for j in range(n):
            s=f'{scope}.selection.{j}';cat=tier if j==0 else int(rng.w(s+'.category',{f'c{k}':WEIGHTS[k-1] for k,v in pool.items() if v})[1:]);item=rng.w(s+'.component',{k:1 for k in pool[cat]});pool[cat].remove(item);selected.append((cat,item));q=rng.i(scope+'.stock.'+item,qlo,qhi);assert qlo<=q<=qhi;stock[tier]+=q
        assert len({c for _,c in selected})==n and max(c for c,_ in selected)==tier and selected[0][0]==tier
        for k in range(1,6):
            for item in POOLS[k]:
                coef=rng.i(scope+'.coefficient.'+item,8000,12000);assert 8000<=coef<=12000;coeffs[tier]+=1
        counts[tier]+=1;products[tier]+=n
out={'purpose':'synthetic fixture; not a final catalogue','fixtures_per_tier':1000,'catalogues':dict(counts),'products':dict(products),'stock':dict(stock),'coefficient_rows':dict(coeffs)}
Path(__file__).with_name('workshop-fixture-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out));print('FIXTURE OK')
