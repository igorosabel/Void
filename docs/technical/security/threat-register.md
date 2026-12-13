# Registro de amenazas de seguridad (SEC)

**T11.1 aprobado · TDD v0.31.0.** [Arquitectura y metodología](01-architecture-threat-model.md). Prioridad inicial de diseño, no estimación probabilística ni auditoría. Estado inicial: identificada; controles en diseño o ya diseñados en bloques enlazados, ninguno verificado como integración de Void Universe. Ampliar controles, pruebas, estado y riesgo residual en apartados posteriores; no reutilizar IDs.

| ID | Amenaza | Prioridad | Control / bloque |
|---|---|---|---|
| SEC-001 | Robo o compromiso de cuentas | Alta | T11.2–5 |
| SEC-002 | Reutilización de credenciales robadas | Alta | T11.4–6 |
| SEC-003 | Acceso a entidades de otros jugadores | Crítica | T11.7 |
| SEC-004 | Escalada de privilegios administrativos | Crítica | T11.5/7 |
| SEC-005 | Manipulación de solicitudes y DTO | Alta | T11.8 |
| SEC-006 | Repetición de operaciones económicas | Crítica | T06/T11.10 |
| SEC-007 | Duplicación concurrente de bienes | Crítica | T06/T13 |
| SEC-008 | Descubrimiento no autorizado del universo | Alta | T11.7 |
| SEC-009 | Distribución WS a destinatarios indebidos | Alta | T11.6–7 |
| SEC-010 | Predicción de resultados aleatorios privados | Alta | T11.9 |
| SEC-011 | Inyección de código o consultas | Crítica | T11.8 |
| SEC-012 | Ataques contra sesiones desde el navegador | Alta | T11.4/8 |
| SEC-013 | Saturación de REST y WebSocket | Alta | T11.10/T12 |
| SEC-014 | Automatización abusiva y colusión | Alta | T11.10 |
| SEC-015 | Filtración de secretos en Git o logs | Crítica | T11.9/11 |
| SEC-016 | Exposición de información personal | Alta | T11.11 |
| SEC-017 | Abuso de facultades administrativas | Crítica | T11.5/7/11 |
| SEC-018 | Dependencias o artefactos comprometidos | Alta | T11.9/T14 |
| SEC-019 | Persistencia privada indebida en frontend | Alta | T11.8/11 |
| SEC-020 | Acceso tras revocación o suspensión | Alta | T11.4/6/7 |
| SEC-021 | Acceso indebido al entorno de desarrollo | Alta | T11.8/T14 |
| SEC-022 | Manipulación o pérdida de auditoría | Alta | T11.11/T14 |

Total 22 (7 críticas, 15 altas). Ciclo: identificada, diseñada, implementada, verificada. Riesgo residual aceptado requiere decisión, justificación, límites y condición de revisión. T11.2 aporta políticas de credenciales/normalización a SEC-001/004/005/015/016; T11.3 aporta tokens, verificación, recuperación y revocación a SEC-001/002/012/015/016/020. La integración, límites y pruebas quedan pendientes; no afirmar cierre de amenazas completas.

## Controles diseñados T11.4–6 (v0.32.0)

Sin nuevos IDs; registro inicial22 amenazas, no declararlas verificadas. SEC-001/004/017: MFA admin obligatoria, replay atómico, recovery limitado, OWNER/CLI, step-up 5min y auditoría; TOTP no resistente a phishing y trust en OWNER/servidor/correo residual. SEC-002/012/019/020: cookies host-only HttpOnly/Secure/Strict, ámbito/origen exacto, cabecera, revocación autoritativa, estado memoria, no refresh token. Normal jugador deslizante7d sin límite absoluto ni rotación periódica por decisión aprobada: riesgo residual credencial robada activa indefinidamente; controles revocación, protección navegador y password en sensibles; no declarar eliminado. SEC-003/008/009: conexión propia, Join/Send contextual, audiencia y proyección, fallo cerrado, bytes ya enviados no retirables. SEC-005/011: JSON estricto WS y contratos cerrados, REST pendiente T11.8. SEC-013/014: cuotas iniciales plugin, rate limits T11.10/carga T12, no garantía capacidad. SEC-015/016: sin secretos en logs/Outbox/storage, cifrado MFA clave dedicada, gestión T11.9. SEC-021: origen entorno exacto, T11.8/T14. SEC-022: auditoría transaccional de cambios MFA y recuperación, retención/operación pendiente. Pruebas SES/MFA/WSSEC propuestas en T11.4–6, T13 real; conservar SEC-006/007/010/018 y pendientes previos. No auditoría de seguridad ni certificación.

## Cobertura T11.7–9 (v0.33.0)

Mantener SEC-001–022, gravedad y estados anteriores; ampliar controles de diseño, sin afirmar implementado/verificado. AUTHZ-01–26 cubren especialmente SEC-003/004/008/009/017/020 (propiedad, proyecciones, conocimiento, reauth, concurrencia, idempotencia y auditoría); HTTPSEC-01–26 SEC-005/011/012/013/015/018/019/021 (CORS, CSRF, XSS, CSP, límites, caché, contratos, entornos); CRYPTO-01–26 SEC-001/002/010/015/018/020/022 (separación, cifrado, firma, RNG, backups y rotación). SEC-002 riesgo residual aceptado de sesión de jugador deslizante; TOTP no resistente a phishing. No token CSRF separado, controles de origen/cabecera obligatorios; CSS inline excepción inicial, revisar CSP real. Todos los escenarios aún pendientes de pruebas de integración T13 y despliegue T14; límites T11.10, privacidad T11.11, cierre T11.12. [Autorización](07-authorization.md) · [HTTP](08-http-browser-security.md) · [Criptografía](09-cryptography-secrets.md).


## Cierre T11.12 — v0.34.0
Todos los 22 IDs conservan prioridad original (7 críticas,15 altas) y pasan a estado **controles diseñados**, no implementadas/verificadas. Matriz de trazabilidad (familias no excluyentes; IDs concretos en apartados y SECINT en cierre):

| SEC | Control consolidado | Pruebas |
|---|---|---|
|001|Argon2id, recuperación, MFA, cuotas|ID/ciclo/MFA/ABUSE/SECINT-01,11|
|002|Cookies opacas revocables, ticket/proof, rotación|SES/WSSEC/CRYPTO/SECINT-01,08|
|003|Propiedad y proyecciones|AUTHZ/WSSEC/SECINT-04,10|
|004|OWNER, MFA, step-up, sesión esperada|MFA/AUTHZ/SECINT-02,03|
|005|JSON original y contratos cerrados|HTTPSEC/WSSEC/ID|
|006|Idempotencia, unicidad permanente|ABUSE/AUTHZ/SECINT-05,06|
|007|Locks, reservas, commit atómico|ABUSE/PRIV/SECINT-05,06,07|
|008|Conocimiento y audiencia|AUTHZ/WSSEC/SECINT-04|
|009|Join/Send contextual, destinatario vigente|WSSEC/AUTHZ/SECINT-04|
|010|RNG privado y semillas persistidas|CRYPTO/SECINT-06|
|011|Validación, SQL parametrizado, CSP|HTTPSEC/WSSEC|
|012|Origin, cabecera, cookies, CSRF, XSS|SES/HTTPSEC/SECINT-10|
|013|Cuotas, límites, saturación|ABUSE/HTTPSEC/SECINT-11|
|014|Integridad y moderación no automática|ABUSE/SECINT-11|
|015|Claves separadas, logs saneados, CI|CRYPTO/PRIV/SECINT-08,12|
|016|Minimización, derechos, cierre/restore|PRIV/SECINT-07,09,12|
|017|Reauth, auditoría, corrección cerrada|MFA/AUTHZ/ABUSE/PRIV/SECINT-02,03|
|018|Lockfiles, auditorías y artefactos|HTTPSEC/CRYPTO/SECINT-12|
|019|Memoria privada y SW solo estáticos|HTTPSEC/PRIV/SES/SECINT-10|
|020|Revocar primero, revalidar, sesión esperada|SES/WSSEC/AUTHZ/PRIV/SECINT-01,02,03,07,08,09|
|021|Entornos y acceso separado|HTTPSEC/CRYPTO/SECINT-12|
|022|Auditoría transaccional, retención y restore|PRIV/CRYPTO/SECINT-09|

Riesgos residuales y puertas de lanzamiento en [cierre T11](12-validation-closure.md). T11.10/11: [abuso](10-abuse-prevention.md), [privacidad](11-privacy-retention.md); T12/T13/T14 pendientes de evidencia. Revisión antes de aceptar riesgo de producción. No afirmar mitigación completa.
