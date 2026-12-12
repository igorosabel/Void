#!/usr/bin/env python3
"""Reproduce the T07 model reference, not a production integration test."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
actual = subprocess.check_output([sys.executable, str(root / 'realtime_reference.py')])
expected = (root / 'results.json').read_bytes()
if actual != expected:
    raise SystemExit('ERROR: los resultados de T07 difieren de la referencia')
print('T07: referencia reproducida byte a byte')
print('VALIDACIÓN T07 OK (modelo reducido, sin BD ni sockets reales)')
