# T13 — Pruebas, integración y calidad

**TDD 0.44.0 · 14/12/2026 · T13.1–12 aprobados (12/12).** T13 cerrado como diseño; R01 y fase C cerrados; T14 ya cerrado; siguiente T15 según [continuidad](../continuity.md). [TDD](../technical-design.md) · [R01](../design-consolidation.md) · [Rendimiento T12](performance.md) · [Registro SEC](security/threat-register.md).

| Apartado | Estado |
|---|---|
| [T13.1 Estrategia general y trazabilidad](testing/01-testing-strategy.md) | Aprobado |
| [T13.2 Entornos, herramientas, fixtures y datos](testing/02-environments-fixtures.md) | Aprobado |
| [T13.3 Pruebas unitarias, fórmulas y reglas](testing/03-unit-calculation-tests.md) | Aprobado |
| [T13.4 Integración MariaDB, ORM y migraciones](testing/04-database-integration.md) | Aprobado |
| [T13.5 Contratos REST, OpenAPI y clientes Angular](testing/05-rest-contracts.md) | Aprobado |
| [T13.6 WS, AsyncAPI, presencia y Outbox](testing/06-websocket-integration.md) | Aprobado |
| [T13.7 Motor temporal, concurrencia y recuperación](testing/07-concurrency-recovery.md) | Aprobado |
| [T13.8 Simulación procedural, economía y equilibrio](testing/08-simulations-balance.md) | Aprobado |
| [T13.9 Seguridad, privacidad y prevención de abusos](testing/09-security-privacy-abuse.md) | Aprobado |
| [T13.10 Angular, Void UI, navegadores, PWA y UX](testing/10-frontend-ui-pwa.md) | Aprobado |
| [T13.11 Calidad de código, cobertura y GitHub Actions](testing/11-quality-coverage-ci.md) | Aprobado |
| [T13.12 Validación conjunta, rendimiento, criterios de aceptación y cierre](testing/12-joint-validation-closure.md) | Aprobado |

[Registro de escenarios](testing/validation-registry.md): 288 aprobados/previstos: 12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT, 30 WSINT, 24 CONC, 14 REC, 32 SIM, 36 SECVAL, 36 UIVAL, 16 QAVAL, 28 E2E. 0 ejecutados en las aplicaciones. No sumar a 105 escenarios de rendimiento ni al registro SEC. Las referencias matemáticas de R01 son evidencia de diseño separada. No nuevas dependencias, DDL, código de producción ni sexto repositorio. Pausas T13 previstas cada tres apartados, ajustadas por R01.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

R01.1–6 aprobados, siguiente R01.7; T13 permanece interrumpido, 2/12 aprobados, T13.3 propuesta pendiente. [Nuevas referencias](../consolidation/validation/r01-4-6/README.md) economía/planificador/taller/engine reproducidas; no nuevas IDs de escenario, no sumar a105 PERF ni28 T13, cero ejecutadas contra juego. T13.4/5/6/7/8/9 deberán contrastar locks, canonicalización, Outbox, recovery, economía/privacidad reales y vectores históricos. Mantener T13.10–12/T14/T15.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01 9/9 cerrado; fase gráfica C inmediata, después retomar T13.3 propuesta preservada; T13.1–2 aprobados, no aprobar T13.3 implícitamente. [119 reglas vigentes](calculation-rules-current.md) y [auditoría](../consolidation/12-final-audit.md), [nuevas referencias](../consolidation/validation/r01-7-9/README.md). Plan T13.4–12 intacto.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

**Checkpoint histórico v0.41.0:** GDD v0.33.4 (cierre gráfico, sin cambio funcional), TDD v0.41.0, funcional 15/15, R01 9/9, técnico T01–12 12/15 (80 %). T13.1–5 aprobados (5/12, 41,7 %); siguiente T13.6 — WebSocket, AsyncAPI, presencia y Outbox. 72 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 18 sugerencias OFW, 5 plugin WS. Sin DDL, código de producción, nuevas dependencias, reglas, tablas, columnas ni rutas. T13.6–12, T14 y T15 pendientes; landing pública y /terms /privacy primer hito, no implementar antes de T15. Los checkpoints anteriores son históricos, no reabrir R01.

[Referencia aislada](testing/validation-v041/validate-reference.py). Próxima pausa tras T13.8.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

**Checkpoint histórico v0.42.0:** GDD v0.33.4 sin cambio funcional ni gráfico, TDD v0.42.0, funcional 15/15, R01 9/9, técnico T01–12 12/15 (80 %). T13.1–8 aprobados (8/12, 66,7 %); siguiente T13.9 — Seguridad, privacidad y prevención de abusos. 172 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT, 30 WSINT, 24 CONC, 14 REC, 32 SIM), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 388 recursos gráficos (383 WebP +5 PNG), 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). T13.9–12, T14 y T15 pendientes; siguiente pausa ordinaria tras T13.11 y cierre T13.12 aparte. Landing pública y /terms /privacy primer hito; no implementar antes de T15 aprobado. Sin DDL, código de producción, nuevas dependencias, tablas, columnas, reglas, endpoints ni acciones. Checkpoints anteriores históricos. No reabrir R01 ni fase C.

[Referencia aislada v0.42.0](testing/validation-v042/README.md) · [Registro](testing/validation-registry.md). Próxima pausa ordinaria tras T13.11; cierre T13.12 separado.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

**Checkpoint histórico v0.43.0:** GDD v0.33.4 sin cambio funcional ni gráfico, TDD v0.43.0, funcional 15/15, R01 9/9, técnico T01–12 12/15 (80 %). T13.1–11 aprobados (11/12, 91,7 %); siguiente T13.12 — Validación conjunta, rendimiento, criterios de aceptación y cierre. 260 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT, 30 WSINT, 24 CONC, 14 REC, 32 SIM, 36 SECVAL, 36 UIVAL, 16 QAVAL), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 388 recursos gráficos (383 WebP +5 PNG), 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). T13.12, T14 y T15 pendientes; cierre documental T13.12 separado. Landing pública y /terms /privacy primer hito; no implementar antes de T15 aprobado. Sin DDL, código de producción, nuevas dependencias, tablas, columnas, reglas de juego, endpoints ni acciones. Checkpoints anteriores históricos. No reabrir R01 ni fase C.

[Referencia aislada v0.43.0](testing/validation-v043/README.md) · [Registro](testing/validation-registry.md). Próximo T13.12 y cierre documental separado.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.4 sin cambio funcional ni gráfico, TDD v0.44.0, funcional 15/15, R01 9/9, técnico T01–13 13/15 (86,7 %). T13.1–12 aprobados (12/12, 100 %); siguiente T14 — Infraestructura, despliegue y monitorización. 288 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT, 30 WSINT, 24 CONC, 14 REC, 32 SIM, 36 SECVAL, 36 UIVAL, 16 QAVAL, 28 E2E), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 388 recursos gráficos (383 WebP +5 PNG), 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). T14 y T15 pendientes. Landing pública y /terms /privacy primer hito; no implementar antes de T15 aprobado. Sin DDL, código de producción, nuevas dependencias, tablas, columnas, reglas de juego, endpoints ni acciones. Checkpoints anteriores históricos. No reabrir R01 ni fase C.

[Referencia aislada v0.44.0](testing/validation-v044/README.md) · [Cierre T13](testing/12-joint-validation-closure.md) · [Registro](testing/validation-registry.md). T13.12: 28 E2E previstos; pila real y manifiesto por versión, contextos independientes, reloj test aislado, invariantes y autorización además de UI. A0 landing, A1 hito vertical, A2 privado5–10 (capacidad no probada), A3 lanzamiento v1 con cinco puertas T11 superadas (actualmente0/5), revisión legal, capacidad y margen medidos. Definición de terminado 8 condiciones aplicables, P0 bloqueante, P1 bloqueante para alcance, no concluir skip/flaky ni trasladar evidencia automáticamente. 105 PERF preservados, no SLA ni estrés servidor compartido; conservar referencias históricas. T14 infraestructura, operación, secretos, restore reconciliado y privacidad; T15 plan vertical, orden físico FK/locks, contratos y pendientes, aceptación términos versionada y landing primero.

DeadlineMonitorService: primera consulta tras vencimiento +2s turno/operación/Nul, +5s misión/publicación visible, adaptar a perfil worker/outbox. Si pendiente, siguientes esperas 2/4/8/16/30s, luego30s mientras necesario; desde final de consulta, una equivalente en curso, respetar Retry-After, sustituir/retirar vigilancia por confirmación o pérdida de contexto. No polling permanente ni mutaciones al llegar a cero. Configurable, T12 mide; umbral de corrección reloj pendiente.

## Precisión histórica T14.1–3 — v0.45.0 (14/12/2026)

[T14](infrastructure.md). Dev local, test local/CI, benchmark temporal autorizado, private único OVH; production por decidir. Separación de datos y seguridad T13 intactas. Modalidades local ordinaria e integración HTTPS; checklist web T14.3 no constituye nuevos IDs ni pruebas superadas. A0–A3 intactos, 288 previstos/0 ejecutados.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

T15.4–6: 214/2195/379 REST (211 juego/168 admin). Variantes de aceptación, migraciones/manifest y fundamentos se trazan a familias existentes (288 T13, 0 ejecutados), 105 PERF y 22 SEC sin incremento; puertas T11 0/5. [Términos](implementation/04-legal-terms.md) · [Modelo físico](implementation/05-physical-schema.md) · [FT-01–10](implementation/06-cross-cutting-foundations.md). No validar por aprobación de diseño.
