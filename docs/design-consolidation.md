# R01 — Recuperación, consolidación y cierre de especificaciones

**Checkpoint 13 de diciembre de 2026 · TDD 0.38.0 · recuperación GDD 0.33.1 parcial.** Bloque extraordinario transversal: no decimosexto bloque técnico ni ampliación del alcance v1. El usuario aprueba el plan y R01.1–3 (3/9). Interrumpe temporalmente T13 después de T13.1–2 aprobados y T13.3 presentado sin aprobación expresa. Próximo R01.4. Las versiones son checkpoints documentales, no releases de software. GDD 0.33.1 indica avance parcial sobre 0.33.0 parcial; no declara cierre íntegro.

[Continuidad](continuity.md) · [GDD](void-universe-gdd.md) · [TDD](technical-design.md) · [T13](technical/testing.md).

| Apartado | Estado | Alcance |
|---|---|---|
| [R01.1 Naves y razas](consolidation/01-ships-races.md) | Aprobado | 36 perfiles, 5 Nul, 16 modificadores |
| [R01.2 Componentes](consolidation/02-components.md) | Aprobado | 93, precios, nombres, 58 WebP pendientes |
| [R01.3 Navegación y recuperación](consolidation/03-navigation-recovery.md) | Aprobado | Autonomía, cuantización, rescate, emergencia |
| R01.4 Economía, extracción y equilibrio | Siguiente | Cantidad RES-03, precios/versionado, misiones, recuperación/abuso, balance |
| R01.5 Generación procedural | Pendiente | Topología opcional, ámbitos RNG, serialización, catálogo, validación |
| R01.6 Consistencia del motor | Pendiente | Locks, causalidad, identidades, correlaciones, transiciones, idempotencia/JSON |
| R01.7 Interfaz | Pendiente | T09.1–5 tokens/componentes/fabricantes/landing/responsive |
| R01.8 Contenido y arte | Pendiente | NPC, misiones, progresión, vestigios, fase gráfica C |
| R01.9 Auditoría final | Pendiente | Consolidar 119 IDs y GDD/TDD, contradicciones, estados, cobertura |

Pausas después de 3/6/9, antes si crece el volumen. Diferenciar recuperación fiel, reconstrucción aprobada, decisión nueva aprobada y pendiente real. No atribuir nuevas tablas al chat perdido; no sustituir histórico por estimación. Se mantienen los 119 IDs originales y precisiones posteriores; actualizar filas vigentes en R01.9. T13.3 propone técnicas de pruebas, no se da por aprobado por el hecho de documentarlo. No iniciar desarrollo hasta T15 aprobado.

## Catálogos estructurados

- [Naves](catalogs/ship-stats.json): 36 perfiles finales, seis perfiles clase y factores de fabricante explicativos, cinco estadísticas Nul; no aplicar duplicados.
- [Componentes](catalogs/components.json): 93 modelos, 10 tipos, 19 familias, diez componentes I; nombres/códigos aprobados, tipos/clases/variantes lógicos y rutas no bélicas planificadas, no IDs físicos.
- [Razas](catalogs/race-modifiers.json): 12 códigos, 16 entradas (7 recuperadas y 9 reconstruidas).
- [Validación](consolidation/validation/README.md): resultados matemáticos reproducibles, 7128 combinaciones, 7 escenarios Specter, 6 cotas iniciales por cada combustible. No implementación ni pruebas integradas.

## Pendientes que no se deben perder

Bloque 16 resto de precios/versionado/parametrización, extracción, misiones, progresión, recuperación y balance; 58 ilustraciones fase C (35 bélicas ya publicadas, 330 gráficos actuales). T05 topología y ámbitos RNG/canonicalización/catálogos, autonomía combinada y liveness de rescate/suministro; T06 orden de locks/dependencias/identidades/correlaciones/transiciones, JSON estricto y petición canónica, control de concurrencia, publicación de reglas. R01.3 deja riesgos explícitos de alternativas remotas, saldo comprometido, rutas de emergencia e ingresos suficientes a cerrar en R01.4/6, no promesa de bloqueo imposible. T07 presencia/autorización y recuperación Outbox, T08 navegador/PWA, T09.1–5 recuperación parcial, 50 vestigios revisión editorial, T11 seguridad/privacidad/cierre cuenta/FK/retención, términos versionados y páginas /terms /privacy, revisión jurídica, recuperación y registro independiente; T13 pruebas, T14 Plesk, FPM/cgroups, HTTPS/CSP/secretos, backup/restauración y operación; T15 planificación de cinco proyectos, landing pública primer hito. Diseño aprobado no es evidencia de implementación. No modificar contratos previos por suposición.

## Magnitudes

15/15 funcionales aprobados (recuperación parcial), T01–12 12/15 (80 %), T13 2/12 (16,7 %, T13.3 presentado), R01 3/9 (33,3 %). 213 tablas, 2186 columnas, 378 REST (210 juego, 168 admin), 119 reglas históricas, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 22 amenazas SEC (7 críticas/15 altas diseñadas), 15 middlewares, 5 familias de claves, 28 rutas reauth, 330 gráficos (325 WebP/5 PNG), 58 WebP pendientes, 18 sugerencias OFW10 (S18 nueva propuesta aceptada para backlog, no implementación), 5 sugerencias plugin WS (S01–04 publicadas 2.1.0, S05 aplazada), investigación backpressure sin ID, 18 índices candidatos, 105 escenarios rendimiento previstos (0 en ApiVoid), 12 TESTENV aprobados y 16 UNIT propuestos (28 previstos, 0 ejecutados en juego). No nuevas tablas/columnas/endpoints/IDs de cálculo ni dependencias. Próxima pausa R01.6; mantener T13.4–12/T14/T15 intactos.
