# T06 — Motor de acciones, tiempo y concurrencia

**Checkpoint:** TDD v0.18.0 · 11 de diciembre de 2026.
**Estado:** T06.1–7 aprobados y consolidados (7/10); siguiente T06.8. T01–T05 cerrados como diseño (5/15 bloques completos).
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
| T06.8 Reposiciones, vencimientos y tareas periódicas | Siguiente |
| T06.9 Mantenimiento, recuperación e integración administrativa | Pendiente |
| T06.10 Validación conjunta y cierre | Pendiente |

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

## Pendientes que no deben confundirse con decisiones cerradas

- T06.6 aprobado: pendientes unicidad física/FK/índices, privacidad de reservas y pruebas concurrentes, rescate ordinario/recuperación cuantitativa; depósitos administrativos T06.9.
- T06.7A–C aprobado: pendientes presencia T07, recuperación de fecha efectiva Nul y trabajo no registrado en operations, catálogo definitivo, pruebas MariaDB, balance y RNG privado T06.10/T11.
- T06.8: reset 03 UTC por entidad y ciclo, ciclos omitidos, tareas idempotentes, vencimientos fuera de operations, gestión persistente de sus errores y concurrencia entre ciclos. T06.9: mantenimiento, recuperación de incidencias y anomalías de reloj, seguridad de abortos, supervisión y backoff de infraestructura.
- T06.10/T11: contrato binario y versionado/rotación de RNG privado de acontecimientos; detección de claves JSON duplicadas, canonicalización exacta y validación de identidad y autorizaciones. T07/T08: sincronización, revisiones visibles, deduplicación y latencia cliente.
- Antes de implementación: registro exhaustivo de bloqueos por tabla, dependencias causales y claves permanentes por dominio; comprobar que cada fecha de acontecimiento sigue recuperable tras fallo/retry/review, y que los intentos administrativos y diferidos conservan el presupuesto correcto incluso al caducar. Resolver cualquier ampliación explícitamente. Índices candidatos, no DDL aprobado.
- T12/T13/T14: EXPLAIN, costes de materialización, latencias, pruebas con PDO/OFW y MariaDB real, caída antes/durante/después de COMMIT, supervisión y recuperación. Sin garantía de ausencia de deadlocks o tiempo máximo de resolución. Pruebas conceptuales y simuladores previos no equivalen a benchmarks.
- T05 conserva sus referencias y pendientes (catálogo final, RNG procedural, topología opcional, visual, equilibrio, autonomía y recuperación). GDD v0.32.1 + cierre v0.33.0 parcial, sin reconstruir datos faltantes. No iniciar implementación hasta T15.

**Modelo sin cambios:** 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. Los tres apartados restantes deberán aprobarse antes de cerrar T06.

## Referencias de combate v0.18.0

Reservas especializadas y compromisos atómicos; combate PvP/PvE común, admisión, snapshots, turnos, precisión, huidas, ciclos Nul, pérdidas, botín y rescate. Dos referencias Python reproducidas byte a byte; no validación de producción. [Validador conjunto](action-engine/validation/README.md). Los paquetes históricos se conservan sin cambios. No modifica referencias T05.
