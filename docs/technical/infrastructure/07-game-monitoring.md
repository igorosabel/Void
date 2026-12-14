# T14.7 — Monitorización del videojuego

**Aprobado con rectificación expresa del usuario · TDD v0.47.0 · 14/12/2026.** [T14](../infrastructure.md) · [T10.3](../administration/03-dashboard.md) · [T10.10](../administration/10-system-audit.md) · [T12](../performance.md) · [INF](decision-registry.md).

El usuario rechaza duplicar la monitorización de infraestructura existente en Plesk. Esta decisión prevalece sobre la propuesta inicial de T14.7. Plesk/herramientas existentes administran servidor, CPU, RAM, disco, inodos, red, TLS, MariaDB, Nginx/PHP-FPM y avisos según sus módulos/configuración; no se verifica aquí qué módulos concretos están habilitados. VoidAdmin administra exclusivamente el juego. Sin integrar API Plesk, instalar monitor Python, void-monitor.service/timer, recolectar cgroups periódicamente, series de CPU/RAM/disco, almacenamiento local de métricas de host, umbrales/histéresis propios de infraestructura, monitor externo propio, Prometheus/Grafana ni gráficos de recursos de host. Se mantienen seis unidades candidatas T14.4 y dos procesos permanentes. Los diagnósticos pasivos T12/T14.2/4 y presupuestos de recursos se conservan; no convierten sus scripts en servicios. Plesk/systemd/SSH para investigar infraestructura; no auto reinicio por métricas, cambio de modo o corrección de patrimonio. Supervisión systemd T14.4 intacta.

## Diagnóstico específico

| Dominio | Fuente y observación |
|---|---|
| REST / DB | Disponibilidad efectiva del circuito consultado, sin pretender administrar el motor |
| Worker | service_instances, heartbeat/progreso, operations y trabajos vencidos/claims/requires_review |
| WS | Instancias, conexiones técnicas y presencia efectiva diferenciadas |
| Outbox | outbox_events y outbox_event_targets, estados y antigüedad, sin falsa confirmación de recepción |
| Tareas | scheduled_task_runs, ciclos previstos, última satisfactoria, avance y revisión |
| Incidencias | system_incidents, dedup y reglas T06/T10 |
| Estadísticas | game_metric_snapshots/values, collectGameMetrics horario y catálogos existentes |

Alive, ready y healthy distintos; heartbeat15s/60s no garantiza progreso ni lease. Reposo sin trabajo vencido no implica fallo; separar futuro, vencido, bloqueado causalmente, procesamiento y requires_review. Mantener fecha efectiva, retraso hasta inicio/commit donde instrumentado, no alterar plazos. Outbox: evento y destino distintos; dispatched es conclusión técnica no ACK. Información ausente/caducada/desconocida distinta de cero, indicar fecha y cobertura. Si API/DB no están accesibles no se puede consultar el diagnóstico de juego; usar herramientas de infraestructura existentes, no inferir caída de todos los servicios. Modo normal/readonly/maintenance y suspension de resolución independientes. No añadir estados persistentes ni controles de administración del sistema operativo.

Reutilizar GET `/admin/dashboard`, `/admin/system/health`, `/admin/system/services`, `/admin/metrics/series` y diagnósticos de Outbox/tareas existentes (prefijo API según T04); sin nuevas rutas, DTOs contractuales, tablas ni columnas. Consultas acotadas/indexadas, no generar universo ni resolver trabajos al consultar, no shell/SQL arbitrario. Refresco30s sólo vista visible, single-flight, manual, pause y limpieza T10; no consultas por tarjeta, no recalcular instantáneas horarias cada refresh. Proyecciones autorizadas, sin secretos ni payloads privados.

## Rendimiento

Conservar T12.1/6/7: P95 servidor estado público50ms, consulta ligera100, ordinaria200, comando300, login sin correo500, admin compleja1000; lag combate500, otras operaciones2000, Outbox500, WS acción100; otros objetivos de sus fuentes. Referencias de pruebas/benchmarks y mediciones justificadas, no SLA ni obligación de percentiles continuos/sondas de event loop de producción. Mantener tamaño muestra, periodo y ámbito; no promediar percentiles ni inventar observaciones. Instrumentación mínima necesaria y diagnóstico bajo demanda, no persistencia por petición/heartbeat. Sin nuevos escenarios PERF/T13. No nuevas sugerencias OFW/plugin. INF-87–92; propuesta inicial INF-87–104 no aprobada, sustituida antes de documentar.
