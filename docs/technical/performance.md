# T12 — Rendimiento, caché y escalabilidad

**TDD v0.37.0 · 13/12/2026 · T12 cerrado (10/10).** Diseño, no implementación ni prueba de capacidad. [TDD](../technical-design.md) · [Continuidad](../continuity.md) · [Seguridad](security.md).

Objetivo: medir primero, optimizar después y ampliar infraestructura sólo cuando esté justificado. Servidor actual para desarrollo, primera implantación y pruebas privadas de 5–10 usuarios. Si se valida el proyecto y tiene potencial, decidir servidor mejor y dominio propio para lanzamiento público. No dimensionar el servidor actual para 500 jugadores. No sacrificar integridad, seguridad, privacidad ni causalidad.

| Parte | Documento / tema | Estado |
|---|---|---|
| T12.1 | [Modelo de carga y objetivos](performance/01-load-model.md) | Aprobada |
| T12.2 | [Servidor y recursos](performance/02-server-resources.md) | Aprobada |
| T12.3 | [MariaDB, consultas e índices](performance/03-database-indexes.md) | Aprobada |
| T12.4 | [Rendimiento de la API REST](performance/04-rest-performance.md) | Aprobada |
| T12.5 | [Estrategias de caché](performance/05-cache-strategies.md) | Aprobada |
| T12.6 | [Rendimiento del Game Worker](performance/06-game-worker-performance.md) | Aprobada |
| T12.7 | [WebSocket, presencia y Outbox](performance/07-websocket-performance.md) | Aprobada |
| T12.8 | [Angular y recursos gráficos](performance/08-frontend-performance.md) | Aprobada |
| T12.9 | [Crecimiento y escalabilidad](performance/09-growth-scalability.md) | Aprobada |
| T12.10 | [Benchmarks, validación conjunta y cierre](performance/10-validation-closure.md) | Aprobada |

Referencias: [registro de índices](performance/index-registry.md), [baseline real del servidor](performance/validation/server-baseline.md). Pausas v0.35.0 (1–3), v0.36.0 (4–6), v0.37.0 (7–10). Progreso técnico 12/15 (80 %), funcional 15/15; cifras T11 intactas: 213 tablas, 2186 columnas, 378 REST, 119 cálculos, 5 acciones WS y 58 acontecimientos. No cambios de DDL/API ni dependencias. Mantener los pendientes T05–T11, recuperación parcial GDD/T09, T13–15 y entregables legales. No comenzar implementación antes de plan T15 aprobado.

## Precisión v0.36.0

[T12.4](performance/04-rest-performance.md), [T12.5](performance/05-cache-strategies.md), [T12.6](performance/06-game-worker-performance.md) aprobados. Tres nuevas sugerencias OFW-S15–17 (17 acumuladas); 38 escenarios adicionales previstos, no ejecutados. Mantener 18 índices registrados y DBPERF-01–15. Un worker/WS, sin Redis; configuración candidata, no aplicada. Siguiente T12.7. No cambios de recuentos de datos ni API.


## Cierre v0.37.0

T12 cerrado como diseño, 10/10. 105 escenarios ([registro](performance/benchmark-registry.md)): 15 DBPERF, 12 RESTPERF, 12 CACHE, 14 WORKERPERF, 16 WSPERF, 16 UIPERF, 12 SCALE, 8 PERFINT. 53 anteriores +52 nuevos. Todos pendientes de ejecución ApiVoid. 18 índices candidatos, 17 sugerencias OFW, cinco mejoras WS y estudio de consumidores lentos sin nuevo ID aprobado. Ver [cierre](performance/10-validation-closure.md). Fase privada 0/1/5/10 jugadores de referencia, 25–500 aplazados; ni capacidad demostrada ni SLA. Siguiente T13, T14 operación y T15 planificación. Sin nuevas rutas, esquema ni implementación.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

[T13.12](testing/12-joint-validation-closure.md). T13.12: 28 E2E previstos; pila real y manifiesto por versión, contextos independientes, reloj test aislado, invariantes y autorización además de UI. A0 landing, A1 hito vertical, A2 privado5–10 (capacidad no probada), A3 lanzamiento v1 con cinco puertas T11 superadas (actualmente0/5), revisión legal, capacidad y margen medidos. Definición de terminado 8 condiciones aplicables, P0 bloqueante, P1 bloqueante para alcance, no concluir skip/flaky ni trasladar evidencia automáticamente. 105 PERF preservados, no SLA ni estrés servidor compartido; conservar referencias históricas. T14 infraestructura, operación, secretos, restore reconciliado y privacidad; T15 plan vertical, orden físico FK/locks, contratos y pendientes, aceptación términos versionada y landing primero.

## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](infrastructure.md). Desarrollo local, una instalación private OVH. [Diagnóstico ampliado](infrastructure/validation/server-baseline.md): cgroup raíz visible, 2 CPU lógicas, max cuota local, límites superiores desconocidos, MemAvailable2546MiB, oom_kill1 histórico jerárquico, no capacidad demostrada. Presupuestos512–768MiB y2GiB, umbrales T12 intactos, void.slice candidato; FPM y MariaDB efectivos pendientes. Outbox integrado WS. 105 PERF preservados.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

T14.7 simplificado: objetivos T12 y105 PERF intactos, medir en pruebas o diagnóstico justificado, no percentiles continuos obligatorios ni sistema paralelo de host. Plesk existente para infraestructura, VoidAdmin juego. [T14.7](infrastructure/07-game-monitoring.md).
