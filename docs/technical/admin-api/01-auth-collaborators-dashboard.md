# T04.6.1 — Autenticación, colaboradores y panel general

**Aprobado · TDD v0.10.0 · 10 de diciembre de 2026.** Diseño de 22 endpoints; no implementación. [Índice administrativo](../admin-api.md) · [HTTP](../http-pipeline.md) · [Contrato](../api-contract.md) · [Diccionario 12](../data-model/12-administration.md).

## Principios y acceso

Cuenta administrativa independiente del juego (accounts/account_sessions/account_tokens frente a admin_accounts/admin_sessions/admin_tokens); mismo correo permitido en ambos ámbitos, credenciales no intercambiables, sin suplantación de jugadores. Un único `administrator`, colaboradores `collaborator` con idénticos permisos de negocio, incluidos publicaciones, correcciones y mantenimiento, salvo gestión de colaboradores. Sin tabla dinámica de permisos. APUB: autenticación pública administrativa; ADMIN: sesión administrativa válida; AWRITE: ADMIN + AdminMutationMiddleware; OWNER: AdminOwnerMiddleware adicional, AWRITE en mutaciones. VoidAdmin no exige GameConnection ni presencia; accesible mediante REST aun con WS caído, en normal/readonly/maintenance. Requisitos específicos de correcciones/publicación por acción.

## Catálogo de rutas

Prefijo común `/api/v1`. Nombres de componentes y servicios candidatos; DTO de entrada tipado por acción, respuesta proyectada, contrato final T04.7. Las acciones de seguridad de credenciales no almacenan respuestas sensibles en idempotencia genérica. Mutaciones de negocio con clave obligatoria, revisión si corresponde, auditoría en transacción.

| Método | Ruta | Componente | Acceso | Resultado |
|---|---|---|---|---|
| POST | `/admin/auth/login` | AdminLoginComponent | APUB | 200 sesión |
| GET | `/admin/auth/session` | GetAdminSessionComponent | ADMIN | 200 sesión actual |
| POST | `/admin/auth/logout` | AdminLogoutComponent | ADMIN | Cierre propio |
| POST | `/admin/auth/activate` | ActivateAdminAccountComponent | APUB | Activación |
| POST | `/admin/auth/password/reset-request` | RequestAdminPasswordResetComponent | APUB | 202 genérico |
| POST | `/admin/auth/password/reset` | ResetAdminPasswordComponent | APUB | Cambio con token |
| POST | `/admin/auth/password/change` | ChangeAdminPasswordComponent | ADMIN | Cambio propio |
| POST | `/admin/auth/email/change-request` | RequestAdminEmailChangeComponent | ADMIN | Solicitud de cambio |
| POST | `/admin/auth/email/change` | ChangeAdminEmailComponent | ADMIN | Confirmar cambio |
| GET | `/admin/auth/sessions` | GetAdminSessionsComponent | ADMIN | 200 lista propia |
| DELETE | `/admin/auth/sessions/:sessionId` | RevokeAdminSessionComponent | ADMIN | Revocar propia |
| GET | `/admin/collaborators` | GetCollaboratorsComponent | OWNER | 200 lista |
| GET | `/admin/collaborators/:adminId` | GetCollaboratorComponent | OWNER | 200 ficha |
| POST | `/admin/collaborators` | CreateCollaboratorComponent | OWNER | 201 creación |
| PUT | `/admin/collaborators/:adminId` | UpdateCollaboratorComponent | OWNER | 200 modificación |
| POST | `/admin/collaborators/:adminId/disable` | DisableCollaboratorComponent | OWNER | Deshabilitación |
| POST | `/admin/collaborators/:adminId/enable` | EnableCollaboratorComponent | OWNER | Reactivación |
| POST | `/admin/collaborators/:adminId/resend-invitation` | ResendCollaboratorInvitationComponent | OWNER | Nueva invitación |
| POST | `/admin/collaborators/:adminId/revoke-sessions` | RevokeCollaboratorSessionsComponent | OWNER | Revocación |
| PUT | `/admin/profile` | UpdateAdminProfileComponent | AWRITE | 200 perfil propio |
| GET | `/admin/bootstrap` | GetAdminBootstrapComponent | ADMIN | 200 inicio |
| GET | `/admin/dashboard` | GetAdminDashboardComponent | ADMIN | 200 panel |

Los códigos satisfactorios no fijados expresamente y el nombre del componente de perfil propio se concretarán en T04.7; no introducir rutas adicionales.

## Autenticación y recuperación

Login `{email,password}` devuelve cuenta (id INT, displayName, email, role, emailVerified, revision) y sesión (id BIGINT string, expiresAt UTC); id de sesión no es credencial. Entrega de credenciales, duración, renovación, autenticación reforzada T11. No enumerar cuentas al recuperar o autenticar. Logout revoca sesión correspondiente. Recuperación por token de un solo uso, solicitud genérica 202; cambio propio requiere contraseña actual. Ambos cambios de contraseña revocan todas las sesiones administrativas propias, nuevo login. Nunca contraseñas, hashes, tokens ni enlaces en auditoría. Intentos fallidos registro técnico de seguridad. Correo: solicitar nuevo correo con contraseña actual, token al destino, anterior vigente hasta confirmación; revalidar unicidad, conservar id/rol/autoría, revocar otras sesiones conservando únicamente la sesión válida confirmante; enlace no autentica por sí mismo. Añadir `admin_tokens.target_email VARCHAR(254) NULL`, obligatorio para token de cambio de correo y NULL para demás propósitos. T11 cierra detalles y revocaciones. Sesiones propias: id, creación, última actividad, expiración, actual, descripción orientativa de agente de usuario, revocación inmediata, futura WS administrativa cerrada si asociada; sin tabla de dispositivos. Nunca alterar sesiones/operaciones de juego.

## Colaboradores y perfil

Tarea OFW `initializeAdministrator` controlada: comprobar unicidad, entrada de datos segura, crear cuenta/registro de inicialización y activar credenciales; sin registro web ni password por defecto, garantizar unicidad condicional, recuperación excepcional T11/T14. Estados `pending_activation`, `active`, `disabled`; no borrar físicamente. Listado paginado administrativo, sin máximo funcional inicial. Alta `{displayName,email,reason}` sin role ni password: servidor fija collaborator, hash no utilizable hasta activación (NOT NULL), crear cuenta/token/auditoría atómicamente; enviar correo tras commit, fallo deja pendiente. Activación `{token,password}` consume token, verifica correo, establece contraseña y estado; sin login automático. Invitación 48 h inicial configurable, T11; reenviar invalida anteriores. PUT `{displayName,expectedRevision,reason}` solo nombre; correo por flujo propio, rol/id inmutables, estado por acciones; correo erróneo de pendiente: deshabilitar y crear nueva cuenta. Disable `{expectedRevision,reason}` revoca sesiones/tokens y audita conjuntamente. Enable no recupera sesiones/tokens: si verificada puede acceder, si nunca activada completar nueva invitación. Revoke-sessions conserva cuenta y revoca sesiones existentes. Acciones sobre cuenta principal rechazadas aun por ella misma. PUT perfil `{displayName,expectedRevision}` propio, auditoría con motivo interno, no exige explicación redactada. Nombre administrativo no comparte restricciones de personaje.

## Bootstrap y panel

Bootstrap: cuenta, permisos derivados `canManageCollaborators`, environment de configuración real, versión aplicación, runtime(serviceMode, activeRulesVersionId, activeGenerationVersionId, revision). Sin descargar catálogos ni estadísticas extensas. Entornos local/pruebas/producción independientes; aviso visible, sin selector para cambiar API/base. Menú conceptual: panel, personajes, universo, catálogos, equilibrio, moderación, operaciones, estadísticas, sistema, auditoría y colaboradores solo OWNER; UI escritorio adaptable móvil, neutral, usa void-ui, diseño T10.

Dashboard: indicadores operativos indexados (cuentas, personajes, presencia efectiva, operaciones pendientes/revisión, denuncias pendientes, incidencias abiertas, service_instances, scheduled_task_runs); agregados costosos desde game_metric_snapshots/values (sistemas/planetas/lunas, población por raza, créditos, distribución naves). `operational.observedAt`, `statistics.snapshotId/observedAt`, `runtime.revision`, antigüedad explícita; conservar última instantánea válida, nunca presentar dato desconocido como 0. Heartbeats no garantizan funcionamiento de todas las tareas; estado detenido/vencido/desconocido y errores/reintentos complementan; umbrales T06/T14, no adoptar 15 s de maqueta. Polling panel inicialmente cada 30 s solo visible + actualización manual, WS opcional para invalidar. Sin nuevas tablas de métricas.

## Implementación candidata y verificación

Routes AdminAuth, AdminAccounts, AdminDashboard; servicios AdminAuthenticationService, AdminAccountService, AdminSessionService, AdminTokenService, AdminBootstrapService, AdminDashboardService, AdminAuditService; políticas AdminAccountPolicy, ServiceHealthPolicy. Inyección OFW por constructor según T04.1–2. Esquemas AdminAccountSummary, AdminSessionState/Summary, CollaboratorSummary/Detail, AdminPermissions, AdminBootstrap, AdminRuntimeState, AdminDashboard, ServiceHealthSummary, MetricSnapshotSummary. Contrato admin separado.

Errores candidatos: INVALID_CREDENTIALS/ADMIN_SESSION_EXPIRED 401; ADMIN_ACCOUNT_DISABLED/ADMIN_ACTIVATION_REQUIRED/ADMIN_OWNER_REQUIRED 403 (estados específicos solo si seguro); ADMIN_ACCOUNT_NOT_FOUND 404; ADMIN_EMAIL_UNAVAILABLE/ADMIN_ACCOUNT_PROTECTED/ADMIN_INVITATION_NOT_AVAILABLE 409; ADMIN_INVALID_TOKEN 400. Auditar toda modificación, rollback si falla auditoría; acceso protegido en apartados siguientes. Nunca auditar secretos. Pruebas: credencial cruzada, mismo correo independiente, dos inicializaciones simultáneas, permisos colaborador, role manipulado, activar/repetir/reenviar, deshabilitar/revocar y reactivar, principal protegida, cambios de correo concurrentes, sesiones revocadas, auditoría rollback, REST sin WS/mantenimiento, snapshot fallido y heartbeat vencido. No pruebas ejecutadas. Sin nuevos cálculos; +1 columna. Pendientes T11/T14, detalles exactos de estados físicos frente a verificación y contratos HTTP no especificados; no fijar credenciales todavía.

## Precisión T11.3 (v0.31.0)

[Políticas](../security/03-account-lifecycle.md): invitación 48h, activación con password y verificación atómica, no login automático; reset 15min y cambio correo 30min configurables. Cambio correo mantiene única sesión confirmante válida; reset/cambio password revocan todas y tokens anteriores aplicables. No reactivar deshabilitados; correo tras commit, no persistir token original. No cambios de rutas/entradas admin. MFA T11.5 y credenciales HTTP T11.4 pendientes.
