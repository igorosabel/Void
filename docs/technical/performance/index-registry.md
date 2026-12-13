# Registro de índices candidatos — T12.3

**TDD v0.35.0.** [T12.3](03-database-indexes.md) · [Integridad](../schema-integrity.md). Registro inicial, no DDL. Identificadores editoriales IDX para seguimiento, no nuevas fórmulas ni objetos físicos. Todos pendientes de validación física/planes de ejecución (los UNIQUE de integridad son requisitos de diseño, no opcionales). Nombres físicos, tipos, collation, FK, orden y redundancia comprobar al migrar. Ampliar cuando se conozca el patrón real de cada servicio. No sustituye registro exhaustivo de FK ni locks T13. Para cada entrada conservar origen, consumidor, consulta, cardinalidad, EXPLAIN/ANALYZE, coste escritura/espacio, decisión y evidencia. Si no se justifica un índice secundario, no crearlo o retirarlo tras verificar FK/otros consumidores.

| ID | Tabla | Columnas | Tipo | Patrón / consumidor | Origen |
|---|---|---|---|---|---|
| IDX-UNI-01 | universe_nodes | x,y | UNIQUE | coordenadas, generación | T03/T05 |
| IDX-UNI-02 | player_system_knowledge | player_id,node_id | UNIQUE | mapa autorizado | T03/T11 |
| IDX-UNI-03 | player_locations | system_id,body_id | INDEX | ubicación, audiencia | T03/T07 |
| IDX-OPS-01 | operations | status,next_run_at,priority,id | INDEX | selección worker | T03/T06 |
| IDX-OPS-02 | operations | status,claim_expires_at | INDEX | recuperación lease | T03/T06 |
| IDX-EVT-01 | event_resolution_runs | status,next_run_at,id | INDEX | vencidos independientes | T06 |
| IDX-EVT-02 | event_resolution_runs | status,claim_expires_at | INDEX | recuperación lease | T06 |
| IDX-BAZ-01 | bazaar_listings | status,expires_at | INDEX | vencimiento bazar | T03/T06 |
| IDX-BAZ-02 | bazaar_listings | status,good_id,buy_now_price,id | INDEX | búsqueda por mercancía/precio | T12.3 |
| IDX-ECO-01 | credit_movements | correlation_key | UNIQUE | unicidad económica | T03/T06 |
| IDX-ECO-02 | credit_movement_lines | player_id,id | INDEX | histórico por jugador cuando contrato ordena id | T12.3 |
| IDX-MSG-01 | private_messages | conversation_id,message_sequence | UNIQUE | cursor conversación | T03/T07 |
| IDX-MSG-02 | private_messages | sender_player_id,sent_at | INDEX | ventanas sociales | T03/T11 |
| IDX-NOT-01 | player_notifications | player_id,read_at,effective_at | INDEX | notificaciones pendientes | T03/T12.3 |
| IDX-OUT-01 | outbox_event_targets | status,available_at,id | INDEX | consumidor WS | T07 |
| IDX-OUT-02 | outbox_event_targets | status,claim_expires_at | INDEX | recuperación lease | T07 |
| IDX-RATE-01 | security_rate_limits | policy_code,subject_hash | UNIQUE | cuota compartida | T11 |
| IDX-RATE-02 | security_rate_limits | expires_at | INDEX | limpieza cuotas | T11 |

Caso IDX-OPS-01: comparar alternativa status,priority,next_run_at,id si selección por prioridad; no crear ambas automáticamente. IDX-ECO-02 debe ajustarse a fecha efectiva si contrato lo exige, no deducir orden causal de ID. IDX-BAZ-02 no sustituye vigencia de lote ni autorización. IDX-UNI-02 no cubre todas las búsquedas inversas. Índices de expiración de sesiones/conexiones y demás dominios siguen como candidatos en sus diccionarios; no se consideran eliminados por no aparecer aquí. Toda consulta respeta autorización actual y los vencimientos aunque limpieza aún no haya ocurrido.
