# T07.4 — Presencia efectiva y conexiones múltiples

**Aprobado · TDD v0.20.0.** [Índice](../realtime.md) · [Autenticación](03-authentication.md) · [Modelo](../data-model/11-social-communications.md) · [Combate T06](../action-engine/07a-combat-start.md)

## Definición y tiempos

Sesión autenticada, instancia conjunta REST+WS y presencia global de personaje son conceptos distintos. Una instancia técnicamente conectada exige ambos transportes de esa misma conexión, sesión/instancia servidor vigentes, autorización, no cierre, gameplay_epoch actual. Presencia jugable sólo normal; readonly conexión para consultas pero no atacable. No combinar REST de una pestaña con WS de otra. Cualquier instancia jugable válida basta. Para cada conexión V=min(rest_valid_until,ws_valid_until,session.expires_at,service.heartbeat_expires_at), además revocaciones, modo, sanciones, parada y generación; proyección personaje V=max(V de conexiones válidas), sin ninguna desconectado. Frontera exclusiva now < V. Antes de acción verificar autoridad, no sólo flag cacheado.

| Mecanismo | Intervalo inicial | Vigencia/timeout |
|---|---:|---:|
| Ping/pong transporte plugin | 30 s | 60 s de espera pong |
| Heartbeat REST aplicación | 15 s | 45 s |
| Heartbeat WS aplicación | 15 s | 45 s |
| Heartbeat service_instances | 15 s | 60 s |

Valores configurables; validar latencia/carga/móvil. Pong automático navegador no demuestra aplicación ni REST. REST POST /game/connections/:connectionId/confirm renueva REST, no WS. Acción WS protegida presence.heartbeat con protocolVersion/requestId, identidad derivada del socket, renueva WS, no REST. Ejemplo data {connected:true,gameplayConnected:true,wsValidUntil:"2026-12-12T12:30:45.000Z",restValidUntil:"2026-12-12T12:30:42.000Z",connectionEpoch:"7"}. Vigencias sólo extendidas por comprobación satisfactoria propia; inicial autenticación provisional con plazo de confirmación acotado T07.3. Revalidar y reconciliar vencimientos previos antes de renovar o admitir. Si ya expiró conexión completa, no resucitar con heartbeat tardío, nueva prepare/auth/confirm. Si servidor pierde lease de instancia, no recuperar conexiones antiguas: nueva identidad de instancia y reconstrucción. No exigir presencia preexistente a flujo de recuperación.

## Desconexión y carga del cliente

Cierre normal hook, revocación/sanción o cambio de generación invalidan sin esperar TTL; pérdida silenciosa se detecta por transporte o vigencia, hasta45s desde última confirmación limitante, no detección instantánea. Sin gracia extra. Hasta detección/caducidad puede seguir siendo elegible a ataque. Cliente bloquea juego al perder uno de los transportes; si REST no responde cerrar WS, si WS cae intentar DELETE con REST, mejor esfuerzo. Error funcional no es desconexión. Pestaña secundaria/minimizada no desconecta por sí sola; móvil suspendido puede expirar. visibilitychange, online/offline, pageshow disparan comprobación al volver, no prueba de conectividad. No impedir suspensión ni simular presencia con Service Worker. T07.8 backoff/resync.

Persistir heartbeat como máximo una vez cada10s por conexión/transporte, respuesta refleja fecha realmente persistida; normal15s con jitter técnico. Validar token no renueva automáticamente; peticiones REST ordinarias tampoco, ni eventos enviados. 100 conexiones×2/15 =13,33 heartbeats/s (no total SQL ni benchmark); medir T12. No Redis inicialmente. No notificación por heartbeat. No actualizar proyección si valores no cambian; revision creciente cuando cambia representación, no evento social por renovación.

## Transiciones y causalidad

player_presence proyección por jugador: last_transition_state, connected_until, connected_at, disconnected_at, connection_epoch, revision, gameplay_epoch. Incrementar connection_epoch en cada transición efectiva online↔offline, no alta/baja de pestaña si agregado igual. Reconciliar hueco de presencia antes de nueva conexión aunque worker atrasado. Ejemplo expiración12:00:45, heartbeat12:00:50: registrar desconexión efectiva :45 y nueva conexión si ninguna otra válida; no borrar intervalo. Varias conexiones superpuestas mantienen presencia continua. Fecha cierre explícito bajo locks, si caducó antes prevalece anterior. Modo invalidación usa primera transición auditada T06.9. No usar proyección como sustituto de sesiones/instancias.

Presencia y admisión de combate comparten bloqueo jugador: desconexión confirmada o expiry anterior impide ataque, contratación antes de pérdida permite continuar combate. No retrocrear ataque Nul si desconexión antes de contratación. Revalidar vigencia al instante de admisión, aunque proyección atrasada. Ampliar jerarquía T06.4: service_instances relevantes después de barrera global y antes de cuentas/jugadores, orden estable IDs; mutex/plan y revalidación, no adquirir antes de lock ya retenido; detalle exhaustivo pendiente. Invalidar una instancia sin bloquear todos sus jugadores; limpieza posterior por jugador. El diseño físico debe asegurar que expiración/renovación y revocación se coordinan con decisiones de presencia, incluido replan si cambian conexiones candidatas.

Desconexión global cancela trade pendiente y libera reservas con fecha efectiva (o caducidad anterior), lock de ambas partes, no cancelar si otra instancia válida. No cancelar combate/travel/extracción/base/bazar contratados. Nul: sólo transición global offline→online reinicia alerta300s si elegible y sin combate contratado; pestaña reconectada con otra válida no reinicia. Combate contratado continúa offline. Readonly/maintenance invalidan presencia jugable, volver a normal nueva vinculación y alerta si corresponde. Mantener prioridad Nul, reglas de T06.7C, no cambiar mecánica por abuso.

## Proyecciones y trabajos

Una presencia social/PvP, sin last seen, duración, dispositivo, invisible o radar. Amigos remotos sólo estado, no ubicación; local exacto y estacionario, no tránsito ni otros cuerpos; no notificación persistente de cada transición. Provider social del Game Worker por índices de vigencia y proyección, sin scan masivo ni timers por jugador; mismo servicio hooks, consultas pertinentes y procesamiento periódico, plan locks/revalidación/consecuencias/Outbox atómicos según T06; error persistente event_resolution_runs con identidad estable del vencimiento, superseded si renovación previa legítima. Detallar identidad y forma de localizar invalidaciones de instancia/generación T07.7/T12. No asumir que MAX cacheado refleja toda revocación.

Pruebas pendientes sockets/navegadores/BD: REST solo, WS solo, mezcla A/B, dos pestañas y última, expiry exacta, hueco antes worker, revocación vs heartbeat/ataque, caída instancia, reconexión Nul continua vs global, combate offline, mantenimiento/readonly, jitter, throttling. Modelo reducido de vigencias comentado en diseño no es integración; no añadir más columnas/endpoints. T07.3 fija hashes, T07.5 canales. T11 seguridad, T12 índices, T13 pruebas, T14 operación.

## Consolidación T07 (v0.21.0)

Heartbeat enriquecido y reconciliación de suscripciones, [resync](08-resynchronization.md); confirm inicial30s desde autenticación WS, vigencias completas45s. Amigo sólo ID público y conectado, no epoch/revisión privada; reconsulta si incertidumbre. No cambio de mecánicas Nul/trade.

## Consolidación T11.4/6 (v0.32.0)

expires_at de sesión normal es deslizante7d, actividad REST admitida (incl. heartbeat REST) actualiza last_used_at/expires_at máximo60s. Refresh cookie no actividad, WS/pong no renuevan sesión HTTP; peticiones ordinarias HTTP no renuevan vigencia REST de conexión (solo confirm/heartbeat). Mantener V de T07 y fronteras exclusivas; no revivir conexión vencida. Sin cambios en presencia, Nul o combate. [T11.4](../security/04-http-sessions.md) · [T11.6](../security/06-websocket-security.md).

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.6](../testing/06-websocket-integration.md) y [T13.7](../testing/07-concurrency-recovery.md) aprobados. Identidad TTL de vencimiento agregado aprobada T13.7: `ev1:presence:ttl:<playerId>:<gameplayEpoch>:<connectionEpoch>:<revision>:<effectiveAt>`, decimal canónico positivo, fecha UTC ms, ASCII case-sensitive, máximo112 bytes con INT UNSIGNED + tres BIGINT positivos y fecha24; límite128. Candidato, no prueba de desconexión; revalidar y conservar hueco histórico real, no descartar por revisión mayor sin comprobar. Cierres/revocación/generación no se fuerzan a este formato, identidades adicionales pendientes si requieren registro. No nueva columna ni cambio de elegibilidad.
