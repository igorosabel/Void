# T03 — Estrategia de migraciones SQL y modelos

**TDD v0.5.0 · 10 de diciembre de 2026 · Diseño aprobado, no implementación.**

[Modelo de datos](data-model.md) · [Integridad](schema-integrity.md) · [Sugerencias OFW](ofw-suggestions.md)

MariaDB 12.3.3, InnoDB, utf8mb4, UTC por conexión y aplicación. Migraciones SQL versionadas son fuente física de verdad, no `build`/`generate` de OFW. Separar desarrollo, pruebas y producción; universo público al publicar v1. No ejecutar datos artificiales en producción. `schema_migrations` registra código, SHA-256, estado, fechas, versión y duración. Bootstrap controlado, una ejecución concurrente, impedir alterar archivos ya aplicados, nueva migración para corregir. DDL puede confirmar implícitamente: detectar aplicación parcial, inspeccionar antes de reintentar, no marcar como aplicada tras fallo. T14 concreta despliegue y recuperación. Sin scripts ejecutables en este checkpoint.

## 1. Directorios propuestos

```
ApiVoid/
  database/
    migrations/     # 0001_...sql, secuencia estable
    seeds/          # JSON oficiales por dominio
    fixtures/       # escenarios exclusivos de pruebas
  src/Model/        # subcarpetas por dominio
  tests/
```

Seeds oficiales mediante códigos estables, no IDs fijos entre entornos, validar dependencias y referencias. Seis natales, civilizaciones, naves/componentes, recursos, instalaciones, NPC, logros, vestigios y equilibrio; falta recuperar valores exactos bloque16, no inventar. Importación no sobrescribe indiscriminadamente ediciones administrativas. Fixtures de simulaciones reproducibles y concurrencia, nunca automáticas en producción. Separar migración de esquema, importación de datos y publicación de reglas.

## 2. Orden conceptual de dependencias

1. Infraestructura y control de migraciones, cuentas administrativas básicas.
2. Catálogos fundamentales (idiomas, razas, categorías físicas, recursos).
3. Identidad, reputación y versiones de reglas/generación.
4. Universo (nodos/sistemas/conexiones/cuerpos/conocimiento).
5. Patrimonio (naves, componentes, hangares, instalaciones, bases, inventarios).
6. Motores (economía, trade, operaciones, navegación, reservas, combate).
7. Contenido/progresión (NPC, misiones, estadísticas, vestigios y logros).
8. Social, presencia, mensajes, moderación, notificaciones, Outbox.
9. Integración final (administración dependiente de negocio, relaciones cruzadas, índices y restricciones).

Es un agrupamiento conceptual, **no orden topológico comprobado**. Construir grafo FK completo antes de escribir DDL. Crear tablas y claves candidatas antes de FK dependientes, dividir ciclos (combate↔rescate, movimientos↔operaciones, actor/autoría e identidad), añadir restricciones con ALTER TABLE cuando todos los extremos existan. La instalación de fila singleton de estado global requiere versiones iniciales. No dejar FOREIGN_KEY_CHECKS deshabilitado. Probar instalación desde DB vacía y actualización incremental; comprobar errores parciales y rerun controlado. No asumir rollback global del DDL.

## 3. Modelos PHP y OFW

Propuesta de subcarpetas de `src/Model`: Identity, Race, Universe, Ship, Resource, Inventory, Economy, Trade, Operation, Navigation, Combat, Installation, Npc, Mission, Progression, Social, Notification, Realtime, Administration, Audit, System. Ejemplos `Identity/Account.php`, `Universe/UniverseNode.php`, `Ship/PlayerShip.php`, `Operation/Operation.php`, `Combat/CombatTurn.php`, `Social/PrivateMessage.php`, `Realtime/OutboxEvent.php`. Namespaces, convenciones de nombres y mapeo final T04. OCore::load() revisado en tag v9.12.1 no escanea obligatoriamente Model de forma plana; esto no certifica el autoloader de aplicación. Probar clases en subcarpetas y mapeo de tabla con alta/lectura/actualización antes de crear en masa. No usar tareas de generación del esquema. PHPDoc completo, tipado estricto, nombres inglés. PK, created_at/updated_at y COMMENT SQL obligatorios incluso en tablas técnicas; PK compartida sin auto increment. No representar columnas generadas como campos escribibles. ORM para operaciones ordinarias, SQL especializado para locks, agregados y operaciones atómicas cuando esté justificado. Preferir mejoras genéricas upstream antes de duplicar internamente.

## 4. Criterios de validación futura

- Matriz de tablas/campos/FK y tipos, índices, CHECK y columnas generadas; comentarios de todas las columnas físicas y tablas, comprobar con information_schema. Probar instalaciones reproducibles y seeds consistentes; no confundir comprobación Markdown con ejecución.
- Pruebas round-trip de tipos/precisión y timestamps, claves compartidas, transacciones, collation, orden causal, restricciones de unicidad condicional; casos de rollback, deadlock y reintento idempotente.
- Revisar versión OFW definitiva, compatibilidad plugin 2.x y autoload; no forzar Composer. Cada sugerencia del documento separado se evalúa con el proyecto OFW, sin convertirla en dependencia publicada inexistente.

## Ampliación aprobada v0.10.0

Crear game_rule_drafts tras admin_accounts, game_rule_versions y universe_generation_versions; FK a versiones/cuentas, PK, timestamps y comentarios. Añadir admin_tokens.target_email y bazaar_listings.commission_rate según diccionario. Sembrar comisión inicial 2% mediante registro de reglas; copiar al crear publicación, no default que ignore versión vigente. No existe aún BD de producción ni migraciones ejecutadas; si hubiese datos al implementar, no inventar comisión histórica. Borrador inicial vacío y publicación efectiva separadas de seeds/migraciones. No publicar reglas mediante DDL; pruebas físicas T13.

## Ampliación aprobada v0.11.0

Dos columnas de diseño, sin nuevas tablas: account_sessions.scope VARCHAR(24) NOT NULL (normal inicial, CHECK normal|sanctions_only); player_sanctions.revision BIGINT NOT NULL (inicial1). Comentarios castellano según diccionario. Migración física, defaults definitivos y tests MariaDB/ORM pendientes; no DDL ejecutado. Recuento 207 tablas/2114 columnas.

## Ampliación v0.13.0 (recuperación)

Incorporar universe_expansion_corridors tras universe_nodes; ocho campos y seis filas según [diccionario](data-model/03-universe.md). No generar DDL ni seeds hasta cerrar restricciones y geometría exacta de [T05](universe-generation.md). 208 tablas, 2122 columnas y 370 endpoints REST; se conservan los 119 IDs anteriores de cálculo. Mantener convenciones SQL y pruebas de migración.

## Alcance añadido T11.5 (v0.32.0)

Diseño pendiente de migraciones: admin_mfa_credentials (7), admin_mfa_recovery_codes (7), admin_mfa_enrollments (13), admin_sessions.reauthenticated_at (1), FK y restricciones diccionario12. PK, timestamps y comentarios SQL obligatorios, orden por dependencias, no semillas con secretos; activación principal CLI. 212 tablas y 2177 columnas. No SQL ejecutable ni migración aplicada.

## Precisión T11.9 (v0.33.0)

Incluir `event_resolution_runs.rng_seed CHAR(64) NULL` y comentario del diccionario 12 en futuro DDL. Recuentos vigentes 212/2178. No migraciones ejecutadas; migración y restauración deben preservar semillas, no inicializar por fallback ni distribuir claves reales en seeds/fixtures. Copias de DB y secretos coherentes, invalidación de credenciales restauradas T14. [Criptografía](security/09-cryptography-secrets.md).


## Cierre T11.10–12 (v0.34.0)
Diseñar security_rate_limits 8 columnas (diccionario12), UNIQUE e índice; 6 columnas existentes pasan a NULL condicionado por estado, admin retired terminal, nombres retirados reservados, preservar integridad y comentarios SQL/PK/timestamps. 213 tablas,2186 columnas,378 REST. Pruebas de nulabilidad, unicidad NULL, FK/cascadas, ORM deleted_at y purga; no DDL todavía. Aceptación/versionado términos pendiente T15, no migración provisional. Ver T11.10–12.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

[T13.4 aprobado](testing/04-database-integration.md): 20 DBINT previstos. Manifiesto independiente por hito, banco ORM/PDO y rollback, FK/constraints, DDL parcial, hashes y seeds. Grafo físico/exclusión T15/T14, no DDL ejecutado. Aclaración expresa del usuario (T13.4): OFW 10 busca mantener retrocompatibilidad sin breaking changes que obliguen a reescribir aplicaciones existentes; si hay ajustes necesarios, utilizar su sistema de migraciones. Las pruebas verifican regresiones y capacidades de la versión realmente instalada, no presuponen una reescritura. No confundir migración del framework con migraciones SQL de ApiVoid; mantener sus contratos y 18 sugerencias existentes.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.6](infrastructure/06-deployment-migrations-rollback.md). Migraciones SQL, schema_migrations, hash/exclusión/preflight y recuperación parcial; DDL implicit commit no rollback universal. No editar migración aplicada, correctiva nueva, expand-and-contract con datos persistentes, no inversión automática ni of build/generate. Con jugadores barrera técnica y drenar REST+ejecutores antes de cambios incompatibles, copia consistente, validar y reabrir explícitamente. Rollback código no rollback datos; restore último recurso con reconciliación T14.10. OFW migraciones propias separadas. T15 grafo físico FK/locks, sin nuevo DDL ni cifras.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.5](implementation/05-physical-schema.md): `database/schema/` esperado por hito, tasks candidatas migrateStatus/migrate --check/migrate/seed --check/seed/schemaCheck, OConfig/ODB, lock exclusivo por destino físico/esquema, bootstrap sólo estado esperado, DDL parcial detiene/inspecciona, no rerun ciego ni down genérico. Seeds por códigos/origen/hash y no sobrescribir admin; fixtures aislados. T15.4 añade tabla 8 y columna runtime. No SQL ejecutado, 214/2195; preservar historia y FK por vertical. Service/Task singular T04.1 prevalece; no OFW build/generate ni copias nuevas.
