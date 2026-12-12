# T07.2 — Protocolo de mensajes y contratos tipados

**Aprobado · TDD v0.20.0.** [Índice](../realtime.md) · [REST T04.4](../api-contract.md) · [Formato plugin](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/message-format.md)

Un mensaje de aplicación JSON por mensaje WS; petición cliente, respuesta correlacionada y evento asíncrono pueden intercalarse. No inferir relación por orden. El plugin exige action string no vacío y data objeto JSON, no array directo ({} válido), ignora campos extra raíz; data pasa a ORequest. Por eso protocolVersion y requestId van dentro de data. Ejemplo:

```json
{"action":"subscription.add","data":{"protocolVersion":1,"requestId":"c127ef99-7c91-4ad7-8fd8-3282e364fd41","scope":"combat","combatId":"1050"}}
```

UUID v4 36 caracteres generado automáticamente por cliente para cada petición; no reutilizar. Diferente de Idempotency-Key (intención negocio REST), eventId (evento). WS sin comandos de negocio inicialmente; presencia y suscripción repetibles según dominio, no sistema HTTP 7 días. Campos reservados no pueden sustituirse mediante payload. Acciones definitivas T07.3–5; validar tipos antes de coerción dentro de lo que permite ORequest.

## Respuestas y errores

```json
{"type":"response","protocolVersion":1,"action":"subscription.add","data":{"scope":"combat","combatId":"1050","subscribed":true},"meta":{"requestId":"c127ef99-7c91-4ad7-8fd8-3282e364fd41","serverTime":"2026-12-12T12:30:00.125Z"}}
```

```json
{"type":"response","protocolVersion":1,"action":"subscription.add","error":{"code":"ACCESS_DENIED","message":"Subscription not allowed.","details":{}},"meta":{"requestId":"c127ef99-7c91-4ad7-8fd8-3282e364fd41","serverTime":"2026-12-12T12:30:00.125Z"}}
```

data XOR error; sin success/status redundante ni código HTTP individual. Mismos códigos/detalles seguros que REST cuando aplicables, inglés fallback, ngx-translate. No trazas, SQL, datos privados. Correlacionar por requestId y validar action, versión y conexión actual; descartar respuestas tardías de peticiones cerradas. Peticiones pendientes en Map, máximo inicial32, timeout10s configurable, estados pendiente/resuelta/rechazada/timeout/interrumpida; resultado desconocido si interrupción, no asumir rollback. No cola infinita offline ni replay ciego; reconstruir suscripciones.

Plugin 2.0.0 emite `{"status":"error","error":"unauthorized"}` sin correlación, también invalid_json, bad_request, unknown_action, invalid_response, server_error. Normalizador cliente separado; no adivinar petición, rechazar pendientes de conexión como resultado desconocido, revalidar sesión para unauthorized, detectar incompatibilidad para JSON/request/action, recuperación técnica para server_error/invalid_response. No bucle infinito. WS-S01 propuesta opcional futura. Si el ID falta o es inválido, no inventar uno; precisar respuesta no correlacionada al implementar. Validar entradas nativas y excepciones de aplicación en sus respectivas fronteras.

## Eventos

```json
{"type":"event","protocolVersion":1,"event":"extraction.completed","schemaVersion":1,"eventId":"evt_7f39a12b86c04d91","subject":{"type":"operation","id":"1842","revision":"3"},"effectiveAt":"2026-12-12T12:30:00.000Z","data":{"operationId":"1842","resourceId":12,"quantity":"38"},"meta":{"serverTime":"2026-12-12T12:30:00.347Z"}}
```

Ejemplo ilustrativo, no catálogo definitivo. subject null sin entidad; revision string o null. Identidad opaca estable (no autoincremental Outbox expuesto ni deducir actividad global); construcción exacta T07.7. effectiveAt momento lógico T06, meta.serverTime al preparar mensaje, distinto del commit y recepción. protocolVersion entero v1 sólo soportada inicialmente; schemaVersion entero por código de evento, cambios incompatibles nueva versión, campos opcionales compatibles tolerados sin cambiar significado previo. Cliente incompatible actualiza, no adaptadores históricos prematuros. Catálogo de compatibilidad T07.6/9.

## Tipado y precisión

Genéricos conceptuales WsRequest<T> action/data (T & metadata), WsResponse<T>=WsSuccess<T>|WsError discriminado por data/error y type=response, WsEvent<T> type=event y metadata anterior, WsSubject. Modelos compartidos REST/WS si significado y visibilidad iguales. JSON público camelCase, BIGINT y revisiones string exacto, ID INT UNSIGNED number, DECIMAL string canónico, UTC ISO8601 ms, DATE YYYY-MM-DD, bool nativo. Comparación de revisiones con BigInt, no Number/parseInt u orden lexicográfico. TS explícito y validación runtime de entrada, JSON.parse no valida interfaces. Ejemplos servicio `subscriptionAdd(params).subscribe(...)`, `combatTurnResolved$.subscribe(...)`; tipos/validadores y código generado separados del motor de transporte reutilizable, sin edición de generado.

Estado completo equivalente sólo si revisión superior; igualdad/antigua descartar; invalidación provoca REST agrupado; histórico dedup por ID/secuencia persistente. No parches JSON genéricos v1; continuidad si futuros parciales. No interpretar orden TCP como orden causal Outbox; no sobrescribir WS nuevo con REST viejo. Resync detallado T07.8.

## Límites y fuente de contratos

Plugin conserva último valor de propiedades duplicadas, pierde distinción objeto/lista vacíos anidados, ignora extras raíz; ORequest coerciona. Rechazar campos desconocidos en data, tipos/rangos donde disponibles, preferir estructuras simples. No prometer recuperar JSON original tras transformación. WS-S02 validación estricta opcional; T07.9/T11 evalúan garantías necesarias antes de contratos ambiguos.

ApiVoid fuente de verdad: candidato public/websocket/websocket-game.json junto a public/openapi/openapi-{game,admin}.json. Debe describir info/servidor, autenticación, acciones/respuestas/errores, eventos/versiones/modelos, suscripciones. Evaluar AsyncAPI antes de formato propio en T07.9; no fijado estándar ni versión ni generador. No cambios de tablas/endpoints, no código ni pruebas de protocolo real.

## Consolidación T07 (v0.21.0)

eventId UUID v4 persistente public_uuid; ejemplos evt_* previos ilustrativos y sustituidos por UUID. [Catálogo](06-event-catalog.md), [Outbox](07-outbox-distribution.md), [AsyncAPI 3.1.0](09-angular-client-generation.md). Contrato en public/websocket/asyncapi-game.json. WS-S01–02 se desarrollarán, errores ilegibles sin correlación siguen posibles. No prometer validación ejecutable aún.
