# T06 — Motor de acciones, tiempo y concurrencia

**Checkpoint histórico de cierre:** TDD v0.19.0 · 11 de diciembre de 2026.
**Estado:** T01–T06 cerrados como diseño (6/15, 40 %); T06.1–10 aprobados (10/10); siguiente T07 — Comunicación en tiempo real.

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. T06 cerrado como diseño; concurrencia real pendiente.
**Alcance:** diseño; sin implementación, DDL, migraciones, cambios de catálogo ni pruebas de concurrencia ejecutadas.

[Volver al TDD](../technical-design.md) · [Continuidad](../continuity.md) · [Arquitectura](architecture.md) · [Servicios](backend-services.md) · [Modelo](data-model/07-operations.md) · [API](api-contract.md) · [T05](universe-generation.md)

| Apartado | Estado y referencia |
|---|---|
| T06.1 Reloj, precisión y vencimientos | [Aprobado](action-engine/01-clock.md) |
| T06.2 Ciclo de vida | [Aprobado](action-engine/02-operation-lifecycle.md) |
| T06.3 Worker y prioridades | [Aprobado](action-engine/03-game-worker.md) |
| T06.4 Transacciones y causalidad | [Aprobado](action-engine/04-transactions-causality.md) |
| T06.5 Reclamaciones, reintentos e idempotencia | [Aprobado](action-engine/05-claims-idempotency.md) |
| T06.6 Reservas de recursos, inventario y créditos | [Aprobado](action-engine/06-reservations.md) |
| T06.7 Combate, interrupciones y encuentros Nul | Aprobado: [A](action-engine/07a-combat-start.md) · [B](action-engine/07b-combat-turns.md) · [C](action-engine/07c-combat-outcomes.md) |
| T06.8 Reposiciones, vencimientos y tareas periódicas | [Aprobado](action-engine/08-daily-cycles.md) |
| T06.9 Mantenimiento, recuperación e integración administrativa | [Aprobado](action-engine/09-maintenance-recovery.md) |
| T06.10 Validación conjunta y cierre | [Aprobado](action-engine/10-validation-closure.md) |

## Principios

MariaDB/InnoDB es la autoridad común; REST, WS, worker, tasks y administración usan los mismos servicios. Eventos programados, no simulación por jugador ni por segundo. Un personaje tiene como máximo una acción principal. No cola de acciones voluntarias. Tiempo efectivo y tiempo real de procesamiento separados. La causalidad prevalece sobre la prioridad de scheduling. Toda mutación relevante se valida bajo bloqueo y se confirma atómicamente con los efectos y Outbox. Idempotencia HTTP, reclamación técnica y unicidad de negocio son protecciones complementarias.

## Configuración inicial de referencia

Nombres de parámetros orientativos; valores iniciales aprobados, configurables por entorno, no snapshot procedural ni benchmarks.

| Parámetro | Valor |
|---|---|
| worker_count | 1, secuencial |
| idle_poll_interval_ms | 5000 desarrollo habitual; 1000 pruebas reales de combate y producción inicial provisional; 250 experimental |
| adaptive_wait_enabled | true |
| max_batch_size | 100 |
| batch_time_budget_ms | 1000 |
| priority_high_weight / normal / low | 6 / 3 / 1 |
| blocked_candidate_delay_ms | 1000 |
| heartbeat_interval_ms / heartbeat_expiration_ms | 15000 / 60000 |
| recovery_interval_ms | 300000 |
| reconciliation_max_events / reconciliation_budget_ms | 10 / 500 |
| transaction_max_attempts | 3 (2 adicionales) |
| transaction_retry_delay_ms | 20–50, luego 50–100 |
| row_lock_wait_seconds / topology_lock_wait_seconds | 2 / 2 |
| claim_duration_ms / claim_renewal_interval_ms | 30000 / 10000 |
| max_retries | 5 adicionales por paso |
| retry_base_delay_ms / retry_backoff_factor / retry_max_delay_ms | 1000 / 2 / 60000 |
| idempotency_retention_days | 7 desde confirmación |

## Parámetros adicionales T06.8–10

| Parámetro | Valor inicial |
|---|---|
| Ciclo diario | 03:00 UTC |
| Lote reposición | 100 candidatos, transacción por entidad |
| Backoff infraestructura | 1,2,4,8,16,30 s, jitter |
| Clock check / alerta / grave / estabilidad | 5 s / 500 ms / 2 s / 60 s |
| RNG juego | HMAC-SHA256 v1, semilla privada32 bytes |

## Cierre y pendientes

209 tablas, 2146 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo. Reposiciones y vencimientos, barrera de modo, publicación versionada, recuperación de eventos, RNG privado v1 y referencias reproducibles. +1 tabla event_resolution_runs (17 columnas), +7 columnas existentes y +1 endpoint administrativo. Sin implementación ni DDL.

Pendientes antes de implementación: registro exhaustivo de locks, dependencias, fechas y correlaciones por dominio; serialización HTTP canónica y JSON duplicado; T07 presencia y Outbox; T08–09 privacidad/UI; T11 secretos y rotación; T12 rendimiento; T13 MariaDB/OFW y pruebas de fallos; T14 despliegue y transiciones. T05, rescate ordinario, catálogos, autonomía, equilibrio y GDD v0.33.0 parcial conservados. No implementación hasta T15.

## Referencias de combate v0.18.0

Reservas especializadas y compromisos atómicos; combate PvP/PvE común, admisión, snapshots, turnos, precisión, huidas, ciclos Nul, pérdidas, botín y rescate. Dos referencias Python reproducidas byte a byte; no validación de producción. [Validador conjunto](action-engine/validation/README.md). Los paquetes históricos se conservan sin cambios. No modifica referencias T05.

## Referencia temporal v0.19.0

[Validador conjunto](action-engine/validation/README.md): 79 comprobaciones específicas de modelos, 1680 combinaciones de daño, 4096 de reservas, 60000+60000 sorteos, 250000 botines, 38 tiradas y 48 palabras RNG contrastadas Python/PHP. Sin BD ni certificación de producción.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.1–5](realtime.md) aprobados en v0.20.0: presencia por vigencias y generación, no reactivar expiradas, lock de jugador compartido con admisión, service_instances relevantes antes de cuenta/jugador. +2 columnas en conexiones, total diseño209/2148. T06 permanece cerrado y referencias matemáticas intactas. Pendientes de integración T07.6–10/T11/T12/T13/T14.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../consolidation/06-engine-consistency.md) y [registro](../consolidation/07-engine-registry.md) consolidan jerarquía14 niveles, padres, causalidad, correlación/idempotencia/JSON, RNG, transiciones y recuperación. R01.4–6 aprobados; matriz física exhaustiva/FK, exactitud de identidades externas, parser PHP, prueba concurrente y T13 pendientes. No DDL ni nuevas rutas.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.7 aprobado](testing/07-concurrency-recovery.md). T13.7: 24 CONC +14 REC aprobados/previstos; MariaDB real, conexiones/procesos independientes, barreras de prueba y fallos controlados, ambos órdenes, estado final e invariantes. Conservar 14 niveles/LockPlan, fechas efectivas, reservas, fencing, commit incierto, reintentos por paso y caída infra diferenciada, recuperaciones administrativas existentes. Matriz física por tabla/ordinal/FK/índice e identidades de efecto pendientes T15 antes de implementar cada dominio. No pruebas reales ejecutadas. Identidad TTL de vencimiento agregado aprobada T13.7: `ev1:presence:ttl:<playerId>:<gameplayEpoch>:<connectionEpoch>:<revision>:<effectiveAt>`, decimal canónico positivo, fecha UTC ms, ASCII case-sensitive, máximo112 bytes con INT UNSIGNED + tres BIGINT positivos y fecha24; límite128. Candidato, no prueba de desconexión; revalidar y conservar hueco histórico real, no descartar por revisión mayor sin comprobar. Cierres/revocación/generación no se fuerzan a este formato, identidades adicionales pendientes si requieren registro.
