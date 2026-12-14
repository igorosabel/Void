# T11.12 — Validación conjunta y cierre

**Aprobado · TDD v0.34.0 · 13/12/2026.** [Índice T11](../security.md) · [Registro SEC](threat-register.md) · [TDD](../../technical-design.md) · [Continuidad](../../continuity.md).

T11 cerrado como diseño 12/12; T01–T11 cerrados 11/15 (73,3 %). No implementación ni DDL ni certificación. Siguiente T12 — Rendimiento, caché y escalabilidad.

## Matriz conjunta
Conservar SEC-001–022, 7 críticas/15 altas, estado controles diseñados; no implementadas/verificadas. Ver registro SEC ampliado. Identidad, integridad, confidencialidad, disponibilidad, equidad y trazabilidad; defensa en profundidad, cliente no confiable, falla segura sin sanción técnica. Cinco clases de información y separación de ámbitos. Angular Void/PWA y VoidAdmin REST, proxy Plesk TLS, ApiVoid PHP8.6 OFW9 inicialmente, WS2.1.0, Game Worker/tasks separados, MariaDB autoritativa, OConfig secretos privados. No Redis inicial ni nuevas dependencias genéricas.

## Credenciales consolidadas
| Credencial | Política |
|---|---|
| Contraseña | Argon2id 64MiB/3/1, 15–128 puntos NFC sin trim, rehash concurrente |
| Sesión normal | 7d deslizante por actividad REST válida, cookie30d renovable sin extender actividad al refresh, sin absoluto/aviso/rotación inicial |
| Admin | 8h absoluto/30min inactividad, TOTP obligatorio |
| sanctions_only | 1h absoluto/15min, solo session/sanctions/logout, login nuevo para elevar |
| Reauth | 5min, 28 rutas, revalidación definitiva |
| TOTP | Periodo30s, 6 dígitos, actual/anterior, replay atómico |
| Enrollment | 10min, finalidad y credencial específica |
| Recovery MFA | 10 códigos128bits, uso único, reemplazo de factor, no login directo |
| Token HTTP/mail | 32 bytes, hash SHA256, TTL por finalidad T11.3 |
| Ticket WS | HMAC versionado, 30s admisión única; hash para conexión admitida |
| Proof | 32 bytes, hash, vigencia de conexión propia |

Cinco familias independientes de 32 bytes: universe_master permanente, game_rng_root sustitución controlada, ws_ticket_signing objetivo90d, admin_mfa_encryption objetivo anual, security_rate_limit_key sustitución coordinada. XChaCha20-Poly1305 MFA formato61 bytes/AAD, rotación y backups según T11.9, no inventar semilla maestra. RNG T05/T06 y visual independientes. PHP8.6/SortDirection nativo, Sodium/64bits.

## Coherencia transversal
Cabecera aprobada `X-Void-Expected-Session-Id` (ID no secreto, BIGINT string canónico) para privadas autenticadas que ya conocen sesión, comparar exactamente con contexto autenticado del ámbito; discrepancia rechaza antes de efectos/entrega y obliga limpiar estado anterior/revalidar; cliente no replay automático, ni logout de sesión nueva. Bootstrap GET session, login y flujos sin sesión no requieren valor previo; excepciones de bootstrap explícitas en registro, evitar bypass en mutaciones. Integrar CORS/contrato/interceptor, descartar respuestas de generación antigua, coordinar cambio de cookie entre pestañas; código de error y detalle de excepciones T13/contratos, no es credencial ni prueba de cliente oficial. Preflight sin autenticación. No agregar tabla/ruta. Revalidar autorización actual antes de recuperar resultado idempotente, no devolver privacidad vencida; no repetir precondiciones mutables ya consumidas. Resolutores leen referencias retiradas bajo permiso explícito, no nuevas acciones. Purga por dependencia (conexión antes de sesión/instancia); no FK desactivadas. Limitar escritura/contención de cuotas y coste Argon2id; T12 cálculos de fracciones/reloj/overflow/cardinalidad, cuotas globales y admisión costosa. Auditoría/Outbox sin secretos. T11.10 amplía RateLimitMiddleware existente desde T04: 15 middlewares distintos, no 16 (recuento oral duplicado), 14 sugerencias OFW intactas.

## Riesgos residuales
Sesión normal robada activa indefinidamente si atacante mantiene actividad (decisión aprobada, revocable); TOTP no resistente a phishing y ventana5min ante cookie admin robada; XSS desde origen autorizado a pesar de CSP, excepción CSS inicial; bytes WS ya enviados no retirables; DDoS volumétrico fuera de capacidad local; bots sofisticados/colusión y falso positivo; confianza en operador/servidor, pérdida/compromiso raíz procedural; restauración antigua que reintroduce credenciales/datos. No aceptar todos automáticamente en producción: revisar evidencia, alcance, mitigación, responsable, motivo y condición de revisión. Cualquier excepción se documenta; defecto crítico sin control verificado bloquea lanzamiento. No afirmaciones de cumplimiento/certificación.

## Evidencia existente y límites
PHP CLI usuario8.6.0 Argon2id 64MiB/3/1 (72,53/66,63ms), intl/mbstring/pcre ICU76.1 [evidencia](validation/php-cli-argon2id.md); Sodium libsodium1.0.18 XChaCha20-Poly1305 disponible, 64bits, SortDirection [evidencia](validation/php-cli-sodium.md). Disponibilidad no acredita FPM/cifrado real/integración. Plugin2.1.0 publicado, suite322 tests/2015 assertions según evidencia previa del mantenedor, WS-S01–04 disponibles, S05 aplazada; no repetir suite ni atribuir a Void. T05 1080 vectores RNG (1048 válidos/32 errores), T06 48 palabras HMAC y38 tiradas contrastadas; conservar referencias y contratos, no reemplazar por nuevos. Sin tests de producción ejecutados aquí.

## Pruebas y puertas de aceptación
Preservar familias ID-01–20, ciclo cuenta sin renumerar, SES-01–20 + refresh, MFA-01–24, WSSEC-01–26, AUTHZ-01–26, HTTPSEC-01–26, CRYPTO-01–26, ABUSE-01–26, PRIV-01–26 en sus documentos. PHPUnit/MariaDB real para servicios/locks; Vitest/Playwright para Angular y libs; CLI/FPM/proxy/WS real, Safari iOS/PWA instalada, CI/contratos OpenAPI/AsyncAPI, benchmarks reproducibles. Mocks no sustituyen integración. Doce nuevos escenarios SECINT, todos pendientes:

| ID | Escenario y garantía | SEC |
|---|---|---|
| SECINT-01 | Reset password con dos dispositivos: revocar sesiones/sockets/tokens, operaciones persistentes intactas | 001/002/020 |
| SECINT-02 | Cambio identidad entre pestañas, acción antigua rechazada por sesión esperada | 004/017/020 |
| SECINT-03 | Deshabilitar colaborador mientras confirma corrección, orden y auditoría | 004/017/020 |
| SECINT-04 | Retirar amistad/cambiar ubicación/terminar combate antes de Send, no fuga | 003/008/009 |
| SECINT-05 | Compras simultáneas saldo común con claves diferentes, sin doble gasto | 006/007 |
| SECINT-06 | Reiniciar worker tras persistir semilla/reserva, mismo resultado sin duplicar | 006/007/010 |
| SECINT-07 | Cierre durante compromisos compatibles de combate/extracción/bazar, liquidación y retiro | 007/016/020 |
| SECINT-08 | Rotación WS/MFA ordinaria, conexiones válidas y TOTP sin cambio de factor | 002/015/020 |
| SECINT-09 | Restore antiguo, no resucitar cuentas/tokens/códigos | 016/020/022 |
| SECINT-10 | PWA offline, reconectar otra identidad sin estado privado previo | 003/012/019 |
| SECINT-11 | Agotar cuota e indisponibilidad BD, fallo seguro sin sanción | 001/013/014 |
| SECINT-12 | Revisar builds, contratos, repos, fixtures, logs sin secretos/datos reales | 015/016/018/021 |

Cinco puertas obligatorias antes del registro público: (1) identidad/acceso/recuperación/MFA/sanciones; (2) integridad economía/concurrencia/RNG/operaciones/WS; (3) contratos estrictos, CSP/cookies/caché/PWA/ausencia secretos; (4) capacidad, infraestructura, monitorización, rotación y restauración probada; (5) privacidad, revisión legal, páginas y aceptación/versionado términos, derechos, retención, incidentes. Pendientes todas; no certificar con CLI/compilación/fixtures. T13 verifica política explícita para cada una de378 rutas y5 acciones WS, 28 reauth, ámbitos, excepciones, DTO, correlaciones y audiencias.

## Transferencia de pendientes
- T12: capacidad real no estimada sin medidas; Argon2id, contención cuotas, EXPLAIN/índices, WS/event loop, Outbox, worker/lotes, histórico/purgas, servidor compartido; valorar infraestructura solo por necesidad medida.
- T13: contratos estrictos antes de coerción OFW; biblioteca TOTP/vectores, exactitud AAD/ticket/canonicalización, bloqueos/identidades/fencing/concurrencia, reauth/expected session, controles perdidos, cierre de cuenta/propiedades, permisos histórico ORM, matriz FK/retención, navegadores y pruebas SEC/SECINT.
- T14: Plesk/Nginx/FPM/TLS, bind WS, Origin/cookies proxy, cuotas globales y permisos, OConfig privado, SMTP y SPF/DKIM/DMARC, tareas, claves y backup/restore con reconciliación independiente de cierres/revocaciones, acceso desarrollo, privacidad/bloqueo/derechos/canal/menores/proveedores, incidentes y revisión legal previa a publicación correspondiente.
- T15: plan incremental cinco proyectos, landing primer hito, dependencias libs WS/AsyncAPI, páginas `/terms` y `/privacy` públicas, i18n/versión/fecha/enlaces; versión aceptada términos y persistencia/contrato por diseñar (no contar esquema todavía), información cookies, contacto, pruebas. Código y docs públicos, juego restringido hasta v1.
- Mantener todos los pendientes previos GDD v0.33.0 parcial (bloque16 y tablas exactas), T09.1–5 parcial, T05 topología/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración/recuperación Outbox, T08 validación, fase C gráfica y revisión50 vestigios. No iniciar implementación hasta plan aprobado.

## Balance
Desde209/2149/371: +4 tablas (MFA3/27 columnas y rate_limits1/8), +2 columnas existentes (reauthenticated_at y event_resolution_runs.rng_seed), total+37 columnas, +7 REST (refresh, close, enrollment, confirm, regenerate, reauth, reset-authentication). Vigente213 tablas/2186 columnas/378 REST (210 juego,168 admin), 6 columnas existentes nullable, retired admin terminal; 15 middlewares distintos; 119 cálculos previos,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,22 SEC,28 reauth,5 familias claves,14 sugerencias OFW10,5 mejoras plugin (4 publicadas/1 aplazada),330 recursos gráficos,5 proyectos principales. No nuevas fórmulas/mecánicas fuera de aprobadas. Recuento de términos pendiente. Cierre de diseño, no implementación.

## Continuación T12.1–3 (v0.35.0)

Objetivo de la infraestructura actual: desarrollo e implantación privada de 5–10 usuarios; eventual lanzamiento público requiere decisión nueva de infraestructura/dominio y las cinco puertas T11.12 verificadas. No se relajan controles de seguridad/privacidad durante pruebas privadas. [Baseline](../performance/validation/server-baseline.md) no demuestra capacidad, FPM efectivo ni cgroup global; no se han ejecutado pruebas SEC/SECINT. Mantener dos trabajos Argon2id simultáneos como candidato, sin locks BD durante hash; mecanismo compartido, fracciones/overflow/reloj de cuotas y mediciones pendientes. No modificar durabilidad ni permisos por rendimiento. Todas las obligaciones sobre términos, privacidad, retención y backups siguen pendientes de implementación/operación.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.9](../testing/09-security-privacy-abuse.md). T13.9: 36 SECVAL previstos, trazabilidad 22 SEC y familias T11, pruebas diferenciales privacidad, autorización por ruta/relación, retención y revocación, cierre irreversible/liquidación, restauración y registro protegido T14. AAD, nombres reservados y matriz física liquidación pendientes; cinco puertas T11 no verificadas; términos aceptación versionada T15, revisión jurídica pendiente. Discrepancia de X-Void-Expected-Session-Id con sesión autenticada del ámbito: HTTP 409 SESSION_CONTEXT_CHANGED antes de efectos/entrega, sin datos de nueva identidad; limpiar contexto anterior, invalidar generaciones, consultar sesión sin ID anterior; no replay ni logout de sesión nueva. Bootstrap/login/flujos sin sesión no requieren valor previo, excepciones explícitas, no bypass en comandos. Token Bucket MariaDB 1 petición cada T ms enteros: coste T unidades, capacidad B*T, 1 unidad/ms, incremento min(max(0,delta),capacidad-unidades), saturar, referencia no retrocede; aritmética exacta y validar overflow/productos, transacción independiente de negocio. No nueva columna; no aplicar a proxy/ventanas funcionales; transición de configuración/reloj T14 sin reinterpretar antiguos ni reset. SECVAL-23/24.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

[T13.12](../testing/12-joint-validation-closure.md). T13.12: 28 E2E previstos; pila real y manifiesto por versión, contextos independientes, reloj test aislado, invariantes y autorización además de UI. A0 landing, A1 hito vertical, A2 privado5–10 (capacidad no probada), A3 lanzamiento v1 con cinco puertas T11 superadas (actualmente0/5), revisión legal, capacidad y margen medidos. Definición de terminado 8 condiciones aplicables, P0 bloqueante, P1 bloqueante para alcance, no concluir skip/flaky ni trasladar evidencia automáticamente. 105 PERF preservados, no SLA ni estrés servidor compartido; conservar referencias históricas. T14 infraestructura, operación, secretos, restore reconciliado y privacidad; T15 plan vertical, orden físico FK/locks, contratos y pendientes, aceptación términos versionada y landing primero.

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

T14 cerrado como diseño, no aceptación: cinco puertas 0/5 verificadas. [Cierre T14](../infrastructure/12-operational-validation-closure.md), validación por A0–A3 y pendientes T15; registro independiente y barrera restore, legal por fase, SMTP, permisos, CORS/TLS y pruebas reales pendientes. Gmail contacto/SMTP único hasta producción, dirección no confirmada. No nuevos escenarios SEC.

## Cierre T15 v0.52.0

Cinco puertas T11 intactas 0/5 verificadas; 22 SEC y criterios originales intactos. T15.4 inventario vigente 214 tablas/2195 columnas/379 REST (211 juego/168 admin); [términos versionados](../implementation/04-legal-terms.md), invalidación provisional/reset, evidencia de activación CLI y revisión jurídica pendientes. [A2](../implementation/10-a2-private-testing.md) acceso doble y correo autorizado privado, sin rebajar controles, evidencia independiente/restore antes de reales. [A3](../implementation/11-a3-public-launch.md) apertura expresa tras puertas, capacidad y legal; preferencia universo público nuevo/Osumi laboratorio privado, no decisión irreversible. [Pendientes](../../implementation/pending.md). Sin pruebas de aplicación ni certificación.
