# Datos declarativos de los sistemas natales

TDD v0.15.0 · 11/12/2026. [Diseño](../06e-homeworlds.md).

- `sol.json`, `axiom.json`, `kharos.json`, `thalassa.json`, `aetheris.json`, `litharis.json`: seis sistemas y todos sus cuerpos, recursos, instalaciones y NPC, sin estado temporal.
- `common.json`: catálogos de referencia y reglas comunes; selectores de componentes, estado inicial, bazar compartido. Los selectores se resolverán contra catálogos de producción, no son códigos SQL aprobados.
- `validation-summary.json`: recuentos derivados de los seis archivos.
- `validate-homeworlds.py`: validador de diseño, Python 3 estándar, solo lectura.

Desde raíz del repositorio:

```bash
python3 docs/technical/universe-generation/homeworlds/validate-homeworlds.py
```

Los códigos lógicos ASCII de sistema/cuerpo/instalación/NPC se generan una sola vez (p.ej. `sol/tierra`, `tierra.market`, `tierra.market.merchant`); los códigos locales se califican por sistema. No usar nombres públicos como claves, ni IDs autoincrementales. Los códigos de recursos coinciden con nombres de archivos del catálogo; los códigos de nave con catálogo existente; otras claves son alias declarativos que requieren mapeo final, no afirmación de códigos SQL fijados. JSON decimal como texto exacto, unidades enteras como números. Fase manual grados, convertir a radianes al persistir. `max_quantity` derivado, se valida frente a abundancia y tamaño; al crear remaining=max, revisión 1, ciclo de reset efectivo, reservas vacías. Stocks actuales no incluidos, se inicializan desde base. Identidad de NPC adicional es manual y retrato reutilizable; no confundir con procedencia del retrato al definir `is_procedural`. Talleres referencian plantillas comunes sin inventar el catálogo final. Naves en stock son cantidades por modelo, no instancias. Bazar es un único mercado con seis accesos.

No incluyen semillas privadas, datos secretos, IDs de BD, versiones/semillas visuales aún pendientes, misiones personales, DDL, ni reservas del grafo. No son seeds ejecutables. Validación de consistencia estática, no prueba de motor, simulación estadística ni equilibrio. Los valores físicos/manuales no son muestras de rangos procedurales; se conservan excepciones. En caso de divergencia de un recuento en conversación, usar recuentos recalculados de las asignaciones textuales aprobadas. No modificar asignaciones sin aprobación.
