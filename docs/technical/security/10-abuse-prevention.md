# T11.10 — Protección contra abusos y trampas

**Aprobado · TDD v0.34.0 · 13/12/2026.** [Índice](../security.md) · [SEC](threat-register.md) · [Cierre](12-validation-closure.md).

## Principios
Prevención automática de operaciones inválidas, detección de anomalías y moderación humana auditada son capas distintas. No anticheat invasivo, telemetría de teclado/ratón, fingerprint, CAPTCHA permanente, sanción automática por señales o denuncias ni confiscación automática. El servidor es autoritativo; idempotencia, reservas, correlaciones permanentes, locks y RNG persistido preservan integridad. Mantener reglas de reputación, comisión bazar 2 %, asistencia económica y pendientes de equilibrio/rescate. No confundir error técnico con abuso.

## Cuotas técnicas compartidas
Token Bucket por política y sujeto, aritmética entera, recuperar fracciones sin perder precisión, comprobar y consumir atómicamente en MariaDB (FPM/WS separados), transacción corta independiente de negocio, contar peticiones inválidas y replays como consumo técnico cuando proceda. No Redis inicial; no escritura adicional por heartbeat ordinario. Nginx limita tráfico antes de PHP con su mecanismo de tasa/ráfaga, plugin2.1.0 conserva límites transporte; dominio conserva ventanas funcionales exactas. No usar IP como identidad personal ni prueba de multicuentas. Obtener IP real sólo de proxy autorizado, rechazar cabeceras ambiguas; normalizar IPv4/IPv6. Cuenta comparte cuota entre sesiones; correo normalizado por ámbito, incluso inexistente. Política por ruta explícita; límites globales previos, cota de sujetos desconocidos y cardinalidad activa sin expulsar contadores agotados. Si cuota obligatoria no verificable: fallo cerrado técnico, no 429 falso ni sanción. Limpieza horaria de recuperados y caducados, con locks y comprobación concurrente. T12 fija unidad, escala, redondeo, overflow, reloj, contención, cuotas globales, transición de configuración; T13 prueba.

Nueva `security_rate_limits` (8 columnas, diccionario12) con UNIQUE(policy_code,subject_hash), índice expires_at. Quinta familia `security_rate_limit_key`, 32 bytes independientes, HMAC-SHA256 de ámbito y representación canónica, seudónimo no anonimato, sustitución coordinada sin resetear cuotas; sin rotación automática. No guardar IP/correo originales en contador.

## Valores iniciales aprobados (candidatos de carga)
Capacidad de ráfaga y recuperación, no máximos exactos de ventana móvil.

| Política | Sujeto | Capacidad | Recuperación |
|---|---|---:|---|
| Contraseña jugador | Identidad | 5 | 1/60s |
| Contraseña admin | Identidad | 5 | 1/120s |
| Comprobaciones contraseña | IP | 20 | 1/5s |
| Segundo factor admin | Cuenta | 5 | 1/120s |
| Segundo factor admin | IP | 20 | 1/10s |
| Registro | IP | 3 | 1/20min |
| Correo | Destinatario y ámbito | 5 | 1/4h48min |
| Solicitud de correo | IP | 10 | 1/6min |
| REST proxy | IP | Ráfaga 60 | 30/s |
| Comando juego | Cuenta | 20 | 1/s |
| Preview costosa | Cuenta | 10 | 1/2s |
| Búsqueda jugadores | Cuenta | 10 | 1/2s |
| Prepare WS | Cuenta | 4 | 1/10s |
| Refresh cookie | Sesión | 3 | 1/60s |
| Nueva solicitud amistad | Cuenta | 5 | 1/60s |

Cuotas de contraseña compartidas en flujos que verifican contraseña, previas a Argon2id y dummy hash; segundo factor compartido entre login/reauth/sustitución/recuperación. Éxito no reinicia automáticamente. Candidato máximo global 2 trabajos Argon2id simultáneos (128MiB nominales + overhead), admisión compartida no validada, sin locks BD durante hash/espera ni sleeps largos. No bloqueo permanente; riesgo de agotamiento dirigido por identidad, recuperación independiente limitada. SMTP: intervalo mínimo 60s entre emisiones equivalentes y cuota global pendiente; no invalidar token anterior por reenvío limitado. 202 genérico aun si cuota destinatario agotada; 429 global/IP independiente de existencia; medir diferencias de latencia SMTP T13, posible entrega asíncrona segura futura, no secreto plano persistido.

429 RATE_LIMIT_EXCEEDED + Retry-After si determinable + no-store; conservar códigos funcionales, CORS en errores. UI bloquea acción afectada durante espera, no logout/sanción ni reenvío automático de mutación. OConfig cerrado y validado al arranque; controles obligatorios no desactivables en producción. `RateLimitMiddleware` ya estaba en T04: ampliar responsabilidades, no duplicar, 15 distintos tras T11.7. Servicios candidatos RateLimitService, RateLimitPolicyRegistry, RateLimitSubjectService, AuthenticationThrottleService; preauth/servicios costosos en fase correcta.

## Conectividad
4 conexiones simultáneas por sesión y 8 por cuenta, incluidas admitidas pendientes de confirmación válidas. Comprobación preliminar prepare, definitiva bajo locks al admitir, no expulsar antigua. Canales 4 ordinarios/8 técnicos, 20 mensajes/s plugin; conservar demás límites T11.6. REST/WS heartbeat cada15s, vigencia45s, actualización persistente limitada a una cada10s por conexión/transporte; no consume cuota comandos; tráfico abusivo limitado por transporte. Reconexión espera base 1,2,4,8,16,30s con jitter acotado y máximo base30s, respetar Retry-After superior, ticket nuevo, no bucle ante credencial inválida. No alterar presencia ni alerta Nul 5min/reinicio legítimo por reconexión global antes del combate contratado. Automatización externa de reconexión abusiva se investiga, no penalizar desconexión manual.

## Equidad y moderación
Permitidas operaciones persistentes, viajes múltiples, huida configurada, resolución automática, reposición NPC, varias pestañas y accesibilidad. Prohibidos bots que contratan nuevas acciones, compras/pujas automáticas externas, control desatendido y explotación deliberada de errores. Prohibido uso coordinado de alternativas propias para ventaja artificial (recompensas iniciales, reputación acordada, subastas, evasión sanciones); mera coincidencia IP/dispositivo/vivienda o varias cuentas no basta. Señales de regularidad, volumen, actividad, reconexión, inválidas repetidas y comercio circular/precios atípicos/patrimonio/recompensas/parejas PvP son indicios, no prueba; colaboración legítima y libertad de precios preservadas. Umbrales económicos pendientes simulaciones. Desajuste de integridad confirmado: bloquear resolución afectada e incidencia; corrección compensatoria autorizada, preview, reauth, motivo, confirmación y auditoría; no borrar movimientos. Sanciones existentes humanas, no escalado automático. No crear denuncias ficticias ni módulo/API anticheat nuevo. Métricas saneadas agregadas en pantallas existentes; sin identificadores privados en etiquetas de métricas. Modo readonly/mantenimiento decisión admin, no disparo automático por cuota; mitigación DDoS externa, límites globales y aislamiento T12/T14.

Social sin cambios: amigos100, pendientes salientes20/entrantes100, vigencia7d, espera rechazo24h, mensaje1000 puntos código, 10 exitosos ventana móvil60s y500 ciclo03UTC, denuncias5/ciclo, mensajes90d; intentos técnicos y envíos exitosos son contadores distintos. Bloqueos y moderación manual.

## Validación prevista
ABUSE-01 bucket; 02 consumo concurrente; 03 procesos compartidos; 04 múltiples sesiones; 05 IP compartida; 06 cambio IP; 07 proxy manipulado; 08 existencia/no existencia; 09 concurrencia Argon2id; 10 MFA compartido; 11 SMTP; 12 token previo intacto; 13 sujetos desconocidos; 14 limpieza; 15 429/Retry-After; 16 admisión concurrente; 17 reconexión masiva; 18 heartbeat; 19 idempotencia; 20 doble gasto; 21 Nul; 22 límites sociales; 23 denuncias no sanción; 24 anomalía no confiscación; 25 corrección auditada; 26 fallo limitador. SEC-001/006/007/013/014/017. No ejecutadas; T12/T13/T14. +1 tabla/+8 columnas; no rutas ni acciones nuevas, no sugerencias nuevas OFW/plugin.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.9](../testing/09-security-privacy-abuse.md). Token Bucket MariaDB 1 petición cada T ms enteros: coste T unidades, capacidad B*T, 1 unidad/ms, incremento min(max(0,delta),capacidad-unidades), saturar, referencia no retrocede; aritmética exacta y validar overflow/productos, transacción independiente de negocio. No nueva columna; no aplicar a proxy/ventanas funcionales; transición de configuración/reloj T14 sin reinterpretar antiguos ni reset. SECVAL-23/24. No nuevas cuotas ni políticas de sanción; pruebas adversariales y falsos positivos.

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

[T14.10](../infrastructure/10-restore-recovery.md): conversión conservadora de crédito disponible al cambiar T/B, limitar máximo, no reset ni reinterpretar unidades, no conceder crédito por intervalos no demostrados tras restore/anomalía reloj; fórmula exacta, locks/overflow y pruebas pendientes. Mantener SECVAL-23/24, sin nueva política ni sanción.
