#!/usr/bin/env python3
"""Reproducir la referencia de diseño T08.10 y verificar bytes."""
from pathlib import Path
import subprocess
import sys
root = Path(__file__).resolve().parent
actual = subprocess.check_output([sys.executable, str(root / 'frontend_reference.py')], cwd=root)
if actual != (root / 'results.json').read_bytes():
    raise SystemExit('ERROR: resultados distintos de la referencia versionada')
print('T08.10 OK: 42 comprobaciones; 384 combinaciones de comandos, 120 permutaciones de cartera, 192 combinaciones PWA. Modelo reducido, no pruebas Angular.')
