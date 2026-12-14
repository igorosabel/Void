#!/usr/bin/env python3
"""Verify fixed reference bytes, source catalog and optional historical data. Read-only."""
import argparse,hashlib,json,sys,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DOCS=ROOT.parents[2]
def blob(data):return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check',action='store_true');p.parse_args()
    if not __debug__:raise SystemExit('Do not use python -O')
    catalog=ROOT/'components-v0.38.0.json'  # immutable original reference input
    assert blob(catalog.read_bytes())=='3def9a35d08afc9db92003b7053e17043109de68','unexpected component catalog; use original reference version'
    hist=DOCS/'technical/universe-generation/validation/balance/balance-results.json'
    if hist.exists():
        data=hist.read_bytes();assert blob(data)=='1f54ff68af714a074ef843b0ad2374b0fec3a562'
        original=json.loads(data);fixture=json.loads((ROOT/'economy-inputs.json').read_text())
        for s in fixture['systems']:
            h=next(x for x in original['systems'] if x['system']==s['system']);a={x['resource']:(x['price_sell'],x['duration_s'],x['mean_units_before_clipping']) for x in h['home_extraction']}
            assert a=={x[0]:tuple(x[1:]) for x in s['resources']}
            assert float(s['workshop_au'])==next(x['one_way_upper_bound_au'] for x in h['services'] if x['type']=='workshop')
        print('T05.8D input cross-check OK')
    else:print('Historical T05.8D absent; fixture-only verification')
    for name in ('economy','topology','workshops','engine'):
        out=subprocess.check_output([sys.executable,str(ROOT/(name+'.py'))])
        expected=(ROOT/(name+'-results.json')).read_bytes()
        if out!=expected:raise SystemExit(name+': fixed reference differs')
        print(name+' OK '+hashlib.sha256(out).hexdigest())
    print('R01.4–6 CHECK OK — isolated design references only')
if __name__=='__main__':main()
