# T11.11 — Privacidad, auditoría y retención

**Aprobado · TDD v0.34.0 · 13/12/2026.** [Índice](../security.md) · [SEC](threat-register.md) · [Cierre](12-validation-closure.md).

## Principios y alcance
Minimización, finalidad, conservación limitada, acceso/rectificación/supresión y demás derechos aplicables, separación identidad privada/personaje, proteger terceros e integridad histórica; sin publicidad, seguimiento comercial, GPS, teléfono, dirección postal, documento identidad ni huella invasiva como requisito inicial. Correo, hash contraseña, nombre personaje, IP/User-Agent limitados, mensajes si se utilizan, actividad; admin añade nombre visible y MFA. Identificadores históricos y HMAC seudonimizados no necesariamente anónimos. Referencias legales para revisión, no certificación: [RGPD](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [LOPDGDD](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673), art.32 bloqueo. Antes de lanzamiento justificar plazos, bases, responsable, proveedores, menores y condiciones de participación. No afirmar cumplimiento solo por diseño.

## Retenciones aprobadas (valores ordinarios sujetos a justificación jurídica)
Plazo terminal desde revocación/consumo/caducidad efectiva/cierre según entidad, no desde creación salvo indicado. Acceso deja de ser válido en frontera aunque limpieza se retrase. Excepciones necesarias documentadas por finalidad, plazo y acceso; obligación de bloqueo legal separada de uso ordinario. No retener por comodidad.

| Registro | Política |
|---|---|
| Cuenta pending_verification | 30d desde creación; reenvío no extiende; eliminar bajo lock si sin personaje ni conservación justificada |
| Cuenta activa inactiva | No eliminar por mera inactividad |
| Sesión jugador finalizada | 30d |
| Sesión admin finalizada | 90d |
| Tokens finalizados | 7d |
| Enrollment MFA | Eliminar al finalizar o caducar |
| Recovery codes usados/revocados | 30d |
| Conexión finalizada | 7d |
| Instancia finalizada | 30d si sin referencias |
| Contador cuota | Hasta recuperado/caducado |
| Logs ordinarios | 30d |
| Logs seguridad | 90d |
| Mensajes | 90d desde envío |
| Conversaciones | Preservar secuencia/relación histórica necesaria |
| Amistades/bloqueos | Mientras vigentes |
| Solicitudes finalizadas | 30d salvo dependencias |
| Notificaciones ordinarias | 90d |
| Avisos administrativos individuales | 180d |
| Historial nombres | 180d salvo necesidad justificada; no público |
| Idempotencia HTTP completada | 7d desde confirmación |
| Outbox dispatched/expired | 7d desde terminal |
| Outbox pendiente/processing/requires_review | Hasta resolver/expirar o revisión resuelta; padre tras todos destinos terminales y dependencias |
| Intentos técnicos finalizados | 90d salvo referencias |
| Auditoría accesos/intervenciones | 2 años ordinarios |
| Denuncia pendiente | Hasta resolución, revisión periódica |
| Denuncia descartada/evidencia | 90d desde resolución |
| Denuncia procedente/evidencia | 1 año desde resolución |
| Sanción vigente | Mientras aplicable, información mínima |
| Sanción finalizada | 2 años |
| Backups operativos | Candidato30d sujeto infraestructura/recuperación/obligaciones |

Mensajes/notificaciones vencidos no visibles aunque aún en DB; no replay idempotente/Outbox ni logs que recuperen contenido vencido. Evidencia snapshot independiente del mensaje original, no explorador general de mensajes; revisión/auditoría/reauth/motivo antes de entrega. Conservar cursores monotónicos y conversación vacía según T04.5.9; recalcular última fecha y contadores. Sanción permanente no justifica evidencia completa eterna. Libro créditos/inventario/combustible, resultados combate, operaciones, recompensas, descubrimientos, versiones y correlaciones de efectos permanecen mientras necesarios para integridad; no conservar datos personales innecesarios. Evaluar archivado/agregados T12, sin partición automática.

## Auditoría
`admin_audit_events` y `admin_audit_changes`: actor, acción, entidad, fecha efectiva, motivo, correlación, proyecciones antes/después específicas; no modelo ORM completo, secretos/hashes/OTP/mensajes originales. Motivos libres también potencialmente personales. Commit de mutación y auditoría juntos; evidencia solo tras auditoría confirmada. Inmutable para operación ordinaria incluso OWNER; corrección nueva enlazada, no editar histórico. T14 permisos SELECT/INSERT ordinarios, UPDATE/DELETE solo procedimientos excepcionales de privacidad/retención autorizados y auditados; no cadena blockchain, ni garantía contra operador con control total. Preservar correlaciones de negocio incluso al vencer detalle auditoría; revisar FK/archivado antes de purgar. Datos bloqueados legalmente: custodia cifrada separada, no accesible por sesiones VoidAdmin normales; uso limitado legal, destrucción al finalizar plazo aplicable, no nuevo módulo. T14 procedimiento, no considerar resuelto por soft delete.

## Cierre voluntario irreversible
POST `/api/v1/auth/account/close`, AUTH normal, sin personaje ni conexión exigidos, permitido readonly/mantenimiento si disponible, `CloseAccountComponent` / `AccountClosureService`. Entrada `{currentPassword,confirmClosure:true}`, verificar contraseña, cuota, sesión esperada y revalidar bajo locks. UI advertencia consecuencias y escribir CERRAR (localizable, no secreto), 204, sin idempotencia genérica que persista secreto/respuesta; revocar todas las sesiones/tokens/WS/presencia, limpiar estado cliente y cookie propia. Respuesta perdida revalidar identidad, no auto replay; cierre no reversible. `sanctions_only` mantiene tres endpoints; canal independiente de derechos disponible aun suspendido. No confundir cierre de cuenta con solicitud RGPD completa.

Cerrar identidad, retirar personaje y revocar acceso atómicamente; limpieza extensa posterior acotada e idempotente, no acceso durante ella. Correo informativo opcional tras commit a dirección anterior en memoria sin persistir original para envío. `accounts.email/email_normalized/password_hash` NULL cuando closed; active/pending no nulos, UNIQUE nullable. `accounts.deleted_at` y `players.deleted_at` existentes. Mantener IDs y FK; sustituir nombre y normalizado por referencia reservada única (ej. Personaje retirado #48, no elegible por usuario, etiqueta localizada). Excluir de búsquedas, ranking, presencia y nuevas interacciones. Liberar correo/nombre previos para registro legítimo, no lista permanente; excepciones individualmente justificadas/plazo/finalidad. Retirar historial de nombre y otras copias identificativas innecesarias, revisar texto libre, snapshots, logs y backups; no afirmar anonimización automática. Descubrimientos/nombres del universo permanecen salvo datos personales que deban retirarse; corrección autorizada existente. No reutilizar IDs.

| Dominio | Tras cierre |
|---|---|
| Créditos/naves/inventarios | Inaccesibles para nuevas acciones, patrimonio retirado fuera de circulación activa |
| Bases | Retirar actividad tras liquidar compromisos, liberar plazas exclusivas de forma controlada |
| Viaje/extracción/combate contratado | Sigue reglas persistentes existentes, no iniciar nuevos |
| Negociación directa | Cancelar como desconexión global y liberar reservas según reglas |
| Bazar | Publicaciones/pujas válidas conservan obligaciones y vencimientos; no aceptar manualmente ni publicar nuevo |
| Social | Terminar amistades/solicitudes, no nuevos mensajes a retirado; históricos autorizados sujetos a privacidad |
| Descubrimientos | Permanecen como hechos del universo |

Liquidar compromisos sin perjudicar terceros; patrimonio restante archivado inaccesible, no regalar/destruir automáticamente, libro económico íntegro; separar riqueza activa/retirada en estadísticas. Matriz de liquidación exacta por entidad, ocupación exclusiva, reservas, recogidas, bases y operaciones pendientes T13; no declarar resuelta ni cambiar mecánicas de bazar. ORM `deleted_at` puede ocultar referencias: resolutores internos autorizados deben poder recuperarlas sin reactivar personaje, no permitir nuevas acciones. Cierre concurrente y worker bajo jerarquía T06.

## Retirada de colaboradores
Nuevo estado `retired` terminal, no equivale a disabled reversible; solo operador autorizado por procedimiento excepcional auditado, no endpoint ni botón nuevo. `admin_accounts.email/email_normalized/password_hash` NULL tras retirada, demás estados no nulos; retirar MFA/tokens/códigos/sesiones y minimizar nombre a Colaborador retirado #3, preservar autoría mínima. No retirar OWNER mediante procedimiento ordinario. No cambiar gestión existente de colaboradores no retirados; no reactivar retired.

## Derechos y publicaciones legales
Canal candidato `privacy@void.osumi.es`, no buzón creado. Verificación proporcionada incluso sin sesión; registro restringido de tramitación fuera de app inicialmente. Exportación interna revisada (account/character/activity/communications JSON + información de tratamiento), excluir secretos y revisar terceros; acceso/portabilidad no equivalentes. Plazo RGPD ordinario un mes, ampliaciones conforme norma; revisar jurídicamente. Añadir `/terms` y `/privacy` públicas, responsive, tema oscuro, i18n, versión/fecha, enlaces landing/footer/registro/preferencias, sin backend/WS. Términos: conducta, automatización, sanciones, propiedad virtual, cierre y disponibilidad. Privacidad: finalidades, bases, datos, retención, cookies, proveedores, derechos y seguridad. Aceptación expresa de versión términos en registro, evidencia/versionado/persistencia/contrato por diseñar T15, no nueva tabla/endpoint aquí. Privacidad informativa no consentimiento universal. Landing información legal aplicable desde publicación; textos revisados antes del registro público. Cookies técnicas y preferencias sin analytics/píxeles/fuentes externas; revisar excepciones de consentimiento, no asumir todo storage exento. [Plan público](../public-development.md).

## Operación
Logs allowlist previo a escritura (timestamp, code, requestId, duración, referencias necesarias, sin cuerpos/SQL interpolado/secretos/PII innecesaria); IP original solo seguridad/infra justificada. Retención incluye logs de proxy y backups. CleanupTechnicalData y CleanupPersonalData reutilizan tareas OFW, batches cortos, no FOREIGN_KEY_CHECKS=0. MFA vencido/contadores cada hora; sesiones/tokens/conexiones, idempotencia/Outbox, mensajes/notificaciones, pendientes/cerradas diariamente; revisión histórica/protegida mensual. Invalidar, verificar FK/compromisos/retención/bloqueo, purgar; padre solo tras dependencias; no borrar efectos inciertos. Registro agregado de resultado, acceso separado a mantenimiento. No acceso ordinario por caducidad tardía.

Restauración no resucita cuentas/sesiones/tokens/códigos usados ni datos suprimidos. Mantener servicio cerrado hasta reconciliar con registro protegido independiente de restauración DB de cierres/supresiones y revocaciones; mínimo imprescindible, persistencia independiente/coherencia ante fallos/retención T14, no resolver por inferencia. Si no se conoce lo ocurrido tras copia, no reapertura segura. Recuperación claves/semilla y prueba restauración T11.9/T14. Incidente: contener, identificar datos, revocar/rotar, preservar evidencia, evaluar riesgo, comunicar a autoridad/afectados cuando corresponda, documentar. RGPD art.33 notificación cuando proceda sin dilación y si posible72h desde conocimiento; art.34 afectados cuando corresponda. Sin automatizar decisión jurídica en API.

## Validación prevista
PRIV-01 cuenta pendiente; 02 activa inactiva; 03 sesiones; 04 conexiones FK; 05 mensaje vencido; 06 evidencia independiente; 07 evidencia expirada; 08 replay; 09 Outbox pendiente; 10 password incorrecto; 11 sin personaje; 12 múltiples sesiones; 13 cierre concurrente; 14 combate; 15 bazar; 16 libro; 17 exclusión ranking/búsqueda; 18 minimización; 19 reutilización identificadores; 20 descubrimientos; 21 retired terminal; 22 auditoría; 23 bloqueo legal; 24 exportación; 25 restore; 26 limpieza idempotente. SEC-015/016/017/019/020/022. Sin ejecutar. Servicios candidatos AccountClosureService, PersonalDataMinimizationService, RetentionPolicyService, SecurityLogSanitizer. +1 REST, 6 columnas existentes nullable, nuevo estado admin, sin tabla/columna nueva. Revisión jurídica y operación pendientes.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.9](../testing/09-security-privacy-abuse.md). T13.9: 36 SECVAL previstos, trazabilidad 22 SEC y familias T11, pruebas diferenciales privacidad, autorización por ruta/relación, retención y revocación, cierre irreversible/liquidación, restauración y registro protegido T14. AAD, nombres reservados y matriz física liquidación pendientes; cinco puertas T11 no verificadas; términos aceptación versionada T15, revisión jurídica pendiente. No modificar plazos de retención.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

T14.8 conserva retenciones30d/90d y saneamiento previo; OLog, Plesk/systemd, sin nuevo visor ni telemetría. Gmail dedicado dev/private requiere revisar tratamiento de correo y copias de enviados, sin cambio de tokens/privacidad. T14.9 backups proveedor diarios/semanales, no política nueva de copias ni gestión propia; no afirmar cobertura. Restauración sin resucitar cuentas/revocaciones/tokens permanece pendiente T14.10. [T14.8](../infrastructure/08-logging-mail-alerts.md) · [T14.9](../infrastructure/09-backups.md).

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

T14.10/11/12: recuperación segura, evidencia de cierres/supresiones/revocaciones fuera del alcance restaurado, intención duradera previa y confirmación posterior, incertidumbre bloquea acceso sin ejecutar cierre no confirmado. Invalidar sesiones/tokens/credenciales temporales y verificar password/MFA/email; no reabrir sin evidencia. Física/identidad/garantías pendientes antes de cuentas reales. Proveedor backups diarios/semanales, no gestión propia. Derechos manuales protegidos, RGPD/LOPDGDD y revisión jurídica por fase; una cuenta Gmail contacto/privacidad/SMTP hasta producción, dirección por confirmar, sustituye candidato privacy@void.osumi.es. No cambiar retenciones ni afirmar cumplimiento. [T14.10](../infrastructure/10-restore-recovery.md) · [T14.11](../infrastructure/11-operational-security.md).

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](../implementation/04-legal-terms.md) aprueba evidencia contractual separada de privacidad y consentimiento específico. Cuenta activa conservar lo necesario, pendiente purga a30d salvo obligación, cerrada retención justificada con plazo jurídico por definir; no trasladar 2 años auditoría, no IP/fingerprint, acceso protegido. Históricos públicos inmutables. Restore reconcilia puntero obligatorio y evidencia fuera estado restaurado; si falta aceptación fiable, solicitar nueva, sin inventar fecha. Gmail único por confirmar, A0 revisión legal aplicable. Reset provisional y actor CLI pendientes; 288 escenarios sin incremento, no pruebas ni cumplimiento certificado.
