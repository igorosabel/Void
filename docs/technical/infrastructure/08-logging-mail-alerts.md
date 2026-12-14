# T14.8 — Logs, correo y alertas

**Aprobado · TDD v0.47.0 · 14/12/2026.** [T14](../infrastructure.md) · [T11.3](../security/03-account-lifecycle.md) · [T11.11](../security/11-privacy-retention.md) · [Configuración](05-configuration-secrets-storage.md) · [SMTP-S01–05](smtp-plugin-suggestions.md).

## Correo electrónico

Decisión expresa del usuario: cuenta Gmail sencilla dedicada a Void Universe durante desarrollo y pruebas privadas; producción proveedor por decidir. Usar plugin OFW `osumionline/plugin-email-smtp`, clase `OEmailSMTP` y PHPMailer. [Repo](https://github.com/osumionline/plugin-email-smtp) declara versión3.1.0 en composer.json, PHP>=8.2, PHPMailer^6.9.1; no comprobar publicación ni asumir versión instalada/compatibilidad efectiva, revisar dependencias y audit al implementar. Incorporar por Composer y lockfile sólo en fase de implementación. Mantener MailService/SecurityMailService/plantillas existentes, proveedor intercambiable si SMTP compatible. Test/CI transporte simulado/captura sin envío real; benchmark simulado. No añadir cola persistente, tabla, endpoint ni daemon de correo. Cuenta dedicada, 2FA y contraseña de aplicación si disponible, no contraseña principal. Gmail límites y entrega no garantizada; mismo buzón para dev/private permitido por decisión, credenciales de aplicación distintas si procede, cuotas y buzón compartidos no aislados. No almacenar credenciales en Git, frontend, CI ordinario o logs.

Plantilla parcial OConfig privada, no configuración operativa:

```json
{"plugins":{"email_smtp":{"host":"smtp.gmail.com","port":587,"secure":"tls","user":"CUENTA_GMAIL","pass":"CONTRASENA_DE_APLICACION"}}}
```

Remitente autorizado coherente con cuenta; código actual requiere `setFrom()` explícito, no confiar en README que afirma configuración por defecto; SMTP-S05 propone mejora compatible. Usar TLS con validación de certificados, no desactivar verificación. Mantener T11: plantillas e idioma, enlaces de entorno fijos con token en fragmento, tokens de un solo uso, envío después del commit sin rollback del estado por fallo SMTP, reemisión autorizada revoca anterior, respuestas públicas genéricas y límites contra enumeración/abuso, medir diferencias de latencia, no originales tokens en DB/Outbox/logs ni errores públicos. SMTP síncrono con timeout acotado (mejora pendiente), no mantener transacción abierta. No prometer entrega al buzón por aceptación SMTP. Validación real antes de private: TLS, auth, verificación/reset/invitación, enlaces de entorno, credenciales incorrectas/timeouts, ausencia de secretos, CI sin correo real. Revisar privacidad de proveedor y copias enviadas/enlaces temporales con probadores; producción revisar SPF/DKIM/DMARC y entregabilidad. No cuenta creada, envío ni instalación en diseño.

## Logs y diagnóstico

| Fuente | Responsable |
|---|---|
| Nginx/FPM/MariaDB/infra | Plesk y herramientas existentes |
| Arranque/parada/exit CLI | systemd/journald |
| REST/Worker/WS/Outbox/scheduler/correo | OLog, mensajes saneados |
| Incidencias del juego | system_incidents / VoidAdmin |
| Auditoría administrativa | admin_audit_events/changes, VoidAdmin |
| Angular | showLog() y DevTools, buffer acotado local |

No visor general de logs, parser periódico, nueva plataforma, motor adicional de alertas por correo/chat/SMS, telemetría remota ni endpoint de logs cliente. Alertas de infraestructura a cargo de Plesk; incidencias específicas en atención Dashboard/registro existente, sin añadir alertas push. Si luego se necesita correo de incidencias críticas, valorar explícitamente, no parte del alcance inicial.

[OLog fuente revisada](https://github.com/osumionline/framework/blob/main/src/Log/OLog.php): debug/info/error, configuración OConfig, clase opcional, fecha/archivo/línea, rotación por tamaño y número. DEBUG development, INFO private/prod, ERROR benchmark, test según prueba; no ALL habitual (plugins pueden volcar datos). Inglés técnico, UTC, códigos estables, correlation/request ID, servicio y referencia mínima cuando necesaria. Registrar arranque/parada, pérdida/recuperación DB, migración, fallo inesperado/SMTP, requires_review; no cada polling, heartbeat, SQL, mensaje o éxito funcional. No duplicar registros con journald. Saneamiento allowlist previo a escritura, límites de tamaño y escape de saltos de línea/control, sin contraseña/token/enlace/clave/SMTP/HTTP bruto/SQL interpolado/mensajes privados; no excepción cruda ni email/IP indiscriminados, restringir finalidad T11. No devolver mensajes de SMTP con destinatario/excepción al cliente. OLog no es auditoría persistente de mutaciones; conservar atomicidad auditada T11.11.

Configuración candidata `log: {name: apivoid, level: INFO, max_file_size: 10, max_num_files: 3}`; MiB, activo +3 históricos en código consultado (~40MiB nominal, no cuota dura ni garantía de plazo). Logs fuera de public/Git; 30d ordinario,90d seguridad conforme T11.11, auditoría/evidencia según política; rotación tamaño no garantiza plazo, aprovechar herramientas existentes sin nuevo servicio. Verificar rotación concurrente de OLog (LOCK_EX en escritura no abarca toda secuencia de filesize/rename; riesgo observado, no fallo probado ni nueva OFW-S). Si confirmado, corregir OFW en trabajo independiente; no logger nuevo. Evitar doble rotación incompatible y verificar permisos. `systemctl status void-game-worker`, `journalctl -u void-game-worker -n 100`, `journalctl -u void-websocket -f` ejemplos de operador autorizado, no ejecutar desde app.

INF-93–104. Cinco sugerencias SMTP separadas aprobadas para conversación independiente; no incrementan 18 OFW o cinco WS. Sin código/config aplicada, sin resultados de tests.

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

Rectificación INF-123: una sola cuenta Gmail dedicada para SMTP y contacto (privacidad incluida) desde landing hasta pruebas privadas. Todavía no creada, dirección pendiente de confirmación por usuario, no publicar ejemplo. No buzones privacy/noreply separados obligatorios; producción cuentas/proveedor a decidir por usuario. Mantener OConfig privado, SMTP-S01–05, pruebas sin correo real y resto T14.8.
