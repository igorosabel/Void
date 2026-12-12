# Sugerencias para osumionline/plugin-websocket

**Origen:** Void Universe, T07.2 y T07.5 · 12 de diciembre de 2026. **Referencia:** tag v2.0.0. Backlog independiente, no cambios implementados ni versión de publicación comprometida. Integrado en TDD v0.20.0. Revisar la versión disponible antes de abordar cada propuesta.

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

## WS-S03 — Resultado detallado opcional de distribución protegida (evaluar T07.7)

**Origen:** [canales v2.0.0](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/channels.md). `sendToChannel()` y `sendToChannels()` devuelven un entero de llamadas de transporte exitosas. Cero puede significar canal vacío, todos denegados, fallos de transporte o parada. Un consumidor persistente necesita distinguir ausencia legítima de destinatarios de fallo técnico sin inferir recepción de cliente.

**Propuesta:** evaluar API adicional compatible con las firmas actuales, resultado agregado de candidatos, autorizados, envíos aceptados, omisiones, errores y si lote pudo procesarse. Definir semántica de validación/política ausente, excepción, parada y entregas parciales, dedup por socket y unión de canales. No incluir IDs, tokens, nombres privados, payload ni trazas en diagnóstico ordinario. No introducir Outbox, SQL, acuses o reintentos de negocio en plugin; no prometer entrega exactamente una vez. Mantener métodos actuales sin ruptura.

**Pruebas:** canal vacío, autorización total/parcial/denegada, fallo validador/autorizador, fallo transporte parcial/total, parada, unión solapada, cambios de pertenencia/asociación durante callbacks, compatibilidad de retorno previo, coste de fanout y diagnóstico sin secretos.

**Solución provisional en Void:** no confundir count=0 con fallo reintentable ni con entrega confirmada; definir política de consumidor y observabilidad en T07.7, resync REST. No es requisito para comenzar ApiVoid.

## Gestión

Asignar identificadores WS-SNN a nuevas propuestas; mantener origen, prioridad, alcance, alternativa provisional, pruebas y estado. No trasladar reglas de Void Universe al plugin genérico. Verificar compatibilidad, pruebas de regresión, benchmarks y documentación antes de publicar. Sin cambios en repositorios ni nuevas versiones por este documento.
