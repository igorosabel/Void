# T04.6.5 — Denuncias, sanciones y moderación

**Aprobado · TDD v0.11.0 · 11 de diciembre de 2026.** 10 endpoints administrativos y ampliación de un endpoint de juego. Diseño, no implementación. [Índice](../admin-api.md) · [Social](../../social.md) · [Diccionarios 11–12](../data-model.md) · [Autenticación](../game-api/01-auth-player-bootstrap.md).

## Principios y catálogo

Separar denuncia, decisión disciplinaria, sanción y corrección patrimonial. No sanción automática por volumen de denuncias, puntos disciplinarios, pérdida de reputación ni confiscación. Ambos roles autorizados; no rol moderador adicional. Prefijo `/api/v1`; DTO por acción, nombres candidatos. ADMIN consulta, AWRITE mutación auditada. I=clave UUIDv4 obligatoria, R=revisión o condiciones esperadas. Códigos HTTP no fijados expresamente siguen candidatos T04.7.

| Método | Ruta | Componente | Acceso | Resultado |
|---|---|---|---|---|
| GET | `/admin/reports` | GetAdminReportsComponent | ADMIN | 200 lista |
| GET | `/admin/reports/:reportId` | GetAdminReportComponent | ADMIN sensible | 200 ficha |
| POST | `/admin/reports/:reportId/evidence/access` | AccessReportEvidenceComponent | ADMIN protegido + reauth reciente | 200 evidencia |
| POST | `/admin/reports/:reportId/resolve` | ResolvePlayerReportComponent | AWRITE I/R + reauth reciente | 200 resolución |
| GET | `/admin/sanctions` | GetAdminSanctionsComponent | ADMIN sensible | 200 lista |
| GET | `/admin/sanctions/:sanctionId` | GetAdminSanctionComponent | ADMIN sensible | 200 detalle |
| GET | `/admin/players/:playerId/sanctions` | GetAdminPlayerSanctionsComponent | ADMIN sensible | 200 historial |
| POST | `/admin/players/:playerId/sanctions` | IssuePlayerSanctionComponent | AWRITE I/R + reauth reciente | 201 medida |
| POST | `/admin/sanctions/:sanctionId/lift` | LiftPlayerSanctionComponent | AWRITE I/R + reauth reciente | 200 retirada |
| POST | `/admin/accounts/:accountId/revoke-sessions` | RevokePlayerAccountSessionsComponent | AWRITE I + reauth reciente | 200 resultado |

## Denuncias y evidencia

Listar pendientes más antiguas primero, filtros reportId,status,reasonCode,reportType,reportedPlayerId,reporterPlayerId,resolvedByAdminId,createdFrom/To,resolvedFrom/To,page,pageSize,sort; 30/100 y total. Listado no muestra denunciante, detalles adicionales ni evidencia; búsqueda por denunciante auditada. Tres estados pending/resolved/dismissed; no asignación exclusiva ni estados intermedios. Detalle individual auditado: id,type,reasonCode,status,reporter/reportedPlayer (id INT,nombre),additionalDetails,evidenceAvailable,createdAt,resolution,relatedSanctions,revision string. Sin texto del mensaje original.

POST evidence/access `{reason}` exige acceso explícito, registrar auditoría protegida antes de devolver contenido; si falla, no entregarlo. No caché genérica idempotente para evidencia, no precargar. Fuente `player_report_evidence.snapshot_data` capturada por servidor: mensaje concreto (texto, remitente/destinatario, nombres y fecha) o perfil público capturado; distinguir identidad histórica y vigente. No reconstruir desde perfil actual, editar evidencia, leer vecinos de conversación o buscar texto global. Contexto insuficiente puede motivar descarte. Mensaje ordinario 90d, evidencia independiente; retención final/legal/eliminación T11/T14. No copiar texto a auditoría, logs o Outbox.

Resolve `{decision:resolved|dismissed,expectedRevision,resolutionNote,sanction:null|IssueSanctionParameters}`. Motivo obligatorio. Resuelta sin sanción válida, descartada sin sanción; medida opcional únicamente si procedente. Destinatario derivado de denuncia, no del cliente. Resolver y sancionar en commit único; doble resolución conflictiva, replay no duplica. Notificación privada persistente al denunciante: resultado, sin sanción ajena/identidad administrativa/notas internas. GET propios reports existentes sin cambios de rutas. Finalizada no editable/reabierta ordinariamente; rectificación excepcional T04.6.6.

## Medidas disciplinarias

Tipos cerrados: warning (informativo), social_restriction (temporal), temporary_suspension (temporal), permanent_suspension (indefinido), rename_required (hasta cumplir/levantar). Listados por personaje,tipo,vigencia,admin,denuncia,fechas. Issue `{type,reason,playerMessage,durationSeconds?,reportId?,expectedActiveSanctionIds}`. Motivo interno y texto visible separados, texto plano, límites T11. Duración entero positivo solo medidas temporales; resto NULL fin; inicio efectivo en commit, no programadas. Puede vincular denuncia procedente del mismo personaje o sin denuncia; pendiente mediante resolve conjunto. Comprobar conjunto vigente y bloquear concurrentes. Varias medidas simultáneas, incluso mismo tipo previa revisión, unión de restricciones ADM-01/02; levantar una no elimina otras. Vencimiento en t>=expires_at independiente de tarea de mantenimiento. Warning no restringe ni exige confirmación de lectura.

Restricción social: impedir exclusivamente envío de mensajes privados y nuevas solicitudes de amistad; permitir lectura/recepción, respuesta a entrantes, retirar propias, eliminar amistad, bloquear, denunciar, comercio y juego normal según reglas restantes. Solicitudes previas conservan su ciclo; cruzadas no eluden prohibición de crear. No invalidar conexión ni cancelar actividad principal.

Suspensión: cuenta sigue activa, acceso derivado, revocar todas las sesiones, invalidar presencia/conexiones y cancelar negociación directa/liberar reservas, auditoría y Outbox en actuación coordinada; cerrar socket tras commit. No nueva acción ni ataque PvP contra desconectado; combate iniciado sigue motor/huida automática, sin órdenes manuales. Viajes, exploración, extracción, reparación, base, rescate, misiones y bazar/pujas conservan compromisos y vencimientos; alertas Nul reglas ordinarias offline. Patrimonio y progreso legítimo se conservan. Revalidar dentro de transacción T06, no solo middleware; socket revocado no recibe proyecciones protegidas.

Rename_required: invalidar conexiones jugables y presencia, conservar sesión normal para flujo correctivo, cancelar trade como desconexión. Reusar PUT /game/player/name (sin conexión previa), exige medida vigente, ausencia de suspensión, revisión, nombre diferente normalizado, globalmente único, 6–32 tras trim, sin emoji, espacios interiores. Cambio válido actualiza nombre/historial/revisión y fulfilled_at de medidas correctivas vigentes, auditoría/Outbox atómicos; mismo nombre con mayúsculas no cumple. No segunda aprobación manual. Normal y readonly (excepción identidad); mantenimiento según disponibilidad. Suspensión prevalece. Identidad, autoría y propiedades no se eliminan; no etiqueta pública sancionado.

## Ampliación de autenticación

GET `/auth/sanctions` (GetOwnSanctionsComponent, SanctionService, AUTH normal o sanctions_only, N, 200 cursor30/100). Historial propio `{id,type,status,message,startsAt,expiresAt,liftedAt,fulfilledAt}`; sin reportId, denunciante, administrador, notas ni evidencia. Login credenciales válidas con suspensión: 200 SessionState limitado con nextStep=suspended, session.scope=sanctions_only. No elevar privilegios al vencer/levantar, nuevo login normal necesario. Ámbito restringido solo GET /auth/session, GET /auth/sanctions, POST /auth/logout; rutas públicas independientes; no WS ni juego, preferencias o notificaciones generales. PLAYER_SUSPENDED 403 sigue en acceso ordinario; scope insuficiente 403. No duplicar sistema de credenciales. `account_sessions.scope VARCHAR(24) NOT NULL` normal|sanctions_only, inicial normal, fijado por servidor. Credenciales/caducidad y seguridad T11.

## Levantamiento, clasificación y seguridad

Lift `{expectedRevision,reason}` registra lifted_at/by/reason, conserva inicio y fin; no revive tokens, conexiones o trades. Warning retirada conserva antecedente y aviso de rectificación. Temporal vencida/correctiva cumplida no levantable ordinariamente. Añadir `player_sanctions.revision BIGINT NOT NULL` inicial 1; incrementar al levantar/cumplir, no por transcurso de tiempo. Vigencia derivada. Vencimientos notificables mediante tarea/effect key estable, sin acción principal ni tabla extra.

Rankings: warning/social no afectan; suspensión y rename_required excluyen inmediatamente con leaderboard_entries.hidden_at; consulta y generación verifican medidas, conservar preferencias y contadores. Sin renumerar snapshot restante ni restaurar entrada vieja; reincorporación próximo ciclo 03:00 UTC si elegible. No divulgar causa a amigos ni eliminar autoría histórica.

Revocar sesiones cuenta `{reason}`, incluso sin personaje: todas existentes, invalidar conexión, cancelar trade pendiente, sin sanción ni impedir login nuevo. Sin modificar contraseña ni suplantar cuenta.

## Integración, errores y pruebas

Routes AdminModeration, AdminPlayerAccounts, Auth; ReportService, AdminReportQueryService, ReportEvidenceService, SanctionService, AdminSanctionQueryService, AdminPlayerAccountService, AccountSessionService, PresenceService, AdminAuditService, NotificationService; políticas ReportResolutionPolicy, SanctionPolicy, SanctionAccessPolicy compartida auth/social/game/rankings. Inyección constructor. Esquemas AdminReportSummary/Detail, ReportEvidence oneOf, ReportResolutionRequest, AdminSanctionSummary/Detail, IssueSanctionRequest oneOf, EffectiveSanctionRestrictions, OwnSanctionSummary, AccountSessionScope, SessionRevocationResult. Eventos report.created/resolved, sanction.changed, session.revoked, social.access.changed, player.identity.changed, leaderboard.changed, notification.created, audiencia privada y admin; T07. Auditoría admin.report.viewed/evidence.accessed/resolved, admin.sanction.issued/lifted/viewed, admin.account.sessions.revoked; system.sanction.fulfilled/expired actor interno real, sin copiar evidencia.

Errores candidatos: ADMIN_REPORT_NOT_FOUND, REPORT_EVIDENCE_NOT_AVAILABLE, ADMIN_SANCTION_NOT_FOUND 404; REPORT_ALREADY_RESOLVED, SANCTION_CONDITIONS_CHANGED, SANCTION_NOT_LIFTABLE 409; REPORT_RESOLUTION_INVALID, SANCTION_DURATION_INVALID, SANCTION_TYPE_INVALID, SANCTION_REPORT_MISMATCH, SANCTION_REASON_REQUIRED 422; PLAYER_SUSPENDED, PLAYER_RENAME_REQUIRED, SOCIAL_RESTRICTION_ACTIVE, SESSION_SCOPE_INSUFFICIENT 403; ADMIN_PROTECTED_ACCESS_FAILED 503; REVISION_CONFLICT común.

Pruebas: no sanción automática, listado sin evidencia, acceso auditado/rollback, evidencia tras depuración, doble resolución y replay, sanción directa/referencia ajena, restricciones exactas y expiración sin cron, suspensión todas sesiones/operaciones/trade/combate/bazar, acceso limitado y no elevación, corrección nombre distinto válida/atómica, medidas combinadas, retirada warning, ranking exclusión y reentrada, revocar sin sanción, propio historial sin datos ajenos, concurrencia real con contratación y WS. No ejecutadas. Pendientes retención, revisión externa, T06/T07/T11. +2 columnas, sin tablas ni fórmulas nuevas.

## Precisión T11.7 (v0.33.0)

Las rutas de esta parte marcadas `reauth reciente` requieren también AdminRecentAuthenticationMiddleware y revalidación definitiva bajo los locks pertinentes; no sustituyen ADMIN/AWRITE/OWNER, motivo, revisión, preview, confirmación ni auditoría. Ventana estricta de 5 minutos desde contraseña y TOTP. Las demás conservan su política explícita y los flujos de ambos factores directos de T11.5. [Matriz completa](../security/07-authorization.md).

