# T12.3 — MariaDB, consultas e índices

**Aprobado · TDD v0.35.0.** [Índice T12](../performance.md) · [Registro de índices](index-registry.md) · [Integridad T03](../schema-integrity.md).

213 tablas/2186 columnas. Una MariaDB/InnoDB por entorno, dominios lógicos, PK/FK reales, normalización, comentarios SQL en castellano para tablas y todas las columnas, migraciones SQL versionadas. Sin particiones, réplicas, servidores separados ni Redis inicialmente. Catálogos/configuración pequeños, estado actual por personaje, universo por exploración, históricos acumulativos, temporales sujetos a retención. Priorizar acceso frecuente, crecimiento y selección de vencidos, no optimizar por cantidad de tablas. Candidatos no DDL ejecutado ni índice físico definitivo.

## Diseño de índices

Justificar cada índice por integridad (PK/UNIQUE), FK, identidad lógica, patrón de consulta o purga. B-tree compuesto: considerar prefijo izquierdo, igualdad, rangos, ordenación y desempate; evitar duplicar prefijos sin motivo y verificar FK antes de eliminar índices. Coste de escritura, memoria/disco y actualización de heartbeats. Ejemplo UNIQUE(player_id,node_id) en player_system_knowledge satisface búsquedas por jugador, no necesariamente por nodo; índice inverso si patrón/FK lo justifica. No indexar todas las columnas ni cada orden posible del bazar. Índices existentes T03/T06/T07/T11 conservados, ver registro inicial. Considerar extensión de índices y PK implícita de InnoDB en DDL definitivo; no eliminar integridad por rendimiento.

## Worker y Outbox

operations candidato (status,next_run_at,priority,id), recuperación (status,claim_expires_at). Ejemplo de selección ilustrativa (no sustituye planificador):

```sql
SELECT id, operation_type, priority, next_run_at
FROM operations
WHERE status = 'pending' AND next_run_at <= :current_time
ORDER BY next_run_at ASC, priority ASC, id ASC
LIMIT 100;
```

Comparar variante (status,priority,next_run_at,id) si se consultan niveles separados; no mantener ambas por defecto. Conservar prioridades, reparto, tiempo efectivo y causalidad T06, reclamo/fencing y lease; selección no autoriza ni reclama, revalidar bajo locks. event_resolution_runs y outbox_event_targets análogos para pendientes y recuperación. No recorrer jugadores ni universo. Ejemplos 100000 operaciones históricas y pocas vencidas son hipotéticos; medir filas reales, no prometer acceso constante.

## Proyecciones y paginación

Partir del conocimiento autorizado, no recuperar universo completo para filtrar en Angular. Ejemplo de proyección básica:

```sql
SELECT un.id, un.x, un.y, psk.knowledge_level
FROM player_system_knowledge psk
JOIN universe_nodes un ON un.id = psk.node_id
WHERE psk.player_id = :player_id;
```

No generation_seed; ID/coord/nivel sólo conforme contrato de conocimiento, no implica permiso sobre conexiones ni cuerpos. Usar actor autenticado, no actor indicado por cliente. Proyecciones explícitas, no SELECT * en respuesta. Paginación por cursor donde contrato lo prevé; ejemplo ilustrativo si orden por id permitido:

```sql
SELECT id, amount_delta, balance_after
FROM credit_movement_lines
WHERE player_id = :player_id AND id < :last_id
ORDER BY id DESC LIMIT 50;
```

Índice (player_id,id) candidato. OFFSET90000 LIMIT50 puede requerir recorrer/descartar muchas entradas, cursor evita offset profundo con índice adecuado; no garantizar exactamente50 filas examinadas. Si contrato ordena por fecha efectiva, cursor e índice respetan fecha e ID desempate, sin cambiar semántica. ID autoincremental no prueba orden de commit ni corte de notificaciones. Bazar candidato (status,good_id,buy_now_price,id) sólo para filtros/orden compatible; vigencia y estado obligatorios. Fechas por rango semiabierto (sent_at>=:day_start AND sent_at<:day_end), evitar funciones innecesarias sobre columna indexada; ciclos diarios03:00UTC. MariaDB puede optimizar expresiones, confirmar plan. Parametrizar valores, whitelist columnas/operadores y SortDirection nativo PHP8.6 para ASC/DESC.

## Validación de planes

EXPLAIN SELECT muestra plan estimado (type,possible_keys,key,rows,Extra). ANALYZE FORMAT=JSON SELECT ejecuta y devuelve estadísticas reales; usar sólo consultas de lectura seguras con datos de prueba, no ANALYZE UPDATE/DELETE en producción. No confundir ANALYZE de sentencia con ANALYZE TABLE. Comparar estimaciones/reales, duración, filas examinadas, loops, ordenación, temporales, lecturas/escrituras y espacio con cardinalidades y distribuciones representativas. Ejemplo ficticio ALL/100000 vs range/125 no es benchmark; ALL/filesort no siempre problema (catálogos pequeños). Hints sólo con justificación medida. Validar índices al crear migraciones y servicios; no completar por inferencia los registros exhaustivos de FK/locks pendientes T13.

## Transacciones y diagnóstico

READ COMMITTED, locks explícitos y orden causal T06, transacciones cortas, revalidación y efectos/Outbox atómicos. Correo y distribución fuera de transacción; no mantener locks durante trabajo externo. Índices ayudan a acotar filas pero no sustituyen invariantes. Conservar idempotencia, RNG, cuotas y protección de datos. No relajar durabilidad. Paneles admin usan agregaciones horarias/diarias ya previstas; histórico autoritativo, agregaciones reconstruibles. No tablas estadísticas nuevas. Baseline temporal en disco91,76% histórico de todas las apps, no diagnóstico de Void; no modificar tmp_table_size/heap ni activar logging global por ahora. Instrumentación ligera por identificador estable de consulta/servicio, número y duración, sin valores privados: SQL ordinaria lenta100ms, especialmente lenta500ms, transacción prolongada1000ms, candidatos diagnósticos no timeout/rechazo. Slow query log y Performance Schema evaluar coste antes de activar globalmente. No estrés en servidor compartido.

## Escenarios DBPERF (todos pendientes)

| ID | Comprobación |
|---|---|
| DBPERF-01 | Localización de operaciones pendientes |
| DBPERF-02 | Recuperación de reclamaciones caducadas |
| DBPERF-03 | Selección de destinos Outbox |
| DBPERF-04 | Conocimiento autorizado del universo |
| DBPERF-05 | Jugadores por ubicación |
| DBPERF-06 | Filtros y ordenación del bazar |
| DBPERF-07 | Paginación de históricos económicos |
| DBPERF-08 | Paginación de mensajes |
| DBPERF-09 | Consulta de notificaciones |
| DBPERF-10 | Consumo concurrente de cuotas |
| DBPERF-11 | Limpieza de vencidos |
| DBPERF-12 | Ausencia de índices redundantes injustificados |
| DBPERF-13 | Contención de transacciones |
| DBPERF-14 | Coste de agregaciones administrativas |
| DBPERF-15 | Crecimiento de datos e índices |

Fixtures sintéticos, no datos reales; probar resultados/integridad además de planes. Completar en T13 y durante implementación, sin nuevos endpoints/columnas/tablas. Referencias oficiales: [EXPLAIN](https://mariadb.com/kb/en/explain/), [ANALYZE](https://mariadb.com/kb/en/analyze-statement/), [índices compuestos](https://mariadb.com/kb/en/compound-composite-indexes/). No se han ejecutado estas consultas sobre el servidor.
