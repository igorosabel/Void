#!/usr/bin/env python3
"""Reproducir referencias fijas sin sobrescribirlas. Solo diseño T05."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
RNG_DIGEST = '9af896c1e61440613660d56057d7bf26e3127fe414f8a5fbdbec8ca2c4d4892b'

def check(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def run(command, cwd):
    return subprocess.check_output(command, cwd=cwd, stderr=None)

def same(generated, reference):
    check(generated.read_bytes() == reference.read_bytes(), 'Diferencia: ' + str(reference))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true', help='Omitir simulación de 8000 sistemas')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    check(not sys.flags.optimize and args.workers >= 1, 'No usar -O; workers >= 1')
    for name, digest in json.loads((ROOT/'reference-manifest.json').read_text()).items():
        p = ROOT/name
        check(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == digest, 'Referencia alterada: '+name)
    check(shutil.which('php') is not None, 'PHP CLI requerido')
    print('Integridad de referencias OK', flush=True)
    with tempfile.TemporaryDirectory(prefix='void-t05-validation-') as tmp:
        p=Path(tmp); v=p/'validation'; shutil.copytree(ROOT,v,ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copytree(ROOT.parent/'homeworlds',p/'homeworlds')
        for f in ('resource-gas-compatibilities.csv','resource-mineral-compatibilities.csv'):
            shutil.copyfile(ROOT.parent/f,p/f)
        print(run([sys.executable,'validate-homeworlds.py'],p/'homeworlds').decode(), end='', flush=True)
        run([sys.executable,'void-topology-validation.py'],v/'topology')
        same(v/'topology/void-topology-proposal.json',ROOT/'topology/void-topology-proposal.json')
        same(ROOT/'topology/void-topology-proposal.json',ROOT/'procedural/topology.json')
        print('Topología OK',flush=True)
        py=run([sys.executable,'void_rng.py'],v/'rng'); php=run(['php','void_rng.php'],v/'rng')
        check(py==php and hashlib.sha256(py).hexdigest()==RNG_DIGEST,'Vectores RNG distintos')
        print('RNG Python/PHP OK',flush=True)
        same(ROOT/'rng/void_rng.py',ROOT/'procedural/void_rng.py')
        run([sys.executable,'analyze.py','--homeworlds',str(p/'homeworlds'),'--output','balance-results.json'],v/'balance')
        same(v/'balance/balance-results.json',ROOT/'balance/balance-results.json')
        print('Equilibrio natal OK',flush=True)
        run([sys.executable,'workshop-fixture.py'],v/'procedural')
        same(v/'procedural/workshop-fixture-results.json',ROOT/'procedural/workshop-fixture-results.json')
        print('Talleres sintéticos OK',flush=True)
        if args.quick:
            print('Simulación completa OMITIDA (--quick)',flush=True)
        else:
            print('Simulación procedural: 8000 sistemas',flush=True)
            run([sys.executable,'simulate.py','--per-band','2000','--workers',str(args.workers)],v/'procedural')
            for f in ('simulation-results.json','sample-systems.json'):
                same(v/'procedural'/f, ROOT/'procedural'/f)
            print('Simulación procedural OK',flush=True)
    print('VALIDACIÓN T05 '+('RÁPIDA' if args.quick else 'COMPLETA')+' OK (referencias de diseño, sin BD)')

if __name__=='__main__':
    main()
