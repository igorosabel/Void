# T04.6.8 — Mantenimiento, comunicaciones, auditoría y supervisión

**Aprobado · TDD v0.11.0 · 11 de diciembre de 2026.** 21 endpoints. [Índice](../admin-api.md) · [Administración](../data-model/12-administration.md) · [Comunicaciones](../data-model/11-social-communications.md). Diseño, no implementación.

## Catálogo

Prefijo /api/v1; ADMIN consulta/preview, AWRITE mutación auditada I (UUIDv4), R revisión/condición. Ambos roles, REST independiente WS/modo, requisitos por acción. Códigos HTTP no fijados candidatos T04.7.

| Método | Ruta | Componente | Acceso |
|---|---|---|---|
| GET | `/admin/system/runtime` | GetSystemRuntimeComponent | ADMIN |
| POST | `/admin/system/mode/preview` | PreviewSystemModeComponent | ADMIN |
| PUT | `/admin/system/mode` | UpdateSystemModeComponent | AWRITE I/R + reauth reciente |
| GET | `/admin/announcements` | GetAdminAnnouncementsComponent | ADMIN |
| GET | `/admin/announcements/:announcementId` | GetAdminAnnouncementComponent | ADMIN |
| POST | `/admin/announcements` | CreateAnnouncementComponent | AWRITE I + reauth reciente |
| PUT | `/admin/announcements/:announcementId` | UpdateAnnouncementComponent | AWRITE I/R + reauth reciente |
| POST | `/admin/announcements/:announcementId/withdraw` | WithdrawAnnouncementComponent | AWRITE I/R + reauth reciente |
| GET | `/admin/players/:playerId/admin-notifications` | GetAdminPlayerNotificationsComponent | ADMIN sensible |
| POST | `/admin/players/:playerId/admin-notifications` | SendAdminPlayerNotificationComponent | AWRITE I + reauth reciente |
| GET | `/admin/system/health` | GetAdminSystemHealthComponent | ADMIN |
| GET | `/admin/system/services` | GetServiceInstancesComponent | ADMIN |
| GET | `/admin/system/services/:instanceId` | GetServiceInstanceComponent | ADMIN |
| GET | `/admin/system/outbox` | GetOutboxDiagnosticsComponent | ADMIN |
| GET | `/admin/system/tasks` | GetScheduledTasksComponent | ADMIN |
| GET | `/admin/system/task-runs` | GetScheduledTaskRunsComponent | ADMIN |
| GET | `/admin/system/task-runs/:runId` | GetScheduledTaskRunComponent | ADMIN |
| POST | `/admin/system/task-runs/:runId/retry` | RetryScheduledTaskRunComponent | AWRITE I/R + reauth reciente |
| GET | `/admin/audit/events` | GetAdminAuditEventsComponent | ADMIN |
| GET | `/admin/audit/events/:eventId` | GetAdminAuditEventComponent | ADMIN |
| GET | `/admin/audit/correlations/:correlationKey` | GetAdminAuditCorrelationComponent | ADMIN |

## Modo operativo

system_runtime_state único, normal/readonly/maintenance; distinguir modo configurado y salud técnica, caída WS no cuarto modo ni REST-only. Runtime devuelve serviceMode,publicMessage,modeReason,modeChangedAt,modeChangedByAdminId,activeRulesVersionId,activeGenerationVersionId,revision,observedAt. Público GET /public/status solo proyección aprobada, no motivo interno, configuración secreta, población ni infraestructura. Preview `{targetMode,expectedRevision}` recuentos informativos de conectados/operaciones/combates/trades, sin reservar ni exigir igualdad exacta de recuentos. PUT `{serviceMode,expectedRevision,reason,publicMessage}` 200, motivo obligatorio y mensaje público texto plano no vacío en readonly/maintenance, normal puede limpiar; cambio solo mensaje permitido, revisión y auditoría/Outbox atómicos.

Readonly: consulta autorizada y conexión técnica para lectura, sin nuevas mutaciones ordinarias (incl. cancelar actividad, social, comercio, combate); cancelar negociaciones directas pendientes/liberar compromisos; bazar y pujas continúan. Logout, estado público, historial disciplinario y cambio obligatorio nombre excepción identidad. Maintenance: bloquear acceso ordinario, invalidar presencia y conexiones jugables, cancelar trades pendientes, conservar sesiones de cuenta válidas; cierre físico y limpieza por lotes si necesario, invalidación lógica inmediata. Barrera contra acciones concurrentes desde commit, no depender de recorrido completo; T06/T07 determinar protocolo/posible epoch persistente, no asumir revision global suficiente. No revivir confirmaciones antiguas, nuevo REST+WS y bootstrap. Acceso correctivo durante mantenimiento según disponibilidad, no nuevas mutaciones jugables.

Actividades contratadas, plazos de viaje/rescate/extracción/exploración/reparación/construcción/misiones/bazar y combate iniciado conservados; huida automática, sin órdenes manuales en mantenimiento; no nuevos ataques PvP/Nul, alerta Nul regla desconexión. Reloj no se detiene, si worker físicamente parado reconciliar al recuperar según calendario/orden causal. T06 coordina barrera y efectos de cancelación, no confundir mantenimiento con aislamiento técnico total. Volver normal solo si DB/esquema, worker/WS preparados y compatibles, versiones reconocidas, reconciliación/transiciones globales seguras. No exigir todas incidencias individuales cerradas; criterios exactos T06/T14. Mantenimiento manual, no programar modo automático; anuncios programables solo informan.

## Comunicados oficiales

admin_announcements una fila global, no copia por jugador ni contador no leído. Tipo information|maintenance|incident, severity info|warning|critical solo visual. GET lista/ficha (incl. históricos), POST 201 `{type,severity,title,body,startsAt,expiresAt,reason}`; UTC, título max150, cuerpo inicial max4000 puntos de código, texto plano; inicio inmediato/futuro, expiración NULL o posterior a inicio, no crear ya vencido. Vigencia starts<=t y (expires NULL o t<expires) y withdrawn NULL; estados derivados scheduled/published/expired/withdrawn, nombres exactos T04.7. No esperar tarea para visibilidad. PUT revisión y motivo, programado editable, vigente conserva inicio efectivo y puede corregir título/cuerpo/tipo/severity/fin. Vencido/retirado no reactivar; nuevo comunicado. Withdraw revisión/motivo, marca fecha, no DELETE; autor/motivo en auditoría. GET /game/announcements y bootstrap existentes, WS announcements.changed para recuperar; notificar inicio/fin programados idempotentemente T06/T07; REST autoritativo aunque señal perdida. Público status informa modo durante mantenimiento.

## Notificaciones administrativas personales

Reusar player_notifications con código estable, texto oficial en data; POST 201 `{title,body,severity,reason,incidentId?}`, referencia incidencia interna sin acceso a su ficha. Listar exclusivamente avisos administrativos al personaje, incl. sanciones/correcciones conservadas, acceso sensible auditado. No chat, cuenta jugable administrador ni respuesta bidireccional, no envíos masivos individuales, rectificación mediante nuevo aviso (no editar/borrar entregado), sin efectos disciplinarios/económicos. Suspensión conserva según retención, scope sanctions_only no se amplía al centro notificaciones. Motivo interno no visible. Límites específicos textos/retención T11/T14.

## Salud y Outbox

GET health: modo, disponibilidad observada, versión desplegada y antigüedad por componente. Proceso vivo vs listo vs funcionando; heartbeat no garantiza resolutor operativo. API REST/PHP-FPM sin fila por petición, DB, worker, WS/consumidor Outbox, tareas. Status degradado puede ser 200 diagnóstico exitoso; si API/DB caen VoidAdmin puede no estar accesible, monitor externo T14. Listar service_instances por tipo, versión, vigencia, fechas; nueva UUID cada ejecución, no sobrescribir historia; activa si t<heartbeat_expires_at y stopped_at NULL (ADM-05), estados detenido/vencido/desconocido. Ficha con fechas/versión y status_data tipado: worker último lote, resueltas/errores/retraso; WS conexiones/distribución/errores. Host/PID solo admin, sin env vars, secretos, tokens lease, configuración red.

GET outbox: agregados outbox_events y targets por estado/tipo, pendientes y antigüedad, reclamaciones vencidas y errores saneados; contar acontecimientos y destinos por separado. Confirmado negocio ≠ entregado transporte ≠ recibido cliente. No reenviar arbitrariamente, no consumir al consultar; recuperar según autorización actual/expiración, resync REST. Sin herramientas shell, reinicio Nginx/FPM/MariaDB, editar configuración, desplegar, migrar o cambiar credenciales; Plesk/systemd/CLI independientes. Refresco 30s solo visible, manual y WS invalidación opcional, observedAt. Umbrales T06/T14, instrumentación T12.

## Tareas periódicas

Registro PHP cerrado, no ejecutar clase arbitraria. Frecuencias aprobadas: recursos y mercados, rankings diario03 UTC; recuperar operaciones fallidas cada5min; integridad/estadísticas/sesiones cada hora; limpieza diaria. Worker resuelve turnos/vencimientos sensibles, no cron por actividad. GET tasks muestra frecuencia, última prevista/exitosa, duración, siguiente esperada; ausencia no éxito. No editar cron web. GET task-runs lista y ficha {id,taskCode,runKey,scheduledAt,startedAt,finishedAt,status,attemptCount,processedCount,lastErrorCode,canRetry}, resumen tipado y referencias a incidencias, sin claim_token. No fila por polling. UNIQUE(task_code,run_key) identifica ejecución lógica, ej. replenishDailyMarkets/2026-12-11.

POST retry `{expectedAttemptCount,reason}` 202 solicitud persistida para recuperar misma ejecución, no finalización; consultar ficha. Revalidar estado, reclamación exclusiva, contador, ciclo, estrategia y ausencia de ejecución incompatible; contador solo condición, no lock. No retry completed o lease vigente. Conservar efectos confirmados por unidad (no confiar solo en processedCount), mismo ciclo, no repetir reset en mercados ya repuestos con comercio posterior; reservas naturales preservadas; no snapshots ranking contradictorios; stats no inventar observaciones. Ciclo superado no sobreescribe posterior. Habilitar solo estrategia segura. Persistencia de solicitud/reclamaciones y efectos T06/T14; si requiere campos extra proponer entonces. Sin botón ejecutar ahora genérico, integridad acotada T04.6.6, tareas intensivas CLI.

## Auditoría

admin_audit_events/changes inmutables, lista filtros actor,acción,entidad/referencia,intervalo,correlación, cursor por effective_at/id estable; actor interno explícito sin admin ficticio. Detalle motivo, antes/después relevantes, no copia íntegra. Correlación agrupa actuaciones y referencias autorizadas a dominios (movimientos, correcciones, notificaciones, Outbox), paginación/forma T04.7, no duplicar libros. Ambos roles acceso autorizado. No evidencias privadas, hashes/tokens/secretos, HTTP bruto; accesos sensibles al detalle auditados sin recursión de contenido; listado general log técnico ordinario, no evento cada refresco. Sin modificar/borrar desde UI; retención/protección física T11/T14.

## Integración y pruebas

Routes AdminSystem, AdminAnnouncements, AdminNotifications, AdminScheduledTasks, AdminAudit. Servicios SystemService, AdminRuntimeService, ServiceInstanceService/QueryService, AdminSystemHealthService, OutboxDiagnosticsService, AnnouncementService, AdminAnnouncementQueryService, AdminNotificationService, ScheduledTaskService/RecoveryService, AdminScheduledTaskQueryService, AdminAuditService/QueryService. Políticas ServiceModePolicy, ServiceHealthPolicy, AnnouncementVisibilityPolicy, ScheduledTaskRegistry. Reutilizar Presence/Notification/Outbox. Esquemas AdminRuntimeState, ServiceModePreview, UpdateServiceModeRequest, AdminAnnouncement/CreateAnnouncementRequest, AdminNotificationRequest, SystemHealthSummary, ServiceInstanceDetail, OutboxDiagnostics, ScheduledTaskDefinition/Run, AdminAuditEvent/Change/Correlation. Eventos candidatos system.mode.changed, announcements.changed, notification.created, service.health.changed, task.run.changed, incident.changed, admin.audit.created; diagnósticos admin-only, REST independiente, T07. ADM-05/06/08 existentes; sin fórmulas nuevas.

Errores candidatos 422 SERVICE_MODE_INVALID, SERVICE_PUBLIC_MESSAGE_REQUIRED, ANNOUNCEMENT_PERIOD_INVALID, ADMIN_NOTIFICATION_INVALID; 409 SERVICE_MODE_TRANSITION_UNAVAILABLE, SERVICE_RECOVERY_NOT_READY, ANNOUNCEMENT_NOT_EDITABLE/NOT_WITHDRAWABLE, SCHEDULED_TASK_RUN_NOT_RETRYABLE, SCHEDULED_TASK_ALREADY_CLAIMED; 404 ANNOUNCEMENT_NOT_FOUND, SERVICE_INSTANCE_NOT_FOUND, SCHEDULED_TASK_RUN_NOT_FOUND, AUDIT_EVENT_NOT_FOUND, AUDIT_CORRELATION_NOT_FOUND.

Pruebas: modos y excepciones, REST admin y público durante mantenimiento, conservar contratos/combate, impedir nuevos ataques y carreras, bootstrap nuevo, recuperación incompatible, rollback auditoría, anuncio futuro/vencido/retirado y no fanout persistente, aviso privado/replay, heartbeat vs progreso, reset parcial/retry ciclo superado/completado/reclamado, consulta Outbox sin efectos, auditoría sin secretos/evidencia, resync tras pérdida WS. Concurrencia real MariaDB/procesos T13. No ejecutadas. Sin nuevas tablas/columnas inmediatas; pendientes T06/T07/T11/T12/T14. Todos los ejemplos anteriores ficticios.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.8–9](../action-engine.md): retry task 202 registra solicitud de misma ejecución lógica en pending y result_data tipado; intento manual único, no reset de historial. Modo bajo lock exclusivo y gameplay_epoch, auditoría de cada transición, limpieza posterior; impedir nuevos ataques Nul también en readonly. resolution_suspended independiente, CLI autorizado y auditado inicialmente. No nuevo endpoint en esta parte.

## Consolidación T07 (v0.21.0)

[Outbox T07.7](../realtime/07-outbox-distribution.md): dispatched conclusión técnica incluso sin destinatario, no recepción; métricas incertidumbre, lag, P95, claims, throughput. Retención técnica7d candidata; no replay arbitrario ni ruta nueva. Recuperación administrativa concreta auditada pendiente T10/T13; no asumir retry-work aplicable a destinos Outbox.

## Precisión T11.7 (v0.33.0)

Las rutas de esta parte marcadas `reauth reciente` requieren también AdminRecentAuthenticationMiddleware y revalidación definitiva bajo los locks pertinentes; no sustituyen ADMIN/AWRITE/OWNER, motivo, revisión, preview, confirmación ni auditoría. Ventana estricta de 5 minutos desde contraseña y TOTP. Las demás conservan su política explícita y los flujos de ambos factores directos de T11.5. [Matriz completa](../security/07-authorization.md).


## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

T14.7 restringe alcance a salud del juego, dependencias REST/DB, instancias, tareas y Outbox; no API/series CPU/RAM/disco/Plesk, monitor externo propio ni nuevos contratos. Plesk/systemd para host; no visor de logs ni administración backups. [T14.7](../infrastructure/07-game-monitoring.md).
