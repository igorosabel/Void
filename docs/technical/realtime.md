# T07 — Comunicación en tiempo real

**Checkpoint:** TDD v0.20.0 · 12 de diciembre de 2026.
**Estado:** T01–T06 cerrados como diseño (6/15); T07.1–5 aprobados (5/10); siguiente T07.6.
**Alcance:** diseño; sin implementación, DDL, contratos ejecutables ni pruebas de integración.

[Volver al TDD](../technical-design.md) · [Continuidad](../continuity.md) · [T06](action-engine.md) · [Plugin 2.0.0](websocket-v2.0.0.md) · [Sugerencias plugin](plugin-websocket-suggestions.md) · [API](api-contract.md)

| Apartado | Estado |
|---|---|
| [T07.1 Arquitectura e integración OFW](realtime/01-architecture.md) | Aprobado |
| [T07.2 Protocolo de mensajes y contratos tipados](realtime/02-message-protocol.md) | Aprobado |
| [T07.3 Autenticación y vinculación REST/WS](realtime/03-authentication.md) | Aprobado |
| [T07.4 Presencia efectiva y conexiones múltiples](realtime/04-presence.md) | Aprobado |
| [T07.5 Canales, suscripciones y autorización](realtime/05-channels.md) | Aprobado |
| T07.6 Catálogo de acontecimientos | Siguiente |
| T07.7 Outbox y distribución | Pendiente |
| T07.8 Reconexión, revisiones y resincronización | Pendiente |
| T07.9 Generación cliente WebSocket Angular | Pendiente |
| T07.10 Validación conjunta y cierre | Pendiente |

## Decisiones transversales

REST comandos y consultas de negocio; WSS autenticación de conexión, presencia, suscripciones y acontecimientos. Mismo monolito modular ApiVoid, procesos FPM, WS CLI (consumidor Outbox integrado inicialmente), Game Worker y tasks separados. MariaDB autoritativa; canales efímeros. Plugin OFW 2.0.0 sin dependencia de mejoras futuras. VoidAdmin REST independiente. Estado y Outbox atómicos; no red en transacciones de negocio. No exactamente una vez ni acuse de recepción del navegador por retorno de transporte.

Conexión por instancia: sesión HTTP, ticket WS temporal de admisión, prueba REST privada; UUID no es credencial. En normal presencia jugable si existe alguna conexión conjunta vigente. En readonly conexión técnica para consulta, sin presencia jugable. Generación global invalida conexiones y negociaciones anteriores; presencia personal controla transición Nul y trade. No reactivar conexiones/instancias vencidas. Ataques comparten bloqueo de personaje y comprueban vigencia real.

Protocolo v1 sobre action/data del plugin, UUID correlación dentro de data; respuestas response y acontecimientos event versionados. BIGINT/DECIMAL exactos como string, UTC ms, revisiones por representación, evento opaco. Canales sistema, personaje, ubicación física, combate activo; autorizaciones al alta y envío, no radar ni permisos implícitos. Reconstruir suscripciones y estado por REST, no replay garantizado. Ver apartados para detalles y limitaciones.

## Modelo y siguientes pasos

209 tablas, 2148 columnas (+2 en player_connections: ws_ticket_hash y rest_proof_hash), 371 endpoints REST (208 juego, 163 admin), 119 identificadores de cálculo, 14 sugerencias OFW 10 y 3 sugerencias independientes para el plugin. Tres endpoints de conexión existentes se concretan, confirm reutilizado para heartbeat REST. Cinco acciones WS candidatas (connection.authenticate, presence.heartbeat, subscription.sync/add/remove); no son nuevos endpoints HTTP. Sin código ni migraciones hasta T15.

T07.6 debe cerrar nombres, esquemas, destinatarios, proyecciones y reacciones; T07.7 entrega, identidades opacas, audiencia contextual por evento, backoff/leases, caducidad y reconciliación de canales; T07.8 bootstrap, huecos, buffers y reconexión; T07.9 evaluar AsyncAPI, generador y mejoras genéricas del plugin; T07.10 referencias y cierre. T11 criptografía, sesión, límites y secretos; T12 coste SQL y event loop; T13 integración concurrente/navegadores; T14 proxy, systemd y configuración. No dar por resueltos los pendientes de T05/T06 ni el cierre funcional v0.33.0 parcial. Los valores técnicos iniciales son configurables, no resultados de benchmark de Void.
