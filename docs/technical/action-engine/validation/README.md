# Referencias de combate T06.7B–C

Integradas en TDD v0.18.0, aprobadas como especificaciones y referencias matemáticas, no implementación. Los paquetes originales se conservan byte a byte; sus README describen el estado de propuesta en el momento de creación, sustituido por esta aprobación.

- [Turnos, daños y huidas](combat-turns/README.md): 30 casos, 1680 combinaciones.
- [Pérdidas y botín](combat-outcomes/README.md): 26 casos, 20 secuencias exhaustivas, 60000+60000 sorteos, 250000 botines.

Desde raíz del repositorio:

```bash
python3 docs/technical/action-engine/validation/validate-combat.py
```

Python 3.10+, biblioteca estándar. Compara los bytes de los resultados sin escribir sobre los originales. No modifica las referencias T05. Los scripts no validan persistencia, concurrencia, seguridad, presencia ni balance del juego. RNG privado de producción pendiente.
