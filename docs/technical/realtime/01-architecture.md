# T07.1 — Arquitectura WebSocket e integración OFW

**Aprobado · TDD v0.20.0.** [Índice T07](../realtime.md) · [Arquitectura T01](../architecture.md) · [Plugin 2.0.0](../websocket-v2.0.0.md)

## Procesos y responsabilidades

Void Angular/PWA usa REST para comandos y consultas (también enviar chat y huir), WSS para autenticar conexión, presencia, suscripciones y recibir acontecimientos. No duplicar 208 endpoints de juego como acciones WS. VoidAdmin Angular usa REST, sin conexión WS obligatoria. ApiVoid comparte código, modelos, servicios y configuración, no memoria entre procesos. PHP-FPM, WS CLI (Outbox integrado), Game Worker y tasks OFW independientes; MariaDB autoritativa. Sin Redis/broker ni escalado múltiple inicial. FPM/worker escriben Outbox junto al cambio, nunca sendToUser/sendToChannel directamente esperando llegar al CLI. El socket ausente no impide completar operaciones ya contratadas.

## Dominios y configuración inicial

Void https://void.osumi.es, REST https://apivoid.osumi.es/api/v1/, WSS wss://apivoid.osumi.es/ws, VoidAdmin https://voidadmin.osumi.es. Nginx/Plesk termina TLS, proxy sólo ruta /ws al loopback 127.0.0.1:8080 (puerto candidato, comprobar disponibilidad); no exponer puerto ni otro certificado necesario. El routing HTTP host y la cabecera Host del proxy deben ser compatibles; validar en T14.

```json
{
  "plugins": {
    "websocket": {
      "host": "localhost",
      "bind_address": "127.0.0.1",
      "port": 8080,
      "path": "/ws",
      "debug": false,
      "handle_signals": true,
      "allowed_origins": ["https://void.osumi.es"],
      "allow_missing_origin": false,
      "max_tcp_connections": 512,
      "max_connections": 256,
      "max_unauthenticated_connections": 32,
      "handshake_timeout": 10,
      "authentication_timeout": 30,
      "heartbeat_interval": 30,
      "heartbeat_timeout": 60,
      "max_message_bytes": 65536,
      "max_messages_per_second": 20,
      "max_frames_per_second": 100,
      "max_frames_per_message": 128,
      "max_json_depth": 64
    }
  }
}
```

Candidato de configuración, no configuración desplegada. En desarrollo permitir http://localhost:4200 sólo en entorno correspondiente. Origin no es autenticación. 256 conexiones no equivalen a 256 jugadores. PHP CLI >=8.5, OFW ^9.12.1 declarado en Composer por plugin 2.0.0; pruebas con 10-dev no garantizan soporte publicado, no forzar Composer. [Configuración oficial](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/configuration.md).

## Integración

OWebsocketAction::register/loadActions, authenticate, setValidateMethod, revokeConnection/Session/User, setChannelAuthorizer, joinAuthorizedChannel, sendToChannel(s), addEventSource, hooks on, getDiagnostics, stop disponibles. Consultar [API](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/api.md). Cargar una sola vez acciones; no setUserData como autenticación. No reglas de Void en plugin genérico.

Organización orientativa src/Websocket/actions.php y Modules/{Authenticate,Heartbeat,Subscribe,Unsubscribe}; task StartWebsocketServerTask, Service/Realtime/{PresenceService,SubscriptionService,RealtimeAuthorizationService,OutboxService,OutboxDispatchService}, Infrastructure/Realtime/{RealtimeTransportInterface,OfwWebsocketTransport,WebsocketBootstrap}. Componentes pequeños, servicios tipados, convenciones T04 (PHPDoc, inglés, inyección). Adaptador estrecho sólo operaciones requeridas por Void, no duplicar API completa; futuro OFW nativo podrá sustituirlo. Motor de juego sólo escribe Outbox, no transporte.

Task `php of startWebsocketServer` (nombre orientativo), valida config/esquema/BD, registra service_instances UUID, carga acciones/validadores/políticas/hooks/timers, inicia OWebsocket::start. systemd void-websocket.service y void-game-worker.service independientes; reiniciar tras desplegar código, limpieza ordenada no garantía entrega, reconstruir al conectar. T14 define unidades y proxy reales.

## Polling y event loop

| Perfil | Worker máximo idle | Outbox |
|---|---:|---:|
| Desarrollo habitual | 5 s | 5 s |
| Pruebas combate | 1 s | 250 ms |
| Producción candidata | 1 s | 250 ms |
| Pruebas rendimiento | 250 ms | 100 ms |

Intervalos independientes; espera media ideal (W+O)/2, cota ideal W+O sólo polling fijo sin cola, red, ejecución o reconciliación. No promesa de SLA. Consumidor dentro del WS usando addEventSource(interval,poll,consume,max_events) o timer propio (decidir T07.7). Máximo inicial 100 candidatos por consulta y 25 ms de presupuesto cooperativo por turno, comprobar entre eventos; no interrumpe PDO bloqueado. addEventSource síncrono, el plugin no persiste ni reintenta eventos por sí mismo. No locks de negocio mientras se envía, ni I/O lento, sleep/usleep, generación universo o combate en event loop. Reconciliación breve y acotada de presencia/suscripciones; medir bloqueo del loop. Fuente [external-events](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/external-events.md).

Benchmarks sintéticos del plugin previamente citados: memoria reposo32,5 MiB, 500 conexiones48,27 MiB, 10481 acciones protegidas/s, mediana fanout500 16,03 ms. No incluyen SQL real, TLS ni lógica Void. Revisar entorno antes de extrapolar. Ping/pong transporte, heartbeats de aplicación y service_instances distintos (T07.4). Sin código, pruebas de carga nuevas ni cambios estructurales. T07.7, T12 y T14 cierran elección consumidor, límites, desempeño y despliegue.

## Consolidación T07 (v0.21.0)

T07.7 elige addPeriodicTimer con consumidor propio, no addEventSource; 100 candidatos, 25ms cooperativos, prioridades 4/4/2. Mejoras genéricas WS-S01–04 previstas antes de integración definitiva, S05 posterior; v2.0.0 referencia histórica. Ver [distribución](07-outbox-distribution.md).
