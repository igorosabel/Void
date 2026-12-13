# T04.6.6 — Operaciones, incidencias y correcciones controladas

**Aprobado · TDD v0.11.0 · 11 de diciembre de 2026.** 25 endpoints tras T06, no implementación. [Índice](../admin-api.md) · [Operaciones](../data-model/07-operations.md) · [Administración](../data-model/12-administration.md) · [Cálculos](../calculation-rules.md).

## Catálogo y acceso

Inspeccionar sin modificar, recuperar efecto legítimo pendiente, compensar efecto incorrecto confirmado, reparación estructural excepcional independiente. No SQL arbitrario ni CRUD patrimonial. Prefijo /api/v1; ADMIN lectura/preview, AWRITE mutación justificada I (UUIDv4), R revisión o condiciones; acceso patrimonial sensible auditado. Status no fijados candidatos T04.7.

| Método | Ruta | Componente | Acceso |
|---|---|---|---|
| GET | `/admin/operations` | GetAdminOperationsComponent | ADMIN |
| GET | `/admin/operations/:operationId` | GetAdminOperationComponent | ADMIN |
| GET | `/admin/operations/:operationId/attempts` | GetOperationAttemptsComponent | ADMIN |
| GET | `/admin/operations/:operationId/reservations` | GetOperationReservationsComponent | ADMIN |
| POST | `/admin/operations/:operationId/retry` | RetryOperationComponent | AWRITE I/R + reauth reciente |
| POST | `/admin/operations/:operationId/cancel` | AdminCancelOperationComponent | AWRITE I/R + reauth reciente |
| GET | `/admin/incidents` | GetSystemIncidentsComponent | ADMIN |
| GET | `/admin/incidents/:incidentId` | GetSystemIncidentComponent | ADMIN |
| POST | `/admin/incidents` | CreateSystemIncidentComponent | AWRITE I |
| POST | `/admin/incidents/:incidentId/acknowledge` | AcknowledgeSystemIncidentComponent | AWRITE I/R |
| POST | `/admin/incidents/:incidentId/resolve` | ResolveSystemIncidentComponent | AWRITE I/R |
| POST | `/admin/incidents/:incidentId/retry-work` | RetryIncidentWorkComponent | AWRITE I/R + reauth reciente |
| GET | `/admin/economy/movements/:kind` | GetAdminEconomyMovementsComponent | ADMIN |
| GET | `/admin/economy/movements/:kind/:movementId` | GetAdminEconomyMovementComponent | ADMIN |
| GET | `/admin/economy/npc-transactions` | GetAdminNpcTransactionsComponent | ADMIN |
| GET | `/admin/economy/markets/:installationId` | GetAdminMarketStateComponent | ADMIN |
| GET | `/admin/economy/direct-trades/:tradeId` | GetAdminDirectTradeComponent | ADMIN |
| GET | `/admin/economy/bazaar/listings` | GetAdminBazaarListingsComponent | ADMIN |
| GET | `/admin/economy/bazaar/listings/:listingId` | GetAdminBazaarListingComponent | ADMIN |
| POST | `/admin/integrity/check` | CheckEntityIntegrityComponent | ADMIN |
| POST | `/admin/integrity/reservations/preview` | PreviewReservationReconciliationComponent | ADMIN |
| GET | `/admin/corrections` | GetAdminCorrectionsComponent | ADMIN |
| GET | `/admin/corrections/:correctionId` | GetAdminCorrectionComponent | ADMIN |
| POST | `/admin/corrections/preview` | PreviewAdminCorrectionComponent | ADMIN |
| POST | `/admin/corrections` | ExecuteAdminCorrectionComponent | AWRITE I/R + reauth reciente |

## Operaciones

Filtros tipo,estado,participante,nave,intervalo,versión,error,reintentos,vencimiento. Estados pending/processing/completed/failed/cancelled/requires_review; overdue, reclamación vencida derivados. failed fallo definitivo resuelto, no agotamiento de reintentos; discrepancia funcional antigua a cerrar T06, recuperación automática hasta cinco y luego requires_review, conservar compromisos. Ficha: identidad y participantes, contrato y snapshot tipado, inicio/vencimiento/siguiente, reclamación sin token, intentos/error saneado, resultado, reservas, incidencias/correcciones. Contexto combate paginado. Fechas efectiva y real separadas (ADM-06); no consultar para resolver. operation_attempts total intentos vs fallos técnicos, pasos correctos no agotan reintentos.

Retry `{expectedRevision,reason,incidentId?}` solo requires_review y reclamación exclusiva común; no tomar lease válido ni reintentar completed. Un intento explícito, conservar historial/contador, resolutor original, verificar efectos ya confirmados, mantener condiciones y sorteos (ejemplo 38u Titanio), idempotencia permanente de efectos además HTTP. Si falla vuelve a revisión con reservas; paso válido multipaso sigue ciclo normal. Procesamiento acotado, no esperar viaje/combate completo; respuesta exacta T04.7. No cambiar fechas causales arbitrariamente. Recuperación también puede registrarse como corrección cuando corresponda, mismo ejecutor, no duplicar efectos.

Cancel `{expectedRevision,reason}` reusar política normal, no exigir conexión jugador: exploración/extracción/recarga solar/reparación/construcción/ampliación antes de vencimiento; viajes internos/interestelares, combate y rescate derrota no; rescate ordinario pendiente. Liberar compromisos según dominio, sin premio parcial. No forzar status completada/cancelada; aborto técnico distinto, solo ejecutor seguro implementado.

## Incidencias

Automáticas worker/integridad/economía/generación/tareas o manuales. Gravedad info/warning/error/critical candidata. Agrupar anomalía lógica mediante deduplication_key/occurrence_count bajo unicidad concurrente T06; nueva si reaparece tras cierre. open/acknowledged/resolved/dismissed; reconocer no resuelve ni asigna exclusividad. Alta manual código reconocido, gravedad, descripción, motivo, referencias tipadas opcionales. Acknowledge revisión; resolve `{decision:resolved|dismissed,expectedRevision,resolutionNote}`. Impedir cerrar anomalía verificable bloqueante no solucionada; manual justificada si no verificable. No modifica patrimonio ni sanciona automáticamente. Correcciones enlazadas por incident_id, cierre inmutable.

## Inspección económica

kind cerrado credits|inventory|fuel, adaptadores y filtros especializados, no nombre tabla. Mostrar todas las líneas de movimiento, correlación con transacciones y correcciones; emisión/retirada/transferencia distintas, suma deltas=emitidos−retirados. Bazar 10000cr, comisión lote 2%, vendedor 9800, retiro 200. Mercados: stock base y actual, reset/ciclo/versión, bienes y modelos; stock actual puede exceder base por ventas, precios personalizados no universales; no ejecutar reset ni otorgar conocimiento. Trade detalle participantes/estado/oferta y revisión estado/aceptaciones/compromisos/resultado, no editar ni aceptar por jugadores. Bazar lista y detalle con pujas históricas/activas, reservas, venta única y recogidas parciales; no declarar ganadora manualmente. Auditar datos individuales.

## Integridad y conciliación

POST check `{target:{type:player,playerId},checks:[wallet,inventories,active_operation]}` ejemplo; registro cerrado, otros ámbitos nave, combustible, operaciones, comercio, universo, progresión. Acotado por entidad, tareas/CLI para global, sin reparación automática. Preview reservations determina origen y compromisos de credit_reservations, inventory_item_reservations, inventory_capacity_reservations, ship_fuel_reservations, body_resource_reservations y plazas/usos; no seleccionar arbitrariamente. Origen pendiente/vencido/en revisión conserva reservas; liberar solo huérfana comprobada, no si consumo/efecto ambiguo. Saldo 10000 reserva3000 libera→disponible10000, saldo no cambia. Distinguir exceso legítimo por reducción de límites de incoherencia (reservas>saldo, nueve componentes). No destruir patrimonio legítimo.

## Correcciones tipadas

Reutilizar admin_corrections y admin_correction_effects; registro cerrado ejecutores, tipos realmente disponibles en representación de preview/listado (ubicación exacta T04.7); no habilitar sin implementación segura. Tipos candidatos aprobados:

| Tipo | Política |
|---|---|
| credit_adjustment | Delta exacto, WalletService, libro compensatorio ADM-03. No saldo negativo, no tocar reservado, no retirada parcial tácita ni deuda/embargo. Referencia movimiento cuando identificable y límite total compensado aun distinta clave HTTP. |
| inventory_adjustment | Inventario propio concreto, goodId y delta; entrada capacidad libre, salida no reservado. Sin componentes instalados, carga misión ni inventario cerrado; no agravar exceso. Administración puede restituir a distancia. |
| fuel_adjustment | Depósito concreto, DECIMAL exacto y libro ship_fuel_movements, no superar máximo/retirar comprometido ni nave en operación incompatible/combate. |
| reputation_adjustment | Personal por civilización, no afinidad ni efectos PvP/otras razas; delta solicitado y aplicable bajo límites, history. |
| reservation_reconciliation | Plan comprobado del preview, conservar legítimas y ambiguas. |
| operation_recovery | Resolutor original y efectos únicos, sin volver a sortear. |
| operation_technical_abort | Solo estrategia específica segura, comprobar efectos, liberar compromisos y acción principal; mantenimiento y aislamiento. No aborto genérico viajes/combates/rescate. |
| statistics_rebuild | Reconstruir desde hechos verificables, cobertura suficiente, fuentes/periodo, corregir contadores y récords arriba/abajo; inconcluso si historial insuficiente. No set contador arbitrario. |
| achievement_reconcile | Conceder omitido, revocar error/fraude, restaurar probado; preservar fila UNIQUE(player_id,achievement_id), historial auditoría, limpiar featured_achievement_id y revisión preferencias si revocado; no reconceder fraude automáticamente. |
| orbital_correction | Inicialmente solo periodo con fase anterior en época nueva; mantener posición angular, viajes contratados; mantenimiento y estrategia probada. |
| report_resolution_correction | Rectificar resolved↔dismissed, no volver pending; conservar original en auditoría, aviso privado al denunciante, no sanción/levantamiento automático. |

Compensaciones no cuentan como extracción, ingreso comercial, repostaje, combate, misión o récord artificial; reconocer hito legítimo omitido con evidencia, recuperación original actualiza progreso normal una vez. No revocar logro legítimo por gastar créditos o subir umbral. PRO-01 distinguir hechos elegibles.

Preview `{type,playerId?,incidentId?,parameters:{...},reason}` discriminado, ej. credit_adjustment amountDelta:"1500",sourceMovementId:"183". Respuesta canExecute,type,effects tipados antes/delta/después,conditions (revisiones y reglas, compromisos),blockingReasons,requiredServiceMode,confirmationToken opaco ligado actor/propuesta/motivo/condiciones. Sin reservas ni efectos provisionales. POST corrections misma propuesta+token, clave I; revalidar bajo bloqueo, conflicto si cambian condiciones; no sustituir plan. Un tipo puede tener efectos múltiples derivados del ejecutor, no lista arbitraria SQL. Commit único corrección/efectos/libros/auditoría/Outbox/aviso persistente al afectado. Intentos fallidos diagnóstico, no figurar como aplicados. No duplicar avisos normales de recuperación. Modos: ordinarias compatibles en cualquiera; aislamiento explícito para abortos/órbitas y reparación estructural; mantenimiento no detiene worker. Límites y locks T06/T12.

## Integración y verificación

Routes AdminOperations, AdminIncidents, AdminEconomy, AdminIntegrity, AdminCorrections. Servicios AdminOperationQueryService/RecoveryService, SystemIncidentService, AdminIncidentQueryService, AdminEconomyQueryService, AdminIntegrityService, ReservationReconciliationService, AdminCorrectionService/QueryService; políticas CorrectionTypeRegistry, CorrectionPolicy, CorrectionEffectPlan, IntegrityCheckRegistry. Delegar a WalletService, InventoryService, ShipFuelService, ReputationService, OperationService/resolutores, StatisticsService, AchievementService, ReportService. Esquemas AdminOperationDetail, OperationAttempt, OperationReservationSummary, SystemIncidentSummary/Detail, AdminEconomyMovement oneOf, IntegrityCheckRequest/Result, ReservationReconciliationPreview, AdminCorrectionRequest/Preview/Detail/Effect. Eventos operation.requires_review/recovered, incident.created/changed, correction.completed, wallet.changed, inventory.changed, statistics.changed, privado/admin según audiencia.

Errores candidatos 404 ADMIN_OPERATION_NOT_FOUND, ADMIN_INCIDENT_NOT_FOUND, ADMIN_CORRECTION_NOT_FOUND; 409 OPERATION_NOT_RETRYABLE, OPERATION_ALREADY_CLAIMED, OPERATION_RECOVERY_UNAVAILABLE, OPERATION_NOT_CANCELLABLE, INCIDENT_ALREADY_CLOSED, INCIDENT_STILL_UNRESOLVED, RESERVATION_RECONCILIATION_UNSAFE, CORRECTION_CONDITIONS_CHANGED, CORRECTION_INSUFFICIENT_AVAILABLE_CREDITS/GOODS, CORRECTION_CAPACITY_EXCEEDED, CORRECTION_ALREADY_COMPENSATED, CORRECTION_EVIDENCE_INSUFFICIENT, CORRECTION_SERVICE_MODE_REQUIRED; 422 INTEGRITY_CHECK_NOT_SUPPORTED, INTEGRITY_CHECK_LIMIT_EXCEEDED, CORRECTION_TYPE_NOT_SUPPORTED.

Pruebas: observación sin resolución, lease concurrente, preservar sorteo, pérdida de respuesta no duplica, reintento fallido conserva reservas, cancelación elegible/no, dedup incidencia y recurrencia, cierre sin efecto, reserva legítima/huérfana/ambigua, compensación doble con otra clave, saldo/capacidad/carga misión/depósito comprometido, progresión no artificial, evidencia insuficiente, revocación destacado, órbita sin salto fase, rectificación independiente, preview desfasado, rollback auditoría/último efecto, suspensión independiente. MariaDB real T13, no ejecutadas. Sin nuevas tablas/columnas/fórmulas; pendientes locks, dedup físico, recuperación histórica, libros inconsistentes, abortos complejos T06/T12.

## Precisión técnica T06.1–5 (v0.17.0)

[T06.2](../action-engine/02-operation-lifecycle.md) y [T06.5](../action-engine/05-claims-idempotency.md): requires_review conserva compromisos y ocupación; cinco reintentos automáticos adicionales por paso, historial acumulado; intento administrativo único, no reset del presupuesto, vuelve a revisión si falla. Aborto técnico sólo estrategia segura de dominio. Fencing y retry auditado; mostrar dependencias causales y errores saneados, nunca token. Recuperación histórica y casos específicos pendientes T06.9/T13.

## Precisión T06.9–10 (v0.19.0)

POST /api/v1/admin/incidents/:incidentId/retry-work: recuperación de una ejecución event_resolution_runs asociada, requiere identidad de ejecución, contador esperado, motivo, autorización, revisión aplicable e Idempotency-Key. Sólo revisión recuperable; un intento administrativo, conservar presupuesto, fencing, mismo vencimiento y resolutor; si falla o se aplaza por dependencia retorna requires_review. DTO exacto y status a concretar conforme T04.7; sin ejecución arbitraria. Ficha incidencia muestra trabajo asociado y errores saneados, nunca claim_token o rng_seed. Total parte25. [T06.9–10](../action-engine.md).

## Precisión T11.7 (v0.33.0)

Las rutas de esta parte marcadas `reauth reciente` requieren también AdminRecentAuthenticationMiddleware y revalidación definitiva bajo los locks pertinentes; no sustituyen ADMIN/AWRITE/OWNER, motivo, revisión, preview, confirmación ni auditoría. Ventana estricta de 5 minutos desde contraseña y TOTP. Las demás conservan su política explícita y los flujos de ambos factores directos de T11.5. [Matriz completa](../security/07-authorization.md).

