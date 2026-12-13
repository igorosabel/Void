# T11 — Autenticación y seguridad

**Checkpoint:** TDD v0.31.0 · 13 de diciembre de 2026. **Estado:** T11.1–3 aprobados (3/12); siguiente T11.4. T01–T10 cerrados como diseño (10/15, 66,7 %).

[Maestro](../technical-design.md) · [Continuidad](../continuity.md) · [HTTP](http-pipeline.md) · [Identidad](data-model/02-identity.md) · [Admin](administration.md) · [Tiempo real](realtime.md) · [Registro SEC](security/threat-register.md) · [Plugin 2.1.0](websocket-v2.1.0.md).

| Apartado | Finalidad | Estado |
|---|---|---|
| [T11.1](security/01-architecture-threat-model.md) | Arquitectura de seguridad y modelo de amenazas | Aprobado |
| [T11.2](security/02-identity-passwords.md) | Identidad, contraseñas y normalización | Aprobado |
| [T11.3](security/03-account-lifecycle.md) | Registro, verificación y recuperación de cuentas | Aprobado |
| T11.4 | Sesiones HTTP y gestión de credenciales | Siguiente |
| T11.5 | Autenticación administrativa reforzada | Pendiente |
| T11.6 | Autenticación y seguridad WebSocket | Pendiente |
| T11.7 | Autorización y control de acceso | Pendiente |
| T11.8 | Seguridad HTTP, navegador y PWA | Pendiente |
| T11.9 | Criptografía, secretos y generación aleatoria | Pendiente |
| T11.10 | Protección contra abusos y trampas | Pendiente |
| T11.11 | Privacidad, auditoría y retención | Pendiente |
| T11.12 | Validación conjunta y cierre | Pendiente |

Pausas previstas tras 3/6/9/12 (v0.31.0–0.34.0, ajustables). Cinco proyectos principales: Void, ApiVoid, VoidAdmin, Void UI y Void Utils. Código y documentación públicos, juego restringido hasta v1. Contrato OpenAPI administrativo público aprobado en T08; seguridad de exposición pendiente T11.8, no reabrir decisión. Landing primer hito T15.

## Consolidación T11.1–3

Seis objetivos, cinco clases de información, defensa en profundidad, fallo seguro y 22 amenazas SEC. Argon2id 64 MiB/3/1, contraseña 15–128 puntos de código NFC sin trim, lista local, sin pepper inicial, rehash concurrente seguro. PHP CLI 8.6.0 comprobado por el usuario ([evidencia](security/validation/php-cli-argon2id.md)); FPM y carga pendientes. Correo normalizado y único por ámbito, dominio IDNA, local ASCII sin heurísticas de proveedor; nombres de jugador Unicode NFC/case folding, acentos distintos, 6 grafemas mínimo/32 puntos de código máximo, perfil restrictivo y catálogo oficial pendiente de concretar. Tokens aleatorios de 32 bytes Base64URL, hash SHA-256 de bytes originales, un vigente por finalidad, POST explícito, enlaces con fragmento, caducidades diferenciadas y correo posterior al commit. Verificación inicial de jugador exige token y contraseña (ampliación de entrada aprobada); no nuevas rutas. Cambio de correo conserva solo sesión confirmante en ambos ámbitos. Retención T11.11.

Plugin 2.1.0 publicado: WS-S01–04 cerradas en plugin, S05 aplazada. Integración real T13 y rendimiento T12 pendientes; OFW 10 estable no soportado por Composer todavía. No declarar pruebas de ApiVoid/Angular ni implementación. Conservamos 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas/1 pendiente). No nuevo DDL ni fórmulas.

## Reanudación y pendientes

T11.4: elegir transporte, almacenamiento, duración, renovación y revocación de credenciales HTTP, sin asumir JWT/cookie; conservar identidad separada, sanctions_only, vinculación REST/WS y sesiones previas válidas en mantenimiento. T11.5 MFA, administrador único y recuperación excepcional; T11.6 tickets/pruebas e integración 2.1.0; T11.7 autorización; T11.8 CORS/CSRF/XSS/CSP/validación estricta/contratos públicos y acceso desarrollo; T11.9 claves/RNG/rotación; T11.10 límites, enumeración y abuso; T11.11 privacidad/retención; T11.12 revisión.

Preservar recuperación GDD v0.33.0 parcial (bloque 16, tablas exactas), T09.1–5 parcial, T05 topología/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración y recuperación Outbox T13, T08 validaciones, fase gráfica C y revisión de 50 vestigios. T12 índices/rendimiento, T13 pruebas reales, T14 Plesk/operación/copias/retenciones, T15 planificación de cinco proyectos. Sin código hasta planificación aprobada. Usuario realiza commits.
