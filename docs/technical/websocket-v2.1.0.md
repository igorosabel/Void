# Void Universe — Infraestructura WebSocket 2.1.0

**Referencia vigente desde TDD v0.31.0, 13 de diciembre de 2026.** [Histórico 2.0.0](websocket-v2.0.0.md) · [Sugerencias](plugin-websocket-suggestions.md) · [T07](realtime.md) · [Plan clientes](asyncapi-to-angular-development-plan.md).

Paquete `osumionline/plugin-websocket` 2.1.0, rango previsto `^2.1`, tag `v2.1.0`, candidata publicada `b0921e48aab7795c1883dfc810ef4ee4e33d4b4a`. Cierre documental S08.4 `09f634e4286939602be742e9c7fcfe2a96b6e72a`. [Release](https://github.com/osumionline/plugin-websocket/releases/tag/v2.1.0) · [Packagist](https://packagist.org/packages/osumionline/plugin-websocket#2.1.0) · [CI](https://github.com/osumionline/plugin-websocket/actions/runs/49098878859) · [Plan de publicación](https://github.com/osumionline/plugin-websocket/blob/09f634e4286939602be742e9c7fcfe2a96b6e72a/docs/development-plan-extensions.md).

Validación documentada del plugin: 322 tests, 2015 aserciones, PHP 8.5/8.6 con OFW 9.12.1, scripts candidate/published confirmados, instalación exacta desde Composer, referencia/autoload/auditoría comprobados. OFW 10-dev probado en revisión fijada `f29369d1ab2c3032c2801755b9d95e1bf92ab67a`, no soporte oficial estable ni ampliación de requisitos Composer (PHP >=8.5, OFW ^9.12.1). No repetir tests desde este documento, no afirmar integración de Void. Rendimiento no acredita 5% en todas las métricas, limitación aceptada por mantenedor; evaluar carga real T12, no SLA ni ausencia de fugas.

## Requisitos T07

| ID | Estado del plugin | Integración Void |
|---|---|---|
| WS-S01 | Publicada | Correlación nativa, ruta data.requestId |
| WS-S02 | Publicada | JSON estricto y árbol tipado; validar contratos propios |
| WS-S03 | Publicada | Resultado detallado y recuperación Outbox propia |
| WS-S04 | Publicada | Autorización contextual por alta/envío |
| WS-S05 | Aplazada | Generador AsyncAPI no bloqueante, manual inicialmente |

### Correlación

`OWebsocket::setErrorCorrelation(['data', 'requestId'], 36);` configura extracción y `meta.requestId` en errores nativos correlacionables. UUID v4 y unicidad de pendientes siguen siendo contrato del cliente. No cambia envelope de éxito ni correlaciona JSON ilegible, duplicados/árbol ambiguo, ID inválido o cierres transporte. No inferir correlación por orden ni resultado no ejecutado; conservar recuperación de estado. [Formato](https://github.com/osumionline/plugin-websocket/blob/v2.1.0/docs/message-format.md).

### Validación

`OWebsocket::setStrictJson(true);` y `OWebsocket::getOriginalJson($request)` permiten detectar duplicados y conservar estructura/tipos/representación numérica. Validación de campos, UUID, rangos, semántica y autorización a cargo de ApiVoid; callback opcional por contrato, no asumir que activar modo estricto valida DTO o campos extra. Límites y errores según versión publicada; probar integración T13. OFW-S13 y canonicalización HTTP pendientes, no resueltos por plugin.

### Distribución

`sendToChannelDetailed()` / `sendToChannelsDetailed()` retornan agregados: candidatos, autorizados, aceptados, denegados, fallos técnicos y aborto, no acuse cliente. Vacío legítimo distinto de error/aborto; denegación normal no equivale fallo técnico; aceptación no garantiza recepción. No repetir lote parcial automáticamente. Consumidor Outbox y recuperación de destinos fallidos propios (T13), resync REST y deduplicación. [Resultados](https://github.com/osumionline/plugin-websocket/blob/v2.1.0/docs/delivery-results.md).

### Contexto

`setContextualChannelAuthorizer`, `OWebsocketChannelContext`, `OWebsocketChannelOperation`; Join/Send diferenciados, contexto explícito efímero y acotado, no global temporal, no secretos. Revalidar permiso de evento/audiencia y pertenencia vigente; envíos históricos sin contexto denegados al activar esta política. No sustituir por primitivas de envío sin autorización contextual. [Autorización](https://github.com/osumionline/plugin-websocket/blob/v2.1.0/docs/contextual-authorization.md). Retirar workarounds de 2.0.0 en integración, conservar tratamiento de errores sin correlación y garantías de revocación/resync.

## Pendientes

WS-S01–04 cerradas como desarrollo/publicación del plugin, no como integración Void. T11.6 seguridad de conexión y T11.7 permisos; T12 coste, T13 integración/Outbox, T14 despliegue. WS-S05 pendiente, contrato manual AsyncAPI y dos librerías auxiliares siguen plan separado. Cinco proyectos principales sin cambios. No código de ApiVoid, Angular, DDL ni pruebas de aplicación.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.6 aprobado](testing/06-websocket-integration.md): 30 WSINT previstos, contratos, presencia, Outbox, generación reproducible y recuperación. T13.6: resultados detallados plugin2.1.0, vacío/denegación legítima concluye, fallo técnico transitorio sin accepted reintento vigente/presupuesto, parcial ordinario con accepted concluye con incertidumbre observable y resync, no reenviar a todo canal. Aborto/configuración/error permanente clasificar todos contadores/motivo, requires_review si no se puede concluir, expiry si pierde utilidad. accepted no es ACK, transportFailures no garantiza cero bytes. Controles internos convergentes al estado actual, no expiry ordinario. Caída BD suspende nuevas reclamaciones, backoff de infraestructura; no incrementar por selección/aplazamiento, conservar intento reclamado confirmado salvo evidencia inequívoca de no confirmación, no decrementar por suposición. CLI interna auditada limitada a destino requires_review, revalidar vigencia, motivo, identidad, audiencia y fencing, un intento manual sin reset ni cambio UUID, fallo vuelve a review; vencidos resolver sin envío, no reabrir terminales. Sin ruta nueva ni reusar retry-work. Permisos/interfaz/auditoría detallados T14/T15. Sin integración ejecutada, sin nueva sugerencia WS.
