#!/usr/bin/env python3
"""Independent acceptance/accounting models, not implementation tests."""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse, re
EXPECTED={'TESTENV':12,'UNIT':16,'DBINT':20,'RESTINT':24,'WSINT':30,'CONC':24,'REC':14,'SIM':32,'SECVAL':36,'UIVAL':36,'QAVAL':16,'E2E':28}

def models():
    states=('previsto','preparado','bloqueado','superado','fallido','no concluyente')
    combos=list(product(states,repeat=5))
    assert len(combos)==7776 and sum(all(x=='superado' for x in c) for c in combos)==1
    for p in range(1,10001):
        fee=p*2//100; seller=p-fee
        assert 0<=fee<=p and seller+fee==p
    assert (1000+600)+(5000-600)==6000 and (50-20)+20==50
    assert 2000+30*20==2600 and 1000-30==970
    for capacity in (0,1,5,10,25,100,250,500):
        nominal=capacity*7//10
        assert nominal*10<=capacity*7<(nominal+1)*10 and capacity-nominal>=0
    assert sum(EXPECTED.values())==288
    print('v0.44.0: 7776 estados puertas, 10000 importes bazar, comercio/extracción sintéticos, 8 ejemplos margen. No pruebas de aplicaciones.')

def ids(path,pattern):
    rows=re.findall(pattern,path.read_text(encoding='utf-8'),re.M)
    assert len(rows)==len(set(rows)),f'IDs duplicados: {path}'
    return rows

def docs(root):
    d=root/'docs'; t=d/'technical/testing'
    rows=ids(t/'validation-registry.md',r'^\| ([A-Z][A-Z0-9]*-\d\d) \|.*\| Aprobado / previsto \|$')
    assert len(rows)==288 and Counter(x.split('-')[0] for x in rows)==EXPECTED
    assert set(rows)=={f'{p}-{i:02}' for p,n in EXPECTED.items() for i in range(1,n+1)}
    perf=ids(d/'technical/performance/benchmark-registry.md',r'^\| ([A-Z][A-Z0-9]*-\d\d) \|')
    sec=ids(d/'technical/security/threat-register.md',r'^\| (SEC-\d{3}) \|')
    assert len(perf)==105 and set(sec)=={f'SEC-{i:03}' for i in range(1,23)}
    idx=(d/'technical/testing.md').read_text(encoding='utf-8')
    assert 'T13.1–12 aprobados (12/12)' in idx and 'siguiente T14' in idx
    assert '(testing/12-joint-validation-closure.md) | Aprobado |' in idx
    assert (t/'12-joint-validation-closure.md').is_file()
    assert 'TDD v0.44.0' in (d/'continuity.md').read_text(encoding='utf-8')
    print('Registro 288/288, 105 PERF, 22 SEC, T13 12/12 y checkpoint v0.44.0 OK')

if __name__=='__main__':
    if not __debug__: raise SystemExit('No ejecutar con python -O')
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--standalone',action='store_true');args=p.parse_args()
    models()
    if not args.standalone: docs(Path(__file__).resolve().parents[4])
