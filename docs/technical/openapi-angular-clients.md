# T04.7 — OpenAPI y generación de clientes Angular

**TDD v0.12.0 · 11 de diciembre de 2026 · Aprobado como diseño.** [TDD](../technical-design.md) · [Contrato común](api-contract.md) · [HTTP](http-pipeline.md) · [Game API](game-api.md) · [Admin API](admin-api.md) · [Tecnologías](technologies.md). Cierre T04 (7/7); 208 operaciones juego/público/auth y 162 admin, 370 totales. No especificaciones ejecutables completas, ni código de producción ni pruebas de ApiVoid ejecutadas. El usuario ha publicado `@osumi/swagger-to-angular` 1.4.0 y confirmado la continuación.

## 1. Fuente de verdad, ubicación y separación

ApiVoid mantendrá dos contratos OpenAPI **3.0.3 JSON**, independientes y autocontenidos, inicialmente manuales desde el primer endpoint implementado. El usuario corrigió la propuesta de guardarlos en docs y duplicarlos en los frontends: se alojarán en `public` de ApiVoid y se consumirán por URL.

```text
ApiVoid/
├── public/
│   └── openapi/
│       ├── openapi-game.json
│       └── openapi-admin.json
├── docs/                 # documentación propia, no copia de especificaciones
├── src/Component/
├── src/DTO/
├── src/Routes/
├── src/Service/
└── tests/Contract/       # organización candidata
```

URLs previstas: `https://apivoid.osumi.es/openapi/openapi-game.json` y `https://apivoid.osumi.es/openapi/openapi-admin.json`. Servidor API en ambos: `https://apivoid.osumi.es/api/v1`; las paths empiezan en `/public`, `/auth`, `/game` para Game, y `/admin/auth`, `/admin` para Admin. No duplicar `/api/v1` en paths. Los endpoints públicos necesarios para Admin se reutilizarán explícitamente sin importar el cliente Game completo. Las especificaciones describen contratos, no contienen credenciales, secretos, seeds de producción, datos de personajes, ejemplos privados ni valores de configuración operativa interna. La exposición pública de las especificaciones Game y Admin está confirmada por el usuario en T08.3; también AsyncAPI será público. [Política pública](public-development.md). No confundir accesibilidad de la especificación con autorización de las operaciones; los middleware son obligatorios.

No conservar copias JSON en Void o VoidAdmin. Sí versionar código generado y una referencia de procedencia (versión del contrato, commit/tag exacto ApiVoid, SHA-256 de los bytes de la especificación, versión del generador y opciones utilizadas). El URL de producción es cómodo para actualizar; para reproducir una generación histórica recuperar el archivo exacto desde el commit/tag autorizado o artefacto inmutable, verificar SHA-256, generar desde temporal con `-f` y eliminarlo. La URL mutable por sí sola no garantiza reproducibilidad. No descargar automáticamente una versión distinta en cada build; la comprobación CI de regeneración usa el origen fijado. El formato del manifiesto y la automatización exacta son candidatos de implementación. No requerir que ApiVoid esté ejecutándose para compilar desde el cliente versionado.

`info.version` semántica del contrato (0.x durante desarrollo, 1.0.0 al estabilizar), independiente de `/api/v1` generación HTTP, release del software y versiones de reglas/generador procedural. Publicación de equilibrio no altera OpenAPI si no modifica el contrato. Conservar commits/tags que correspondan a contratos publicados; comprobar compatibilidad de clientes PWA antiguos en T08/T14. El catálogo de diseño completo no equivale a rutas disponibles: incorporar al JSON solo operaciones implementadas, verificadas y expuestas; los 370 endpoints son objetivo aprobado, no API desplegada.

## 2. Convenciones de especificación

- `operationId` explícito, inglés camelCase, estable, único por contrato; comprobar también colisiones tras la normalización del generador. Tags por dominio, summary/descripción y respuestas relevantes. OFW `:id` se representa como `{id}` con parámetro path requerido. Los nombres definitivos se fijan en la implementación sin perder trazabilidad con los catálogos; no deducir métodos únicamente de paths ni cambiar rutas por comodidad del generador.
- `components.schemas`, `components.parameters`, `components.responses` con `$ref` locales. No referencias externas en 1.4.0. Los esquemas comunes en ambos JSON deben ser equivalentes y comprobarse automáticamente. No introducir empaquetador ni tercer archivo compartido inicialmente.
- Representaciones de entrada y salida explícitas, no serializar ORM. No declarar contexto interno, identidad de middleware ni credenciales de reclamación como input. Comandos cerrados `additionalProperties: false` donde proceda, validación real en PHP; respuestas pueden admitir ampliaciones compatibles. Ejemplos solo ilustrativos. Campos requeridos vs omitidos vs nullable tienen semántica propia; no convertir automáticamente null a omitido. Cuidado con siblings de `$ref` y `nullable` de OpenAPI 3.0; usar construcciones válidas y comprobar con validador y fixtures. No usar `const` de JSON Schema moderno; discriminante literal con enum de un valor.
- `oneOf` para variantes mutuamente excluyentes por discriminante obligatorio; `allOf` para composición compatible, no para mezclar proyecciones privadas. Ejemplos de dominios: conocimiento de nodos, operaciones, nextStep autenticación, evidencias, sanciones, cambios de catálogo, correcciones, condiciones de logros y notificaciones. Definir variantes específicas, no `any` o un objeto de propiedades arbitrarias. `oneOf` no autoriza datos; el servidor construye exclusivamente la proyección autorizada. Game nunca contiene los esquemas administrativos privados ni secretos incluso si el cliente los ignora.
- La validación OpenAPI/TS no reemplaza validación PHP estricta, tipo/origen de JSON, rangos, autorización y comprobaciones transaccionales. DTO y componentes OFW mantienen sus propias convenciones aprobadas. Contratos REST separados del protocolo WS (T07).

## 3. Tipos reutilizables y precisión

| Esquema candidato | TS | Regla |
|---|---|---|
| IntId | number | INT UNSIGNED positivo y dentro de rango |
| BigIntId | string | BIGINT positivo, sin ceros iniciales, hasta 9223372036854775807 |
| BigIntCoordinate | string | Entero con signo, límites BIGINT |
| CreditAmount / CreditDelta | string | Entero exacto no negativo / con signo |
| Revision | string | Entero creciente, comparar numéricamente |
| Decimal6 / MetricValue | string | DECIMAL exacto según escala, métricas DECIMAL(38,9) |
| UtcDateTime | string | ISO 8601 UTC con milisegundos |
| CycleDate | string | YYYY-MM-DD, ciclo 03:00 UTC |
| DistanceAu | number | DOUBLE finito, magnitud aproximada |

Ejemplo `BigIntId`: `type: string`, `pattern: ^[1-9][0-9]{0,18}$`, `maxLength: 19`, `example: "9007199254740993"`. El patrón no verifica el máximo exacto: PHP debe comprobarlo. No `number` para BIGINT ni DECIMAL, ni conversión de fechas a Date en el código generado. BigInt y aritmética decimal exacta fuera de generado, convertir a cadena para JSON. Booleano nativo. `format: date-time` no basta para exigir UTC ms. Unidades explícitas en nombres y descripciones. Pruebas de límites y roundtrip.

## 4. Envolturas, paginación y errores

Respuesta ordinaria `data` + `meta` con `requestId`, `serverTime`, paginación cuando corresponda. Envolturas concretas por representación (OpenAPI no tiene genéricos TS); reutilizar esquemas de meta, data cuando idénticos. `ResponseMeta`, `CursorResponseMeta`, `PageResponseMeta` candidatos. Cursor: `meta.pagination` con `limit`, `hasMore`, `nextCursor` (null al acabar). Página: `page`, `pageSize`, `totalItems` (string exacto), `hasMore`. Límites generales 30 por defecto/100 máximo, excepciones de catálogo prevalecen. No inventar totales ni obligar a paginar catálogos pequeños. La interpretación exacta de cursores y revisiones conserva T04.4 y endpoints especializados.

200 consulta o acción resuelta, 201 creación confirmada, 202 aceptación de procesamiento diferido, 204 sin cuerpo. No cambiar status para adaptarse a generador. Si la operación admite 200 y 201, usar la misma representación cuando sea semánticamente correcta (por ejemplo unión discriminada de los resultados de solicitud de amistad); no inventar campos. 1.4.0 selecciona el menor 2xx explícito, o rango 2XX en su ausencia; no une respuestas diferentes ni conserva por sí solo todos los códigos de éxito. Si hay representaciones distintas, 200 y 204 mezclados, o media types incompatibles, revisar explícitamente el contrato y usar una adaptación tipada o una mejora genérica del generador antes de integrar; no ocultar la incompatibilidad. No asumir que body-only Observable incluye status/cabeceras de éxito.

Error `error:{code,message,details}` + `meta:{requestId,serverTime}`. Código estable, HTTP coherente, detalles tipados autorizados, traducción ngx-translate y fallback seguro. No registrar cuerpo privado ni secretos; tratar también HTML de proxy, fallo de red, errores no JSON y códigos desconocidos. `ApiErrorService` candidato fuera de generado: comprobar estructura en runtime, usar status, detalles, requestId y `Retry-After` cuando exista y sea accesible por CORS. Preservar el objeto original en RxJS con la opción del generador. No generar clases por código. 400/401/403/404/409/413/415/422/429/500/503 según HTTP y dominio; no confundir rechazo de negocio con 200.

## 5. Seguridad, idempotencia, revisiones y acceso

`securitySchemes` definitivos tras T11 (no anticipar JWT/cookie). Separar sesión de jugador y admin; acceso OWNER titular, ADMIN/AWRITE, PUB/AUTH/PLAYER/ACCESS/GAME/WRITE y excepciones de flujo correctivo según HTTP y catálogos. `sanctions_only` permite únicamente las rutas aprobadas de sesión/sanciones/logout. Interceptores HTTP por aplicación, no asumir que el generador configura autenticación desde `securitySchemes`. Si cookies, verificar credenciales, CORS y CSRF según T11. No secretos en environment. T07 conexión conjunta y cabeceras definitivas. Extensiones candidatas `x-void-access`, `x-void-idempotency`, `x-void-audit` para documentar y probar cobertura (no mecanismos de autorización).

`Idempotency-Key` reusable en `components.parameters`, `in: header`, required cuando I, `type: string`, `format: uuid`; validar UUID v4 en servidor. Una clave por intención confirmada, conservarla en recuperaciones de esa intención; no crear nueva por reintento ni aplicar retry indiscriminado. Revisión BIGINT esperada y condiciones de previsualización, revalidación servidor, conflicto requiere nueva revisión/confirmación si cambia contrato; no autoaceptar precio nuevo. Retención y garantías conforme T04.4/T06/T11. Errores estructurados preservados y cabeceras expuestas por CORS cuando proceda.

## 6. Cliente Angular y versión 1.4.0

Revisión estática de tag [v1.4.0](https://github.com/osumionline/swagger-to-angular/tree/v1.4.0), package.json versión 1.4.0, Node >=24, Angular 22 por defecto (`@Service()`), opción `--angular21` para Angular 21 (`@Injectable`). Void y VoidAdmin Angular 22/Node 26.15.0, no usar angular21. Usuario confirma publicación npm y pruebas del proyecto de librería. No se ha ejecutado aquí la CLI ni compilado cliente real de Void.

Instalar en ambos repos como devDependency exacta, mantener lockfile:

```bash
npm install --save-dev --save-exact @osumi/swagger-to-angular@1.4.0
```

Void:

```bash
npx swagger-to-angular -u https://apivoid.osumi.es/openapi/openapi-game.json -d src/app/generated --name game-api --preserve-http-errors
```

VoidAdmin:

```bash
npx swagger-to-angular -u https://apivoid.osumi.es/openapi/openapi-admin.json -d src/app/generated --name admin-api --preserve-http-errors
```

| Elemento | Void | VoidAdmin |
|---|---|---|
| Directorio bajo generated | game-api | admin-api |
| Archivo | game-api.service.ts | admin-api.service.ts |
| Clase | GameApiService | AdminApiService |
| Entorno | basePathGameApi | basePathAdminApi |

No editar generados manualmente. Environment selecciona base URL de cada entorno sin regenerar código. Servicios de dominio y stores Angular con signals se sitúan fuera de `generated`; componentes llaman a esos servicios, que consumen Observables tipados de los clientes; HttpClient e interceptores para transporte. No introducir dependencias de ApiVoid en `@osumi/void-ui`. Arquitectura de estado T08; política de lint de generado sin ocultar errores de contrato.

## 7. Estado de las mejoras del generador

Documento original `swagger-to-angular-mejoras-void-universe.md` enviado a conversación de librería. Dos mejoras requeridas/convenientes implementadas, tres auditorías de compatibilidad cubiertas por archivos de prueba específicos. La revisión de esta sesión confirma la presencia y finalidad de los tests, no una ejecución independiente de la suite.

| Código | Estado comprobado en tag v1.4.0 |
|---|---|
| STA-01 | CLI `--preserve-http-errors`, options propagadas, `template.ts` omite handler/imports y `methods.ts` omite catchError; conserva error original, comportamiento por defecto anterior. |
| STA-02 | CLI `--name`, validación slug lowercase ASCII, nombres independientes de servers[0].url sin cambiar URL; default anterior. |
| STA-V01 | `multiple-success-responses.test.ts`: 200/201 iguales y distintos, 200/204, 202, 204, 2XX, limitación media types. Sigue menor 2xx; no unión automática. |
| STA-V02 | `void-schema-compatibility.test.ts`: oneOf discriminadas, composición, required/optional/nullable, DTO estricto, compilación prevista. |
| STA-V03 | `void-transport-compatibility.test.ts`: BIGINT/DECIMAL/date-time strings, operationId, cabecera idempotencia, security/extensions, parámetros, determinismo; comportamiento nullable scalar query documentado. |

Fuentes: [CLI](https://github.com/osumionline/swagger-to-angular/blob/v1.4.0/bin/cli.ts), [template](https://github.com/osumionline/swagger-to-angular/blob/v1.4.0/src/generator/template.ts), [methods](https://github.com/osumionline/swagger-to-angular/blob/v1.4.0/src/generator/methods.ts), [service-info](https://github.com/osumionline/swagger-to-angular/blob/v1.4.0/src/generator/service-info.ts), [response-info](https://github.com/osumionline/swagger-to-angular/blob/v1.4.0/src/generator/response-info.ts), [tests](https://github.com/osumionline/swagger-to-angular/tree/v1.4.0/test), [README](https://github.com/osumionline/swagger-to-angular/blob/v1.4.0/README.md). Verificar fixtures reales de cada contrato conforme se implementa. No contar estas dos mejoras como nuevas sugerencias OFW (continúan 14).

## 8. REST frente a WebSocket

Decisión expresa del usuario: swagger-to-angular es REST. No ampliar su alcance a WebSocket ni forzar mensajes/acontecimientos como paths HTTP. T07 definirá contrato propio, mensajes entrantes/salientes, eventos, autenticación, correlación, suscripciones, reconexión, revisiones, recuperación REST y confirmaciones. Evaluar una librería distinta, posiblemente AsyncAPI si encaja; no se ha elegido estándar, nombre ni implementación. Reutilizar tipos REST solo si la representación es idéntica y autorizada; cambios parciales con esquemas específicos, no `Partial` indiscriminado. El protocolo definitivo y la generación de clientes WS no quedan aprobados aquí.

## 9. Distribución, compatibilidad y CI

Flujo: cambios de implementación/DTO/OpenAPI en ApiVoid, validación y pruebas de contrato, commit/release por usuario, importar contrato correspondiente desde URL (o commit exacto), verificar origen, generar, revisar diff, lint/strict/build/tests, commit frontend. Mantener API y cliente compatibles durante despliegues; evitar automatización que escriba otros repos sin revisión. Versionar resultado y lockfile. Regeneración CI desde entrada fijada en temporal, comparación byte a byte; fallar si cambia código generado o si hay referencias/operaciones/nombres inválidos. No depender de URL mutable ni de la fecha de generación. No distribuir credenciales en artefactos.

Cambios incompatibles: eliminar campo comprometido, cambiar tipo/unidad, añadir requisito de entrada, cambiar seguridad sin transición, ampliar enum cerrado que rompe consumidores exhaustivos, cambiar identificadores sin adaptación. Añadir endpoint o campo opcional suele ser compatible; respuestas deben admitir adiciones cuando corresponda, error desconocido con fallback. Evaluar compatibilidad de cada release y clientes antiguos. No prometer retrocompatibilidad universal.

Pruebas: validar OpenAPI 3.0.3 con herramienta elegida en implementación; refs locales y schemas comunes, operación y rutas OFW existentes, `:id`/`{id}`, colisiones estáticas/parametrizadas, middleware y cabeceras, status reales, 204 sin cuerpo, envelopes y límites exactos, discriminantes/null, ausencia de información privada, autenticación/CSRF/CORS T11, idempotencia y carreras T06, transporte de errores JSON/no JSON, Retry-After, generar fixtures TS strict y verificar reproducibilidad. PHPUnit/Angular/Vitest/Playwright según T13. No considerar el catálogo de diseño como validación ejecutable. No se han ejecutado pruebas de ApiVoid en este checkpoint.

## 10. Cierre y continuidad

OFW `generateOpenAPI`/OMetadata previstos para 10.2: mantener JSON manual como fuente de verdad inicial; evaluar equivalencia de futuro generador con pruebas y migrar a única fuente cuando validado, no mantener dos fuentes indefinidamente. T04 7/7, T01–T04 4/15 (26,7 % por bloques); 207 tablas, 2114 columnas, 119 reglas de cálculo, 370 endpoints y 14 sugerencias OFW sin cambios. T05 siguiente: motor de universo y generación procedural. No escribir código de producción ni generar migraciones hasta aprobar T15. Pendientes: detalles de esquemas y status de cada endpoint durante implementación, autenticación/retención T11, modo y causalidad T06, WS T07, arquitectura frontend T08, rendimiento/telemetría T12/T14 y pruebas T13, recuperación de tablas de equilibrio bloque16. No inventar datos funcionales faltantes.

## Precisión técnica T06.8–10 (v0.19.0)

Checkpoint T06 v0.19.0: 208 juego +163 admin =371 REST. Incorporar POST /admin/incidents/:incidentId/retry-work al futuro contrato administrativo, mantener rutas base y generación desde ApiVoid/public/openapi. Sin OpenAPI ejecutable generado.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.2–3](realtime.md): los 3 endpoints REST de conexión existentes se concretan; añadir schemas/headers de vinculación al futuro OpenAPI del juego, sin aumentar total371. Contrato WS separado candidato public/websocket/websocket-game.json; evaluar AsyncAPI en T07.9 antes de formato propio. No duplicar JSON en frontends ni generar código aún.

## Consolidación T07 (v0.21.0)

T07 aprueba AsyncAPI 3.1.0 JSON independiente en ApiVoid/public/websocket/asyncapi-game.json; equivalencia de DTO REST/WS y manifiesto reproducible. Dos nuevos paquetes previstos: @osumi/asyncapi-to-angular (dev), @osumi/websocket-client (runtime). [Plan](asyncapi-to-angular-development-plan.md). No cambiar contratos OpenAPI ni afirmar parser/compilación comprobados.

## Precisión T08.1–5 (v0.22.0)

[Integración T08.4](frontend/04-transport-integration.md): interceptores funcionales limitados a origen y rutas autorizadas; Idempotency-Key explícita por intención; registro acceso contrastado OpenAPI; consultas single-flight; errores preservados; generación reproducible. No nueva sugerencia de generador. WalletSummary/WalletDetail distinguen proyecciones REST/WS (T08.3).

## T11.4–6 — Ampliación de contratos (v0.32.0)

377 REST, 209 juego/168 admin. Nuevas rutas refresh juego y cinco MFA/reauth/reset colaborador, entradas login y activate admin ampliadas, perfil MFA, detalles en catálogos T04.5.1/T04.6.1. OpenAPI apiKey in cookie separado por ámbito, no secretos; interceptores Angular gestionan withCredentials/cabecera exacta, no requiere cambio swagger-to-angular1.4.0 inicialmente. Contratos publicados siguen públicos, ninguna credencial en ejemplos reales. No generación ni tests ejecutados.

## Precisión T11.7–8 (v0.33.0)

Contratos públicos sin credenciales, CORS * solo estáticos, no-cache, ejemplos sintéticos. Cookie auth por ámbito y headers X-Void-Client/X-Void-Client-Build/Idempotency-Key/proof según política; campos de estado mínimo/recomendado build. Documentar 28 rutas admin con reauth reciente sin sustituir sus políticas previas. DTO de ordenación REST sin cambio; mapear a SortDirection PHP8.6 en servidor. No nueva ruta, no modificar swagger-to-angular por esta precisión. [Seguridad](security.md).


## Cierre T11.10–12
Contratos previstos 210 juego/168 admin, +POST /auth/account/close con 204 y entrada password/confirmación; X-Void-Expected-Session-Id en privadas con sesión conocida, no credencial, bootstrap excepciones explícitas, 429/Retry-After; no auto replay de mutación. Estado admin retired y proyecciones históricas nullable según dominio; aceptación términos pendiente T15. Generación de clientes/validación estricta T13, no contratos JSON ejecutables creados.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

[T13.5 aprobado](testing/05-rest-contracts.md): 24 RESTINT previstos, 210 Game +168 Admin. Contratos reales progresivos, comparación rutas/políticas, JSON estricto antes de coerción, huella y replay autorizado, tipos/proyecciones, errores, 2xx, generación reproducible y versiones. Sin ejecución de API o Angular ni cambio de contratos. T13.6 siguiente.
