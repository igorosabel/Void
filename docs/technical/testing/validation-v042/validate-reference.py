#!/usr/bin/env python3
"""Independent arithmetic/serialised models, not implementation tests."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import argparse
import math
import re

EXPECTED = {'TESTENV':12,'UNIT':16,'DBINT':20,'RESTINT':24,'WSINT':30,'CONC':24,'REC':14,'SIM':32}

def check_models():
    n = 0
    for a,b,c,d in product((10,20,30), repeat=4):
        for t in (0,10,20,30,40):
            assert (t < max(min(a,b),min(c,d))) == ((t<a and t<b) or (t<c and t<d))
            n += 1
    assert n == 405
    for sequence in permutations((9,10,9007199254740992,9007199254740993)):
        current = 0
        for x in sequence: current = max(current, int(str(x)))
        assert current == 9007199254740993
    for captured,delta,ok in product(range(5),range(5),(False,True)):
        assert (ok and captured == captured+delta) == (ok and delta == 0)
    assert Counter((10,20,10,20,30,10,20,10,20,30)) == {10:4,20:4,30:2}
    assert Counter((10,20,10,30,10,20,10,20,10,10)) == {10:6,20:3,30:1}
    assert sum(2**i for i in range(5)) == 31
    n = 0
    for stock,a,b,order in product(range(41),range(1,41),range(1,41),(0,1)):
        requests = (a,b) if order==0 else (b,a)
        first = min(stock,requests[0]); second = min(stock-first,requests[1])
        assert first+second == min(stock,a+b) and 0<=first<=requests[0] and 0<=second<=requests[1]
        n+=1
    assert n==131200
    n=0
    for cap,o,r in product(range(21),repeat=3):
        for delivered in range(r+1):
            assert o+r==(o+delivered)+(r-delivered)
            assert max(0,cap-o-r)==max(0,cap-(o+delivered)-(r-delivered))
            n+=1
    assert n==101871
    for offset in range(-2,3):
        assert (offset<0) != (offset>=0)
        arrivals=[(100,1050),(100+offset,1051),(101,1052)]
        for ordering in permutations(arrivals): assert min(ordering)==min(arrivals)
    assert [10000 if x<0 else 10000-30 for x in (-1,0,1)]==[10000,9970,9970]
    key=f'ev1:presence:ttl:{2**32-1}:{2**63-1}:{2**63-1}:{2**63-1}:2026-12-14T12:05:00.000Z'
    assert len(key.encode('ascii'))==112<=128
    d2=[a*a+(b-c)**2 for a,b,c in product(range(18,25),range(-8,9),range(-8,9))]
    assert len(d2)==2023 and min(d2)==324 and max(d2)==832
    assert sum(100<=x*x+y*y<=900 for x,y in product(range(-30,31),repeat=2))==2516
    prices=[D(x) for x in ('350.20','418.46','303.06','418.46','387.53','444.49')]
    assert round(sum(prices)/6,2)==D('387.03')
    assert round((max(prices)/min(prices)-1)*100,2)==D('46.67')
    buy=math.ceil(1000*F(80,100)*F(120,100)*F(85,100)); sell=math.floor(1000*F(120,100)*F(80,100)*F(115,100))
    assert (buy,sell,sell-buy)==(816,1104,288)
    with localcontext() as ctx:
        ctx.prec=80
        for n,want_mean,want_pct in [(1000,'10.00','0.0000'),(2500,'25.00','0.0006'),(5000,'47.20','51.9092'),(6000,'49.69','91.6662'),(7500,'50.00','99.9139'),(10000,'50.00','100.0000')]:
            p=D('.99')**n; mass=D(0); weighted=D(0)
            for k in range(50):
                mass+=p; weighted+=k*p
                p=p*(n-k)/D(k+1)/99
            tail=1-mass; mean=weighted+50*tail
            assert D(0)<tail<1 and mean<50
            assert round(mean,2)==D(want_mean) and round(100*tail,4)==D(want_pct),(n,mean,tail)
    print('Modelos v0.42.0 OK: presencia405, revisiones24, invalidaciones50, reservas131200, capacidad101871, llegadas30, fronteras, TTL112, geometría2023/2516, economía, vestigios6. No pruebas de aplicaciones.')

def check_docs(root):
    docs=root/'docs'; testing=docs/'technical/testing'
    text=(testing/'validation-registry.md').read_text(encoding='utf-8')
    rows=re.findall(r'^\| ([A-Z]+-\d\d) \|.*\| Aprobado / previsto \|$',text,re.M)
    # v0.43.0: validate the historical families even when the live registry grows.
    rows=[x for x in rows if x.split('-')[0] in EXPECTED]
    assert len(rows)==len(set(rows))==172
    assert Counter(x.split('-')[0] for x in rows)==EXPECTED
    for prefix,n in EXPECTED.items(): assert {x for x in rows if x.startswith(prefix+'-')}=={f'{prefix}-{i:02}' for i in range(1,n+1)}
    idx=(docs/'technical/testing.md').read_text(encoding='utf-8')
    assert ('T13.1–8 aprobados (8/12)' in idx or 'T13.1–8 aprobados (8/12, 66,7 %)' in idx) and 'siguiente T13.9' in idx
    for name in ('06-websocket-integration.md','07-concurrency-recovery.md','08-simulations-balance.md'):
        assert f'(testing/{name}) | Aprobado |' in idx
        assert (testing/name).is_file()
    assert 'TDD v0.42.0' in (docs/'continuity.md').read_text(encoding='utf-8')
    print('Registro 172/172, T13 8/12, checkpoint v0.42.0 OK')

if __name__=='__main__':
    if not __debug__: raise SystemExit('No ejecutar con python -O')
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--standalone',action='store_true');args=parser.parse_args()
    check_models()
    if not args.standalone: check_docs(Path(__file__).resolve().parents[4])
