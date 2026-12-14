# T13 — Pruebas, integración y calidad

**TDD 0.38.0 · 13 de diciembre de 2026 · T13.1–2 aprobados; T13.3 presentado, pendiente de confirmación expresa.** Interrupción acordada R01 para recuperación documental, retomar T13.4 una vez recuperado diseño y aprobada T13.3. [TDD](../technical-design.md) · [R01](../design-consolidation.md) · [Rendimiento T12](performance.md) · [Registro SEC](security/threat-register.md).

| Apartado | Estado |
|---|---|
| [T13.1 Estrategia general y trazabilidad](testing/01-testing-strategy.md) | Aprobado |
| [T13.2 Entornos, herramientas, fixtures y datos](testing/02-environments-fixtures.md) | Aprobado |
| [T13.3 Pruebas unitarias, fórmulas y reglas](testing/03-unit-calculation-tests.md) | Presentado, no aprobado expresamente |
| T13.4 Integración MariaDB, ORM y migraciones | Pendiente |
| T13.5 Contratos REST, OpenAPI y clientes Angular | Pendiente |
| T13.6 WS, AsyncAPI, presencia y Outbox | Pendiente |
| T13.7 Motor temporal, concurrencia y recuperación | Pendiente |
| T13.8 Simulación procedural, economía y equilibrio | Pendiente |
| T13.9 Seguridad, privacidad y prevención de abusos | Pendiente |
| T13.10 Angular, Void UI, navegadores, PWA y UX | Pendiente |
| T13.11 Calidad de código, cobertura y GitHub Actions | Pendiente |
| T13.12 Validación conjunta, rendimiento, criterios de aceptación y cierre | Pendiente |

[Registro de escenarios](testing/validation-registry.md): 12 TESTENV aprobados; 16 UNIT candidatos. 0 ejecutados en las aplicaciones. No sumar a 105 escenarios de rendimiento ni al registro SEC. Las referencias matemáticas de R01 son evidencia de diseño separada. No nuevas dependencias, DDL, código de producción ni sexto repositorio. Pausas T13 previstas cada tres apartados, ajustadas por R01.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

R01.1–6 aprobados, siguiente R01.7; T13 permanece interrumpido, 2/12 aprobados, T13.3 propuesta pendiente. [Nuevas referencias](../consolidation/validation/r01-4-6/README.md) economía/planificador/taller/engine reproducidas; no nuevas IDs de escenario, no sumar a105 PERF ni28 T13, cero ejecutadas contra juego. T13.4/5/6/7/8/9 deberán contrastar locks, canonicalización, Outbox, recovery, economía/privacidad reales y vectores históricos. Mantener T13.10–12/T14/T15.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01 9/9 cerrado; fase gráfica C inmediata, después retomar T13.3 propuesta preservada; T13.1–2 aprobados, no aprobar T13.3 implícitamente. [119 reglas vigentes](calculation-rules-current.md) y [auditoría](../consolidation/12-final-audit.md), [nuevas referencias](../consolidation/validation/r01-7-9/README.md). Plan T13.4–12 intacto.
