# T11.3 — Registro, verificación y recuperación de cuentas

**Aprobado · TDD v0.31.0.** [Índice](../security.md) · [Identidad](02-identity-passwords.md) · [REST juego](../game-api/01-auth-player-bootstrap.md) · [REST admin](../admin-api/01-auth-collaborators-dashboard.md).

## Estados y tokens

Cuentas jugador pending_verification → active → closed; pendiente no tiene sesión ordinaria ni personaje, cerrada no autentica; sanciones independientes, no introducir estado suspended. Cierre/anonimización T11.11. Admin conserva pending_activation/active/disabled y administrador único de T10. No reactivar cuentas cerradas/deshabilitadas mediante recuperación.

Token opaco de 32 bytes de `random_bytes`, codificación Base64URL canónica sin padding (43 caracteres), `token_hash` SHA-256 hexadecimal de los 32 bytes originales, nunca del texto codificado ni almacenar original. Validar alfabeto, longitud y recodificación canónica. Finalidad y ámbito separados; verificar cuenta y estado, caducidad UTC (ahora >= expires_at), uso y revocación. Un token no se renueva, se emite otro; uno vigente por cuenta y finalidad, revocación/emisión bajo lock de cuenta según T06; consumo de un solo uso atómico. No recuperar hashes como credenciales. Estado derivado de used_at/revoked_at/expires_at, no columna status, no revivir. Retención T11.11.

| Finalidad | Juego | Admin |
|---|---:|---:|
| email_verification | 24 h | 24 h si procede |
| password_reset | 30 min | 15 min |
| email_change_verification | 60 min | 30 min |
| Invitación colaborador | — | 48 h (acuerdo previo) |

Valores iniciales configurables de backend. Activación admin incluye verificación; no segundo enlace. Mantener nombres de tipos admin según diccionario/contrato; no introducir endpoint de verificación admin adicional. `account_tokens.type` y `admin_tokens.token_type` existentes; target_email solo para cambio de correo, asociado al token. UNIQUE(token_hash) por tabla, índice cuenta/finalidad y expiración, coherencia fechas y propósito; DDL pendiente. No nuevas tablas/columnas.

## Registro y verificación jugador

`POST /api/v1/auth/register`: email y password, normalizar y validar T11.2, crear cuenta pendiente/hash/token atómicamente; commit antes de enviar correo. No crear personaje, saldo, nave ni inventarios. Si correo existente pendiente/activo/cerrado, no sobrescribir contraseña ni reactivar; respuesta pública genérica 202 para entradas válidas, sin enumeración; errores de formato/política/registro deshabilitado y límites independientes de existencia. Reenvío público genérico a dirección almacenada de cuenta pendiente elegible; no usar variante solicitada como destino. Registro configurable, deshabilitarlo no impide recuperación/gestión permitida de cuentas existentes.

**Ampliación de contrato expresamente aprobada:** `POST /api/v1/auth/email/verify` recibe `{token,password}` (antes solo token). Verificar contraseña elegida al registrar, además de token vigente y cuenta pendiente, para reducir activación accidental de cuenta preregistrada por tercero. No consumo en fallo de contraseña, aplicar límites. Preparar verificación costosa fuera de lock cuando viable y comprobar hash/estado/token nuevamente antes de commit. Consumir token, establecer email_verified_at y active, revocar otros tokens de verificación y recuperación previos; no login automático ni personaje. Volver a login; si no inició registro, no confirmar. Mantener 200 emailVerified. No nuevas rutas, solo esta ampliación. El control no prueba identidad física ni elimina otros escenarios de preapropiación; evaluar abuso de reemisiones, solicitudes concurrentes y diferencias temporales T11.10/T13.

## Enlaces y navegador

Rutas candidatas Void `/verify-email`, `/reset-password`, `/confirm-email`; VoidAdmin `/activate`, `/reset-password`, `/confirm-email`. URL base fija por entorno, no Host de petición. `#token=...` fragmento (no se envía al servidor web en GET); Angular extrae a memoria, elimina fragmento con reemplazo de historial, POST explícito en JSON al confirmar. No GET con efectos; antivirus/prefetch no consumen. No localStorage, logs, analytics, tracking de clics ni recursos terceros en estas vistas; HTTPS, no-store, referrer policy en T11.8. Fragmento reduce filtración, no protege de extensiones/scripts maliciosos ni proveedores de correo. Si se pierde token de memoria, abrir de nuevo enlace vigente o solicitar otro. No token en Outbox/DTO de diagnóstico.

## Recuperación y cambio de contraseña

`POST /auth/password/reset-request` y `/auth/password/reset` (equivalentes admin). Respuesta genérica 202 al solicitar; cuenta inexistente/no elegible/cerrada/deshabilitada no revela existencia ni envía secretos. Enviar al correo almacenado autorizado. Reset con token y nueva contraseña, validar política, preparar hash fuera de lock cuando viable, revalidar cuenta/token bajo lock; actualizar hash, consumir, revocar tokens previos aplicables (reset y cambio de correo; verificación anterior si pendiente), revocar todas las sesiones y conexiones propias, reconciliar presencia/efectos/outbox sin secretos y auditar admin en transacción. Commit antes de cerrar sockets físicamente y correo informativo. No login automático, no alterar sanciones ni reactivar cuentas. Viajes, extracción, construcción y combate iniciado siguen reglas previas; negociación directa y Nul según desconexión aprobada.

Cuenta pendiente puede recuperar contraseña demostrando posesión del correo, sigue pendiente; invalidar verificación anterior y emitir nueva verificación, enviar después de commit. No permitir que tercero conserve acceso con contraseña inicial. En admin pending_activation usar invitación, no activar mediante reset; MFA/recuperación excepcional T11.5. `POST /auth/password/change` (y admin) requiere sesión válida y currentPassword/newPassword; rechazar cambio equivalente NFC, revalidar hash y sesión bajo lock; revocar todas las sesiones incluso actual y tokens de recuperación/cambio previos. Sin historial de contraseñas ni cambio periódico. `sanctions_only` conserva solo session/sanctions/logout; no ampliar por este apartado, recuperación pública según elegibilidad.

## Cambio de correo

`POST /auth/email/change-request` con newEmail/currentPassword, requiere sesión válida, normalizar/validar nuevo, token ligado a cuenta y target_email, anterior sigue vigente. Confirmar con token y sesión válida de cuenta propietaria en `/auth/email/change`; revalidar estado, finalidad, titularidad, unicidad y credenciales vigentes bajo lock. Si destino ocupado al confirmar, no modificar anterior; consulta inicial no reserva. Actualizar email/email_normalized y fecha verificación, conservar ID/contraseña/relaciones, consumir y revocar otros cambios/reset previos. Conservar únicamente sesión confirmante válida y revocar las demás en ambos ámbitos (admin ya aprobado, juego aprobado T11.3), invalidar conexiones de sesiones revocadas conforme T07. Confirmación no autentica por sí misma. Notificar anterior al solicitar y al completar, nuevo enlace al solicitar y confirmación de éxito al completar; no revelar dirección nueva completa ni ofrecer token de toma de control al correo anterior. Recuperación excepcional admin T11.5.

## Invitación administrativa

OWNER invita con nombre, correo y motivo; rol collaborator fijado por servidor, cuenta pendiente/token/auditoría en transacción. Hash de secreto aleatorio descartado inmediatamente para NOT NULL, no utilizable mientras pendiente; nunca contraseña temporal conocida por OWNER. Correo tras commit, token 48h, reenvío invalida anterior. Activación token + password conforme T11.2, verificar correo, establecer hash/estado y consumir atómicamente; no login automático. Deshabilitar revoca sesiones/tokens; reactivar no revive. Mantener administrador único protegido, sin registro público, mismo correo que juego permitido. MFA T11.5.

## Servicio de correo y fallos

Candidatos SecurityTokenService/AccountTokenService/AdminTokenService y `src/Services/Mail/{MailService,SecurityMailService,MailTemplateService}.php`; reutilizar T04, no duplicar responsabilidades. Remitentes candidatos noreply@void.osumi.es y noreply@voidadmin.osumi.es, no comprobada existencia; configurable Plesk, SPF/DKIM/DMARC T14. HTML y texto plano; jugador sin personaje idioma de petición activo, después preferencia persistente; admin idioma petición; fallback es. Identificadores candidatos: account-verification, password-reset, password-changed, email-change-confirmation, email-change-requested, email-changed, admin-invitation, admin-account-activated (8). Bocetos y textos ilustrativos, no logo ni plantillas definitivas.

Enviar tras commit, sin cola persistente específica inicial. No almacenar originales en Outbox, DB, logs ni idempotencia. SMTP con timeout acotado; error no revierte estado confirmado, registrar técnico saneado, nueva solicitud emite token nuevo y revoca anterior. Aviso informativo fallido no revierte cambio. No declarar entrega de correo garantizada. SMTP síncrono puede revelar existencia por latencia: medir y resolver en T11.10/T13; si se necesita cola específica, no persistir secretos en claro. Intervalo mínimo orientativo 60s por reenvío/verificación, reset, cambio correo e invitación; límites acumulados cuenta/origen/global T11.10; no solo IP ni bloqueo permanente por solicitudes de terceros. No imponer denegación observable según existencia.

## Validación

Token correcto/manipulado/caducado/usado/revocado, finalidad/ámbito incorrectos; dos consumos simultáneos, reenvío concurrente, GET sin efectos, contraseña verificación incorrecta, destino ocupado al confirmar, reset suspendido/deshabilitado, pendiente recuperada, fallo SMTP, reset previo invalidado por cambio correo, login concurrente con cambio contraseña, ausencia secretos logs/Outbox. MariaDB real T13, no mocks como sustituto. Retenciones T11.11, MFA T11.5, sesiones T11.4, límites T11.10. Sin implementación, DDL ni prueba real de aplicación.

## Complemento T11.5 (v0.32.0)

[TOTP obligatorio admin](05-administrative-authentication.md): activación amplía entrada con enrollmentToken y totpCode, confirma ambos factores y emite códigos una vez; principal conserva contraseña CLI previa y la verifica. Reset por correo no elimina MFA. Cambio password/email sujeto a step-up reciente, reglas revocación conservadas; recuperación de factor por código + contraseña o procedimiento OWNER/CLI, no correo solo para login. Prevalece sobre descripción inicial de activación sin MFA. Correo tras commit, sin secretos en Outbox/logs.

## Cierre T11.10–12
Cuentas pendientes no verificadas30d desde creación, reenvío no extiende. Cuotas por identidad/IP y correo (60s mínimo,5 capacidad/1 cada4h48min), 202 genérico, no invalidar token por reenvío limitado. Cierre definitivo POST /auth/account/close con sesión normal, password/confirmación, revocación total y NULL credenciales; no WS ni modo normal obligatorio, sin acceso nuevo; scope sanctions_only canal privacidad independiente. Admin retired terminal distinto de disabled. [Abuso](10-abuse-prevention.md) · [Privacidad](11-privacy-retention.md). Aceptación versión términos pendiente T15.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

Gmail dedicado para development/private, plugin OEmailSMTP, remitente autorizado explícito, credencial de aplicación con 2FA si disponible y OConfig privado. Proveedor producción pendiente; no envío real tests/bench; preservar token, post-commit, anti-enumeración, timeout y ausencia de secretos; validar antes de private. [T14.8](../infrastructure/08-logging-mail-alerts.md) · [SMTP](../infrastructure/smtp-plugin-suggestions.md).

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

INF-123: una cuenta Gmail dedicada para remitente autorizado SMTP y contacto hasta producción, aún sin dirección confirmada. No exigir noreply@ ni privacy@ antes de producción. No modificar flujos, TTL, post-commit, respuestas genéricas ni límites. [T14.11](../infrastructure/11-operational-security.md). Tras restore, revocar tokens anteriores y no enviar recuperación a email histórico sin verificar vigencia/identidad. [T14.10](../infrastructure/10-restore-recovery.md).

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](../implementation/04-legal-terms.md) amplía registro con aceptación contractual expresa, misma transacción cuenta/aceptación/token; duplicado 202 no modifica aceptación. Mantener token+password y correo tras commit. Reset de cuenta no verificada invalida aceptación provisional; definir mecanismo exacto con UNIQUE antes de cuentas reales, no atribuir aceptación de tercero. Nuevo accept AUTH normal y nextStep accept_terms, no estado físico nuevo ni cambios de sanciones.
