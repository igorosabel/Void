# T13.1 — Estrategia general de pruebas y trazabilidad

**Aprobado · TDD 0.38.0.** [Índice T13](../testing.md) · [Registro](validation-registry.md).

Prioridad: integridad, corrección, seguridad, privacidad por encima de rendimiento/disponibilidad. Pruebas independientes del orden, aislamiento, servidor autoritativo, reproducibilidad, regresión, evidencia y proporcionalidad. No confundir diseño probado con implementación probada; no sustituir integración por mocks o cobertura.

## Capas

Unitarias: funciones y reglas puras, determinismo, errores y límites. Integración: MariaDB real, ORM y PDO misma transacción, rollback, servicios, migraciones y restricciones físicas. Contratos REST/WS: payloads, errores, seguridad, serialización BIGINT como cadena, revisiones y compatibilidad. E2E: flujos representativos con navegador real y pila integrada; no duplicar toda lógica de dominio. Transversales: estática, seguridad, concurrencia, simulación, recuperación, rendimiento. Humana: juego real, UX, accesibilidad, diversión y balance; no sustituye invariantes.

Ejemplo sintético extracción 30+12=42; caída precommit: rollback y recuperación una sola vez; caída poscommit: no repetir efecto; distribución WS parcial: resync REST. Efecto confirmado exactamente una vez mediante transacciones/idempotencia, no promesa de entrega exactamente una vez.

## Cinco proyectos

| Proyecto | Suites |
|---|---|
| ApiVoid | PHPUnit, PHP CLI, Python, MariaDB real, HTTP/WS, procesos concurrentes, worker y recuperación |
| Void | Vitest/Angular, Signals, contratos cliente, Playwright, PWA en navegador/dispositivos |
| VoidAdmin | Vitest/Angular, Playwright y operaciones privilegiadas contra entorno sintético, no juego real |
| Void UI | Vitest, showcase, teclado/foco/táctil/accesibilidad, pruebas visuales selectivas, paquete consumidor |
| Void Utils | Vitest Node, TS, funciones independientes sin Angular/navegador cuando no se requieren, tree-shaking |

Librerías propias mantienen suites independientes y pruebas de integración de uso en los consumidores. Mantener referencias T05, T06, T07, T08 como oráculos independientes, no regenerar esperado desde la implementación para pasar. T11 amenazas SEC, T12 105 escenarios previstos preservados. R01 incorpora referencias nuevas sin reescribir históricas.

## Registro y evidencia

Registro central Markdown e informes generados, enlaces a matrices especializadas sin duplicarlas, no BD/admin nuevo. ID de escenario significativo, no por cada método trivial. Campos ID, descripción, fuente, proyecto, tipo, precondiciones, esperado, prioridad, fase, evidencia (SHA, versión, entorno, fecha, resultados). Estados previsto, preparado, bloqueado, superado, fallido, no concluyente; skip nunca superado. P0 pérdida/corrupción/unauth; P1 fallo núcleo; P2 ordinario; P3 mejora. No eximir crítico por velocidad. Criterios completos T13.12. Prefijos candidatos UNIT, DBINT, RESTINT, WSINT, CONC, REC, SIM, SECVAL, UIVAL, E2E; comprobar colisiones antes de asignar.

Local: pruebas rápidas, lint y builds pertinentes. Push/PR: CI reproducible por repo. Manual/programado: simulación intensiva, recuperación, concurrencia y rendimiento aislados; no estrés del OVH compartido desde CI. Joint E2E en hitos, aceptación humana privada y evaluación de balance. Regresión reproduce fallo antes de corregir y comprueba solución y casos relacionados. Preferir pruebas antes/con código en cálculos, estado, transacciones y concurrencia, no TDD universal impuesto. No meta arbitraria 100 % cobertura ni plataforma adicional; decisiones CI T13.11.
