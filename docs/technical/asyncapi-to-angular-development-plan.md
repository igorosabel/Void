# Osumi — Plan de desarrollo de AsyncAPI y cliente WebSocket para Angular

**Origen:** Void Universe, T07.1–T07.10. **Checkpoint de origen:** TDD v0.20.0, commit `6d24e50b9ec2c1243e016bd36806b5e30edeafd2`, más decisiones aprobadas T07.6–10. Destino `docs/technical/asyncapi-to-angular-development-plan.md` en v0.21.0. Diseño de requisitos, no implementación ni versiones npm ya publicadas.

## 1. Contexto y objetivo

Void Universe es un juego web Angular (standalone, SCSS, tipado explícito, ESLint, ngx-translate y @osumi/void-ui), con backend PHP Osumi Framework 9, evolución prevista a OFW 10, MariaDB y plugin osumionline/plugin-websocket. REST sigue siendo autoridad de comandos y consultas (208 endpoints juego, 163 admin); WSS comunica eventos, autenticación de conexión, presencia y suscripciones. Un jugador sólo juega desde su propia instancia con REST+WS vinculados. VoidAdmin usa REST inicialmente. El servidor WS y PHP-FPM comparten BD, no memoria. El Outbox es persistente, el socket y canales no. No prometer entrega exactamente una vez, replay completo ni recepción por cliente.

Referencias: https://github.com/igorosabel/Void/tree/main/docs/technical ; https://github.com/igorosabel/ApiVoid ; https://github.com/osumionline/plugin-websocket/tree/v2.0.0 ; https://github.com/osumionline/swagger-to-angular/tree/v1.4.0 ; https://www.asyncapi.com/docs/reference/specification/v3.1.0 ; https://www.asyncapi.com/docs/reference/bindings/websockets . Revisar versiones publicadas antes de iniciar. El usuario quiere realizar las mejoras genéricas del framework y plugin cuando reduzcan complejidad: evitar workarounds permanentes y no introducir reglas del juego en librerías. Mantener desarrollo incremental con aprobación, pruebas, commit/push del usuario, documentación y releases separadas.

## 2. Productos y alcance

- `@osumi/asyncapi-to-angular`: CLI de desarrollo, analiza AsyncAPI 3.1.0 JSON (perspectiva servidor), emite modelos TS, validadores runtime, servicios Angular y manifiesto deterministas. Node >=24 candidato; entorno Void Node 26. Angular 22 por defecto, opción `--angular21`, probar realmente ambas matrices TS/Node/Angular. Evaluar parser oficial AsyncAPI y Ajv standalone según dialecto soportado. No incluir parser ni compilador de esquemas en bundle navegador. No asumir soporte universal de AsyncAPI ni que un parser válido basta para generación.
- `@osumi/websocket-client`: dependencia runtime reutilizable sin reglas de Void, motor de conexión WebSocket nativa, correlación y recepción, errores tipados, cancelación, límites y herramientas de backoff; interfaz RxJS Observable en integración Angular. Evitar dependencia de Angular en núcleo si es viable; decidir arquitectura de peer dependencies en L01. Motor usable sin generador. Posible monorepo npm workspaces, publicaciones independientes con rango de compatibilidad explícito. Repositorio y nombre definitivos a confirmar al iniciar (no creados). Licencia a acordar, no asumir.

Soporte inicial: WSS/WS, texto JSON, request/reply en misma conexión, eventos servidor, esquemas locales y modelos reutilizados. No MQTT/Kafka/AMQP, binarios, RPC de negocio Void ni todos los bindings/dialectos. Fallar de forma explícita antes de escribir ante construcciones no soportadas, referencias externas (inicialmente no), colisiones, discriminantes ambiguos o esquemas no traducibles. Documentar matriz de soporte por versión; comprobar compatibilidad de validadores, parser, CSP (sin eval en navegador) y tamaño del bundle.

## 3. Contrato de ejemplo y convenciones

ApiVoid public/websocket/asyncapi-game.json, URL https://apivoid.osumi.es/websocket/asyncapi-game.json . Documento autocontenido, no copiar JSON al frontend. No datos privados, credenciales, reglas secretas ni identificadores internos reales. OpenAPI separado en public/openapi/openapi-game.json y openapi-admin.json. `info.version` del contrato independiente de `protocolVersion`, `schemaVersion`, versiones npm y reglas del juego. Inicialmente manual y validado; WS-S05 automatización posterior. Publicar sólo contratos implementados/verificados, no fingir que el catálogo objetivo está desplegado.

AsyncAPI perspectiva servidor: `receive` = cliente envía acción; `send` = cliente recibe evento. Canal físico único `game`, address `/ws`, host apivoid.osumi.es, protocol wss. Los canales player/location/combat son suscripciones internas de la aplicación, no canales físicos AsyncAPI. Request/reply declarados con `operations.*.reply` y referencias a mensajes de canal; correlationId de petición `$message.payload#/data/requestId`, respuesta `$message.payload#/meta/requestId`. Extensiones `x-osumi-*` mínimas para reglas no expresables, especificadas y versionadas, no otro lenguaje. Verificar ejemplos con parser y validación semántica antes de cerrar formato. No confundir esquema de mensaje completo con DTO de params que pasa el consumidor.

Petición (UUID generado por motor, no suministrado por el componente):

```json
{"action":"subscription.add","data":{"protocolVersion":1,"requestId":"c127ef99-7c91-4ad7-8fd8-3282e364fd41","scope":"combat","combatId":"1050"}}
```

Respuesta correcta o error (data XOR error):

```json
{"type":"response","protocolVersion":1,"action":"subscription.add","data":{"scope":"combat","combatId":"1050","subscribed":true},"meta":{"requestId":"c127ef99-7c91-4ad7-8fd8-3282e364fd41","serverTime":"2026-12-12T12:30:00.125Z"}}
```

```json
{"type":"response","protocolVersion":1,"action":"subscription.add","error":{"code":"ACCESS_DENIED","message":"Subscription not allowed.","details":{}},"meta":{"requestId":"c127ef99-7c91-4ad7-8fd8-3282e364fd41","serverTime":"2026-12-12T12:30:00.125Z"}}
```

Evento:

```json
{"type":"event","protocolVersion":1,"event":"wallet.changed","schemaVersion":1,"eventId":"8aa8211c-12b9-4bf8-a730-31064ecad82c","subject":{"type":"wallet","id":"48","revision":"18"},"effectiveAt":"2026-12-12T12:30:00.000Z","data":{"balance":"158400","reservedCredits":"25000","availableCredits":"133400","revision":"18"},"meta":{"serverTime":"2026-12-12T12:30:00.347Z"}}
```

Ejemplos ilustrativos, no contrato ejecutable definitivo. Acciones iniciales: connection.authenticate, presence.heartbeat, subscription.sync/add/remove. Catálogo objetivo 58 eventos, 32 notificaciones (sólo un evento notification.created); controles internal.* exclusivos de servidor. Eventos con subject null si no hay entidad y revision null cuando no existe revisión fiable. eventId UUID v4 persistente de Outbox. No auto ID global. IDs INT UNSIGNED number; BIGINT, revisiones y DECIMAL string exacta; UTC ISO8601 ms; DATE YYYY-MM-DD. Comparar BigInt exacto sin Number; validar límites, no sólo regex. Campos no conocidos en request rechazados; respuestas toleran adiciones compatibles según esquema, no cambios de significado. No coerción, defaults mutantes o eliminación de campos al validar. Discriminación por type, action/event y versión; proteger claves reservadas protocolVersion/requestId. No entregar payload ambiguo como válido; errores no correlacionados son caso explícito. Cliente antiguo incompatibilidad: recuperación/actualización dirigida por aplicación. Comprobar equivalencia de DTO REST/WS (nullable, requerido, escala, enums y semántica), no importar generador HTTP en runtime.

## 4. CLI y salida

```bash
npm install @osumi/websocket-client
npm install --save-dev @osumi/asyncapi-to-angular
npx asyncapi-to-angular -u https://apivoid.osumi.es/websocket/asyncapi-game.json -d src/app/services --name void-websocket
```

Opciones -u/--url o -f/--file mutuamente excluyentes, -d/--dest, --name (slug explícito), --angular21, --check. `--check` no escribe, comunica diferencias con salida no cero. Validar fuente y todo el plan antes de modificar; escritura segura/rollback, detectar colisiones postnormalización, no borrar ficheros manuales. Limitar tamaño/tiempo de lectura URL y no resolver referencias remotas por defecto. Manifiesto de generación: versión contrato, commit/tag exacto ApiVoid cuando se suministre, SHA-256 bytes de entrada, versión CLI/runtime compatible y opciones, lista de archivos propios. Nada de fecha variable que impida determinismo. URL mutable no basta para reproducir: recuperar bytes de commit/artefacto fijado y verificar hash. Build frontend no depende de backend en ejecución; CI --check sobre fuente fijada. Publicar README breve y docs detalladas.

Salida candidata: void-websocket.service.ts, .models.ts, .events.ts, .validators.ts, .contract.ts, generation-manifest.json. Código TS explícito y estricto, nombres derivados de operationId y discriminante estables; Angular 22 @Service() y 21 @Injectable({providedIn:'root'}) si pruebas reales lo confirman; inyección conforme a convenciones de proyecto y evaluar compatibilidad. Separar parámetros públicos de envelope. Método `subscriptionAdd(params): Observable<SubscriptionAddResponse>` frío: una invocación por suscripción, compartir explícitamente. `combatTurnResolved$: Observable<CombatTurnResolvedEvent>` flujo compartido; subscribe local no cambia canal remoto, no abre socket ni reenvía eventos anteriores implícitamente. No editar generados. Evaluar si el runtime público será TS puro con adaptador Angular/RxJS o RxJS directamente.

## 5. Runtime y seguridad

Una conexión física por instancia de cliente, no por componente/stream. Transport factory inyectable para pruebas, URL configurable, conectar/cerrar, estado observable, generación local para descartar callbacks anteriores, cleanup de listeners, timers y mapa de pendientes. Registrar antes de send; correlacionar ID único UUIDv4, acción esperada y generación, validar envelope/error; respuestas tardías/desconocidas no resuelven otra petición. Máximo inicial32 pendientes y timeout10s configurables. Cancelación local no afirma que el servidor no ejecutó la acción. Error distinguible por timeout, transport, protocolo, autorización, aplicación, resultado desconocido. No replay ni cola offline infinita; no reutilizar ticket de un solo uso, no autorreconectar sin política de aplicación. Backoff configurable con jitter y cancelación, no lógica de identidad de Void. Eventos intercalados no consumen pendientes. Validar inbound antes de tipar; límites de tamaño y profundidad, tratamiento de JSON duplicado/estructura original coordinado con plugin; no prometer que JSON.parse detecta duplicados. No logs de tokens/payloads privados. Probar desconexión, respuesta antes/después de timeout, cierre, reentrada, aborto de suscripción y send que lanza. Rechazar nuevas solicitudes tras cerrar, liberar mapas. No confiar en orden TCP como orden de negocio.

## 6. Responsabilidades exclusivas de Void

Ticket HMAC temporal de 30s y prueba REST por conexión, sesión HTTP, prepare/auth/confirm y renovación de vigencias, epochs de modo y presencia, canal propio y ubicación, combate, bootstrap, alertas, revisiones por entidad, invalidaciones 100ms, recuperación de historiales y contadores. Conectividad REST/WS cada15s con vigencia45s, revalidación servidor15/60s; no renovar ambos por una llamada. Reconciliación periódico candidato60s y watchdog de actividades, buffers 512 eventos/2MiB/15s, dedup 4096 UUID recientes más IDs persistentes/revisiones. Los intervalos son candidatos de Void, no defaults obligatorios de librería. Sin replay de negocio automático. Cliente no inventa progreso; REST autoridad, señales de presencia y reconexión en T07.8. No meter Outbox, MariaDB, Nul, reglas de combate o UI en paquetes genéricos.

## 7. Dependencias de plugin y OFW

Las mejoras se abordarán como desarrollo independiente, con compatibilidad y pruebas. Ver `plugin-websocket-suggestions.md` y `ofw-suggestions.md` en documentación Void. No asumir métodos ya publicados; planificar versiones en L01/L08.

| ID | Requisito | Criterio |
|---|---|---|
| WS-S01 | Correlación opcional del dispatcher, incluso errores antes del componente | ID válido y acotado, no reflejar secretos; si JSON ilegible no fabricar ID. Compatibilidad con formato anterior. |
| WS-S02 | Validación estricta opcional de estructura JSON original | Detectar duplicados tras escapes, distinguir objetos/arrays, preservar tipos; límites previos; no coerción ni logs. |
| WS-S03 | Resultado detallado opcional de distribución protegida | Candidatos/autorizados/aceptados/denegados/errores/abortado, sin confundir transporte con recepción, preservar firmas existentes. |
| WS-S04 | Contexto explícito de autorización por envío | Parámetros de aplicación efímeros para política de audiencia, no serializar ni conservar, no reentrada insegura; combinar con S03. |
| WS-S05 | Generación de AsyncAPI desde metadatos declarados | Task candidata generateAsyncAPI, acciones + DTO + replies + registro de eventos explícito, no inferir por inspección de cuerpos PHP; reutilizar introspección OFW cuando proceda. No requisito del primer generador manual. |

S01/02 coordinación runtime/contrato; S03/04 consumidor Outbox PHP, no responsabilidad de npm; S05 generador servidor opcional posterior. Si aparecen limitaciones genéricas en OFW/DTO, anotarlas y solucionarlas en librería antes de workaround permanente. No forzar Composer si OFW 10 no soportado por versión publicada del plugin. El desarrollo de la librería y el juego son conversaciones/proyectos diferenciados.

## 8. Plan por bloques y criterios de aceptación

| Bloque | Entrega |
|---|---|
| L01 | Repositorios/monorepo, paquetes, licencia, TS/ESLint, CI, matriz versiones, contrato soportado y convenciones. |
| L02 | Núcleo transporte, conexión y limpieza, estados y generación, fake transport y tests. |
| L03 | Correlación concurrente, timeouts, cancelación, límites, errores correlacionados/no correlacionados, no replay ciego. |
| L04 | Eventos discriminados, Observables compartidos, versiones, validación y errores de protocolo. |
| L05 | Parser/validación AsyncAPI, refs, perspectiva server, reply y correlationId, diagnósticos y subconjunto. |
| L06 | Modelos y validadores generados, unions/nullable/optional/enum/precisión; fixtures de datos y validación Ajv o alternativa. |
| L07 | Generador Angular y CLI, reproducibilidad, check, manifiesto, rollback y compatibilidad real 21/22. |
| L08 | Integración con plugin real y servidor de ejemplo independiente (acciones, fallos, revocación, protección, eventos); no necesitar juego completo. |
| L09 | Pruebas adversariales, benchmarks, regresión, README y docs separadas, ejemplos reproducibles y empaquetado. |
| L10 | Versiones npm y releases GitHub, verificación previa/posterior, compatibilidad runtime/CLI, guía de migración. |

Pruebas mínimas: intercalar evento/respuesta, varias solicitudes, IDs erróneos/repetidos, generaciones viejas, error nativo, timeout/cancelar, desconexión y cierre, mensajes ilegibles/oversize/duplicados/nulos/unknown version, números fuera safe JS, compilación estricta de código generado, salida idéntica en dos ejecuciones, --check sin escritura, rechazo sin salida parcial, manifest y archivo manual protegido, ejemplos ejecutables en Angular 21 y 22, plugin real con versiones publicadas, tamaño bundle y coste de validación. Evitar benchmark inventado. Separar pruebas unitarias, integración y rendimiento. Versiones definitivas por acuerdo y verificación, no comprometer fecha. No modificar repositorios ni publicar hasta indicación del usuario.

## 9. Estado y continuación

Diseño T07.9 aprobado por usuario; T07.10 en revisión final. Primer paso en conversación independiente: leer este documento y versión vigente del TDD, confirmar repositorio/workspace y dependencias, revisar estado actual de plugin/OFW y publicar plan técnico L01 antes de código. No confundir referencias Python de T07 con pruebas de la librería real. Mantener plan completo y requisitos enlazados a Void para evitar pérdida de contexto. Decisiones de nombres, compatibilidad, Ajv, CLI y estructuras son candidatos de diseño hasta demostrar funcionamiento; las cinco mejoras se realizarán según plan y pruebas, S05 no bloquea cliente manual.

## Actualización de dependencia (v0.31.0)

[Plugin 2.1.0 publicado](websocket-v2.1.0.md), WS-S01–04 completas; WS-S05 sigue pendiente. L01–L10 conservados. Revisar contratos reales 2.1.0: errores nativos meta.requestId cuando correlacionables, JSON estricto opcional, envíos detallados y autorización contextual; no asumir correlación universal ni entrega/replay. No se declara publicación de las dos librerías ni se alteran nombres o alcance candidatos.

## Actualización T11.6 (v0.32.0)

[Seguridad WS](security/06-websocket-security.md): plugin2.1.0 con errores nativos correlacionables meta.requestId (no garantizados), modo estricto y autorización contextual. Runtime genérico no persiste credenciales ni incorpora lógica Void, Void solicita ticket nuevo al reconectar. No nuevos requisitos fundamentales ni inicio de implementación; generación automática WS-S05 sigue aplazada, AsyncAPI manual inicial. No afirmar publicación de las dos librerías.

## T15.2 — Orden de incorporación (v0.49.0)

[Dependencias](implementation/02-projects-dependencies.md). L01–10 conservado, paquetes antes del cierre de primera vertical que requiera REST+WS, no dependencia de A0 ni cliente provisional desechable. WS2.1.0 S01–04 publicadas, S05 aplazada. Recuentos REST del contexto de origen históricos: vigentes 210 juego/168 admin, 378 total; no modifica contratos ni alcance de librerías. Repos y licencia por decidir L01; no publicación ni pruebas nuevas.
