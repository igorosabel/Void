# Void Universe — Infraestructura WebSocket disponible

Estado: plugin publicado y verificado, 9 de diciembre de 2026. Paquete `osumionline/plugin-websocket` 2.0.0, tag `v2.0.0`, commit `89116250ed56def1b28b20a6ae66f0a523865573`.

- Release: https://github.com/osumionline/plugin-websocket/releases/tag/v2.0.0
- Packagist: https://packagist.org/packages/osumionline/plugin-websocket#v2.0.0
- API: https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/api.md
- Configuración: https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/configuration.md
- Despliegue: https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/deployment.md

## Integración futura en ApiVoid

Instalar `composer require osumionline/plugin-websocket:^2.0` en una aplicación con PHP >=8.5 y OFW ^9.12.1. OFW 10-dev ha superado los 240 tests en el commit `f29369d1ab2c3032c2801755b9d95e1bf92ab67a`, pero el rango de Composer todavía no admite OFW 10. Reevaluarlo cuando exista un tag estable; no forzar la instalación.

El plugin proporciona un servidor CLI independiente de PHP-FPM, acciones JSON, credenciales independientes por socket, `authenticate()`, revocación por conexión/sesión/usuario, `sendToUser()` y canales protegidos (`setChannelAuthorizer`, `joinAuthorizedChannel`, `sendToChannel`, `sendToChannels`), temporizadores, hooks, `addEventSource()` opcional, heartbeat, cuotas de admisión, límites de entrada, logging saneado y parada ordenada. Usar WSS mediante Nginx, bind local y allowlist de los orígenes reales del cliente. El login debe completar la primera validación dentro del plazo configurado. No usar `broadcast()` para información sensible.

ApiVoid conserva la autoridad sobre operaciones de negocio REST, credenciales persistentes, autorización de canales, outbox transaccional, reintentos, deduplicación y recuperación de estado. Los envíos son locales al proceso WebSocket y no garantizan recepción. Un proceso PHP-FPM no puede usar su propio `sendToUser()` para llegar a los sockets del servidor CLI. Registrar las fuentes externas de forma explícita con intervalos configurables; durante desarrollo individual preferir intervalos largos y ajustar tras medir. No existe consumidor ni intervalo impuesto por el plugin. Tras reconectar, el cliente debe autenticarse, reconstruir sus suscripciones y recuperar el estado mediante REST.

## Evidencia y límites

240 tests (186 unitarios, 54 integraciones), CI PHP 8.5/8.6 con OFW 9.12.1. En Debian con PHP 8.6 y dos CPU lógicas, los benchmarks sintéticos registraron 0% CPU observado sin conexiones, RSS de 32,5 MiB en reposo y 48,27 MiB con 500 conexiones, 10.481 acciones protegidas/s con 500 clientes y mediana de fanout a 500 clientes de 16,03 ms. La actividad moderada con 500 clientes consumió aproximadamente 1,47% de un núcleo. Pruebas de reconexión: descriptores liberados y memoria recuperable mediante GC; no se introduce GC periódico. Estos valores no incluyen SQL, TLS ni lógica de juego y no constituyen una garantía de capacidad real.

Antes de la v1 pública: evaluar carga representativa, cuotas por usuario/IP/membresías, límites de colas salientes y consumidores lentos, fragmentos incompletos, volumen de logs, monitorización y recuperación. Mantener el seguimiento de la obsolescencia conocida de RFC6455 0.3.1 y ampliar compatibilidad con OFW 10 únicamente tras verificar la versión estable. No introducir Redis, broker obligatorio ni escalado anticipado durante el desarrollo individual.

Este documento registra la dependencia disponible y sus contratos; no altera el GDD ni decide nuevas reglas de juego. Integrar en el repositorio de Void únicamente cuando corresponda a su fase de desarrollo.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.1–5](realtime.md) aprovecha directamente tag v2.0.0. [Backlog plugin](plugin-websocket-suggestions.md) WS-S01 correlación errores, WS-S02 validación original estricta opcional, WS-S03 resultado protegido detallado. No cambios al plugin ni nueva versión comprometida; alternativas provisionales y pruebas descritas.

## Nota histórica v0.31.0

Esta evidencia de 2.0.0 se conserva sin alterar sus resultados. Referencia inicial vigente: [2.1.0](websocket-v2.1.0.md), publicada 13/12/2026, WS-S01–04 disponibles; integración real pendiente.
