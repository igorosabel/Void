# T06.4 — Transacciones, bloqueos y orden causal

**Aprobado · TDD v0.17.0.** [Índice](../action-engine.md) · [Servicios T04](../backend-services.md) · [Integridad](../schema-integrity.md) · [Materialización](../universe-generation/07-materialization.md)

## Autoridad, aislamiento y transacción

MariaDB/InnoDB común para FPM, WS, worker, tasks y admin. `TransactionManager` propietario de apertura/commit/rollback; `TransactionContext` comparte PDO, instante y correlación; coordinador organiza efectos, servicios de dominio participan, motores/calculadores sin persistencia. ORM OFW y SQL parametrizado explícito deben usar misma conexión; comprobar rollback real, sin nuevo ORM. No commits parciales de servicios, ni llamadas de red o notificaciones WS dentro de transacción. Outbox y efectos persistentes en mismo commit; distribución posterior T07.

READ COMMITTED inicial por conexión de ApiVoid, no configuración global del servidor compartido; REPEATABLE READ para consultas que requieran snapshot, no SERIALIZABLE general. Lecturas revalidan tras locks. `SELECT ... FOR UPDATE`, UNIQUE/CHECK/FK y revision complementarios; revisión no sustituye bloqueo. Usar fila padre estable para proteger conjunto incluyendo inserciones ausentes: players (ocupación/ubicación), inventories (entradas/capacidad), body_resources (reservas/restante), universe_nodes (llegadas/autoría), celestial_bodies (exploración), mercado NPC (stocks), publicación bazar (pujas y cierre). Todos los escritores, incluidos admin/tasks, deben adquirir misma protección. No confiar en lock de fila inexistente bajo READ COMMITTED.

## Jerarquía inicial

| Orden | Familia |
|---:|---|
| 0 | Exclusión topológica nominal, si necesaria |
| 1 | Estado operativo global y versión activa |
| 2 | Cuentas, autorización e identidad idempotente |
| 3 | Personajes participantes |
| 4 | Nodos interestelares |
| 5 | Cuerpos celestes |
| 6 | Instalaciones, bases, mercados, compromisos compartidos |
| 7 | Naves, hangares, depósitos |
| 8 | Yacimientos naturales |
| 9 | Inventarios |
| 10 | Saldos y reservas económicas |
| 11 | Operaciones, combates y acontecimientos asociados |
| 12 | Progreso personal, estadísticas y misiones |

Dentro de familia: orden fijo de tablas, IDs numéricos ascendentes. Adquirir únicamente necesarias. El registro exhaustivo por tabla y las dependencias FK/inserciones quedan pendientes antes de implementar. Efectos, auditoría y Outbox respetan FK y se confirman juntos. Las transacciones técnicas de claim no adquieren locks de negocio; resolución posterior sí usa jerarquía y verifica token bajo lock. No adquirir padre anterior tardíamente.

`LockPlan`: leer preliminarmente, construir/ordenar, adquirir dentro de transacción, revalidar. Si aparecen necesidades de nuevos locks no previstos, rollback y reconstruir, no invertir orden. No reutilizar ORM anterior a rollback. `LockManager`, `LockTarget`, `TopologyLock`, `TransactionRetryPolicy` nombres orientativos en Infrastructure/Database; `CausalReconciliationService` en Service/Operation. Posible utilidad OFW futura, no añadir ahora al framework ni a su lista de acuerdos sin revisión.

## Barreras globales

`system_runtime_state` ID1: bloqueo compartido por PK (`LOCK IN SHARE MODE`) para admisión y resolución ordinarias; exclusivo (`FOR UPDATE`) para cambio de modo o publicación de reglas. Compartidos compatibles; no upgrade tardío. Mantener hasta commit, modo y versión coherentes. T06.9 precisará mantenimiento; transacciones técnicas de claim no sustituyen barrera de resolución. Evitar mantener locks esperando servicios externos.

Cambios topológicos serializados con `GET_LOCK('void.production.topology', 2)` (nombre por entorno/universo, ejemplo). Sólo continuar si retorno 1; obtener antes de cualquier lock de juego, sobre mismo PDO; transacción después de obtener; RELEASE_LOCK en finally tras commit/rollback. GET_LOCK pertenece a conexión, no a transacción. Cerrar/descartar conexión si no se garantiza liberación. Aplica a inicialización, escaneo que crea conexiones, avance protegido; no consulta/escaneo resuelto, viajes, materialización de nodo reservado sin alterar topología, extracción ni combate. Si cambia alcance, reconstruir plan. Unicidad XY sola no garantiza separación mínima. Ver [T05](../universe-generation.md). Referencias técnicas: [MariaDB SET TRANSACTION](https://mariadb.com/kb/en/set-transaction/), [FOR UPDATE](https://mariadb.com/kb/en/for-update/), [GET_LOCK](https://mariadb.com/kb/en/get_lock/).

## Concurrencia de recursos

Disponible = restante físico − suma de reservas activas; 0 ≤ reservado ≤ restante ≤ máximo. Dos peticiones sobre 40 disponibles con tiradas32/28 obtienen 32/8 o 12/28 según orden de contratación bajo lock, limitadas también por espacio y reglas de dominio. Si no queda cantidad viable rechazar contratación. Reservar no consume físicamente; finalizar consume, cancelar libera. No contador duplicado inicialmente mientras rendimiento adecuado. Lock de inventario protege capacidad. T06.6 precisa reservas y reconciliación.

## Causalidad

No cola global total; orden efectivo dentro de ámbitos de dependencia compartidos: personaje, nodo, cuerpo, yacimiento, mercado, subasta, combate. Acontecimientos independientes pueden resolverse según prioridad del worker. Acontecimiento de prioridad alta no adelanta a antecedente de menor prioridad que modifica su estado. Antes de admitir mutación o confirmar resultado, detectar antecedentes efectivos no terminales aunque tengan backoff, claim ajeno o revisión. Incluir precursores capaces de generar acontecimientos aún no persistidos (derrota→rescate). No asumir que sólo los registros actuales definen causalidad; registro de dependencias por dominio pendiente T06.6–8/10.

| Empate efectivo | Regla |
|---|---|
| Finalización / cancelación voluntaria | Finalización |
| Llegadas al mismo destino desconocido | Menor ID de operación |
| Primeras exploraciones del mismo cuerpo | Menor ID de operación |
| Reset / finalización extracción | Reset primero |
| Puja / vencimiento | Vencimiento primero (puja estrictamente anterior) |
| Finalización ordinaria / ataque | Finalización primero |

Turno/huida/derrota y otros empates específicos T06.7. Usar fecha efectiva, no availableAt/next_run_at de retry ni orden de adquisición del lock. No resolver recursivamente otra operación mientras se mantienen locks del trabajo actual. Liberar/revertir, reconciliar mediante servicio común en transacción independiente, repetir plan/revalidación. Nueva petición toma instante tras adquirir locks. REST reconciliación máximo 10 acontecimientos y 500ms monotónicos inicialmente; no interrumpir transacción actual por presupuesto. Si queda antecedente imprescindible devolver conflicto temporal, nunca encolar solicitud voluntaria. El tiempo máximo real puede superar el presupuesto por un paso costoso o espera de lock.

## Primer descubridor

T05.7: una materialización/autoría/recompensa global y conocimiento personal posterior. Admisión de viaje interestelar bloquea destino universe_nodes antes de fijar inicio, calcular vencimiento y registrar operación/destino. Resolución bloquea mismo nodo; consultar llegadas no terminales por `(scheduled_end_at, operation_id)` incluyendo pending, processing, requires_review. Aplicar análogo a exploración bajo lock de celestial_bodies. La barrera de admisión con duración positiva evita introducir nuevos antecedentes invisibles en resolución (supone reloj sin anomalía grave; T06.9). Si existe anterior elegible, no adjudicar a posterior; si se confirma anterior, posterior llega normalmente sin premio global; si anterior se cierra legítimamente sin descubrimiento, recalcular. Si requiere revisión, mantener dependencia y exponer incidencia a admin. Resolver antecedente fuera de transacción actual, no adquirir locks de otros personajes arbitrariamente. No prometer que un fallo en una primera llegada no afectará otras.

Reset natural: ejemplo restante100 reservado30, máximo10000. Finalización antes 03 UTC: restante70, después reset10000. Empate o posterior: reset10000 conservando reserva30, después consumo→9970. Resolver anteriores antes de reset, preservar reservas activas, misma protección del yacimiento para task y operación. Ciclos omitidos y commits por lotes T06.8.

## Conflictos técnicos

Deadlocks posibles incluso con orden por FK/índices. Máximo 3 intentos transaccionales (2 adicionales), backoff aleatorio técnico 20–50ms y 50–100ms, timeout de espera de lock de fila 2s inicial por conexión. No son límite global de una petición. Rollback completo ante deadlock/timeout, recargar, planificar y revalidar; no reintentar sólo SQL. Sin azar procedural para backoff. Contrato previamente persistido no cambia. Agotamiento se clasifica T06.5, no multiplicar indiscriminadamente intentos. Commit de resultado desconocido: abandonar conexión incierta y comprobar identidad/resultado persistente desde conexión sana antes de repetir efectos. No asumir rollback. Token de claim y su vigencia comprobados bajo lock en transacción de efectos; no reemplazar mientras ésta mantiene lock (detalle T06.5).

## Índices y pruebas pendientes

Candidatos: interstellar_travels(destination_node_id,operation_id), exploration_operations(body_id,operation_id), extraction_operations(body_resource_id,operation_id), reservas de yacimiento/inventario por padre y estado; revisar cobertura y EXPLAIN, no DDL aprobado. Probar PDO/ORM misma conexión, compras última unidad, extracciones, transferencias cruzadas, doble inicio, escaneos cercanos, empate llegada/autoría, admisión concurrente y primera llegada en revisión, ataque/fin, reset, publicación/contratación, mantenimiento, deadlock/timeout, commit incierto, rollback Outbox. Forzar intercalaciones con conexiones independientes y MariaDB real (T13). No ejecutadas aún.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.4](../realtime/04-presence.md): incorporar service_instances relevantes a LockPlan inmediatamente después de barrera global y antes de cuentas/jugadores, orden estable IDs; expiración/cierre/renovación coordinados con admisión, replan sin violar jerarquía. Invalidación de instancia sin lock de todos los jugadores; reconciliación individual y dependencias trade. Registro exhaustivo y pruebas MariaDB pendientes.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../../consolidation/06-engine-consistency.md) consolida14 niveles (0–13) incluyendo service_instances antes de cuentas/jugadores. [Registro](../../consolidation/07-engine-registry.md): padres y locks por dominio, precursores, replan y desempates. Mantener GET_LOCK/compartido global, READ COMMITTED, reintentos y presupuestos. No matriz física exhaustiva ni prueba concurrente hasta T13/T15.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.7 aprobado](../testing/07-concurrency-recovery.md). T13.7: 24 CONC +14 REC aprobados/previstos; MariaDB real, conexiones/procesos independientes, barreras de prueba y fallos controlados, ambos órdenes, estado final e invariantes. Conservar 14 niveles/LockPlan, fechas efectivas, reservas, fencing, commit incierto, reintentos por paso y caída infra diferenciada, recuperaciones administrativas existentes. Matriz física por tabla/ordinal/FK/índice e identidades de efecto pendientes T15 antes de implementar cada dominio. No pruebas reales ejecutadas.
