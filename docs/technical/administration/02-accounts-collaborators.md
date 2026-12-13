# T10.2 — Administración y colaboradores

**Estado:** aprobado; TDD v0.27.0. [T10](../administration.md) · [22 endpoints T04.6.1](../admin-api/01-auth-collaborators-dashboard.md) · [Datos](../data-model/12-administration.md).

## 1. Acceso y aislamiento

Cuentas `admin_accounts/admin_sessions/admin_tokens` independientes de las de jugador. Mismo correo permitido, credenciales no intercambiables, cerrar/revocar sesión admin no afecta juego ni viceversa. Login sobrio oscuro con [símbolo SVG aprobado](assets/void-admin-logo.svg), correo, contraseña, recuperar acceso, aviso restringido, sin registro público/invitado. Compatible gestores de contraseñas/autocomplete, etiquetas/foco, errores genéricos para no enumerar cuentas. Login accesible si API admin disponible aunque juego mantenimiento o WS caído.

Administrador único creado por tarea OFW candidata `initializeAdministrator`, contraseña por entrada segura (no argv, logs ni seeds), unicidad garantizada en backend también en concurrencia, sin contraseñas por defecto. No promover colaboradores ni deshabilitar/eliminar principal desde UI. Recuperación excepcional T11/T14; no fijar comandos concretos, credenciales, renovación, MFA ni almacenamiento antes de T11.

## 2. Colaboradores y activación

Menú sólo `canManageCollaborators` del bootstrap y guard UX, backend OWNER obligatorio. Igual acceso de negocio de ambos roles (publicación, correcciones, mantenimiento, etc.), sólo administrador gestiona colaboradores; no roles/permisos dinámicos. Lista paginada y ficha autorizada (nombre, correo, estado, fechas, acciones), estados `pending_activation`, `active`, `disabled`. No eliminación física; conservar autoría. Invitación: nombre, correo, motivo; backend fija `collaborator`, sin role/password en solicitud. Crear cuenta/token/auditoría atómicamente; enviar correo tras commit, si falla no duplicar cuenta, reenviar cuando elegible. 48h inicial configurable según T04.6.1/T11, reenvío invalida previas. Enlace a activación con contraseña y confirmación; no login automático; tratar caducado/inválido/usado sin revelar información innecesaria.

Acciones de ficha según contrato: modificar nombre con motivo/revisión, reenviar invitación, deshabilitar (revocar sesiones/tokens), reactivar (no recuperar sesiones/tokens; si nunca activó requiere nueva invitación), revocar sesiones. No editar correo o contraseña de otro usuario; si correo erróneo de pendiente, deshabilitar y crear nueva según T04.6.1. Confirmaciones explícitas y consecuencias, motivo/revisión/idempotencia cuando aplicables, no sobreescribir cambios concurrentes. Auditar toda modificación según contrato, no registrar secretos. Cuenta principal protegida también en backend.

## 3. Perfil y sesiones propias

Perfil: nombre, correo, rol, icono genérico/iniciales (sin avatares personalizados), accesos a credenciales, sesiones, preferencias y logout. Nombre editable según PUT perfil (motivo interno de auditoría, no exigir motivo redactado). Preferencias locales no sensibles (idioma, menú, movimiento reducido), sin selector de tema; no endpoints nuevos. Cambiar correo: contraseña actual, token a nuevo correo; anterior vigente hasta confirmación, revalidar unicidad, conservar ID/rol/autoría, revocar otras sesiones conservando únicamente confirmante válida según contrato, enlace no autentica. Cambio contraseña propia requiere actual; reset por token de un uso; ambos revocan todas las sesiones admin propias y requieren login. Solicitud recuperación respuesta genérica 202. Política contraseña, expiración y límites T11. Nunca almacenar contraseñas/tokens en log o auditoría.

Sesiones propias: creación, última actividad, expiración, actual, descripción orientativa del navegador/dispositivo (no identidad fiable); revocación individual confirmada, sesión actual mediante logout o revocación según contrato. Sin tabla dispositivos nueva. Revocar colaborador desde su ficha revoca las sesiones existentes, no deshabilita cuenta. No recuperar sesiones revocadas al reactivar.

## 4. Ciclo Angular

Login → sesión válida → GET `/admin/bootstrap` → navegación autorizada → dashboard. Recarga: GET `/admin/auth/session` y bootstrap antes de activar área privada. No presencia jugable ni WS obligatorio; no precargar catálogos/jugadores/mapa. Con pérdida REST conservar últimos datos autorizados marcados stale, bloquear comandos no confirmables; al recuperar revalidar sesión/runtime, reconciliar estados. Revocación/deshabilitación/logout retira datos privados, invalida generaciones, detiene consultas y vuelve a acceso. No compartir sesión/estado con Void; no guardar datos privados offline. Guards/interceptors no sustituyen autorización backend; detalles de credenciales T11.

Rutas frontend candidatas `/login`, `/activate`, `/forgot-password`, `/reset-password`, `/confirm-email`, `/profile`, `/profile/security`, `/profile/sessions`, `/collaborators`, `/collaborators/new`, `/collaborators/:adminId`. `core/auth/{admin-auth.service,admin-session.service,admin-auth.guard,admin-owner.guard,admin-auth.interceptor}.ts`, `features/auth/{login,activate,forgot-password,reset-password,confirm-email}`, `features/collaborators/{pages/{collaborator-list,collaborator-create,collaborator-detail},components/{collaborator-form,collaborator-status,collaborator-actions}}`, `features/settings/{profile,security,sessions,preferences}`. Ajustar rutas/nombres al implementar, cliente generado y DTO existentes.

## 5. Validación prevista

Credenciales cruzadas, correo común, admin único concurrente, invitación vencida/repetida/fallo email/reenvío, cambio correo y contraseña, sesión propia/revocada, deshabilitar pendiente/activar/reactivar, cambios concurrentes, guard y rechazo servidor a colaborador/role manipulado, cuenta principal protegida, auditoría y no secretos, REST sin WS/mantenimiento, borrado de estado privado al salir. Maquetas sin conexión a ApiVoid. Sin nuevos roles, tablas, columnas o endpoints.

## Consolidación T11.5 (v0.32.0)

[MFA](../security/05-administrative-authentication.md) obligatoria TOTP, login correo/password/código, activación con QR/primer código y 10 códigos recovery una vez, perfil seguridad, sustitución y regeneración, sin desactivar. OWNER reset excepcional colaborador con reauth reciente/motivo/auditoría, conservar identidad; principal recuperación CLI recoverAdministrator, no REST. Sesiones8h/30min, step-up5min, sin aviso periódico; no ampliación absoluta. Confirmaciones/revisiones y permisos T10 se mantienen. No implementación.

## Cierre T11.11
Retired colaborador terminal distinto de disabled, excepcional operador autorizado/auditado, sin botón/REST. Retirar correo/hash/MFA y nombre identificativo innecesario, conservar ID/autoría, no reactivar, no OWNER ordinario. Cuentas jugador cerradas irreversibles, compromisos/patrimonio históricos según T11.11; privacidad y derechos no dependen de acceso a VoidAdmin.
