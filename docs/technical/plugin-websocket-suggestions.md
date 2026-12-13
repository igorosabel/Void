# Sugerencias para osumionline/plugin-websocket

**Origen:** Void Universe, T07.2 y T07.5 · 12 de diciembre de 2026. **Referencia de origen:** tag v2.0.0. **Estado vigente:** v2.1.0 publicada el 13/12/2026; WS-S01–04 cerradas en plugin, WS-S05 pendiente. El plan original se conserva como histórico. Consolidado en TDD v0.21.0. WS-S01–04 previstos para integración definitiva; WS-S05 automatización posterior no bloqueante. Evitar workarounds permanentes. Revisar la versión disponible antes de abordar cada propuesta.

## WS-S01 — Correlación de errores del dispatcher (alta)

**Origen:** [formato de mensajes v2.0.0](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/message-format.md). Los seis errores nativos (`invalid_json`, `bad_request`, `unknown_action`, `unauthorized`, `invalid_response`, `server_error`) se devuelven sin identificador de petición. Con varias solicitudes en vuelo el cliente no sabe cuál falló. Los campos raíz adicionales se ignoran y los componentes no intervienen en todos los errores.

**Propuesta:** mecanismo genérico y opcional para correlacionar respuestas de error con un identificador de petición validado y acotado, cuando pueda recuperarse con seguridad del mensaje original. Definir ubicación, tipo, límites, comportamiento de identificadores inválidos/duplicados y compatibilidad con aplicaciones existentes. En JSON ilegible no inventar un identificador; mantener un error no correlacionado. No reflejar datos arbitrarios, secretos ni excepciones. Evaluar si conviene también facilitar correlación de respuestas satisfactorias sin imponer un envelope de negocio.

**Pruebas:** dos peticiones pendientes, fallo antes de componente, autorización fallida, excepción de componente, respuesta inválida, acción desconocida, JSON ilegible, ID ausente/inválido/largo, compatibilidad del formato anterior, no filtración de secretos. Medir overhead y actualizar API, contrato de mensajes y migración cuando corresponda.

**Solución provisional en Void:** normalizador de errores nativos; no adivinar correlación, resolver pendientes como resultado desconocido y recuperar estado o detectar incompatibilidad. Revisar en T07.9.

## WS-S02 — Validación estricta opcional del JSON original (alta)

**Origen:** el decoder de v2.0.0 conserva el último valor de propiedades duplicadas; ORequest recibe objetos anidados transformados en arrays PHP y pierde distinción entre `{}` y `[]` vacíos. Los campos adicionales raíz se ignoran. El componente no puede recuperar toda la estructura original a posteriori.

**Propuesta:** ofrecer una política de validación estricta opcional antes de transformar los datos a ORequest, y/o acceso seguro, acotado y de solo lectura a la estructura JSON tipada original. Detectar propiedades duplicadas en todos los niveles (incluidos nombres equivalentes tras escapes), distinguir objetos/listas, preservar tipos de escalares y permitir que la aplicación rechace campos desconocidos según contrato. No imponer esquemas de negocio al plugin. Mantener límites de tamaño, profundidad, frecuencia y fragmentación antes de cualquier trabajo costoso. No registrar el cuerpo original ni prolongar su vida útil sin necesidad.

**Pruebas:** duplicados raíz/anidados, claves escapadas equivalentes, objetos/listas vacíos, claves numéricas, null, bool, números fuera del rango seguro, UTF-8/escapes inválidos, profundidad/tamaño límite, autenticación fallida y compatibilidad por defecto. Benchmark de coste y memoria con entrada adversarial acotada. Coordinar con OFW-S13 (validación estricta DTO) sin duplicar responsabilidades.

**Solución provisional en Void:** contratos simples, validación de parámetros y campos conocidos tras decodificación, identidad exclusivamente de contexto autenticado; no prometer detectar duplicados o distinguir estructuras que el decoder ya ha colapsado. Resolver antes de habilitar contratos que necesiten estas garantías; revisar en T07.9/T11.

## WS-S03 — Resultado detallado opcional de distribución protegida (alta)

**Origen:** [canales v2.0.0](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/channels.md). `sendToChannel()` y `sendToChannels()` devuelven un entero de llamadas de transporte exitosas. Cero puede significar canal vacío, todos denegados, fallos de transporte o parada. Un consumidor persistente necesita distinguir ausencia legítima de destinatarios de fallo técnico sin inferir recepción de cliente.

**Propuesta:** evaluar API adicional compatible con las firmas actuales, resultado agregado de candidatos, autorizados, envíos aceptados, omisiones, errores y si lote pudo procesarse. Definir semántica de validación/política ausente, excepción, parada y entregas parciales, dedup por socket y unión de canales. No incluir IDs, tokens, nombres privados, payload ni trazas en diagnóstico ordinario. No introducir Outbox, SQL, acuses o reintentos de negocio en plugin; no prometer entrega exactamente una vez. Mantener métodos actuales sin ruptura.

**Pruebas:** canal vacío, autorización total/parcial/denegada, fallo validador/autorizador, fallo transporte parcial/total, parada, unión solapada, cambios de pertenencia/asociación durante callbacks, compatibilidad de retorno previo, coste de fanout y diagnóstico sin secretos.

**Solución provisional en Void:** no confundir count=0 con fallo reintentable ni con entrega confirmada; definir política de consumidor y observabilidad en T07.7, resync REST. No es requisito para comenzar ApiVoid.

## WS-S04 — Contexto explícito de autorización por envío (alta)

Origen T07.7–8: callback de autorización recibe canal, socket y claims, no evento concreto. La pertenencia al canal propio no autoriza presencia de un amigo anterior. Propuesta: API opcional junto a WS-S03 pasa contexto acotado y explícito de la llamada al autorizador; datos definidos por aplicación, no interpretados por plugin, no enviados ni almacenados/logueados; preservar firma/comportamiento actual. Sin contexto implícito global ni recursión; distinguir denegación de fallo, no prometer atomicidad BD/red. Pruebas aislamiento entre llamadas, excepción/parada, reentrancia, ausencia de contexto, compatibilidad callbacks, datos no expuestos, unión y autorización contextual. Alternativa v2.0.0 adaptador síncrono con finally, sólo provisional.

## WS-S05 — Generación de contratos AsyncAPI (posterior)

Origen T07.9: task candidata `php of generateAsyncAPI`, desde acciones registradas, DTO y metadatos explícitos de respuestas, correlación y catálogo de eventos de aplicación. AsyncAPI 3.1.0 JSON, no inferir hechos del cuerpo PHP. Reutilizar introspección DTO/OpenAPI de OFW10 cuando viable; no introducir reglas de Void en plugin. Validar contrato con parser, refs, unicidad, compatibilidad y reproducción determinista; sin secretos ni datos reales. Manual inicialmente, no bloquea integración. Delimitar responsabilidades plugin/framework en desarrollo independiente. [Plan](asyncapi-to-angular-development-plan.md).

## Gestión

Asignar identificadores WS-SNN a nuevas propuestas; mantener origen, prioridad, alcance, alternativa provisional, pruebas y estado. No trasladar reglas de Void Universe al plugin genérico. Verificar compatibilidad, pruebas de regresión, benchmarks y documentación antes de publicar. Sin cambios en repositorios ni nuevas versiones por este documento.

### Precisión T07.7–10

WS-S03 resultado candidato candidates/authorized/accepted/denied/transportFailures/authorizationFailures/aborted; retorno no prueba recepción. WS-S01–04 se abordarán como mejoras genéricas antes de integración definitiva; revisar versiones publicadas, tests/benchmarks y migración. S05 posterior. Las cinco propuestas se mantienen separadas de las 14 sugerencias OFW10.

## Estado actualizado v0.31.0

[Plugin 2.1.0](websocket-v2.1.0.md) cumple WS-S01–04; cerradas como desarrollo/publicación, no integración. WS-S05 pendiente no bloqueante. Propuestas y soluciones provisionales anteriores son históricas: usar correlación nativa, modo JSON estricto, distribución detallada y contexto explícito en integración definitiva; conservar recuperación de errores no correlacionados, autorización de negocio, límites y resync. T12 rendimiento, T13 integración/Outbox. No modificar OFW-S13 ni los 14 IDs OFW10.

## Investigación T12.7 — v0.37.0 (sin nuevo ID aprobado)

[WSPERF-10](performance/07-websocket-performance.md): investigar consumidores lentos y backpressure saliente con Ratchet/ReactPHP y APIs soportadas. Límites entrantes no acotan salida; `accepted` no es ACK ni longitud de buffer. Reproducir acumulación con cliente lento, medir bytes/heap/RSS/lag y aislar socket si viable sin perjudicar otros. Si se demuestra carencia, proponer WS-S06 independiente con pruebas de compatibilidad; no contabilizar aún ni modificar plugin. REST resync tras cierre controlado, sin descartar datos autoritativos ni fingir entrega. Cinco propuestas existentes, cuatro publicadas, S05 pendiente.
