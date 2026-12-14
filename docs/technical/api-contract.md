# T04.4 — DTO, validación, serialización y errores

**TDD 0.6.0 · 2026-12-10 · Aprobado.** Contrato transversal, no catálogo de endpoints final ni OpenAPI ejecutable. [HTTP](http-pipeline.md) · [Servicios](backend-services.md) · [Modelo](data-model.md). Fuentes OFW 9.12.1: [ODTO](https://github.com/osumionline/framework/blob/v9.12.1/src/DTO/ODTO.php), ODTOField, ORequest, OUrl, OComponent, OCore y ApiKromoak JsonResponse; revisión estática.

## Convenciones y DTO

MariaDB y variables/parámetros PHP snake_case; métodos PHP camelCase; clases PascalCase; JSON público y propiedades TS camelCase, propiedades de DTO ligadas al JSON también camelCase por mapeo de nombre de ODTO. Convención confirmada expresamente por usuario. Ejemplo destination_body_id SQL/PHP, destinationBodyId JSON/TS/DTO. Contexto interno y cabeceras pueden conservar snake_case. Código inglés, PHPDoc todos métodos, TS tipado explícito. Usar ODTO nativo y ODTOField con nullable ?string, ?int, ?float, ?bool, ?array. Atributos existentes required, requiredIf, middleware, middlewareProperty, header. Separar Request/Response por dominio; reutilizar representaciones de salida donde equivalentes; vistas pública, privada y admin separadas. Objetos de motor no son ODTO ni ORM. Nunca serializar modelo entero y filtrar después.

```php
class StartInternalTravelDTO extends ODTO {
    #[ODTOField(required: true)]
    public ?string $destinationBodyId = null;

    #[ODTOField(required: true, middleware: 'PlayerRequired', middlewareProperty: 'player_id')]
    public ?int $player_id = null;

    #[ODTOField(required: true, header: 'Idempotency-Key')]
    public ?string $idempotency_key = null;
}
```

Ejemplo conceptual. Input JSON solo `{"destinationBodyId":"216"}`. Identidad de middleware, clave cabecera. No declarar player_id interno en OpenAPI como input cliente. Nave, posición, velocidad, consumo, duración, fecha final y versión de reglas obtenidos/calculados por servidor; cliente no fija rendimiento de extracción ni parámetros autoritativos.

## Validación

Cuatro niveles: transporte (media type, tamaño, JSON, fuentes); ODTO (presencia, tipos y requiredIf); semántica (rango, longitud, formatos, enum, objetos/listas); negocio (estado/propiedad/reservas/autorización transaccional). ORequest puede convertir escalares a string, canonical int strings a int, strings a bool, OUrl mezcla fuentes; no confiar solo en DTO hidratado para contrato estricto. Validar datos originales antes de conversión, distinguir body ausente/malformado, path/query/body/header/context por origen. Rechazar colisiones incluso si mismo valor, e identidad reservada aportada por cliente. Path y query son textuales por transporte, validación según tipo lógico; JSON exige tipo nativo correcto. Rechazar campos desconocidos en comandos; diferenciar ausente/null cuando semántica distinta, no convertir vacíos a null indiscriminadamente; validar cada elemento de lista/objeto, defaults documentados; respuestas toleran campos añadidos sin cambiar los existentes. No aceptar notación científica para entero/decimal exacto. Ejemplos BIGINT id válidos "216", "9007199254740993"; inválidos 216 (número JSON), "21.6", "2e6", "-216", "000216", true, null salvo nullable. Identificador positivo, no cero; cantidades/revisiones aplican rango propio. Validadores candidatos Infrastructure/Http/Validation/{BigIntValidator,DecimalValidator,EnumValidator,DateTimeValidator,PaginationValidator,RequestValidator}. Reutilizar, no duplicar regex; negocio no en validadores genéricos.

La estrategia concreta de preservar fuente/tipo original con OFW actual está pendiente de prueba, incluidas rutas y DTO construidos antes de run. S12/S13/S14 documentan limitaciones y mejoras. No inferir errores estructurados analizando texto de getValidationErrors(). Validar presencia y null de manera explícita; evitar coerciones/errores de precisión; definir estructura de entrada según contrato de cada endpoint.

## Tipos de transporte

| Magnitud | JSON / TS | Reglas |
|---|---|---|
| INT UNSIGNED | number | Rango SQL 0..4294967295, validar campo |
| BIGINT con signo | string | Máx. 9223372036854775807, min. -9223372036854775808 si admite negativos; sin ceros iniciales |
| ID BIGINT | string | Positivo, no signo ni cero inicial, rango exacto |
| Créditos/unidades BIGINT/revisiones | string | Rango según campo, importes no negativos salvo deltas |
| DECIMAL exacto | string | Punto decimal, no miles/exponente, escala/rango por campo |
| DOUBLE | number | Finito, geometría aproximada |
| Booleano | boolean | SQL TINYINT(1) 0/1, ORM OField::BOOL, PHP bool, JSON true/false |
| VARCHAR/TEXT | string | Longitud y normalización por campo |
| DATETIME(3) UTC | string | ISO 8601 UTC YYYY-MM-DDTHH:mm:ss.SSSZ |
| DATE | string | YYYY-MM-DD, no conversión a medianoche local |
| Enum | string | Conjunto cerrado tipado PHP/TS |
| Relación ausente | null | Cuando contrato nullable |

Precisión aclarada por usuario: MariaDB BOOL/BOOLEAN son alias de TINYINT(1), no limitan solos a 0 y 1. DDL canónico TINYINT(1) NOT NULL/NULL según modelo, DEFAULT 0/1 cuando proceda, CHECK (campo IN (0,1)); nombre y comentario SQL español. No cambiar conteo de tablas/columnas; diccionarios BOOL/BOOLEAN semánticamente equivalentes. Validar mapeo PHP real. Un booleano JSON no se envía como 0/1 ni "true". 

JS max seguro 9007199254740991, BIGINT máximo ~1024 veces mayor. Ejemplo "9007199254740993" → number 9007199254740992 (pérdida), conservar string; BigInt interno para comparar/operar enteros exactos, convertir a string antes de JSON, no Number/parseInt para magnitudes exactas grandes ni orden lexicográfico de revisiones. DECIMAL exacto entrada hasta escala admitida, salida escala canónica definida por campo; rechazar exceso en vez de redondear silenciosamente. Signo negativo solo permitido, cero normalizado. Ejemplo veltrio "87.250000", astralio "42.750000", hull "475.500000", credits "158400", distanceAu 3.274891. Presentación por idioma sin perder precisión ni alterar estado; formateador exacto para grandes, no convertir a float. Duraciones ms enteras, string si BIGINT, number si acotadas como INT; nunca cambiar tipo según valor. `durationMs:"300000"` = 5 minutos. Fecha UTC `2026-12-10T18:30:00.000Z`; cycleDate `2026-12-10`, ciclo cambia 03:00 UTC, no zona local. Nombres unidad distanceLy, distanceAu, radiusKm, temperatureC, durationMs, speedAuPerSecond, gravityG, regenerationPctPerMinute. REST y WS misma convención. Precisión de cálculo y redondeos pendientes T05/T06 donde marcado.

## Respuestas satisfactorias

JSON ordinario `data` tipado + `meta` con requestId y serverTime UTC ms; meta.pagination cuando aplica. No success/status ok redundante; estados funcionales en data. Ejemplo:

```json
{
  "data": {"playerId":37,"balance":"25000","reservedCredits":"8000","availableCredits":"17000","revision":"16"},
  "meta": {"requestId":"8b28fd17-3c89-4fde-a607-895a774f6b8c","serverTime":"2026-12-10T18:42:00.347Z"}
}
```

HTTP 200 consulta/acción resuelta, 201 creación recurso/operación ya registrada (Location si procede), 202 aceptación de procesamiento diferido cuando corresponda, 204 sin cuerpo. Binarios/no-content excepciones expresas. Para extracción iniciada normalmente 201 no 202 por el mero hecho de durar. 

```json
{
  "data": {"operation":{"id":"1842","type":"extraction","status":"pending","startedAt":"2026-12-10T18:30:00.000Z","scheduledEndAt":"2026-12-10T18:33:00.000Z","revision":"1"}},
  "meta": {"requestId":"7ed71c3a-42ba-48cf-935a-4bd58e2ae905","serverTime":"2026-12-10T18:30:00.025Z"}
}
```

Estados pending, processing, completed, failed, cancelled, requires_review (semántica T03/T06; no confundir fallo técnico reintentable con resultado final). Cliente temporizador solo visual, al cero esperar confirmación WS o reconciliar REST; no entregar unilateralmente resultado ni revelar cantidad oculta de extracción antes de confirmar. No enviar claim_token, errores internos, worker, intentos; DTO admin separado. 

## Paginación y consultas

Cursor preferente para mensajes, registro de a bordo, notificaciones, bazar dinámico; página/total/filtros para tablas admin cuando interesa saltar páginas; colección completa pequeña (civilizaciones, equipamiento). Por defecto 30, máximo general 100, buscador jugador 20, primera carga mensajes y registro 30. Límites específicos prevalecen. No contar total si innecesario. Filtros/ordenación explícitos, no nombres SQL arbitrarios. Cursor opaco, vinculado a orden y filtros, validar contenido y actor; no credencial de acceso. Orden total con desempate estable según endpoint; mensajes por sequence, historial fecha/id. No garantiza snapshot inmutable si cambian claves de orden; definir consistencia por colección. Ejemplo primera #105,#104,#103; llega #106; offset 3 devuelve #103 repetido; cursor anterior a #103 devuelve #102,#101. Respuesta `data` lista y `meta.pagination:{"limit":2,"hasMore":true,"nextCursor":"..."}`. Esquema común aprobado en T04.7: cursor limit/hasMore/nextCursor nullable, página page/pageSize/totalItems (string exacto)/hasMore; meta.pagination. No fijar formato criptográfico del cursor aún.

## Revisiones y previsualizaciones

Revisión BIGINT string por entidad/representación, no global del universo; comparar valores exactos. Estado completo equivalente se aplica si recibida > local; igual/antigua descartar como duplicada/obsoleta. Parciales exigen continuidad y resync si faltan cambios, T07. REST y WS misma regla (ej. saldo rev16=25000, WS17=30000, REST16 tardío no retrocede, REST18=32000 aplica). No ordenar por hora o requestId. Bootstrap incluye revisiones independientes, corte y buffers T07. No sustituir campos de representación parcial con otra distinta solo por revisión.

Previsualización de compra/venta/equipo/ampliación, etc., devuelve condiciones esperadas relevantes (importe, revisión, versión reglas según acción). Cliente confirma esas condiciones, servidor recalcula/valida bajo transacción. Si cambiaron, conflicto y nueva confirmación; ej. 50.000→55.000 no comprar automáticamente. No tabla de cotizaciones temporales. No confiar en importe cliente ni revelar resultados ocultos. Política de revisiones y valores esperados detallada por endpoint.

## Errores

Error ordinario `error:{code,message,details}` y `meta:{requestId,serverTime}`; code estable, message inglés genérico seguro como fallback, details parámetros autorizados (tipados por error cuando proceda). No data y error juntos ni HTTP 200 para rechazo. Ejemplo:

```json
{
  "error":{"code":"INSUFFICIENT_CREDITS","message":"Insufficient available credits.","details":{"required":"50000","available":"37000"}},
  "meta":{"requestId":"8b28fd17-3c89-4fde-a607-895a774f6b8c","serverTime":"2026-12-10T18:42:00.347Z"}
}
```

HTTP 409. Angular ngx-translate usa código+parámetros para traducir/formatear, castellano inicial, euskera/inglés futuros; código desconocido fallback seguro. Servicio no conoce idioma ni HTTP. No filtrar existencia de entidad oculta/privada (404/denegación indistinguible donde proceda). Nunca SQL, trazas, rutas servidor, secretos, hashes, DB, diagnósticos worker, datos de otros ni resultado oculto. Logs/incidencias con correlación saneada. Tabla HTTP en http-pipeline.md.

Códigos candidatos: AUTHENTICATION_REQUIRED, SESSION_EXPIRED, ACCESS_DENIED, PLAYER_REQUIRED, PLAYER_SUSPENDED, GAME_CONNECTION_REQUIRED, SERVICE_READ_ONLY, SERVICE_MAINTENANCE, INSUFFICIENT_CREDITS, INVENTORY_FULL, INSUFFICIENT_GOODS, INSUFFICIENT_FUEL, OPERATION_ALREADY_ACTIVE, MARKET_STOCK_CHANGED, PRICE_CHANGED, TARGET_NOT_AVAILABLE, MISSION_EXPIRED, FRIEND_LIMIT_REACHED, REVISION_CONFLICT, IDEMPOTENCY_KEY_CONFLICT, INTERNAL_ERROR, VALIDATION_FAILED. Catálogo se ampliará por endpoint. No clase por código.

422 validación: `error.code=VALIDATION_FAILED`, message genérico; `details.fields=[{"field":"name","code":"MIN_LENGTH","parameters":{"minimum":6}},{"field":"avatarId","code":"REQUIRED"}]`. Recopilar errores de campos, rutas compuestas `items[2].quantity`; no devolver valor sensible de entrada. ODTO isValid y getValidationErrors list<string> existentes; necesitamos detalles estructurados sin analizar textos. 

## Integración OFW y serialización

Infrastructure/Http/{ApiResponse,ApiError,ApiErrorCode,ApiExceptionMapper,ApiSerializer}. Centralizar JSON encode seguro, cabeceras, HTTP status, meta, valores exactos y proyecciones explícitas. Inicialmente OStreamResponse con mecanismo JsonResponse de ApiKromoak (json_encode JSON_THROW_ON_ERROR, unicode/slashes no escapados innecesariamente, stream de memoria, rewind, cierre al fallar, Content-Type application/json, no-store, nosniff); no asumir que es memoria constante. No plantilla por respuesta ni retornar ORM. Los servicios no devuelven stream. Evaluar respuesta JSON nativa futura OFW (S10) sin parchear vendor. 

Limitaciones confirmadas por lectura: OCore::getExpectedResponseType busca plantilla y por defecto html; middleware anterior puede devolver HTML en componente stream sin plantilla. Cuerpo OStreamResponse no reemplazable en middleware. 404/405 antes de middleware normales. Normalización de middleware en fase final donde viable, validación mediante mapeo, excepciones de servicio/componente ApiExceptionMapper, frontera general para construcción DTO/routing y fallos inesperados; mecanismo exacto a probar contra versión OFW real. No afirmar que ApiResponseMiddleware resuelve todo. Nginx/PHP fuera del control de aplicación puede devolver error no JSON (502, etc.); Angular maneja fallo de transporte. Cabeceras de error y preflight también se validan. Efecto confirmado + serialización perdida se recupera mediante idempotencia, no deshacer arbitrariamente.

## Idempotencia HTTP

Idempotency-Key UUID v4 generado por Angular una vez por intención, repetir mismo valor al recuperar; acción voluntaria nueva genera clave nueva. VARCHAR(80) existente. Ámbito (cuenta jugador/admin, action_code, clave) con separación por actor. SHA-256 de representación canónica de parámetros validados, acción, versión contractual e IDs/path relevantes; orden de propiedades de objetos no importa; orden de listas se conserva cuando significativo, normalización tipada de valores; no requestId, tiempo ni secretos. Criterio exacto de canonicalización y claves duplicadas de JSON a verificar, no inferir equivalencias incorrectas. Ejemplo {goodId:12,quantity:"100"} reordenado es misma intención. Persistir resultado y efectos en una transacción. 

| Caso | Tratamiento |
|---|---|
| Nueva clave | Ejecutar con validación |
| Misma clave/huella | Recuperar resultado original autorizado |
| Misma clave/huella distinta | 409 IDEMPOTENCY_KEY_CONFLICT |
| Original en curso | Coordinar o indicar pendiente, protocolo T06 |
| Original revertida | Nuevo intento seguro |
| Sesión revocada/no autorizado | Rechazo |

Revalidar identidad/autorización actual antes de replay; consultar clave antes de precondiciones mutables alteradas por operación original. No devolver datos ya no autorizados. Meta requestId/serverTime de nueva respuesta, resultado original, revisiones impiden regresión. Retención inicial configurable **7 días desde confirmación**, no eliminar pendiente/requerida para recuperación. Expiración HTTP no sustituye claves de negocio permanentes. Si clave caducada y resultado desconocido, comprobar estado o solicitar confirmación nueva; no repetir compra automáticamente. Retención y recuperación definitivas T06/T11. No nuevas tablas.

## OpenAPI

Dos contratos versionados desde primer endpoint: openapi-game.json y openapi-admin.json en ApiVoid/public/openapi, OpenAPI 3.0.3 JSON autocontenidos, separados por ámbito, juego incluye autenticación jugador/público según contrato; generar clientes TS mediante @osumi/swagger-to-angular 1.4.0 con --name y --preserve-http-errors; no editar generados ni duplicar JSON en frontends; inicialmente manual, futuro OFW generateOpenAPI cuando validado. WS contrato propio T07, posible librería independiente. [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md). Esquemas reutilizables, no any genérico. Ejemplos de esquemas (no spec completa):

```yaml
components:
  schemas:
    BigIntId:
      type: string
      pattern: '^[1-9][0-9]{0,18}$'
      maxLength: 19
      example: '1842'
    Decimal6:
      type: string
      pattern: '^-?(0|[1-9][0-9]*)\.[0-9]{6}$'
      example: '87.250000'
    UtcDateTime:
      type: string
      format: date-time
      example: '2026-12-10T18:42:00.347Z'
    CreditAmount:
      type: string
      pattern: '^(0|[1-9][0-9]*)$'
      maxLength: 19
      example: '25000'
```

Patrones ejemplos de salida no validan por sí solos máximo BIGINT ni precisión total DECIMAL; server valida rango exacto. Entrada hasta escala según campo, UTC ms explícito además de format date-time. Versionado de OpenAPI, nullable/oneOf, operationId y generación/validación CI cerrados como diseño en T04.7; no asumir compatibilidad de ejemplos hasta probar contratos reales.

## Pruebas y decisiones pendientes

Roundtrip BIGINT > safe y fuera rango; decimal exceso; booleano string; identidad/path manipulados; campo desconocido; null/omitido; listas inválidas; fecha ms; revisiones REST/WS antiguas; cambio precio; replay JSON reordenado; conflicto misma clave; middleware/404/405/DTO antes de run; error DB saneado; extracción oculta; no serializar datos privados; códigos desconocidos y fallo no JSON. Pruebas de transporte real OFW y MariaDB, no ejecutadas. T04.5/6 endpoints concretos y T04.7 contratos OpenAPI, T06 temporal/concurrencia, T07 sync, T11 autenticación/privacidad. Los números/IDs de ejemplos no son datos de catálogo; no se han generado código, migraciones ni specs ejecutables. OFW-S10–S14 backlog independiente.

## Precisión de nombre público (T04.5.9)

Nombre de personaje mínimo 6 caracteres después de trim exterior; espacios interiores permitidos, emojis no; máximo VARCHAR(32) del modelo. Unicidad global normalizada sin distinción mayúsculas/minúsculas. Compartir validación entre alta, consulta disponibilidad, cambios voluntarios y correctivos administrativos. T11 concretará Unicode, collation, repertorio exacto y reutilización de nombres. Mensajes y detalles de denuncia admiten emojis; máximo1000 puntos de código Unicode, no UTF-16/bytes, con validación de codificación. No reutilizar validación de nombres para texto social.

## Integración T04.6.1–4

[Contratos administrativos](admin-api.md), 162 rutas aprobadas. Separar DTO de diagnóstico de juego, incluir observedAt/revisiones y distinguir desconocido de cero. Consultas sensibles auditadas, sin reconciliar. Catálogos por adaptadores cerrados, oneOf tipado por familia/acción, no tabla/columna SQL arbitraria. Borrador/rebase/publicación con revisión y ambas versiones base, token validación ligado al actor/candidato, advertencias aceptadas y revalidación, idempotencia en publicación. Autenticación sensible fuera de replay genérico. Formato definitivo de tokens T11, estados HTTP y esquemas concretos pendientes de implementación conforme a T04.7; paginación común aprobada.

## Integración v0.11.0

370 rutas (208 juego, 162 admin). SessionState incluye scope normal|sanctions_only, siguiente suspended; lista cerrada session/sanctions/logout, no elevación ni idempotencia genérica de secretos. Evidencia POST protegido con auditoría previa y sin replay del contenido. Correcciones/conciliación tipadas, tokens vinculados a condiciones y actor, revalidación; reintento de tarea 202 aceptación no finalización. Métricas DECIMAL(38,9) string, cobertura y muestra, no sustituir ausencias por cero. Estado salud degradado puede devolver 200 diagnóstico. Candidatos de rutas/status/esquemas concretar durante implementación conforme a T04.7.

## Cierre T04.7 (v0.12.0)

[T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md): contratos separados, fuente de verdad ApiVoid/public/openapi, generación por URL o archivo temporal fijado por commit/hash, no copias JSON en frontends. 1.4.0 preserva errores HTTP originales mediante opción; interpretar errores fuera de generado y exponer Retry-After por CORS cuando proceda. El menor 2xx explícito determina el tipo generado: no combinar representaciones incompatibles sin adaptación. Los 370 endpoints son catálogo aprobado, no OpenAPI ejecutable. T11 seguridad, T07 WS separado, T13 pruebas; T05 siguiente.

## Precisión técnica T06.1–5 (v0.17.0)

[T06.5](action-engine/05-claims-idempotency.md) precisa normalización tipada, UUID v4 por intención, SHA256 de acción/versión API/path/revisión/parámetros (excluir versión activa de reglas), unicidad por actor, replay autorizado antes de precondiciones mutables, efectos y resultado en mismo commit; espera acotada o conflicto temporal si en curso. Siete días desde confirmación; no retry automático de intención caducada incierta. Canonicalización exacta/detección de claves duplicadas y seguridad pendientes de prueba. [T06.1](action-engine/01-clock.md): UTC ms, tiempo efectivo/real, finalizando derivado. [T06.4](action-engine/04-transactions-causality.md): reconciliación REST hasta diez antecedentes y 500ms de presupuesto, no SLA ni cola.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.9–10](action-engine.md): retry-work administrativo I/R, datos técnicos mínimos sin token ni rng_seed, contrato exacto del RNG en referencia. Idempotencia HTTP permanece 7d; canonicalización/JSON duplicado y replay de intenciones con rotación pendientes de implementación.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.2](realtime/02-message-protocol.md): action/data con protocolVersion y requestId dentro de data; type=response data XOR error/meta, type=event schemaVersion/eventId opaco/subject/effectiveAt/data/meta. Tipos exactos REST compartidos. Errores nativos plugin sin correlación, normalizar y recuperar; validación original limitada, WS-S01/02 pendientes. T07.6–9 cierra catálogo, sync y documento descriptivo.

## Precisión T08.6–10 (v0.23.0)

[T08.6–7](frontend.md): meta.serverTime al preparar respuesta, estimación cliente no autoridad; Accept-Language para consultas localizadas, es fallback, Vary: Accept-Language en públicas cacheables, privadas no-store; Content-Language según contenido real, detallar fallback parcial. IDs/códigos/cantidades invariantes, proyecciones localizadas no equivalentes por mera igualdad de revisión. No campos físicos ni endpoints nuevos.

## Precisiones T11.7–9 (v0.33.0)

Denegación por defecto por método/ruta y autorización de campos; recuperar idempotencia solo bajo autorización actual, sin reejecutar efectos ni devolver proyecciones ya no visibles. No exigir saldo previo para recuperar una compra confirmada. 401/403/404/409/422/503 según catálogo, no revelar recurso ajeno. `SortDirection::Ascending` y `SortDirection::Descending` nativos PHP8.6 en backend; mapear entrada contractual a enum y luego `ASC`/`DESC` mediante match; columna/operador desde registro cerrado, valores parametrizados, sin cambiar JSON/TS ni introducir polyfill. [Manual PHP](https://www.php.net/manual/es/enum.sortdirection.php). JSON original estricto, tipos/duplicados/origen antes de ODTO, sin regex para duplicados; limits T11.8. Añadir a estado público campos candidatos aprobados minimumGameClientBuild, recommendedGameClientBuild, minimumAdminClientBuild, enteros crecientes independientes de TDD; X-Void-Client-Build en peticiones privadas según ámbito y CORS. No autenticación por build; política de transición T14. Sin nuevos endpoints. [T11.7](security/07-authorization.md) · [T11.8](security/08-http-browser-security.md).


## Cierre T11.10–12 (v0.34.0)
Añadir cabecera `X-Void-Expected-Session-Id` (BIGINT string canónico, no secreto) a contratos privados autenticados con sesión conocida; discrepancia rechaza y exige revalidación, código HTTP 409 SESSION_CONTEXT_CHANGED (T13.9 aprobado). GET session bootstrap/login/flujos sin sesión no requieren ID previo; no mutaciones con excepción implícita. 429 RATE_LIMIT_EXCEEDED + Retry-After si determinable + no-store; error técnico si cuota obligatoria no verificable. Replay sujeto a autorización/retención actuales, no devolver datos vencidos. POST /auth/account/close AUTH normal, `{currentPassword,confirmClosure:true}`, 204, sin cuerpo de salida ni almacenamiento genérico de respuesta/secreto. Retirada definitiva y scopes T11.11. Términos versionados/aceptación futura pendiente T15 sin cambios actuales de registro. [Cierre](security/12-validation-closure.md).

## Precisión T12.4 — v0.36.0

[REST rendimiento](performance/04-rest-performance.md): proyecciones tipadas explícitas, no serializar modelo entero, agrupación de consultas y lotes candidatos100 IDs internos, límites contractuales vigentes. `limit+1` sólo donde no se exige contador exacto; conservar orden/desempate/cursor y autorización. Objetivos JSON antes de compresión: estado2KiB, resumen5KiB, listado50KiB, bootstrap100KiB, región250KiB; orientativos, no límites nuevos ni truncamiento. Compresión proxy T14 sólo clases apropiadas, excluir secretos y revisar mezcla con input controlado. Sin endpoint múltiple ni GraphQL; bootstrap T07/T08 intacto. Instrumentación saneada sin contenido ni parámetros.



## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../consolidation/06-engine-consistency.md): objeto canónico de intención SHA256 `{contract,action,path,query,body}`, tipos originales antes normalizar, duplicados incluso escapes, defaults explícitos, BIGINT/decimal escala. No aplicar prohibición de float canónico indiscriminadamente a DTO físicos válidos; representación específica pendiente. Replay reautoriza sin revalidar efectos consumidos; no cambiar rutas existentes. [Registro](../consolidation/07-engine-registry.md).

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

[T13.5 aprobado](testing/05-rest-contracts.md): 24 RESTINT previstos, 210 Game +168 Admin. Contratos reales progresivos, comparación rutas/políticas, JSON estricto antes de coerción, huella y replay autorizado, tipos/proyecciones, errores, 2xx, generación reproducible y versiones. Sin ejecución de API o Angular ni cambio de contratos. T13.6 siguiente.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.9](testing/09-security-privacy-abuse.md). Discrepancia de X-Void-Expected-Session-Id con sesión autenticada del ámbito: HTTP 409 SESSION_CONTEXT_CHANGED antes de efectos/entrega, sin datos de nueva identidad; limpiar contexto anterior, invalidar generaciones, consultar sesión sin ID anterior; no replay ni logout de sesión nueva. Bootstrap/login/flujos sin sesión no requieren valor previo, excepciones explícitas, no bypass en comandos.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](implementation/04-legal-terms.md) añade POST /auth/terms/accept AUTH normal/N, amplía register y SessionState/public status, detalle admin existente. Boolean true nativo, versión/idioma/hash exactos, fecha UTC servidor, no replay genérico ni cambio de fecha al repetir. 403 TERMS_ACCEPTANCE_REQUIRED, 409 TERMS_VERSION_CHANGED, 422 TERMS_DOCUMENT_INVALID; fallo técnico 503. Actualizar contratos y clientes al implementar, no duplicar JSON. FT-03/06 parser y canonicalización pendientes antes de uso. 379 REST de diseño, no ejecutables.
