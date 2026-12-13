# T12.7 — WebSocket, presencia y Outbox

**TDD v0.37.0 · aprobado como diseño.** [T07](../realtime.md) · [Outbox](../realtime/07-outbox-distribution.md) · [T11](../security.md) · [Plugin 2.1.0](../websocket-v2.1.0.md).

Un proceso WS PHP CLI, consumidor Outbox integrado; REST FPM y Game Worker escriben estado y Outbox en MariaDB. No tercer consumidor independiente, broker ni Redis. Reutilizar API publicada 2.1.0, validación JSON estricta, correlación, autorización contextual y resultados detallados. 322 tests/2015 aserciones del plugin (no ApiVoid). [Benchmarks](https://github.com/osumionline/plugin-websocket/blob/v2.1.0/docs/extension-benchmarks.md): S06.2/R y S06.3 con hasta500 sockets sintéticos; reposo0% CPU observado, RSS postdesconexión ~52–57MiB en soak500 natural. No SQL/TLS/lógica Void, no capacidad garantizada; objetivo 5% no acreditado en todas las métricas. No extrapolar ni repetir benchmark sin motivo.

## Presencia y carga

Ping/pong30s timeout60s transporte, heartbeats REST y WS15s validez45s cada uno, instancia15/60s. C conexiones => C/15 heartbeats/s por transporte, C×4 ping+pong/min nominal; diez jugadores una conexión 1,33 heartbeats/s conjuntamente. Persistencia máximo una actualización/10s por conexión y transporte según T07/T11; no inserción por heartbeat, no notificar cada renovación, no ampliar otro transporte, no recorrer personajes. Presencia agregada por jugador, transición real no pestaña; última desconexión deja no atacable y cancela negociación pendiente según reglas, compromisos contratados continúan. Autoridad MariaDB, no confiar en registro sockets local. Mantener límites 4 por sesión/8 cuenta incluidos provisionales, canales autorizados y expiraciones T11.

## Distribución y planificación

`outbox_events` contenido común por proyección autorizada; `outbox_event_targets` unidad de selección/claim. Preparar representaciones separadas cuando audiencia requiere campos distintos (viaje privado vs salida local sólo si autorizada según T07.6), no payload privado filtrado en cliente. UUID público estable, unicidad de negocio independiente, no confundir ID con orden de commit. `OWebsocket::addPeriodicTimer` propio para presupuesto temporal, no `addEventSource` como sustituto. Perfiles dev5s, privado250ms, experimental100ms; 17280/345600/864000 ciclos/día nominales, no SQL ni escrituras medidas. Consultas vacías indexadas sin escrituras. No parar todo consumidor sin clientes: revocaciones, controles y recuperación siguen.

100 candidatos por consulta, claim individual, presupuesto cooperativo25ms por tick (no timeout PDO), lease30s, comprobar presupuesto entre destinos. Cinco reintentos adicionales a inicial (6 intentos), backoff1,2,4,8,16s exacto T07.7; infraestructura caída no agotar masivamente, clasificación exacta T13. Ejemplo2ms/destino => floor(25/2)=12 por tick, 48/s a250ms, sin overhead, no capacidad real. Prioridad 10/20/30 (controles/críticos, interacción inmediata, ordinaria), rueda [10,20,10,20,30,10,20,10,20,30], 40/40/20 por selecciones, cursor entre ticks; vacíos aprovechan capacidad, dentro nivel available_at,id; evitar starvation SQL. No nueva columna. Controles hasta reconciliar, turnos activos máximo2min, presencia/ubicación1min, otros avisos/invalidaciones5min según T07; no replay terminal, destino terminal7d, requires_review conservar hasta resolver, padre tras dependencias.

## Event loop y autorización

Callbacks síncronos: consulta bloqueante afecta todos sockets. SQL breve y acotada, evitar locks prolongados; no sleep/usleep, SMTP, Argon2id, generación procedural ni resolución combate en loop; no red bajo locks. Presupuesto cooperativo no corta I/O bloqueada. Medir sonda monotónica100ms benchmark (exceso entre ticks, no deriva), monitor ordinario candidato1s, distribuciones acotadas sin guardar muestras indefinidamente. Objetivos P95 loop25ms, P99 100ms, WS ligera P95 100ms, Outbox ready→distribución P95 500ms. No SLA, timeout ni motivo de expulsión. 

Fanout nominal eventos/s × receptores × bytes JSON; 3×5×600=9000 bytes/s (~8,79KiB/s), excluye framing/TLS/TCP. Reutilizar payload serializado y definiciones inmutables dentro de envío; no reutilizar permisos obsoletos entre sockets/eventos. Validador de credencial y autorizador contextual siempre con estado vigente, union de canales no intersección. Medir SQL/candidato, pertenencia y destino, tiempos callback, autorizados/denegados; optimizar proyecciones sin relajar autorización. Sin promesa de atomicidad autoridad/red ni recuperación de bytes encolados.

`OWebsocketDeliveryResult` partición candidates = accepted+denied+skipped+authenticationFailures+authorizationFailures+transportFailures+unprocessed; authorized=accepted+transportFailures; authorizationAttemptFailures no pertenece a partición; aborted y abortReason distintos. Ejemplo10 candidatos,8 autorizados,7 accepted,2 denied,1 fallo transporte,0 restantes; no reenviar a todos. Aceptación transporte no ACK ni recepción; contadores agregados no IDs. Vacío legítimo distinto de aborto técnico, parcialidad no retry ciego. T13 precisar recuperación por tipo, eventId estable, expiración y resync. Referencia [delivery-results](https://github.com/osumionline/plugin-websocket/blob/v2.1.0/docs/delivery-results.md).

## Consumidores lentos, reconexión y recursos

Entrada limitada no equivale a buffers salida acotados. Investigar Ratchet/ReactPHP con cliente que no lee/lee lento; medir acumulación, memoria, lag y si API soportada permite cerrar sólo socket afectado. No afirmar capacidad existente de backpressure; posible WS-S06 sólo tras evidencia y aprobación, no nueva mejora contabilizada. Cierre controlado y REST resync preferibles a cola infinita, no garantía entrega. Reconnect base1,2,4,8,16,30s+jitter, respetar espera superior Retry-After; ticket nuevo, confirmar REST, sincronizar; no credenciales reutilizadas ni replay indiscriminado.

Un WS, PHP memory_limit128M candidato, RSS objetivo96MiB, caché explícita hasta32MiB, TCP512/autenticadas256/anónimas32, mensaje64KiB,20 mensajes/s, demás límites T11 intactos. No elevar por benchmark500. Medir FD, canales/suscripciones, heap/RSS y limpieza, no GC periódico preventivo. Diagnósticos `OWebsocket::getDiagnostics()` agregados y métricas ApiVoid; dashboard existente, sin secretos, payloads, ID socket ni endpoints nuevos. Separar lag ready→selección, claim, autorización, transporte, recepción y render. Config OConfig independiente (poll250ms privado, maxBatch100, tick25ms, claim30s, maxRetries5, base1000ms factor2, rueda4/4/2, probe1000ms y memoryCheck60000ms candidatos). Cap 60000ms del ejemplo no cambia secuencia efectiva 1–16s. Sin benchmarks nuevos.
## Escenarios previstos (sin ejecutar)

| ID | Comprobación |
|---|---|
| WSPERF-01 | Consumo en reposo con Outbox activo |
| WSPERF-02 | Coste SQL de heartbeats |
| WSPERF-03 | Presencia con múltiples pestañas |
| WSPERF-04 | Frecuencia y presupuesto Outbox |
| WSPERF-05 | Reparto de prioridades |
| WSPERF-06 | Latencia del event loop |
| WSPERF-07 | Coste de autorización contextual |
| WSPERF-08 | Fanout con múltiples destinatarios |
| WSPERF-09 | Distribuciones parciales y errores |
| WSPERF-10 | Clientes con recepción lenta |
| WSPERF-11 | Reconexiones simultáneas |
| WSPERF-12 | Estabilidad prolongada de memoria |
| WSPERF-13 | Recuperación de descriptores y suscripciones |
| WSPERF-14 | Indisponibilidad MariaDB |
| WSPERF-15 | Convivencia REST y Game Worker |
| WSPERF-16 | Latencia completa hasta cliente |
