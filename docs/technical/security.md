# T11 — Autenticación y seguridad

**Checkpoint:** TDD v0.33.0 · 13 de diciembre de 2026. **Estado:** T11.1–9 aprobados (9/12); siguiente T11.10. T01–T10 cerrados como diseño (10/15, 66,7 %).

[Maestro](../technical-design.md) · [Continuidad](../continuity.md) · [HTTP](http-pipeline.md) · [Identidad](data-model/02-identity.md) · [Admin](administration.md) · [Tiempo real](realtime.md) · [Registro SEC](security/threat-register.md) · [Plugin 2.1.0](websocket-v2.1.0.md).

| Apartado | Finalidad | Estado |
|---|---|---|
| [T11.1](security/01-architecture-threat-model.md) | Arquitectura de seguridad y modelo de amenazas | Aprobado |
| [T11.2](security/02-identity-passwords.md) | Identidad, contraseñas y normalización | Aprobado |
| [T11.3](security/03-account-lifecycle.md) | Registro, verificación y recuperación de cuentas | Aprobado |
| [T11.4](security/04-http-sessions.md) | Sesiones HTTP y gestión de credenciales | Aprobado |
| [T11.5](security/05-administrative-authentication.md) | Autenticación administrativa reforzada | Aprobado |
| [T11.6](security/06-websocket-security.md) | Autenticación y seguridad WebSocket | Aprobado |
| [T11.7](security/07-authorization.md) | Autorización y control de acceso | Aprobado |
| [T11.8](security/08-http-browser-security.md) | Seguridad HTTP, navegador y PWA | Aprobado |
| [T11.9](security/09-cryptography-secrets.md) | Criptografía, secretos y generación aleatoria | Aprobado |
| T11.10 | Protección contra abusos y trampas | Siguiente |
| T11.11 | Privacidad, auditoría y retención | Pendiente |
| T11.12 | Validación conjunta y cierre | Pendiente |

Pausas previstas tras 3/6/9/12 (v0.31.0–0.34.0, ajustables). Cinco proyectos principales: Void, ApiVoid, VoidAdmin, Void UI y Void Utils. Código y documentación públicos, juego restringido hasta v1. Contrato OpenAPI administrativo público aprobado en T08; política de exposición aprobada T11.8, despliegue y verificación pendientes. Landing primer hito T15.

## Consolidación T11.1–3

Seis objetivos, cinco clases de información, defensa en profundidad, fallo seguro y 22 amenazas SEC. Argon2id 64 MiB/3/1, contraseña 15–128 puntos de código NFC sin trim, lista local, sin pepper inicial, rehash concurrente seguro. PHP CLI 8.6.0 comprobado por el usuario ([evidencia](security/validation/php-cli-argon2id.md)); FPM y carga pendientes. Correo normalizado y único por ámbito, dominio IDNA, local ASCII sin heurísticas de proveedor; nombres de jugador Unicode NFC/case folding, acentos distintos, 6 grafemas mínimo/32 puntos de código máximo, perfil restrictivo y catálogo oficial pendiente de concretar. Tokens aleatorios de 32 bytes Base64URL, hash SHA-256 de bytes originales, un vigente por finalidad, POST explícito, enlaces con fragmento, caducidades diferenciadas y correo posterior al commit. Verificación inicial de jugador exige token y contraseña (ampliación de entrada aprobada); no nuevas rutas. Cambio de correo conserva solo sesión confirmante en ambos ámbitos. Retención T11.11.

Plugin 2.1.0 publicado: WS-S01–04 cerradas en plugin, S05 aplazada. Integración real T13 y rendimiento T12 pendientes; OFW 10 estable no soportado por Composer todavía. No declarar pruebas de ApiVoid/Angular ni implementación. Conservamos 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas/1 pendiente). No nuevo DDL ni fórmulas.

## Reanudación y pendientes

T11.4: elegir transporte, almacenamiento, duración, renovación y revocación de credenciales HTTP, sin asumir JWT/cookie; conservar identidad separada, sanctions_only, vinculación REST/WS y sesiones previas válidas en mantenimiento. T11.5 MFA, administrador único y recuperación excepcional; T11.6 tickets/pruebas e integración 2.1.0; T11.7 autorización; T11.8 CORS/CSRF/XSS/CSP/validación estricta/contratos públicos y acceso desarrollo; T11.9 claves/RNG/rotación; T11.10 límites, enumeración y abuso; T11.11 privacidad/retención; T11.12 revisión.

Preservar recuperación GDD v0.33.0 parcial (bloque 16, tablas exactas), T09.1–5 parcial, T05 topología/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración y recuperación Outbox T13, T08 validaciones, fase gráfica C y revisión de 50 vestigios. T12 índices/rendimiento, T13 pruebas reales, T14 Plesk/operación/copias/retenciones, T15 planificación de cinco proyectos. Sin código hasta planificación aprobada. Usuario realiza commits.

## Consolidación T11.4–6 y checkpoint vigente

T11.1–6 aprobados (6/12, 50 %); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11.7 — Autorización y control de acceso. 212 tablas, 2177 columnas, 377 endpoints REST (209 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC. +3 tablas MFA (27 columnas), +1 columna admin_sessions, +1 REST juego, +5 REST admin desde v0.31.0. No DDL, código de producción ni pruebas de integración. Sesiones normales de jugador deslizantes7d, cookie30d renovable transparentemente sin rotación inicial, sin límite absoluto ni avisos; admin8h/30min, TOTP obligatorio y reauth5min. Plugin2.1.0: integración de diseño WS-S01–04, ticket HMAC versionado y proof, no cambio de presencia. Prevalece este checkpoint sobre resúmenes históricos. Mantener todos los pendientes previos: GDD v0.33.0 parcial, recuperación T09.1–5 parcial, T05 topología/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración y Outbox T13, T08 validaciones, fase gráfica C y revisión de 50 vestigios. T11.7–12 autorización, HTTP/navegador, criptografía, abuso, privacidad y cierre; T12 rendimiento, T13 pruebas reales, T14 Plesk/operación/copias/retenciones, T15 planificación de cinco proyectos y landing primer hito. Desarrollo público, juego restringido hasta v1, contratos públicos; no iniciar implementación hasta planificación aprobada.

T11.4 revisión aprobada: no límite absoluto del jugador normal ni aviso de caducidad; refresh de cookie no amplía actividad. T11.5 obligatorio TOTP para OWNER y colaboradores, tres tablas y reauthenticated_at. T11.6 WS-S01–04 activadas en diseño; firma/clave detallada pendiente T11.9. Los apartados T11.1–3 anteriores son históricos. Siguiente pausa tras T11.9, v0.33.0 técnica (no confundir con GDD).

## Checkpoint técnico v0.33.0 — T11.7–9

T11.1–9 aprobados (9/12, 75 %); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11.10 — Protección contra abusos y trampas. 212 tablas, 2178 columnas, 377 endpoints REST (209 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC y 15 middlewares candidatos de aplicación. +1 columna `event_resolution_runs.rng_seed` respecto a v0.32.0; ningún nuevo endpoint ni tabla. PHP 8.6 mínimo, `SortDirection` nativo, Sodium y arquitectura 64 bits comprobados en CLI del usuario; FPM e integración pendientes. T11.7: 28 rutas administrativas con autenticación reciente y política explícita por ruta; T11.8: CSP, CORS/CSRF, JSON estricto, caches y build mínimo; T11.9: cuatro familias independientes, cifrado MFA, rotación y RNG persistente. Sesión ordinaria jugador deslizante7d, cookie30d renovable sin caducidad absoluta ni avisos; admin8h/30min MFA obligatorio, reauth5min. Plugin 2.1.0, WS-S01–04 integradas en diseño. Cinco proyectos principales, desarrollo público y juego restringido hasta v1, landing primer hito. No DDL, código de producción ni pruebas de integración. Prevalece este checkpoint sobre resúmenes históricos, sin alterar sus referencias de validación.

Conservar pendientes: GDD v0.33.0 parcial (bloque16 y tablas numéricas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración real de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C arte equipo no combate y revisión editorial de vestigios. T11.10 cuotas y abuso; T11.11 privacidad/retención; T11.12 cierre; T12 rendimiento/índices/capacidad; T13 pruebas reales, recuperación, cobertura de rutas y vectores; T14 despliegue, Plesk, HTTPS, CSP, configuración privada, backups y rotación/recuperación; T15 plan incremental. No reemplazar contratos RNG ni resolver por inferencia los pendientes. Próxima pausa tras T11.12, TDD v0.34.0.

