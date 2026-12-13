# Registro de escenarios de rendimiento — T12

**TDD v0.37.0 · 105 escenarios previstos; 0 ejecutados en ApiVoid.** Los IDs son escenarios de diseño, no casos automatizados ni garantías de capacidad. La fuente de cada grupo fija detalle y criterios; T13/T14 concretarán procedimientos y evidencias. No confundir con tests del plugin o referencias matemáticas.

| Grupo | Fuente | Cantidad |
|---|---|---:|
| DBPERF | [03-database-indexes.md](03-database-indexes.md) | 15 |
| RESTPERF | [04-rest-performance.md](04-rest-performance.md) | 12 |
| CACHE | [05-cache-strategies.md](05-cache-strategies.md) | 12 |
| WORKERPERF | [06-game-worker-performance.md](06-game-worker-performance.md) | 14 |
| WSPERF | [07-websocket-performance.md](07-websocket-performance.md) | 16 |
| UIPERF | [08-frontend-performance.md](08-frontend-performance.md) | 16 |
| SCALE | [09-growth-scalability.md](09-growth-scalability.md) | 12 |
| PERFINT | [10-validation-closure.md](10-validation-closure.md) | 8 |
| **Total** | | **105** |

| ID | Escenario | Fuente | Estado |
|---|---|---|---|
| DBPERF-01 | Localización de operaciones pendientes | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-02 | Recuperación de reclamaciones caducadas | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-03 | Selección de destinos Outbox | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-04 | Conocimiento autorizado del universo | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-05 | Jugadores por ubicación | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-06 | Filtros y ordenación del bazar | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-07 | Paginación de históricos económicos | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-08 | Paginación de mensajes | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-09 | Consulta de notificaciones | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-10 | Consumo concurrente de cuotas | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-11 | Limpieza de vencidos | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-12 | Ausencia de índices redundantes injustificados | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-13 | Contención de transacciones | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-14 | Coste de agregaciones administrativas | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| DBPERF-15 | Crecimiento de datos e índices | [03-database-indexes.md](03-database-indexes.md) | Pendiente |
| RESTPERF-01 | Hidratación individual y colecciones | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-02 | Detección N+1 | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-03 | Recuperación agrupada | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-04 | JOIN vs consultas separadas | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-05 | Proyección SQL vs modelo completo | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-06 | ORM y PDO misma transacción/rollback | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-07 | Lecturas frescas tras modificaciones externas | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-08 | Memoria ORM en procesos permanentes | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-09 | Cobertura y coste instrumentación | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-10 | Tamaño y serialización | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-11 | Paginación sin contadores innecesarios | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| RESTPERF-12 | Bootstrap sin consultas redundantes | [04-rest-performance.md](04-rest-performance.md) | Pendiente |
| CACHE-01 | Cachés vacías | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-02 | Definiciones versionadas | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-03 | Publicación concurrente | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-04 | Operaciones con versión anterior | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-05 | Coherencia entre procesos | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-06 | LRU | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-07 | Límites memoria | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-08 | Archivos corruptos/reconstrucción | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-09 | Ausencia de privado en OCache | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-10 | Recursos HTTP versionados | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-11 | Limpieza Angular al cambiar identidad | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| CACHE-12 | BD no disponible, sin autoridad obsoleta | [05-cache-strategies.md](05-cache-strategies.md) | Pendiente |
| WORKERPERF-01 | CPU y SQL en reposo | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-02 | Espera adaptativa y vencimiento conocido | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-03 | Trabajo nuevo durante espera | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-04 | Límites lote | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-05 | Refresh y prioridades | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-06 | Bloqueados sin busy loop | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-07 | Turnos simultáneos | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-08 | Recuperación backlog | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-09 | Turnos atrasados individuales | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-10 | Estabilidad memoria prolongada | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-11 | Indisponibilidad y recuperación BD | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-12 | Parada ordenada | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-13 | Contención REST/tasks | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WORKERPERF-14 | Heartbeat vs progreso | [06-game-worker-performance.md](06-game-worker-performance.md) | Pendiente |
| WSPERF-01 | Consumo en reposo con Outbox activo | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-02 | Coste SQL de heartbeats | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-03 | Presencia con múltiples pestañas | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-04 | Frecuencia y presupuesto Outbox | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-05 | Reparto de prioridades | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-06 | Latencia del event loop | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-07 | Coste de autorización contextual | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-08 | Fanout con múltiples destinatarios | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-09 | Distribuciones parciales y errores | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-10 | Clientes con recepción lenta | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-11 | Reconexiones simultáneas | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-12 | Estabilidad prolongada de memoria | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-13 | Recuperación de descriptores y suscripciones | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-14 | Indisponibilidad MariaDB | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-15 | Convivencia REST y Game Worker | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| WSPERF-16 | Latencia completa hasta cliente | [07-websocket-performance.md](07-websocket-performance.md) | Pendiente |
| UIPERF-01 | Tamaño de builds y chunks | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-02 | Tree shaking Void UI y Void Utils | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-03 | Carga diferida de terminales | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-04 | Actualizaciones aisladas de Signals | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-05 | Identidad estable de colecciones | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-06 | Rendimiento del mapa por volumen | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-07 | Culling y niveles de detalle | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-08 | Consultas regionales durante desplazamiento | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-09 | Generación procedural de geometrías | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-10 | Animación orbital y reloj común | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-11 | Imágenes y memoria decodificada | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-12 | Listados extensos y virtualización | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-13 | Animaciones y movimiento reducido | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-14 | Carga y actualización PWA | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-15 | Liberación de recursos tras navegación | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| UIPERF-16 | Sesiones prolongadas en dispositivos reales | [08-frontend-performance.md](08-frontend-performance.md) | Pendiente |
| SCALE-01 | Crecimiento por materialización procedural | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-02 | Crecimiento del conocimiento individual | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-03 | Medición de tamaño tablas e índices | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-04 | Estabilización de tablas temporales | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-05 | Limpieza por lotes y presupuesto | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-06 | Conservación de históricos e invariantes | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-07 | Convivencia limpieza y operaciones activas | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-08 | Identificación del componente saturado | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-09 | Migración íntegra del universo | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-10 | Conservación de semillas y versiones | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-11 | Cambio de dominio, cookies y PWA | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| SCALE-12 | Prevención de escritores simultáneos durante migración | [09-growth-scalability.md](09-growth-scalability.md) | Pendiente |
| PERFINT-01 | Universo en reposo sin jugadores ni trabajo vencido | [10-validation-closure.md](10-validation-closure.md) | Pendiente |
| PERFINT-02 | Cinco jugadores con perfiles mixtos | [10-validation-closure.md](10-validation-closure.md) | Pendiente |
| PERFINT-03 | Diez jugadores con actividad sostenida | [10-validation-closure.md](10-validation-closure.md) | Pendiente |
| PERFINT-04 | Combates, comercio y extracciones simultáneos | [10-validation-closure.md](10-validation-closure.md) | Pendiente |
| PERFINT-05 | Reconexión conjunta y resincronización | [10-validation-closure.md](10-validation-closure.md) | Pendiente |
| PERFINT-06 | Recuperación de operaciones tras una parada | [10-validation-closure.md](10-validation-closure.md) | Pendiente |
| PERFINT-07 | Actividad jugable durante limpieza y estadísticas | [10-validation-closure.md](10-validation-closure.md) | Pendiente |
| PERFINT-08 | Estabilidad prolongada backend y frontend | [10-validation-closure.md](10-validation-closure.md) | Pendiente |

Validación por hito: 0/1/5/10 privados, mayores sólo con justificación e infraestructura apropiada. Guardar evidencia versionada, entorno, muestra, resultado, invariantes y limitaciones. Los 105 escenarios no sustituyen matrices de seguridad, integración y recuperación.
