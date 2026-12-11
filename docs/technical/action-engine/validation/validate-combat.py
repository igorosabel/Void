#!/usr/bin/env python3
"""Reproducir ambos paquetes históricos sin modificar referencias."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for folder, script in [('combat-turns', 'combat_reference.py'), ('combat-outcomes', 'outcomes_reference.py')]:
    p = ROOT / folder
    result = subprocess.run([sys.executable, str(p / script)], cwd=p, check=True, stdout=subprocess.PIPE).stdout
    if result != (p / 'results.json').read_bytes():
        raise SystemExit(f'ERROR: {folder}: resultado distinto de la referencia')
    print(f'{folder}: referencia reproducida byte a byte')
print('VALIDACIÓN DE COMBATE OK (referencias matemáticas, sin BD)')
