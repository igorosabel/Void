# Sugerencias para Osumi Framework 10

**Documento independiente de propuestas · 10 de diciembre de 2026 · Origen: diseño técnico de Void Universe, T03.**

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

**Origen:** ~206 tablas. OCore::load() del tag revisado no escanea Model de forma plana; probar autoload, namespaces y resolución de nombres de tabla (incluidas PK compartidas/compuestas). Si herramientas auxiliares `build`/`generate` solo recorren carpeta plana, valorar descubrimiento recursivo compatible, orden determinista, sin incluir archivos arbitrarios; ApiVoid no depende de esas tareas. Atributo de nombre de tabla explícito si necesario y no existente. Tests dos subdirectorios, nombre de clase repetido en namespaces distintos, mapeo correcto, autocarga CLI/FPM, evitar colisiones de cachés de metadata. No es requisito cambiar OCore si funciona con autoloader actual.

## OFW-S06 — Metadatos de esquema, comentarios y restricciones (media)

**Origen:** todas las tablas y columnas comentadas en castellano, índices y FK compuestas. Si se amplía generador SQL, valorar atributo de comentario de tabla, comentarios de campos/timestamps y metadatos índices/constraints (FK y CHECK) con escaping seguro y nombres estables. No sustituir migraciones SQL de ApiVoid ni intentar construir un ORM de migraciones completo de inicio. Tests round-trip de comentarios UTF-8 y comillas, tipos y restricciones, preservación de compatibilidad. Opción de inspección/validación esquema vs modelo para detectar desajustes sin modificar esquema. Sugerencia de utilidad general, no bloqueo de juego.

## OFW-S07 — Reloj, workers y ciclo de vida de conexiones (media)

**Origen:** procesos CLI persistentes independientes, distintas del ciclo HTTP de OCore::run(). Revisar si ya existen mecanismos de reconexión, cierre ordenado, reinicio de contexto de petición, límites de memoria/cache y salud de conexión. Si falta, exponer utilidades genéricas de ciclo de vida de ODB y reloj/tiempo monotónico para duración de ejecución; no usar monotónico como fecha UTC persistida. Evitar reconectar en mitad de una transacción como si hubiera continuado. Tests de caída, recuperación fuera de transacción, rollback, reutilización en CLI, estabilidad memoria. El worker, los leases, las reglas de concurrencia y el Outbox de Void siguen siendo dominio de aplicación. Coordinar con plugin WebSocket 2.x y futuro soporte nativo, no trasladar reglas del juego al core.

## Propuesta de priorización y relación con roadmap OFW

| Orden candidato | Sugerencia | Motivo |
|---|---|---|
| 1 | S01 | Necesidad concreta de precisión, cambio opt-in y generalizable. |
| 2 | S02 | Tipos y round-trip imprescindibles antes de generar muchos modelos. |
| 3 | S03/S04 | Restricciones y atomicidad; primero verificar capacidades existentes. |
| 4 | S05/S06 | Organización y herramientas, no bloquean migraciones SQL manuales. |
| 5 | S07 | Validar con pruebas de procesos persistentes. |

No asignar sin acuerdo a 10.0, 10.1, 10.2 o 10.3. El roadmap OFW independiente se conserva (MCP, OpenAPI/sitemap/robots/OMetadata, WebSockets según planificación previa); evaluar qué merece entrar en la base de 10 y qué puede esperar. No hacer breaking changes por Void, no forzar dependencias Composer. Comenzar ApiVoid con versión compatible realmente disponible y probar migración. Cada propuesta debe pasar revisión de código OFW, diseño API, tests regresión/integración, benchmarks y documentación antes de publicarse; cerrar o descartar si la rama actual ya resuelve la necesidad. Mantener este documento como backlog independiente y enlazar decisiones de OFW cuando se acuerden.
