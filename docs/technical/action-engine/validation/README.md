# Referencias del motor temporal T06

Integradas en TDD v0.18.0, aprobadas como especificaciones y referencias matemáticas, no implementación. Los paquetes originales se conservan byte a byte; sus README describen el estado de propuesta en el momento de creación, sustituido por esta aprobación.

- [Turnos, daños y huidas](combat-turns/README.md): 30 casos, 1680 combinaciones.
- [Pérdidas y botín](combat-outcomes/README.md): 26 casos, 20 secuencias exhaustivas, 60000+60000 sorteos, 250000 botines.

Desde raíz del repositorio:

```bash
python3 docs/technical/action-engine/validation/validate-combat.py
```

Python 3.10+, biblioteca estándar. Compara los bytes de los resultados sin escribir sobre los originales. No modifica las referencias T05. Los scripts no validan persistencia, concurrencia, seguridad, presencia ni balance del juego. RNG privado v1 definido y contrastado por referencia; integración de producción pendiente.

## Referencia T06.10, integrada v0.19.0

[Temporal y RNG](temporal/README.md): 23 casos, 4096 combinaciones de reservas, 38 tiradas/48 palabras HMAC. Archivos originales intactos. Ejecutar desde raíz:

```bash
python3 docs/technical/action-engine/validation/validate-temporal.py
```

Python 3.10+ y PHP CLI 64 bits. Reproduce combate y temporal, compara JSON byte a byte y verifica vectores en PHP. No prueba BD, OFW, concurrencia ni seguridad. No usar la clave pública de los vectores en producción.
