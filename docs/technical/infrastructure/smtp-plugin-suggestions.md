# Sugerencias para plugin-email-smtp (SMTP-S01–05)

**Aprobadas para estudio/desarrollo separado por el usuario · 14/12/2026 · TDD v0.47.0.** [T14.8](08-logging-mail-alerts.md). No cambios implementados ni releases realizadas; no forman parte del registro OFW-S01–18 ni WS-S01–05. Repositorio real [osumionline/plugin-email-smtp](https://github.com/osumionline/plugin-email-smtp), composer.json declara3.1.0, PHP>=8.2, PHPMailer^6.9.1 en revisión. Revisar HEAD/release y pruebas al retomar.

| ID | Hallazgo en OEmailSMTP.php / README | Propuesta y validación |
|---|---|---|
| SMTP-S01 | send() instancia PHPMailer, configura host/port/secure/auth/user/pass, no timeout configurable por plugin. | Configurar timeouts SMTP acotados con defaults compatibles y validación; probar destino lento/no disponible, errores y límites de tiempo efectivos; distinguir timeout por operación y duración total. |
| SMTP-S02 | Con ALL, log incluye destinatario y excepción; status/mens contiene destinatario y mensajes crudos. | Saneamiento de logs/resultados antes de salida, códigos estables y sin secretos/PII innecesaria; mantener compatibilidad de resultados internos y comprobar que no se filtran a HTTP ni logs. Probar errores auth, destinatario y servidor malicioso, no SMTPDebug con secretos. |
| SMTP-S03 | setIsHtml()/getIsHtml() existen pero send() siempre usa msgHTML(). | Respetar HTML/texto plano y probar UTF-8, MIME y cuerpo; valorar alternativa de texto para HTML sin romper usos existentes. |
| SMTP-S04 | Array errors contiene dos claves es, segunda con inglés. | Corregir segunda a en y comprobar idioma no soportado/fallback definido, mensajes localizados. |
| SMTP-S05 | README indica remitente por Config.json, pero from inicia vacío y send usa getFrom(); setFrom explícito disponible. | Remitente configurable en OConfig con precedencia documentada de setFrom, validar ausencia/valores y compatibilidad. Verificar remitente autorizado por SMTP. |

Fuente [src/OEmailSMTP.php](https://github.com/osumionline/plugin-email-smtp/blob/main/src/OEmailSMTP.php) y README/composer.json consultados. No reproducir errores como pruebas ejecutadas. Crear conversación de plugin independiente; revisar alcance, añadir regresiones, ejecutar tests/validaciones y publicar deliberadamente por usuario antes de integración que dependa de las mejoras. No usar credenciales reales en fixtures, ni efectuar envíos masivos. OFW-S18 y resto intactos. Riesgo de rotación concurrente OLog registrado en T14.8, no forma parte de estas cinco sugerencias.
