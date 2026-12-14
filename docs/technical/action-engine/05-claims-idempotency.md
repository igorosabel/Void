# T06.5 — Reclamaciones, reintentos e idempotencia

**Aprobado · TDD v0.17.0.** [Índice](../action-engine.md) · [Transacciones](04-transactions-causality.md) · [Modelo](../data-model/07-operations.md) · [Contrato API](../api-contract.md)

## Tres protecciones

Idempotencia HTTP por identidad de petición; lease/estado/paso para resolución; unicidad de negocio persistente para cada efecto. No son alternativas. MariaDB autoridad, efectos y transición en la misma transacción; no confiar sólo en memoria, revisiones o lease.

## Lease

`operations.status=processing`, `claim_token=bin2hex(random_bytes(32))` (64 hex), `claimed_by` identifica ejecutor, `claim_expires_at` UTC. Token nuevo por adquisición, secreto (no UI/admin/log), independiente de RNG del juego. Duración inicial 30000 ms, renovación durante preparación prolongada cada 10000 ms, recuperación global cada 300000 ms, también bajo demanda desde caducidad. Lease protege intento de procesamiento, no duración de juego.

Adquisición: transacción técnica breve, lock de operación, comprobar estado/revision/disponibilidad/permiso, tomar referencia UTC tras lock, crear token/expiración y registro operation_attempts, commit. No locks de negocio en esta fase. Si claim vigente ajeno no duplicar; si terminal descartar; si caducado recuperar antes de reclamar. Exclusividad comprobada también en transacción de resolución siguiendo LockPlan. Verificar token, estado, paso y vigencia bajo lock antes de efectos y antes de commit; mantener lock hasta terminar transacción. Si insuficiente vigencia, rollback seguro. Un commit que se hace visible después de expirar no permite takeover mientras mantiene lock: no prometer precisión temporal del instante físico de commit. Un antiguo ejecutor no puede confirmar tras sustitución de token. Caducidad no libera locks InnoDB. Renovación condicional al token vigente y now < expiry; no resucitar caducado. No renovar desde otra conexión que espere nuestros propios locks. No transacciones abiertas durante preparación larga o espera.

Recuperación: revalidar bajo lock; si terminal no tocar; si vigente respetar; cerrar intento abandonado con claim_expired, conservar contrato, fechas, compromisos, pasos, ocupación y azar. Programar recuperación si presupuesto lo permite, si agotado requires_review. En caso de commit incierto comprobar persistencia antes de decidir. No confundir heartbeat con lease.

## Reintentos y clasificación

5 adicionales por acontecimiento/paso, no 5 intentos totales. Base1000ms factor2, cap60000ms; D(n)=min(60000,1000*2^(n−1)) para n=1..5, desde fallo registrado. Esperas 1,2,4,8,16s; suma31s sin procesamiento ni scheduling. original+5 fallidos→requires_review. `retry_count` reintentos automáticos programados/consumidos por el paso actual; al confirmar paso correcto multipaso vuelve a cero para el siguiente; historial acumulado no se reinicia. No incrementar nuevamente por adquirir un intento ya programado ni por aplazamiento causal; distinguir un intento administrativo para que su fallo no otorgue nuevo presupuesto. Formalizar persistencia/recuperación del origen del intento y paso en T06.10 antes de implementación; no alterar contador por un éxito del mismo paso salvo transición al siguiente.

| Situación | Tratamiento |
|---|---|
| Obsoleto / terminal / lease ajeno | Descartar o esperar, sin consumir retry |
| Dependencia causal pendiente | Aplazar sin consumir retry |
| Deadlock/timeout recuperable | Hasta 3 intentos transaccionales T06.4 |
| Fallo transitorio de resolución o lease abandonado | Retry temporal si elegible |
| Configuración histórica ausente / invariante rota | requires_review inmediato |
| Rechazo de requisitos / derrota | Resultado de negocio, no error técnico |
| Commit incierto | Recuperar resultado antes de repetir |

Caída general MariaDB: suspender actividad, reconectar con backoff de infraestructura, diagnosticar sin agotar artificialmente miles de contadores. Al volver comprobar efectos/reclamaciones; resolver tratamiento de expiraciones durante indisponibilidad global en T06.9. Backoff infraestructura concreto pendiente. `requires_review` mantiene reservas y ocupación; no finalización ficticia. Aborto sólo específico seguro T06.2.

`operation_attempts`: UNIQUE(operation_id,attempt_number), número secuencial de intentos reclamados incluidos pasos exitosos y aplazamientos; no contar cada polling ni SQL retry interno. Fecha efectiva en scheduled_at, inicio/fin reales y duración monotónica donde medible, ejecutor, código saneado. Catálogo propuesto y aprobado: running, succeeded, retryable_error, permanent_error, claim_expired, deferred. Cerrar intento y transición conjuntamente; antiguo ejecutor no modifica historial ajeno. Duración abandonada puede quedar desconocida, no inventar medición. No token, secretos ni excepciones sensibles. Admin retry solo requires_review, revisión esperada, razón, autorización y auditoría; un intento explícito, mismo resolutor/contrato, no reiniciar presupuesto del paso; si falla vuelve a revisión, incluso si lease de intento admin caduca; éxito intermedio permite ciclo normal. Correlacionar intento admin y su solicitud idempotente; detalle exacto de respuesta T04.7 y recuperación pendiente.

## Idempotencia HTTP

Contrato I/I-R de T04: `Idempotency-Key` UUID v4 generado una vez por intención; repetir mismo valor al recuperar, nueva intención voluntaria nueva clave. Ámbito cuenta jugador/admin + action_code + clave; dos índices UNIQUE separados según actor no nulo, no una combinación con NULL ambiguo. Autenticar y autorizar actualmente antes de replay. Validar formato e identidad, calcular huella SHA256 de versión contractual API, acción, IDs/path, revisión esperada y parámetros tipados que definan intención. No incluir requestId, tiempo, secreto ni versión activa de reglas; no invalidar replay por cambio de reglas. Reordenar objetos no cambia huella, preservar listas significativas; BIGINT cadena decimal canónica, decimales escala DTO, booleanos reales, NULL significativo, omitidos sólo defaults explícitos. Rechazar claves JSON duplicadas antes de perderlas en decodificación; comprobar OFW. Serializador exacto/casos Unicode/versión contractual y equivalencias tipadas a probar, no confundir con snapshot procedural.

| Caso | Resultado |
|---|---|
| Nueva clave | Validar/ejecutar |
| Misma clave/huella | Replay resultado original autorizado |
| Misma clave/distinta huella | 409 IDEMPOTENCY_KEY_CONFLICT |
| Original en curso | Espera acotada o conflicto temporal, misma clave |
| Original revertida | Nuevo intento seguro |
| Sesión revocada/sin autorización | Rechazo |

La identidad se comprueba antes de precondiciones mutables alteradas por operación original (stock, saldo, revisión). Revalidar autorización actual sobre resultado; no devolver información ya no autorizada. Mantener response_status y payload mínimo/operation_id, completed_at, expires_at; meta requestId/serverTime nuevos, revisiones evitan regresión visual. En la misma transacción se protege/adquiere identidad antes de efectos y confirma resultado; unicidad serializa concurrentes. Si colisión, comprobar huella/estado tras finalizar intento de transacción correspondiente; no INSERT IGNORE indiscriminado. No efectos y clave por commits separados; rollback no deja compra huérfana. Una operación temporal creada se devuelve según contrato (201, no esperar fin), replay de contratación no ejecuta resolución adicional. Ejemplo nave50000 desde150000: misma clave repetida compra una, saldo100000; nueva intención compra otra si elegible.

Retención inicial configurable 7 días desde confirmación; limpieza diaria no elimina pendientes o registros necesarios para recuperación incierta. Cliente conserva intención durante recuperación, no reintenta automáticamente tras caducidad desconocida, consulta estado y nueva confirmación cuando proceda. Una clave eliminada puede resultar indistinguible de nueva; no prometer idempotencia HTTP ilimitada. Correlaciones permanentes de negocio independientes. T11/cliente define persistencia local/seguridad y casos de autorización.

## Idempotencia permanente y azar

Identidades lógicas de efectos: descubrimiento sistema/cuerpo global, extracción operation_id, combate+turno UNIQUE, combate+beneficiario+tipo, misión+recompensa, publicación bazar/venta, entidad+ciclo reset, corrección admin. Ejemplos `discovery:system:148`, `discovery:body:972`; registro exhaustivo de correlaciones y límites pendiente por dominio. No duplicar movimientos de inventario, crédito, combustible, contribución de misión o premios. Validar colisiones, no ocultar inconsistencia. No afirmar protección perpetua de nuevas compras voluntarias después de borrar clave HTTP si carecen de identidad permanente independiente de petición.

Extracción: cantidad sorteada y reservada (ej.38 Titanio) permanece en reintentos, no resorteo. Para azar durante resolución aún no comprometido (ej. vestigio), RNG privado por acontecimiento lógico estable, ámbito y clave privada, independiente de RNG procedural y credenciales. Ej. `extraction.1050.lore.chance`, `extraction.1050.lore.selection`. Misma tirada subyacente al reintentar; elección válida sobre estado revalidado. No adelantar resultados secretos al jugador. Contrato binario, identidad estable ante rollback de contratación, versión/rotación y conservación de claves pendientes T06.10/T11; no utilizar ID autoincremental transitorio como semilla irreversible antes de commit sin definir estrategia. Efectos persistentes no se resortean.

## Otros proveedores y tasks

Vencimientos no operations (bazar, negociación, misión, Nul): lock padre, revalidar estado/vencimiento, efectos y unicidad en transacción breve. No operations ficticias ni presuponer lease/retry persistente idéntico. Sus incidencias y recuperación detalladas T06.7–8. `scheduled_task_runs` UNIQUE(task_code,run_key); identidad lógica por tarea/ciclo (ej. 2026-12-11, 2026-12-11T13 UTC horario). Evitar ejecuciones incompatibles de ciclos distintos; fencing por lote, recuperación por entidad/ciclo y resultado persistente; no resetear 700 ya confirmados de 1000 al recuperar mismo ciclo. last_reset_date por entidad y causalidad; no confiar sólo en estado de tarea. Protocolo completo T06.8/9.

## Pruebas obligatorias (pendientes)

Worker/REST simultáneo, caída antes/después de claim, durante resolución y después de commit, lease expirado y ejecutor antiguo, renovación inválida, rollback, intento admin abandonado, 6 intentos fallidos y revisión, contador por paso y diferidos, caída BD, dos compras misma clave, distinta huella, JSON reordenado/duplicado, revocación, replay posterior a cambio de stock/reglas, expiry y recuperación, extracción/reward/turno únicos, reset parcial y corrección auditada. Usar reloj controlado y conexiones independientes a MariaDB; terminar procesos en puntos controlados. Sin pruebas de producción ejecutadas.

## Cierre T11.11–12
Idempotencia completada7d, intentos técnicos terminales90d salvo referencias. No purgar pendientes/incertidumbre ni correlaciones permanentes. Replay revalida autorización/privacidad actuales (incluida caducidad de mensaje), no reevaluar condiciones consumidas. Cierre cuenta no destruye referencias, resolutor interno autorizado lee retiradas según contrato, no contrata nuevas. Matriz liquidación y FK T13. Cuota técnica independiente de transacción/replay.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../../consolidation/06-engine-consistency.md): SHA256 del objeto de intención tipado `{contract,action,path,query,body}`, normalización DTO explícita, sin secretos/fecha/requestId/reglas activas. JSON duplicado se rechaza incluso por escape equivalente. [Registro](../../consolidation/07-engine-registry.md) event_key, correlación ≤100 ASCII, m1:hash compuesta, no confundir lease/retry/idempotencia/permanente. Retención7d intacta. Parser PHP y matriz exacta de efectos pendientes.
