# T12 — Rendimiento, caché y escalabilidad

**TDD v0.36.0 · 13/12/2026 · T12.1–6 aprobados (6/10).** Diseño, no implementación ni prueba de capacidad. [TDD](../technical-design.md) · [Continuidad](../continuity.md) · [Seguridad](security.md).

Objetivo: medir primero, optimizar después y ampliar infraestructura sólo cuando esté justificado. Servidor actual para desarrollo, primera implantación y pruebas privadas de 5–10 usuarios. Si se valida el proyecto y tiene potencial, decidir servidor mejor y dominio propio para lanzamiento público. No dimensionar el servidor actual para 500 jugadores. No sacrificar integridad, seguridad, privacidad ni causalidad.

| Parte | Documento / tema | Estado |
|---|---|---|
| T12.1 | [Modelo de carga y objetivos](performance/01-load-model.md) | Aprobada |
| T12.2 | [Servidor y recursos](performance/02-server-resources.md) | Aprobada |
| T12.3 | [MariaDB, consultas e índices](performance/03-database-indexes.md) | Aprobada |
| T12.4 | [Rendimiento de la API REST](performance/04-rest-performance.md) | Aprobada |
| T12.5 | [Estrategias de caché](performance/05-cache-strategies.md) | Aprobada |
| T12.6 | [Rendimiento del Game Worker](performance/06-game-worker-performance.md) | Aprobada |
| T12.7 | WebSocket, presencia y Outbox | Siguiente |
| T12.8 | Angular y recursos gráficos | Pendiente |
| T12.9 | Crecimiento y escalabilidad | Pendiente |
| T12.10 | Benchmarks, validación conjunta y cierre | Pendiente |

Referencias: [registro de índices](performance/index-registry.md), [baseline real del servidor](performance/validation/server-baseline.md). Pausas v0.35.0 (1–3), v0.36.0 (4–6), v0.37.0 (7–10). Progreso técnico 11/15, funcional 15/15; cifras T11 intactas: 213 tablas, 2186 columnas, 378 REST, 119 cálculos, 5 acciones WS y 58 acontecimientos. No cambios de DDL/API ni dependencias. Mantener los pendientes T05–T11, recuperación parcial GDD/T09, T13–15 y entregables legales. No comenzar implementación antes de plan T15 aprobado.

## Precisión v0.36.0

[T12.4](performance/04-rest-performance.md), [T12.5](performance/05-cache-strategies.md), [T12.6](performance/06-game-worker-performance.md) aprobados. Tres nuevas sugerencias OFW-S15–17 (17 acumuladas); 38 escenarios adicionales previstos, no ejecutados. Mantener 18 índices registrados y DBPERF-01–15. Un worker/WS, sin Redis; configuración candidata, no aplicada. Siguiente T12.7. No cambios de recuentos de datos ni API.

