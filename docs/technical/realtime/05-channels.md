# T07.5 — Canales, suscripciones y autorización

**Aprobado · TDD v0.20.0.** [Índice](../realtime.md) · [Presencia](04-presence.md) · [Canales plugin v2.0.0](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/channels.md) · [Social](../../social.md)

Canales agrupaciones en memoria por socket, no entidades persistentes, no tabla de canales/suscripciones. Plugin crea al primer miembro, elimina al último, limpia al cerrar/revocar/reiniciar. ID de socket reutilizable no identidad permanente. Suscripciones no sobreviven a nueva conexión. Nombres internos ASCII canónicos, no nombres públicos ni secretos; no expuestos como permiso al cliente.

| Canal | Modalidad | Autorización |
|---|---|---|
| game:system | automática | instancia conjunta vigente compatible con modo |
| player:48 | automática | conexión propia conjunta vigente, proyección según modo |
| location:37:entry o location:37:215 | automática | presencia jugable en ubicación física exacta estacionaria |
| combat:1050 | explícita | participante autorizado del combate activo y conexión jugable |

Máximo un canal por cada tipo, normalmente4; límite técnico total inicial8 configurable (no autoriza más ámbitos). Sin canal global/racial/local de chat, radar/sistema completo, ni canal por amigo, mensaje, misión, inventario, mercado o trade. Servidor gestiona automáticos; cliente no puede retirarlos. Readonly sistema y contenido privado compatible con consultas, sin presencia espacial/combate activo; qué proyecciones privadas compatibles se decide en catálogo T07.6. Maintenance invalida generación, recuperar status público REST. No recibir datos de juego por autenticación WS provisional.

## Suscripciones

Acciones protegidas subscription.sync (reconcilia automáticas según estado autoritativo), subscription.add/remove (explícitas, inicialmente scope combat + combatId BIGINT string), metadata de T07.2 dentro de data. No aceptar channel arbitrario (player ajeno etc.). Respuesta add ilustrativa {scope:"combat",combatId:"1050",subscribed:true}; remove/sync forma completa T07.6/8/9, no listar miembros ni canales ajenos. Repetición idempotente en estado vigente, duplicado revalida permiso; remove ausente permitido; joinAuthorizedChannel false puede significar duplicado o denegación, no prueba de autorización. Tras confirm REST, subscription.sync desde socket, no acceso FPM directo a memoria. Reconciliar ubicación automáticamente al inicio viaje/rescate (sin canal), llegada (nuevo canal) y estado/pérdida permiso; consultar mapa remoto no concede acceso. Los triggers, limpieza, orden de alta y recuperación de notificación perdida se cierran T07.7/8; no confiar sólo en evento de cambio para seguridad.

## Audiencias

- Canal personaje: créditos/inventario/nave, operaciones, misiones, reputación, logros, alertas Nul/rescate, mensajes/notificaciones, bazar propio, inicio y resultado combate en proyección individual. Todas las instancias autorizadas, una sola mutación en BD. No sendToUser ordinario, que no garantiza conectividad conjunta; usar canal protegido.
- Ubicación: avisos de invalidación location.players.changed sin listado/identidad/detalle de llegada histórica; Angular agrupa y recarga listado de ubicación propia vía REST. No canal si tránsito/rescate. Revalidar ubicación real al enviar incluso pertenencia antigua. Observadores ven actividad general según REST, no casco/escudo/turnos/datos privados.
- Combate: turnos, impactos, casco/escudo y preparación de huida compartida autorizada; no combustible, equipo, créditos, inventario ni configuración automática ajenos. Datos propios por canal privado. Inicio/resultado siempre aviso privado aunque no suscrito, no confiar en canal activo para último resultado; al recibir inicio pedir suscripción y snapshot; histórico REST, secuencias T07.8.
- Amistades: aviso presencia por canal privado de amigos autorizados actuales, sin ubicación, nave, actividad ni última conexión. Eliminar amistad/bloqueo cesa avisos remotos, no revelar quién bloqueó, ni notificar bloqueo. Historial previo de mensajes sigue accesible hasta90d; nuevos mensajes incompatibles rechazados, no afecta local/PvP/bazar. Nuevo mensaje ambos participantes; lectura sólo lector (todos sus dispositivos), nunca recibo al remitente. No crear canal conversación, ni mostrar indicadores de escritura. Solicitudes/relaciones según T04.5.9.
- Trade por canales privados de dos participantes, proyección apropiada a cada uno; no canal por negociación. Bazar sólo afectados, sin feed universal; mercados NPC REST/refresco según corresponda. Bases/inventario/hangares/cartografía/misiones propietario. Comunicados globales game:system, sin duplicar notificación persistente.

## Seguridad y distribución

setChannelAuthorizer callback síncrono, observacional, rápido, sin contexto implícito, recibe canal/ID/claims sin token; true estricto. joinAuthorizedChannel valida alta; sendToChannel(s) revalida credenciales, pertenencia y permiso actuales; permisos negados no necesariamente quitan pertenencia. Nunca joinChannel como autorización ni getChannelConnections + envío público. No confiar en claims viejos, ni mantener locks durante red. No confundir snapshot de IDs con objetos actuales. Comprobar sesión/conexión/generación, modo y autorización del dominio cerca de entrega. Una pertenencia no garantiza acceso permanente.

Además del permiso de canal, validar audiencia concreta del evento: pertenecer al propio player:48 no demuestra que otro personaje siga siendo su amigo ni que un payload atrasado siga siendo autorizado. EventAudienceService debe resolver/revalidar relación y proyección por evento antes de distribución; T07.7 cerrará mecanismo y pruebas. Si autorización no puede garantizarse, omitir contenido privado y recuperar por REST autorizado. Revisar caducidad de mensajes y contenido histórico, no revocar retrospectivamente acceso legítimo al historial sólo por bloqueo. No enviar listas brutas ni secretos. Hay carrera entre comprobación y transporte, bytes ya encolados no se pueden retirar, no atomicidad SQL/red; invalidaciones espaciales minimizan exposición, no garantía absoluta de revocación instantánea de bytes ya enviados. T07.7/T11 evaluar tratamiento seguro y auditar.

sendToChannels calcula unión, no intersección: una copia por socket en una llamada, payload apto para TODOS los destinatarios autorizados en cualquier canal. Separar proyecciones privadas con identidad/evento apropiados; no dedup entre reintentos, Angular eventId. Retorno count transporte, no confirmación navegador; 0 ambiguo, WS-S03 sugerencia de resultado detallado opcional, evaluar en T07.7.

Service/Realtime/{PresenceService,SubscriptionService,RealtimeAuthorizationService,EventAudienceService,OutboxService,OutboxDispatchService}, nombres orientativos, compartir políticas con REST, evitar ciclos de dependencias. Sin nueva tabla/columna/endpoint ni código. Pruebas T13: acceso ajeno, provisional, mapa remoto, salida/llegada y revocación con eventos atrasados, espectador, amistad eliminada, mensaje leído privado, dedup/limite/duplicado, reconexión, cambio modo y pérdida de evento de suscripción. Coste revalidación y coordinación Outbox pendientes.

## Consolidación T07 (v0.21.0)

[Catálogo](06-event-catalog.md) y [Outbox](07-outbox-distribution.md) cierran códigos y audiencia contextual. WS-S03–04 mejoras previstas; v2.0.0 provisional. [Resync](08-resynchronization.md) define subscription.sync y recuperación de canal activo; no exponer IDs internos de pertenencia. Readonly sistema y privado compatible con consulta, sin L/C.

## Actualización v0.31.0

[Plugin 2.1.0](../websocket-v2.1.0.md) publica WS-S03/04: distribución detallada y política contextual Join/Send. No usar contexto global temporal ni primitivas históricas sin contexto al activar política contextual. Reglas de canal/audiencia y revalidación T07 intactas. Resultado aceptado no es recepción; recuperación Outbox T13. Integración y pruebas pendientes.

## Consolidación T11.6 (v0.32.0)

[Seguridad WS](../security/06-websocket-security.md) sustituye propuesta de política tradicional por setContextualChannelAuthorizer de plugin2.1.0. Join contexto null; Send contexto explícito y audiencia evento, servicios construyen contexto/payload coherentes. APIs detalladas obligatorias, context_required si falta; no bypass mediante sendToUser/broadcastAuthenticated/joinChannel. Invariantes de resultados, no ACK, unión no intersección, no repetir parcial indiscriminadamente. Recuperación Outbox T13. [Canales 2.1.0](https://github.com/osumionline/plugin-websocket/blob/v2.1.0/docs/contextual-authorization.md).
