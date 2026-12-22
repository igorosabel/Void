# Sugerencias para Osumi Framework 10

**Documento independiente de propuestas · 10 de diciembre de 2026 · Origen: diseño técnico de Void Universe, T03 y T04.1–4 · TDD 0.6.0.**

[Modelo de datos](data-model.md) · [Integridad](schema-integrity.md) · [Migraciones](database-migrations.md)

Objetivo: resolver capacidades generales del framework, cuando aporten valor a cualquier aplicación, antes de introducir soluciones particulares en ApiVoid. Son sugerencias para el desarrollo independiente de OFW 10, no cambios ya aprobados del framework ni compromisos de release. Base revisada: [OModel.php v9.12.1](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/OModel.php), [OField.php](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/OField.php), [OCore.php](https://github.com/osumionline/framework/blob/v9.12.1/src/Core/OCore.php). Contrastar nuevamente con la rama real de OFW 10 antes de implementar: la revisión es estática de 9.12.1, no auditoría de la última rama ni prueba de ejecución. Mantener compatibilidad con aplicaciones OFW existentes, PHPDoc completo, tests y benchmarks; evitar dependencias de reglas de Void Universe en el core.

## OFW-S01 — Precisión configurable de timestamps automáticos (prioridad alta)

**Propuesta expresa del usuario:** introducir una opción en OConfig para guardar created_at y updated_at con precisión de milisegundos. Actualmente `OModel::save()` en v9.12.1 utiliza `date('Y-m-d H:i:s')`, por lo que un DATETIME(3) recibe segundos completos. `date()` con timestamp entero no basta para generar fracciones reales.

### Diseño candidato

- OConfig `ormTimestampPrecision` (nombre provisional), entero 0..6; por defecto 0, preservando comportamiento actual. Valor 3 para milisegundos. Alternativa más simple a evaluar: booleano `ormTimestampsWithMilliseconds`, default false. Preferencia por precisión numérica si no complica API.
- `OCreatedAt` y `OUpdatedAt`: misma precisión para altas y actualizaciones; considerar override por modelo/atributo solo si existe necesidad real de esquemas mixtos. ODeletedAt y campos DATETIME ordinarios requieren decisión explícita, no cambiar silenciosamente sus formatos. En alta obtener un instante común para ambos timestamps.
- `DateTimeImmutable` con timezone configurada (UTC en ApiVoid) y microsegundos reales; truncar fracción al número elegido de dígitos de forma determinista; precisión 3 produce `2026-12-10 10:34:12.347`, precisión 0 conserva `2026-12-10 10:34:12`. No cambiar a epoch entero en BD: se mantiene DATETIME(3), no se confunde precisión de fecha con duración en ms.
- Integrar precisión en mapeo/hidratación, validación, SQL generado si se usa y metadata de esquema. No alterar columnas existentes automáticamente: migración explícita de cada aplicación. Compatibilidad con SQLite/otros drivers si soportados, errores claros cuando no puedan conservar precisión.
- `updated_at` sigue indicando modificación, no versión optimista ni instante efectivo del juego. Dos modificaciones pueden compartir milisegundo; las revisiones son independientes.
- Posible reloj inyectable/abstracción interna reutilizable para ORM y tests, sin convertir reloj del juego en dependencia del framework. No modificar OCore timezone global arbitrariamente; respetar OConfig.

**Pruebas de aceptación:** default 0 conserva tests previos y esquema; configuración 3 produce exactamente tres dígitos; fixture de instante fijo `.347891` → `.347`; alta igualdad created/updated, update mantiene created, updated refleja instante nuevo, round-trip MariaDB DATETIME(3), fecha límite de segundo/día, timezone, nullable cuando proceda, no redondeo accidental al segundo siguiente; precisión inválida se rechaza; schema generator si aplica. Benchmark save()/metadata para confirmar impacto. En ApiVoid usar configuración 3 si la mejora existe y ha sido validada; mientras tanto evaluar persistencia explícita de fechas efectivas, no parches dispersos.

## OFW-S02 — Tipos SQL y mapeo ORM (alta)

**Origen:** T03 requiere BIGINT, DECIMAL exacto, JSON, DOUBLE, TINYINT/SMALLINT, UNSIGNED y fechas fraccionales. 9.12.1 dispone de NUMBER, BIGINT, TEXT, LONGTEXT, DECIMAL, BOOL, DATE, DATETIME, FLOAT; no asumir que cubre todas las variantes SQL nativamente. TEXT SQL vs OField::TEXT (VARCHAR) también merece comprobación.

Propuestas: ampliar atributos de OField/OPK con metadatos de tipo, signación, precisión/escala y longitud cuando aplicables, sin cambiar defaults existentes; soporte DOUBLE y enteros estrechos; JSON con política explícita de representación PHP (string validado o estructuras tipadas, no conversión silenciosa) y error de codificación; TEXT de longitud variable sin confundir VARCHAR; soporte CHAR si útil. DECIMAL conservar string/precisión, BIGINT respetar rango PHP/driver, error de overflow claro; API no asumir que JS number representa BIGINT. No obligar a todo driver a soportar todas las opciones. Mantener coherencia entre validación/reflection, parámetros PDO, hidratación, SQL de schema cuando disponible. Tests de round-trip para límites, ceros, NULL, tipos negativos vs unsigned, escala, JSON inválido, double, timestamp, compatibilidad modelos existentes. Evaluar primero funcionalidades ya disponibles en OFW10; no duplicarlas.

## OFW-S03 — Columnas generadas y campos de solo lectura (alta/media)

**Origen:** unicidad condicional, dimensiones normalizadas, claves de consulta. MariaDB calcula determinadas columnas, ORM no debe intentar INSERT/UPDATE sobre ellas. Posible atributo `OField(readonly: true)` o `generated: true` (nombres candidatos); distinguir readonly PHP, campo generado DB y propiedad inmutable después de alta. Incluir en SELECT/hidratación si declarado, excluir de escritura, defaults y validación de entrada obligatoria; actualizar tras save si el contrato requiere valor generado. La expresión DDL queda en SQL de aplicación, no ejecutar expresiones arbitrarias desde input. Tests insert/update, refresh, ausencia de columna writable, nullable y PK no generada por error, compatibilidad. Si no hace falta exponer columna auxiliar a PHP, permitir omitirla del modelo. No cambiar comportamiento de campos normales.

## OFW-S04 — Transacciones compartidas y bloqueo explícito (alta)

**Origen:** una operación de juego afecta inventario, cartera, estadísticas, auditoría y Outbox dentro de la misma transacción. Revisar API de ODB/ODBContainer y uso de conexión por ORM antes de añadir nada: no afirmar ausencia de capacidad existente. Propuesta si falta: helper `transaction(callable)` que comparte conexión, commit solo por coordinador, rollback al lanzar excepción, política explícita de nesting (participación o savepoint, nunca commit prematuro), `inTransaction`, acceso tipado a SQL parametrizado y consultas de bloqueo FOR UPDATE. Diferenciar error de negocio/technical; retry deadlock opt-in solo si callback seguro e idempotente, no repetir efectos externos. Sin lógica de reservas, Outbox, combate o reglas particulares en OFW. Tests múltiples modelos/servicios en mismo rollback, excepción, nesting, aislamiento conexión, lock real con dos conexiones MariaDB, reintento controlado, callback sin commit parcial. Mantener rendimiento de save() y consultas ordinarias.

## OFW-S05 — Mapeo de modelos y subdirectorios (media)

**Origen:** ~206 tablas. OCore::load() del tag revisado no escanea Model de forma plana; probar autoload, namespaces y resolución de nombres de tabla (incluidas PK compartidas/compuestas). Si herramientas auxiliares `build`/`generate` solo recorren carpeta plana, valorar descubrimiento recursivo compatible, orden determinista, sin incluir archivos arbitrarios; ApiVoid no depende de esas tareas. Atributo de nombre de tabla explícito si necesario y no existente. T04.1–2: getTableName() deriva snake_case singular; se detectan llamadas self::getTableName() que podrían no respetar la sobrescritura. Probar todos caminos de consulta, count, insert, update, delete y relaciones; si necesario usar metadato explícito coherente y late static binding. No asumir override suficiente. Tests dos subdirectorios, nombre de clase repetido en namespaces distintos, mapeo correcto, autocarga CLI/FPM, evitar colisiones de cachés de metadata. No es requisito cambiar OCore si funciona con autoloader actual.

## OFW-S06 — Metadatos de esquema, comentarios y restricciones (media)

**Origen:** todas las tablas y columnas comentadas en castellano, índices y FK compuestas. Si se amplía generador SQL, valorar atributo de comentario de tabla, comentarios de campos/timestamps y metadatos índices/constraints (FK y CHECK) con escaping seguro y nombres estables. No sustituir migraciones SQL de ApiVoid ni intentar construir un ORM de migraciones completo de inicio. Tests round-trip de comentarios UTF-8 y comillas, tipos y restricciones, preservación de compatibilidad. Opción de inspección/validación esquema vs modelo para detectar desajustes sin modificar esquema. Sugerencia de utilidad general, no bloqueo de juego.

## OFW-S07 — Reloj, workers y ciclo de vida de conexiones (media)

**Origen:** procesos CLI persistentes independientes, distintas del ciclo HTTP de OCore::run(). Revisar si ya existen mecanismos de reconexión, cierre ordenado, reinicio de contexto de petición, límites de memoria/cache y salud de conexión. Si falta, exponer utilidades genéricas de ciclo de vida de ODB y reloj/tiempo monotónico para duración de ejecución; no usar monotónico como fecha UTC persistida. Evitar reconectar en mitad de una transacción como si hubiera continuado. Tests de caída, recuperación fuera de transacción, rollback, reutilización en CLI, estabilidad memoria. El worker, los leases, las reglas de concurrencia y el Outbox de Void siguen siendo dominio de aplicación. Coordinar con plugin WebSocket 2.x y futuro soporte nativo, no trasladar reglas del juego al core.

## OFW-S08 — Descubrimiento recursivo de rutas (media)

**Propuesta expresa del usuario en T04.1:** permitir organizar src/Routes en subdirectorios. OCore::load en 9.12.1 usa scandir y archivos PHP de primer nivel. Evaluar carga recursiva explícita, orden determinista compatible con precedencias actuales (incluidos archivos planos), detección clara de duplicados/conflictos de rutas, no recorrer symlinks o incluir archivos ajenos sin política definida. Conservar configuración de directorio y convenciones actuales. Tests rutas planas antiguas sin cambios, dos niveles, orden estable Linux/Windows, conflictos y middleware heredados, rendimiento del arranque. ApiVoid mantiene rutas planas mientras no esté publicada y validada la mejora.

## OFW-S09 — Identidad completa de servicios inyectados (alta/media)

**Origen T04.1–2:** inject() de 9.12.1 usa nombre corto de clase sin Service como clave de contenedor, por lo que clases RepairService en namespaces distintos colisionan. Propuesta: usar FQCN canónico de Reflection como identidad de instancia, preservar APIs anteriores que consulten por nombre corto mediante estrategia compatible y error claro si ambiguo. No introducir otro contenedor ni cambiar a DI automática de constructor como requisito. Usuario confirma patrón atributo privado nullable null + inject en constructor de cada consumidor, incluidos servicios. Tests dos FQCN con mismo nombre corto, inyectar repetidamente misma clase, dependencias transitivas acíclicas, compatibilidad de acceso legacy, CLI/FPM y ciclos detectables. ApiVoid usa nombres inequívocos hasta validar.

## OFW-S10 — Respuestas JSON y personalización global de errores HTTP (alta)

**Origen T04.3–4:** OCore v9.12.1 determina tipo esperado por plantilla (default HTML), genera 404/405 antes de middleware ordinario y errores middleware mediante templates; OStreamResponse impide sustituir su cuerpo en fases posteriores. ApiKromoak JsonResponse usa stream de memoria para JSON completo. Valorar respuesta JSON nativa no dependiente de plantilla/stream, tipo explícito de endpoint y frontera de errores configurable también para routing, DTO y excepciones previas a run. Mantener status y cabeceras, integración con middleware, preservar streaming real y APIs existentes; no convertir todos errores a 200, no exponer detalles internos. Tests 200/201/204, 400/401/403/404/405/422/500, Allow/WWW-Authenticate cuando corresponda, error de DTO antes de run, error middleware, excepción inesperada, JSON UTF-8/escape, error de codificación, headers y streaming sin regresión, compatibilidad HTML/XML. Sin prometer que intercepta fallos externos Nginx/PHP. No imponer envelope específico de Void al framework.

## OFW-S11 — CORS configurable (media)

**Origen T04.3:** opción general de 9.12.1 emite Access-Control-Allow-Origin: *. Evaluar configuración de orígenes permitidos por entorno, métodos/cabeceras, preflight OPTIONS, expose headers, max-age y credenciales con combinaciones válidas (no wildcard con credenciales), Vary: Origin cuando refleja origen. No usar CORS como autenticación; configuración segura y compatible con aplicaciones existentes. Tests orígenes válidos/no válidos/ausentes, preflight, error 404/401, cabeceras personalizadas Idempotency-Key/X-Request-ID, credenciales y wildcard rechazado cuando incompatible, no doble cabecera con proxy. ApiVoid definirá política en T11.

## OFW-S12 — JSON malformado según Content-Type (alta)

**Origen T04.3–4:** OUrl::setCheckUrl intenta decodificar raw body y puede ignorar JsonException porque no todo body es JSON. Propuesta: si media type declara JSON (incluidos tipos +json aplicables), distinguir cuerpo vacío, JSON válido y malformado; error 400 configurable, preservar otros formatos y límites. No convertir JSON malformado en petición sin parámetros; definir top-level permitido por contrato. Tests JSON truncado, UTF-8 inválido, vacío, null, objeto/array, no JSON, multipart, tamaño, formato desconocido, no double parsing innecesario. Mantener compatibilidad mediante opción si necesario.

## OFW-S13 — Fuentes explícitas y validación estricta opcional de DTO (alta)

**Origen T04.4:** OUrl mezcla fuentes y ODTO/ORequest realizan coerciones (getParamString convierte escalares, getParamInt acepta cadenas, getParamBool convierte). ODTOField ya tiene middleware/middlewareProperty y header. Valorar origen explícito path/query/body para cada campo, conservar tipo original y presencia, detectar colisiones y campos desconocidos según política, modo estricto opt-in sin romper DTO actuales. Path/query son textuales por naturaleza, diferenciar coerción legítima de tipo JSON incorrecto. Alias de nombre de campo solo si aporta valor. Proteger identidad de middleware contra input cliente. Diferenciar null/omitido/vacío, listas y objetos compuestos, claves duplicadas de JSON si procede. Tests body string vs number/boolean, BIGINT fuera del rango seguro, fuentes conflictivas, path int textual válido, header y context sin fallback, requiredIf, nullable y arrays, regresión DTO y benchmark de metadata. No asumir API nueva hasta revisar OFW10.

## OFW-S14 — Errores estructurados de validación (alta/media)

**Origen T04.4:** ODTO::getValidationErrors() devuelve list<string>. Valorar acceso estructurado adicional a código, campo/ruta y parámetros (required, invalid_type, etc.), conservar método anterior por compatibilidad y no deducir códigos mediante parseo de texto. Posibilidad de agregación de errores en DTO compuestos, no exponer valores sensibles. Permitir a aplicación mapear HTTP/idioma sin convertir framework en traductor de reglas de negocio. Tests múltiples campos, requiredIf, header/middleware, lista anidada, códigos estables, mensaje legacy, sin secretos, regresión y benchmark. ApiVoid mantiene código de error funcional propio.

## OFW-S15 — Control explícito de la caché de resultados del ORM (alta)

**Origen T12.4, aprobado por usuario.** Revisión estática de [OModel v9.12.1](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/OModel.php) y [10.x-dev](https://github.com/osumionline/framework/blob/10.x-dev/src/ORM/OModel.php) (blob 41d25c0f0579e18d1d446fc5a8f8c351a8767f59). `where()`/`all()` almacenan filas en `results_cache` estática, hit vuelve a hidratar; `findOne()` delega en where. `clearResultsCache()` protegido, persistencia ORM invalida localmente; SQL PDO directo, cambios de otros procesos y rollback no necesariamente invalidan. Riesgo de lectura obsoleta y crecimiento en CLI/WS, incluso dentro de FPM si se mezcla PDO y ORM. No fallo reproducido todavía.

Propuesta: opción global en OConfig candidata `ormResultsCacheEnabled` que al desactivar suprima lectura y escritura de resultados, no metadatos/Reflection; invalidación pública explícita y valorar lectura fresca por consulta. Preservar comportamiento por defecto de aplicaciones existentes salvo acuerdo explícito de migración. Precisar alcance por conexión/modelo/contexto, transacciones (incluido rollback), límites y ciclo de vida; no prometer invalidación entre procesos por limpiar una variable estática. Evitar exponer resultados privados, parámetros y conexiones. ApiVoid comenzará con resultados desactivados; antes de disponer de mejora validada, SQL directo en lecturas mutables autoritativas, sin editar vendor ni acceder a propiedades protegidas con Reflection. Verificar también caminos indirectos de relaciones y autorización.

Aceptación: dos consultas desactivadas llegan a BD; escritura PDO y desde conexión/proceso independiente seguida de lectura fresca; rollback no conserva cambios revertidos en caché; prueba CLI prolongada sin crecimiento por resultados; metadatos conservados, compatibilidad del modo legacy, límites y benchmarks con caché activa/desactiva; verificar cambios de configuración sin reutilizar entradas obsoletas. Revisión e implementación independiente OFW, no en Void.

## OFW-S16 — Instrumentación opcional del acceso a base de datos (media)

**Origen T12.4, aprobado por usuario.** [ODB](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/ODB.php) devuelve PDO en getInstance; ORM usa PDO directamente y `ODB::query()` no abarca todos los caminos. [ODBContainer](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/ODBContainer.php) reutiliza conexión por configuración. Propuesta de observer genérico (`QueryObserverInterface::onQuery(QueryMeasurement $measurement): void`, nombres candidatos), duración monotónica, clase de operación, resultado técnico e identificador estable cuando disponible; no valores SQL ni cuerpos/secretos. Cobertura de prepare/execute, query, exec, errores, ORM y SQL directo en capa apropiada, sin doble conteo de prepare y execute ni de fases inclusivas. Definir qué mide (ejecución, fetch, transacción), cuándo cuenta intentos fallidos y cómo separar operaciones de control. No confundir tiempo de pared con CPU o tiempo de servidor SQL. Desactivado por defecto, bajo overhead, sin alterar resultado ni propagar fallo del observer al negocio, sin recursión de instrumentación. Mantener compatibilidad PDO/tipos y prepared statements nativos. No prometer mecanismo técnico concreto hasta revisar branch real.

Aceptación: conteo por petición/trabajo con sentencias conocidas, ORM y PDO misma conexión, prepare reutilizado, error prepare/execute, query/exec, ausencia de parámetros y secretos, observer fallido no altera commit/rollback, no pérdida de comportamiento PDO, reset de contexto CLI, coste medido activado/desactivado. API y benchmarks en proyecto OFW independiente. Mientras no exista, medir consultas especializadas instrumentadas de ApiVoid y declarar cobertura parcial, no presentar contador parcial como total.

## OFW-S17 — Robustez y ciclo de vida de OCache (media)

**Origen T12.5–6, aprobado por usuario.** Revisión estática de [Cache v9.12.1](https://github.com/osumionline/framework/tree/v9.12.1/src/Cache) y [Cache 10.x-dev](https://github.com/osumionline/framework/tree/10.x-dev/src/Cache): OCache blob 5a5870618a7aa2688ec83d8650facc739e25d628, OCacheContainer blob f43b1c30522d96dc962396c4a957f83cc4d3c72e. OCache guarda JSON (`expiresAt`, `value` Base64URL), TTL default siete días; `load()` retorna si loaded, comprueba expiración al cargar (`time() > expiresAt`); `save()` usa file_put_contents directo; `reload()` reinicia vista. Contenedor lista archivos al iniciar/loadItems, getItem retorna instancia listada o nueva, deleteItem requiere hasItem, save sólo añade si clave no listada. No asumir coherencia entre procesos ni escritura atómica. Casos a reproducir antes de cambiar.

Cinco subpropuestas:

1. Expiración en memoria: conservar fecha y comprobar al acceder; frontera explícita, reloj controlable en pruebas; hit/miss y nueva carga cuando proceda.
2. Sustitución atómica de archivo: temporal único en mismo directorio/sistema de archivos, escritura completa comprobada, cerrar y rename, limpiar al fallar, verificar Linux/Windows y semántica real del FS. No prometer durabilidad de datos ni locking distribuido. Proteger directorio/archivos, prevenir carreras entre escritores y lectores; fallo conserva copia válida si posible o miss.
3. Ciclo de vida y coherencia local: probar creación externa tras init, eliminación externa, nueva instancia misma clave guardada, clear con nuevas entradas, miss previo convertido en hit. Política explícita de recarga/listado y actualización de referencia en contenedor; no coherencia distribuida estricta. Definir semántica de clear/delete y errores frente a concurrencia, no extender silenciosamente garantías.
4. Claves/valores: gramática segura o transformación no ambigua a nombre de archivo, evitar traversal/separadores/nombres problemáticos, validar TTL negativo y overflow, frontera de expiración, formato/tipos realmente admitidos, tamaño acotado y lectura corrupta como miss. Compatibilidad con claves/archivos válidos existentes o migración documentada. Base64URL no cifra.
5. Limpieza acotada de expirados (`pruneExpired()` candidato), no escaneo por lectura. Verificar versión efectiva y coordinar eliminación con renovación concurrente (no basta una comprobación separada de unlink); definir mecanismo seguro y probarlo, sin prometer atomismo portable inexistente.

Aceptación: reloj y límite exacto, lectura repetida tras expiry, miss/corrupción y recuperación, dos instancias y dos procesos, interrupción durante escritura, fallo rename/espacio/permisos, limpieza temporal, actualización de misma clave, delete/clear con cambios externos, carrera renovación/purga, traversal, tamaños/TTL inválidos, compatibilidad archivos existentes y benchmark. No guardar datos personales/secretos por defecto ni usar caché para estado autoritativo. Esta mejora no bloquea la primera implantación de Void; OCache sólo candidato para representaciones regenerables, evaluar beneficio y seguridad. No se han ejecutado estas pruebas.

## Propuesta de priorización y relación con roadmap OFW

| Orden candidato | Sugerencia | Motivo                                                                      |
| --------------- | ---------- | --------------------------------------------------------------------------- |
| 1               | S01        | Necesidad concreta de precisión, cambio opt-in y generalizable.             |
| 2               | S02        | Tipos y round-trip imprescindibles antes de generar muchos modelos.         |
| 3               | S03/S04    | Restricciones y atomicidad; primero verificar capacidades existentes.       |
| 4               | S05/S06    | Organización y herramientas, no bloquean migraciones SQL manuales.          |
| 5               | S07        | Validar con pruebas de procesos persistentes.                               |
| 6               | S08/S09    | Organización, identidad de servicios y compatibilidad.                      |
| 7               | S10–S14    | Contrato HTTP robusto; priorizar según pruebas y necesidades reales de OFW. |

No asignar sin acuerdo a 10.0, 10.1, 10.2 o 10.3. El roadmap OFW independiente se conserva (MCP, OpenAPI/sitemap/robots/OMetadata, WebSockets según planificación previa); evaluar qué merece entrar en la base de 10 y qué puede esperar. No hacer breaking changes por Void, no forzar dependencias Composer. Comenzar ApiVoid con versión compatible realmente disponible y probar migración. Cada propuesta debe pasar revisión de código OFW, diseño API, tests regresión/integración, benchmarks y documentación antes de publicarse; cerrar o descartar si la rama actual ya resuelve la necesidad. Mantener este documento como backlog independiente y enlazar decisiones de OFW cuando se acuerden.

## Ampliación de priorización T12.4–6 — v0.36.0

17 propuestas acumuladas. S15 alta, especialmente para coherencia ORM/PDO y procesos persistentes de ApiVoid; S16 y S17 media, generalizables. S17 no bloquea Void. Evaluar primero funcionalidades reales de OFW10 y coordinar con S04/S07, no asignar release sin acuerdo. El usuario aprueba incorporar S15/S16 y S17 al backlog independiente; no implementadas ni validadas por este checkpoint.

## Consolidación R01.1–3 y T13 — v0.38.0

## OFW-S18 — Configuración de entorno estricta opcional (media)

Propuesta aceptada por el usuario para backlog independiente, no implementación ni requisito de release. OConfig OFW v9.12.1 carga Config.json y overlay Config_<environment>.json si existe; en su ausencia puede caer a común. Proponer un modo opt-in, p. ej. `require_environment_config: true`, que al especificar perfil no permita inicializar la aplicación si el archivo requerido falta o es inválido. Mantener comportamiento compatible por defecto y errores explícitos sin secretos. Pruebas independientes: perfil presente/válido, ausente, inválido, sin modo estricto; no cambiar config tras iniciar dependencias. Revisar OFW10 actual antes de implementar, no afirmar ausencia de función equivalente. T13.2 ApiVoid debe comprobar su propio perfil, tuple/DB efectiva y permisos incluso con S18. No usar variables de entorno por obligación. Prioridad media, no bloqueante. 18 sugerencias acumuladas; S15–17 permanecen. [T13.2](testing/02-environments-fixtures.md).

## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

18 sugerencias, sin S19. R01.6 amplía casos de aceptación existentes, no nuevas funcionalidades asumidas ni cambios de OFW:

- S04: misma PDO ORM/SQL, rollback íntegro y participación anidada sin commit prematuro, pruebas con dos conexiones reales.
- S12: claves JSON duplicadas detectadas antes de parseo destructivo, incluidas escapes Unicode equivalentes y anidadas; distinguir JSON válido/malformado y límites.
- S13: preservar tipo y fuente originales; ausente/null/valor explícito y default contractual; BIGINT/decimal sin coerción silenciosa; huella sólo tras validar. No regex ingenua ni lógica Void en framework.

Consultar [R01.6](../consolidation/06-engine-consistency.md); comprobar OFW10 antes de implementar. Sin nueva sugerencia plugin WS.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

Aclaración expresa del usuario (T13.4): OFW 10 busca mantener retrocompatibilidad sin breaking changes que obliguen a reescribir aplicaciones existentes; si hay ajustes necesarios, utilizar su sistema de migraciones. Las pruebas verifican regresiones y capacidades de la versión realmente instalada, no presuponen una reescritura. No confundir migración del framework con migraciones SQL de ApiVoid; mantener sus contratos y 18 sugerencias existentes.

## Evidencia de implementación — A1.2.D.2.1 (22/12/2026)

La implementación de ApiVoid sobre OFW 9.12.2, PHP 8.6.1 y
MariaDB 12.3.3 ha reproducido dos incompatibilidades previamente
identificadas en este documento.

### OFW-S01: precisión temporal

Los timestamps automáticos contienen segundos completos.

Valor PHP observado: 2026-12-22 16:28:44.
Valor MariaDB DATETIME(3): 2026-12-22 16:28:44.000.

La precisión de milisegundos sigue pendiente de implementación
y validación.

### OFW-S05: mapeo plural

La sobrescritura de getTableName() permite insertar, actualizar
y eliminar registros en la tabla plural orm_bank_records.

findOne(), where(), all(), count() y count() con condiciones
resuelven incorrectamente el nombre singular orm_bank_record.

Resultado real: SQLSTATE 42S02 / MariaDB 1146 en 5/5 caminos
de lectura examinados.

La organización del modelo sintético en subdirectorios y su
autoload mediante namespaces han funcionado correctamente en CLI.

### Decisión de implementación

El titular decide pausar temporalmente Void Universe y retomar
el desarrollo independiente de OFW 10.

Se revisarán las 18 propuestas existentes contra la rama real
del framework, sin crear nuevas propuestas por estas dos evidencias.

No se asignan automáticamente las 18 sugerencias a una misma
versión de OFW.

Consultar el [checkpoint de pausa](../implementation/a1-2-ofw10-pause.md)
y el [registro técnico de ApiVoid](https://github.com/igorosabel/ApiVoid/blob/main/docs/validation/a1.2-ofw10-checkpoint.md).

GDD v0.33.4 y TDD v0.52.0 permanecen sin cambios.
