# T11.7 — Autorización y control de acceso

**Aprobado · TDD v0.33.0 · 13 de diciembre de 2026.** [Índice](../security.md) · [HTTP](../http-pipeline.md) · [MFA](05-administrative-authentication.md) · [WS](06-websocket-security.md). Diseño, no implementación.

## Principios

Autenticación identifica, autorización decide. Combinar RBAC (dos roles admin), atributos (modo, sanciones, ubicación, conexión), propiedad y relaciones. Denegación por defecto: cada método/ruta, acción WS y audiencia tiene política explícita; omisión error de configuración. No tablas roles/permissions ni lenguaje de reglas dinámico. Identidad de contextos servidor, nunca body/query/path. Guards Angular y flags canAttack/canTrade/canExecute son UX, no autoridad. Void UI/Utils sin autoridad de negocio.

Niveles existentes PUB, AUTH, PLAYER, ACCESS, GAME, WRITE; no redefinir excepciones de T04. Sesión normal y propia conexión REST+WS para consultas/mutaciones ordinarias; readonly consultas y conexión técnica sin presencia jugable, mantenimiento bloquea conexión ordinaria, conserva HTTP válida y administración independiente. Mutaciones según política, no verbo HTTP. Operaciones persistentes contratadas continúan/cancelan conforme a T03/T06; no alterar resultados retroactivos.

## Propiedad, relaciones y proyecciones

Acotar consulta desde inicio por ID y propietario/relación (SQL parametrizado), seguir relaciones indirectas inventario→nave→jugador, verificar coherencia de rutas anidadas. Cuenta/sesión propias, naves/hangares/bases/inventarios/operaciones/misiones propios o relación autorizada, notificaciones destinatario, conversación y mensajes participantes, combate participantes, bazar representación según relación. No confiar en identificador difícil de adivinar. ID actor de contexto; cliente no aporta autoridad.

DTO por contexto, lista positiva de campos, no serializar ORM y filtrar después. Perfil público, amigo remoto (presencia autorizada sin ubicación/nave), jugador local (datos locales autorizados), participante combate (casco/escudo en representación autorizada, no equipamiento privado), propio y administrativo; respetar proyecciones exactas T04.5.6/9. Conocimiento procedural por niveles detectado/cartografiado/visitado/cuerpo explorado; aplicar filtros, contadores, búsquedas, rutas y previsualizaciones al conocimiento autorizado. Cartografía adquirida no concede descubridor, visitas personales, exploración personal, bases/inventarios ajenos, existencias remotas actuales o actualizaciones futuras del vendedor. Administrador inspecciona materializado según T10, no semilla ni materialización arbitraria; simulación aislada.

## Sanciones y modos

warning informativa, social_restriction limita mensajes/solicitudes según reglas, no comercio/extracción/viaje; temporal/permanente bloquea juego, rename_required restringe hasta corregir. Acumular restricciones. `sanctions_only` exclusivamente GET /api/v1/auth/session, GET /api/v1/auth/sanctions, POST /api/v1/auth/logout; sin refresh/WS/notificaciones ni auto elevación al levantar sanción. Excepción PUT /api/v1/game/player/name para corrección obligatoria sin conexión jugable, incluso readonly, no si suspensión incompatible, no ampliar a otros campos. Estado público y credenciales según contratos previos y salud real; mantenimiento no permite acceso jugable. No usar verbo HTTP como autorización.

## Dominio, transacciones e idempotencia

Middlewares identidad/estado/conexión/modo; servicios específicos comprueban titularidad, ubicación real, exploración, equipo/capacidad, recursos, revisiones y reglas. Preview no reserva ni permiso persistente. Revalidar bajo locks T06, incl. revocación/sanción y autenticación reciente admin, antes de admitir definitivamente. Orden efectivo determina si una nueva acción es válida; no cambiar retroactivamente la operación ya contratada. Jerarquía exhaustiva de locks/dependencias pendiente T06/T13.

Replay: comprobar identidad/autorización actual de acceso al resultado, localizar idempotencia por actor/acción/clave, comprobar huella; si completada no repetir efectos, devolver únicamente proyección aún autorizada. No exigir condiciones previas que el efecto ya cambió (p.ej. saldo antes de compra); para nueva ejecución comprobar todas las reglas. Retención 7d no cambia. 401 identidad inválida; 403 prohibición comunicable; 404 recurso inexistente o no visible (indistinguibles), 409 conflicto, 422 semántica, 503 fallo técnico de comprobación. Catálogo de errores específico prevalece. Fail closed, no sanción por indisponibilidad técnica.

## Administración y autenticación reciente

Administrador principal único `administrator`, `collaborator` iguales facultades de negocio salvo gestión de colaboradores. No SQL arbitrario, suplantación, secretos ajenos ni borrar auditoría. `ADMIN` sesión MFA válida; `ADMIN_RECENT` requisito adicional ventana <5min desde verificación completa, `ADMIN_FACTORS` ambos factores directos en flujos T11.5. OWNER independiente y acumulable, AWRITE/motivo/revisión/idempotencia/auditoría siguen vigentes. Nuevo `AdminRecentAuthenticationMiddleware` tras AdminAuthentication antes de componente, revalidación al autorizar definitivamente bajo locks. 15 middlewares candidatos (14 previos +1, no nueva sugerencia OFW).

### Matriz aprobada: 28 rutas con reauth reciente

Prefijo común `/api/v1`. La lista se ha contrastado con catálogos v0.32.0 y sus filas se anotan sin cambiar método, ruta ni componente.

| Método | Ruta | Catálogo |
|---|---|---|
| POST | `/admin/auth/password/change` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/auth/email/change-request` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/auth/email/change` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/collaborators` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| PUT | `/admin/collaborators/:adminId` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/collaborators/:adminId/disable` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/collaborators/:adminId/enable` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/collaborators/:adminId/resend-invitation` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/collaborators/:adminId/revoke-sessions` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| POST | `/admin/collaborators/:adminId/reset-authentication` | [01](../admin-api/01-auth-collaborators-dashboard.md) |
| PUT | `/admin/universe/systems/:systemId/name` | [03](../admin-api/03-universe-generation.md) |
| PUT | `/admin/universe/bodies/:bodyId/name` | [03](../admin-api/03-universe-generation.md) |
| POST | `/admin/rules/drafts/:draftId/publish` | [04](../admin-api/04-catalogs-rules-balance.md) |
| POST | `/admin/reports/:reportId/evidence/access` | [05](../admin-api/05-moderation.md) |
| POST | `/admin/reports/:reportId/resolve` | [05](../admin-api/05-moderation.md) |
| POST | `/admin/players/:playerId/sanctions` | [05](../admin-api/05-moderation.md) |
| POST | `/admin/sanctions/:sanctionId/lift` | [05](../admin-api/05-moderation.md) |
| POST | `/admin/accounts/:accountId/revoke-sessions` | [05](../admin-api/05-moderation.md) |
| POST | `/admin/operations/:operationId/retry` | [06](../admin-api/06-operations-incidents-corrections.md) |
| POST | `/admin/operations/:operationId/cancel` | [06](../admin-api/06-operations-incidents-corrections.md) |
| POST | `/admin/incidents/:incidentId/retry-work` | [06](../admin-api/06-operations-incidents-corrections.md) |
| POST | `/admin/corrections` | [06](../admin-api/06-operations-incidents-corrections.md) |
| PUT | `/admin/system/mode` | [08](../admin-api/08-maintenance-system-audit.md) |
| POST | `/admin/announcements` | [08](../admin-api/08-maintenance-system-audit.md) |
| PUT | `/admin/announcements/:announcementId` | [08](../admin-api/08-maintenance-system-audit.md) |
| POST | `/admin/announcements/:announcementId/withdraw` | [08](../admin-api/08-maintenance-system-audit.md) |
| POST | `/admin/players/:playerId/admin-notifications` | [08](../admin-api/08-maintenance-system-audit.md) |
| POST | `/admin/system/task-runs/:runId/retry` | [08](../admin-api/08-maintenance-system-audit.md) |

El resto conserva su política previa: dashboard, métricas, inspección individual auditada, correo completo auditado, denuncia sin evidencia original, borradores y validaciones/simulaciones, previews, incidencias ordinarias, perfil. TOTP/contraseña directos para reauth, reemplazo de autenticador y regeneración de códigos según T11.5; activation/recovery tienen permisos provisionales cerrados y no sesiones ordinarias. No automatizar replay de mutación tras reauth; volver a verificar preview/revisión/precondiciones y confirmación. Ventana compartida entre pestañas de misma sesión, no autorización criptográfica ligada a operación.

## Evidencias y procesos internos

Consulta operativa ordinaria vs inspección privada individual auditada vs evidencia original protegida: denuncia, solicitud expresa, reauth, motivo, auditoría confirmada antes de devolver exclusivamente evidencia autorizada. No explorador general de mensajes privados; fallo de auditoría impide entrega o mutación protegida; no copiar texto privado a auditoría. Retención T11.11.

PHP-FPM acciones REST, WS admisión/presencia/suscripciones/distribución, worker resolver operaciones y acontecimientos persistidos, tareas OFW cerradas, CLI recuperación/init autorizada. Contexto interno explícito, sin administrador ficticio. Una operación contratada puede resolverse sin sesión HTTP, pero no iniciar operaciones arbitrarias. Outbox y autorización contextual T07/T11.6.

## Registro y servicios

Registro cerrado en código/metadatos por método/ruta, nivel, relación/propiedad, requisito de conexión, reauth y auditoría; no tabla, no router alternativo. Comprobar cobertura catálogo OpenAPI/AsyncAPI, middleware y excepciones en T13. Candidatos Security/AccessPolicyService, EntityOwnershipService, AccountScopePolicy, AdminAccessPolicy; lógica de dominio en servicios específicos. No servicio gigantesco. No nuevos endpoints, tablas ni columnas.

## Validación prevista

AUTHZ-01 nave ajena; 02 propiedad indirecta; 03 ruta anidada incoherente; 04 identidad cliente; 05 perfil público; 06 amigo remoto sin ubicación; 07 observador combate; 08 sistema desconocido/inexistente; 09 filtros/contadores; 10 cartografía sin descubridor; 11 sanciones acumulativas; 12 social no bloquea comercio; 13 scope restringido; 14 excepción nombre; 15 readonly; 16 colaborador gestiona colaboradores; 17 reauth vencida; 18 evidencia sin motivo; 19 auditoría fallida; 20 suspensión concurrente; 21 revocación concurrente; 22 replay tras pérdida permiso; 23 ruta sin política; 24 worker sin sesión; 25 audiencia WS retirada; 26 fallo técnico. SEC-003/004/008/009/017/020. Pendiente T13: cobertura exhaustiva y pruebas reales, no ejecutadas.

## Cierre T11.10–12
Registro por ruta incorpora cuotas y cabecera de sesión esperada en privadas con sesión conocida, comparar contexto y no replay automático; bootstrap explícito. 28 rutas de reauth sin cambio. Cierre cuenta AUTH normal sin GAME; sanctions_only solo tres rutas, derechos por canal externo. Retired no reactivar, referencias históricas internas no acceso jugable. Idempotencia respeta autorización y retención vigentes. RateLimitMiddleware ya existente, 15 distintos. [Cierre](12-validation-closure.md).

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](../implementation/04-legal-terms.md): revalidar versión obligatoria y aceptación en backend, onboarding, acceso GAME/WRITE, prepare/auth/confirm WS y continuidad; autorizar sólo excepciones cuenta/gestión según contrato, conservar correctivo nombre y sanctions_only (tres rutas). No guard como autoridad ni nuevo scope; fallo técnico cerrado. POST accept AUTH normal, sesión esperada, cuota, Origin y lock compartido de runtime/cuenta. No ampliar privilegios ni cancelar compromisos persistentes.
