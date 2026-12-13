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
