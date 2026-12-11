#!/usr/bin/env python3
"""Reproducir referencias de T06 sin modificar los resultados originales."""
from pathlib import Path
import subprocess
import sys
root = Path(__file__).resolve().parent
subprocess.run([sys.executable, str(root / 'validate-combat.py')], check=True)
p = root / 'temporal'
result = subprocess.run([sys.executable, str(p / 'temporal_reference.py')], cwd=p, check=True, stdout=subprocess.PIPE).stdout
if result != (p / 'results.json').read_bytes():
    raise SystemExit('ERROR: temporal: resultado distinto de la referencia')
print('temporal: referencia reproducida byte a byte', flush=True)
subprocess.run(['php', str(p / 'verify_vectors.php')], cwd=p, check=True)
print('VALIDACIÓN T06 OK (referencias matemáticas, sin BD)')
