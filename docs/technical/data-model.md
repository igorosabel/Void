# T03 — Modelo de datos y persistencia

**Versión técnica:** TDD 0.35.0 · 13 de diciembre de 2026  
**Estado:** partes 1–12 aprobadas (12/12); 214 tablas y 2195 columnas tras T15.4. T03 cerrado como diseño.  
**Continuidad global:** T15.1–6 aprobados; 214 tablas y 2195 columnas de diseño (+1 tabla/+9 columnas en T15.4). [Punto de reanudación](../continuity.md).
**Alcance:** especificación de diseño; no migraciones, modelos PHP ni código de producción.

[Volver al TDD](../technical-design.md) · [Arquitectura T01](architecture.md) · [Tecnologías T02](technologies.md) · [GDD](../void-universe-gdd.md) · [Continuidad](../continuity.md)

## 1. Organización y estado

| Parte | Documento | Tablas | Estado |
|---|---|---:|---|
| 1 | Fundamentos y convenciones (este documento) | 0 | Aprobada |
| 2 | [Cuentas, personajes y civilizaciones](data-model/02-identity.md) | 15 | Aprobada; ampliación T15.4 |
| 3 | [Universo y exploración](data-model/03-universe.md) | 15 | Aprobada; una ampliación T05.2 |
| 4 | [Naves y equipamiento](data-model/04-ships.md) | 24 | Aprobada |
| 5 | [Recursos e inventarios](data-model/05-inventory.md) | 20 | Aprobada |
| 6 | [Economía y comercio](data-model/06-economy.md) | 17 | Aprobada |
| 7 | [Tiempo, navegación y operaciones](data-model/07-operations.md) | 18 | Aprobada |
| 8 | [Combate](data-model/08-combat.md) | 15 | Aprobada |
| 9 | [Instalaciones y construcción](data-model/09-installations.md) | 15 | Aprobada |
| 10 | [NPC, misiones y progresión](data-model/10-missions-progression.md) | 37 | Aprobada |
| 11 | [Social y comunicaciones](data-model/11-social-communications.md) | 13 | Aprobada |
| 12 | [Administración e integración final](data-model/12-administration.md) | 25 | Aprobada; ampliaciones T06/T11 |
| **Total definido** | | **214** | **12/12** |

Esta pausa documental conserva los acuerdos del chat y las precisiones aprobadas después de las primeras propuestas. El progreso es por número de partes, no esfuerzo de desarrollo. T01–T03 cerrados (3/15). Las partes 11–12 completan el modelo de v1; validación física posterior. El GDD y documentos funcionales mantienen sus reglas; las propuestas numéricas de ejemplo, maquetas y estimaciones no constituyen nuevos parámetros de equilibrio. La consolidación funcional v0.33.0 sigue parcial: faltan los textos completos de partes 1–3 y tablas exactas de partes 4–5 del bloque 16, como indica [su continuidad](../block-16-continuity.md). Recuperarlas antes de fijar los valores pendientes o sembrar catálogos definitivos.

## 2. Fundamentos aprobados en la parte 1

- Una MariaDB 12.3.3 por entorno, InnoDB, utf8mb4, UTC; separación lógica por dominio, no bases independientes por dominio ni prefijo general `void_`. Tablas plural snake_case inglés, columnas snake_case, FK `<entidad>_id`, índices `idx_`, `uq_`, `fk_`, `chk_`, según T02.
- Distinguir catálogos, entidades persistentes, relaciones, operaciones, históricos, datos técnicos y estadísticas; modelo relacional normalizado, FK reales y restricciones. Identificadores numéricos autoincrementales cuando sean independientes (`INT UNSIGNED` catálogos/cuentas/personajes, `BIGINT` universo/operaciones/movimientos/históricos donde se especifica); PK compartida válida para relación 1:1, no autoincremental si es FK. BIGINT con signo salvo especificación; en API string, importes monetarios también strings. El esquema definitivo debe garantizar tipos compatibles en ambas columnas de FK.
- Catálogos con código interno estable y único (o único en su ámbito), nombres visibles editables y traducibles cuando procede. Seeds JSON referencian códigos, no IDs fijos entre entornos. Nombre propio no se traduce cuando ya se acordó. Idiomas centralizados, castellano inicial, UI ngx-translate y tablas de traducciones específicas por entidad; no tabla polimórfica de traducciones sin integridad. Política fallback y activación coordinada con JSON del frontend por cerrar. Las categorías simples señaladas (abundancia/tamaño) pueden traducirse por código.
- Tablas intermedias admiten campos propios (autoría, fechas, orden); normalización como base. No grandes arrays JSON de relaciones ni duplicación indiscriminada; JSON justificado para snapshots históricos, parámetros visuales, metadata, eventos o reglas fijadas, no para eludir FK. Desnormalizar solo por necesidad medida y estrategia explícita de coherencia.
- Campos opcionales según dominio: `code`, `deleted_at` (borrado lógico cuando proceda), `is_active`, `revision`, `sort_order`. `revision` creciente en entidad/estado mutable comunicado por REST/WS, actualizar dentro de la misma transacción; cliente descarta revisiones antiguas y duplicadas y resincroniza si falta información. No almacenar estados derivados redundantes. Estados estructurales cerrados con enum PHP/TS y VARCHAR+CHECK MariaDB, no ampliar arbitrariamente desde admin. Catálogos configurables cuando proceda.
- Índices según patrones de acceso (vencimientos, propiedad, conocimiento, mercados, sesiones, Outbox, históricos), no indexar todo; validar composición y eficacia con EXPLAIN y benchmarks. FK y restricciones por tabla; invariantes entre filas en servicios transaccionales y bloqueos. Determinar RESTRICT/CASCADE/SET NULL de cada relación en cierre T03, no cascadas destructivas de históricos. Diagramas por dominio, no uno gigantesco. DTO, objetos de cálculo y proyecciones no necesariamente modelos ORM.
- Diccionario por tabla con propósito, campos, tipos, PK, comentarios SQL, relaciones, restricciones, índices, ciclo de vida, reglas y fuentes. La versión parcial recoge los campos acordados y sus restricciones conocidas; defaults técnicos, FK exactas, políticas de eliminación, precisión y casos límite no fijados quedan explícitamente pendientes. En los tipos sin NULL explícito se documenta NOT NULL como interpretación de las propuestas, a validar en el cierre antes de migrar; no es una decisión nueva de negocio.

## 3. Convenciones obligatorias añadidas durante T03

### Comentarios SQL

Por petición expresa del usuario, **todas las tablas y todas las columnas** tendrán `COMMENT` en castellano, incluidas las intermedias, históricas y técnicas. Nombres SQL/código en inglés. Explicar significado, unidades, rangos, estados y particularidades; actualizar comentario al cambiar semántica. Los atributos ORM también tendrán `comment`. Las migraciones SQL son fuente de verdad física, incluido comentario de tabla, ya que el generador de OFW revisado no lo incorpora. Test de integración contra `information_schema` para detectar tabla/columna sin comentario.

### Compatibilidad estructural OFW

Revisión estática anterior sobre [OModel.php, v9.12.1](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/OModel.php#L78-L170), `OPK.php`, `OCreatedAt.php`, `OUpdatedAt.php`, `OField.php` del mismo tag: `validateModel()` exige al menos un `OPK`, exactamente un `OCreatedAt` y un `OUpdatedAt`, admite como máximo un `ODeletedAt`. No exige PK denominada id ni autoincremental; admite compuestas y PK/FK. Para todas las tablas del juego, incluso las que eventualmente utilicen SQL especializado, se acuerdan PK, `created_at`, `updated_at` y comentarios. Los dos timestamps son DATETIME(3) UTC en el diseño, ambos obligatorios, con `updated_at = created_at` en alta; un histórico inmutable no se modifica después (salvo la transición de un registro técnico todavía en curso, cuando proceda). `deleted_at` solo cuando justificado. Los timestamps de operación de negocio (`effective_at`, `known_at`, `arrived_at`, etc.) no sustituyen los campos comunes.

Convención confirmada en T04.4: las columnas booleanas de diseño (BOOL/BOOLEAN en los diccionarios) se declararán físicamente `TINYINT(1)` con valores 0/1, CHECK (campo IN (0,1)), nulabilidad y default según cada ficha, OField::BOOL en ORM, bool en PHP y boolean true/false en JSON/TS. BOOL y BOOLEAN son alias en [MariaDB](https://mariadb.com/docs/server/reference/data-types/numeric-data-types/boolean); no limitan solos a 0/1. No cambia ninguna tabla ni columna.

Tipos OFW revisados: NUMBER (INT), BIGINT, TEXT (VARCHAR), LONGTEXT, DECIMAL, BOOL, DATE, DATETIME, FLOAT. Sin tipo específico en OField para DOUBLE, JSON, SMALLINT, TINYINT, UNSIGNED ni precisión DATETIME(3); el generador SQL no cubre todas las variantes. TEXT SQL vs OField::TEXT requiere verificar mapeo concreto. `save()` genera fechas mediante `date('Y-m-d H:i:s')`, sin ms; no asumir que la hidratación/validación/escritura conserva todas las variantes. Usar migraciones SQL versionadas y reloj de servidor para tiempos efectivos, comprobar transacciones/precisión y conversiones de BIGINT/DECIMAL, JSON, DOUBLE, tipos estrechos y PK/FK compartidas antes de implementar. OFW 10 futuro se valida aparte; no modificar OFW todavía por esta razón. La revisión fue estática, no prueba de ejecución ni certificación de compatibilidad.

### Corrección de las 28 tablas de partes 2 y 3

Todas ya tenían PK. Se incorporaron 16 columnas de fecha a 14 tablas:

| Tabla | Añadido |
|---|---|
| account_sessions | updated_at |
| account_tokens | updated_at |
| player_name_history | updated_at |
| player_preferences | created_at |
| player_reputations | created_at |
| player_reputation_history | updated_at |
| universe_nodes | updated_at |
| system_connections | updated_at |
| race_homeworlds | updated_at |
| stellar_objects | updated_at |
| body_atmospheric_components | updated_at |
| player_system_knowledge | created_at |
| player_connection_knowledge | created_at, updated_at |
| player_body_explorations | created_at, updated_at |

Total 5 created_at y 11 updated_at. Las demás 14 ya cumplían. Desde parte 4 se daban por incluidos los timestamps en todas las tablas: ahora aparecen de forma explícita en cada ficha. Test posterior de PK/timestamps/comentarios en esquema real.

## 4. Integración de los dominios ya acordados

- Parte 5 añade `celestial_bodies.resource_body_size_id` (FK resource_body_sizes) a la tabla de parte 3. Parte 6 amplía `inventory_item_reservations` con origen alternativo `trade_participant_id`, `operation_id` pasa a nullable y se exige exactamente un origen. Unicidad/retención de reservas resueltas frente a reaceptación y borrado de entradas se concreta al cierre. Ambas correcciones están incorporadas directamente en los diccionarios originales; no se cuentan nuevas tablas.
- Parte 7 establece `operations` y las relaciones de reservas/históricos a ella. `player_active_operations` garantiza una acción principal por personaje; `operation_participants` admite PvP compartido y nave inactiva reparada. Las referencias a operaciones antes pendientes se conservan. Tipos específicos, contexto y efectos están en tablas del dominio, no gran JSON genérico.
- T01 distinguía trabajo multipaso incluyendo rutas. Precisión de parte 7: salto interestelar múltiple es una única acción indivisible, no una operación por tramo; persistir pasos como snapshot, procesar llegada final. Planificación manual independiente. Se actualiza architecture.md para evitar contradicción. Combate sí tiene múltiples pasos. Otros vencimientos con fecha propia pueden consultarse desde tablas de dominio sin duplicar operaciones. Un Game Worker, 5 s reposo configurable; consumidor Outbox 5 s independiente, 100 por lote inicialmente, 5 reintentos, recuperación cada 5 min; ajustar para combate. La estimación de consultas de T01 suponía una consulta por ciclo, no se extiende automáticamente a todos los proveedores del worker.
- Integridad transaccional: servicios compartidos para saldos/inventario/combustible/operaciones, idempotencia, reserva vs propiedad, bloqueos y revalidación; histórico monetario y auditoría inmutables y correcciones compensatorias. No eventos sensibles antes de commit. Resultados y Outbox en misma transacción; detalle Outbox en parte 11. No nuevos ataques offline; sesión no implica presencia; REST y WSS necesarios. La ubicación confirmada no permite interacción durante tránsito. T06 define orden global y causal, no confiar solo en FIFO de worker, prioridades o primero en obtener bloqueo.
- Los cambios de balance/versiones no recalculan viajes en curso ni snapshots de coste. Preservar mercancías ante capacidad rebajada administrativamente; cambios voluntarios respetan contenido y reservas. Parámetros gráficos persistentes; posiciones orbitales/escudo calculables sin actualización continua. Cambios globales de reglas requieren política de aplicación que mantenga los estados coherentes.

- Parte 8: motor común PvP/Nul, `combats.operation_id` PK/FK, dos combatientes, snapshots de los diez componentes de jugadores, turnos y huida idempotentes, resultados, botín, protecciones, parejas y ciclos Nul. `rescue_operations.combat_id` referencia combate; combustible de huida usa reservas existentes. Adaptar espera del worker a eventos conocidos, sin asumir detección inmediata de nuevos combates; T06. No duplicar estadísticas de equipo ni exponer datos privados al rival.
- Parte 9: `public_installations` y `player_bases` completan FK de mercados/reparaciones/inventarios. Procedurales máximo cinco y un tipo por sistema (GDD instalaciones §1); UNIQUE por cuerpo no sustituye esta regla. Natal seis garantizadas y hasta tres adicionales, sin segundo mercado/bazar. Base privada logística, una inicial configurable, reserva de plaza, crea base/inventario al finalizar, ampliación mismo inventario, cancelación libera, desmantelamiento histórico. Cambios de capacidad conservan mercancía y compromisos. Se conserva regla explícita funcional omitida en el resumen de la propuesta; sin cambiar GDD.
- Parte 10: NPC persistentes, informador 50% procedural/garantizado natal, catálogos diferidos por jugador/centro/ciclo 03:00, misiones y objetivos con idempotencia, carga especial FK a player_missions; estadísticas y logros junto a transacción de origen. Se añade `player_preferences.featured_achievement_id` (1 columna, no tabla) y se comprueba concesión vigente. Registro de a bordo 90 días visible, seis rankings con snapshots diarios, exclusión inmediata, reentrada siguiente ciclo. No XP, ranking PvP/riqueza ni recompensas por logro. Catálogo de vestigios privado hasta descubrir.
- Por petición expresa del usuario, [calculation-rules.md](calculation-rules.md) centraliza fórmulas recuperadas de los acuerdos y fuentes, unidades, parámetros, redondeos, ejemplos esperados y pendientes. No convertir simuladores o referencias en datos definitivos. Cada bloque posterior debe actualizarlo cuando cambie o complete reglas.

## 5. Integración final de partes 11 y 12

- Presencia efectiva por instancia REST+WSS, agregado y transiciones, amistades, conversaciones con secuencias/cursor privado, bloqueos, denuncias/evidencias, notificaciones y Outbox en misma transacción; consumidor en daemon WS 5s configurable. [Diccionario social](data-model/11-social-communications.md). Ubicación compartida incluye código original por coordenadas, sin cartografía (SOC-08).
- Administración única + colaboradores, sesiones separadas, sanciones derivadas, auditoría inmutable, correcciones compensatorias, versiones de reglas y generación, estado operativo, comunicados, heartbeat, tareas, incidencias, métricas y migraciones. [Diccionario administración](data-model/12-administration.md).
- [Integridad transversal](schema-integrity.md): relaciones, reservas históricas, unicidad condicional y NULL, claves compuestas, índices, invariantes, retención y concurrencia. [Migraciones](database-migrations.md): orden conceptual, organización por dominios y pruebas. [Sugerencias OFW](ofw-suggestions.md): propuestas independientes, no funcionalidades publicadas.
- Cambios aprobados a fichas previas: cuentas sin suspensión redundante, inventario reserva con referencia histórica y FK viva nullable, versionado coherente, misión con versión y clave de sujeto distinto, reconciliación released, códigos pvp/nul, unicidad activa e iniciación. No nuevas tablas por estos ajustes. Columnas auxiliares generadas físicas pendientes; no contabilizadas en fichas hasta DDL.

## 6. Pendientes técnicos y de equilibrio que no deben perderse

| Tema | Dónde resolver |
|---|---|
| Coordenadas natales/entrada, alcance escáner, garantías de expansión, condicionantes y pesos de generación, tamaños/atmósfera/unidades ambientales, compatibilidades | T05 y recuperación bloque 16 |
| Valores de 36 naves, 93 componentes, estadísticas y equilibrio exacto, capacidades/consumos, precios, recompensas, órbitas y abundancias | Bloque 16 pendiente de consolidación, T05/T06/T13 |
| Rescate ordinario: condiciones, coste, cancelabilidad/protección/interrupciones y evitar abuso; autonomía y recuperación viable con asistencia 500 cr | GDD/bloque 16, T06/T13; no declarar cerrado |
| Milisegundos, tipos ORM, precisiones, redondeos y tiempos mínimos; no consumir cero por redondeo, aritmética exacta | T03/T06/T13 |
| Reclamación/lease, intentos, política de reintento, orden causal global, llegadas simultáneas, reset, vencimientos, bloqueos/deadlocks, proveedores de trabajo | T06 |
| Retención de operaciones y reservas resueltas, integridad al eliminar entradas, FKs históricas, revisión administrativa y compensaciones, auditoría | T06/T11 |
| Sesiones/tokens, email, nombre normalizado y collation, seguridad, privacidad/cierre de cuenta, idempotencia y caducidad | T04/T11 |
| Negociaciones: caducidad inactividad, reservas ante reaceptación, huella cartográfica/versionado, historial de pujas y política de precio/capacidad cuando cambian reglas | T06 |
| Cambio administrativo de capacidades/escudos/órbitas y parámetros versionados; coherencia sin actualizaciones retroactivas | T05/T06 |
| Intervalo visible de extracción cerrado en T04.5.4: no mostrar intervalo ni reserva exacta | Aplicar en T08/T09 |
| Fase C arte de componentes no bélicos y revisión editorial de vestigios | Independientes; no bloquean este checkpoint |

### Pendientes adicionales de partes 8–10

- Combate: precisión interna/empates de velocidad, criterio exacto de ventana 24h y puntos autorizados vs aplicados; recuperación de combate durante interrupción total del servidor, intervalo base/aviso del worker, equilibrio y algoritmo agrupado de pérdidas.
- Instalaciones: generación y restricciones globales por sistema, ajuste de capacidad y compromisos, autonomía de emergencia, precio/consumo/redondeo, parámetros definitivos de catálogo. Los 66 WebP ya existentes se referencian, sin nuevo arte.
- Misiones: modificadores de entorno, reglas de seeds/snapshots y plazos, digest y unicidad de objetivos distintos, pruebas de catálogo incompleto, viabilidad recuperación económica, orden temporal y liberación de reserva diaria, garantía de una iniciación por plantilla/personaje, catálogo de nombres/diálogos. No inventar nuevos destinos ni contenido.
- Progresión: unicidad con NULL en estadísticas de misiones, clasificación de créditos y correcciones auditadas, evidencia/fecha de logro retroactivo, sincronización de revisiones compuestas, sanciones y retención técnica de rankings, privacidad y caché. Los datos no pueden contradecir exclusión inmediata ni revelar puntos diplomáticos o conocimiento oculto. Los cambios de catálogo preservan conjuntos originales.
- Parte 12: revisar integridad de todas las FK, referencias compuestas, PK compartidas, ciclos (combate/rescate, movimientos/operaciones), códigos y tipos coherentes (`pve`/`nul`), restricciones NULL y CHECK, retención de históricos y reservas, índices y orden de migraciones. Verificar OFW y DATETIME(3), no afirmar DDL probado. Diferenciar revisiones de catálogo y versión global de reglas. No crear tablas futuras por suposición.

## 7. Reanudación

**T05 — Motor del universo y generación procedural.** [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md) cerrado, [T04.6 completo](admin-api.md) (162 endpoints), [T04.5 completo](game-api.md) (208 endpoints). Revisar diccionario 03 y reglas UNI/NAV, topología, versiones, restricciones y expansión garantizada; no inventar coordenadas o valores pendientes. T06 concurrencia y motor, T07 eventos, T11 seguridad; no iniciar código antes del plan de implementación.

## 8. Auditoría documental

Base v0.4.0 recuperada del ZIP anterior; nueve diccionarios originales, no ocho (corrección del recuento expresado en el chat). Los nueve hashes Git blob coinciden con el árbol publicado 548021cf5292c8639d7d681251f81ebf5b3bce7c. 174 tablas y 1728 columnas antes de cambios. Las partes 11–12 se documentan a partir de las propuestas aprobadas, preservando los acuerdos del GDD y la precisión del usuario sobre coordenadas. Se han comprobado además los tipos de 14 referencias explícitas nuevas/ajustadas. No se han ejecutado migraciones/ORM ni revisado exhaustivamente todas las FK físicas. Los valores exactos faltantes del bloque16 no se sustituyen por ejemplos. Los campos auxiliares de columnas generadas todavía no están contabilizados.

Recuento histórico anterior a T06 (no vigente; ver cierre T07.1–5 al final).

| Parte | Tablas | Columnas documentadas |
|---|---:|---:|
| 2 | 14 | 129 |
| 3 | 15 | 152 |
| 4 | 24 | 184 |
| 5 | 20 | 175 |
| 6 | 17 | 167 |
| 7 | 18 | 204 |
| 8 | 15 | 197 |
| 9 | 15 | 130 |
| 10 | 37 | 410 |
| 11 | 13 | 134 |
| 12 | 20 | 240 |
| **Total** | **208** | **2122** |

Comprobación estructural de fichas: PK, created_at, updated_at, comentarios de tabla y columna, nombres únicos. 119 reglas identificadas en el catálogo, no tests ejecutados.

## 9. Checkpoint T04.5.1–3 (v0.7.0)

206 tablas, 2094 columnas (dos nuevas en identidad: account_tokens.target_email y player_preferences.revision). [84 endpoints](game-api.md), INV-04 completada y dos reglas derivadas INV-07/08, NAV-02 máximos confirmados. Escáner presencial estacionario aprobado. No añadir tablas ni columnas por previews o comparación; configuración de combate fijada al iniciar, snapshot exacto T04.5.6. Las pruebas DDL y ORM siguen pendientes. Las nuevas columnas deben conservar comentarios, invariantes y validación.

## 10. Checkpoint T04.5.4–6 (v0.8.0)

153 endpoints aprobados, 206 tablas, 2095 columnas. `direct_trades.state_revision` BIGINT NOT NULL con comentario; revision DB sigue versión de ofertas; JSON offerRevision y revision de estado. ECO-17/18 derivadas, ECO-09/15 completadas en redondeo, huida mutua y supresión automática con campos existentes. No DDL ni tests de ejecución. [Catálogo](game-api.md).

## 11. Checkpoint T04.5.7–9 (v0.9.0)

207 endpoints aprobados, 206 tablas y 2097 columnas: 5 nuevas desde T03. Dos nuevas desde v0.8.0, `player_preferences.featured_mission_id` BIGINT NULL FK a misión propia y `player_statistics.interstellar_travels` BIGINT NOT NULL inicial0. 115 fórmulas conservadas, precisiones sin duplicar MSG-01..04. Nombres mínimo6 post-trim, espacios interiores, sin emojis, máximo físico32; Unicode exacto T11. T04.5 completo, siguiente T04.6. Pendientes anteriores se interpretan con decisiones posteriores: huida mutua y supresión aprobadas en v0.8.0, cinco minutos trade, compensación suministro redondeada, asistencia saldo total/repetición y reconciliación ciclo inicio, PAT-03 instancia, misión destacada, stats de viaje, retención notificación ordinaria90d. No afirmar pruebas de ORM/DDL, locks, retención legal ni recuperación garantizada. [Catálogo](game-api.md).

## 12. Checkpoint T04.6.1–4 (v0.10.0)

93 endpoints admin aprobados y 207 juego, 300 totales; 207 tablas y 2112 columnas. +15 desde v0.9.0: admin_tokens.target_email VARCHAR(254) NULL, game_rule_drafts (13 campos) y bazaar_listings.commission_rate DECIMAL(9,6) NOT NULL. 115 fórmulas; ECO-08 tasa fijada por publicación. Borrador persistente sustituye anterior cliente-only. Consultas administrativas sin reconciliar, acceso sensible auditado, publicación de conjunto versionada, transiciones de casco/escudo/combustible pendientes. [API administrativa](admin-api.md). No DDL ni tests de ejecución.

## 13. Checkpoint T04.6.5–8 (v0.11.0)

162 admin +208 juego =370 endpoints; 207 tablas y 2114 columnas. + account_sessions.scope VARCHAR(24) NOT NULL (normal|sanctions_only), player_sanctions.revision BIGINT NOT NULL inicial1; +ADM-09–12 (119 IDs). Sin nuevas tablas. Revisión de vigencia/compensación/progreso; ver [API administrativa](admin-api.md). No dar por resueltas las necesidades de barrera de modo, reclamaciones, deduplicación, cortes estadísticos e instrumentación: T06/T07/T12/T14 pueden requerir cambios explícitos. No DDL ejecutado.

## 14. Checkpoint T05.1–T05.3 (v0.13.0, recuperación)

208 tablas, 2122 columnas y 370 endpoints REST; se conservan los 119 IDs anteriores de cálculo. Una nueva tabla de ocho campos: [universe_expansion_corridors](data-model/03-universe.md). No se añaden columnas de región a universe_nodes. Consultar [T05](universe-generation.md); restricciones físicas exactas pendientes de contraste. No DDL ejecutado.

## Precisión técnica T05.4–T05.6C (v0.14.0)

208 tablas, 2122 columnas, 370 endpoints REST y 119 identificadores previos de cálculo (precisiones nuevas en el catálogo, sin nuevos IDs en este checkpoint). No cambios de esquema: resultados en tablas existentes, 300 filas de compatibilidad de recursos en body_resource_compatibilities, 120 pesos atmosféricos dentro de snapshot. [T05](universe-generation.md).

## Precisión técnica T05.6D–E (v0.15.0)

208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 6 sistemas natales, 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC. Sin cambios de esquema. [T05](universe-generation.md).

## Precisión técnica T05.7–8 (v0.16.0)

208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 153 nodos y conexiones comprometidas; seis sistemas natales materializados, 147 posiciones reservadas; 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC. Sin nuevas tablas/columnas/endpoints/IDs. Índices de destino y operación candidatos para T06/T12, no aprobados como DDL. [Materialización](universe-generation/07-materialization.md).

## Precisión técnica T06.1–5 (v0.17.0)

208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. Sin cambios de esquema, API ni fórmulas identificadas; sin implementación. [T06](action-engine.md) precisa semántica de operations, attempts, idempotency_requests, scheduled_task_runs y barreras; índices y registro completo de locks candidatos, no DDL aprobado.

## Precisión técnica T06.6–7C (v0.18.0)

208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. Sin cambios de esquema ni implementación. [T06](action-engine.md): seis reservas y combate, invariantes, fechas y resultados; sin DDL, pendientes índices y validación física.

## Cierre T06 (v0.19.0)

209 tablas, 2146 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo. Reposiciones y vencimientos, barrera de modo, publicación versionada, recuperación de eventos, RNG privado v1 y referencias reproducibles. +1 tabla event_resolution_runs (17 columnas), +7 columnas existentes y +1 endpoint administrativo. Sin implementación ni DDL. Diccionarios 06,07,11,12 actualizados. Pendientes antes de implementación: registro exhaustivo de locks, dependencias, fechas y correlaciones por dominio; serialización HTTP canónica y JSON duplicado; T07 presencia y Outbox; T08–09 privacidad/UI; T11 secretos y rotación; T12 rendimiento; T13 MariaDB/OFW y pruebas de fallos; T14 despliegue y transiciones. T05, rescate ordinario, catálogos, autonomía, equilibrio y GDD v0.33.0 parcial conservados. No implementación hasta T15.

## Checkpoint T07.1–5 (v0.20.0)

209 tablas, 2148 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo; 14 sugerencias OFW 10 y 3 sugerencias plugin WebSocket. Única ampliación: ws_ticket_hash y rest_proof_hash en player_connections. Sin DDL. [T07](realtime.md).

| Parte | Tablas | Columnas vigentes |
|---|---:|---:|
| 2 | 14 | 129 |
| 3 | 15 | 152 |
| 4 | 24 | 184 |
| 5 | 20 | 175 |
| 6 | 17 | 169 |
| 7 | 18 | 205 |
| 8 | 15 | 197 |
| 9 | 15 | 130 |
| 10 | 37 | 410 |
| 11 | 13 | 138 |
| 12 | 21 | 259 |
| **Total** | **209** | **2148** |

Conteo de diccionarios, excluye columnas generadas físicas pendientes. Pendientes: T07.6 catálogo y audiencias, T07.7 Outbox y reconciliación de canales, T07.8 resync, T07.9 AsyncAPI/generador y mejoras genéricas plugin, T07.10 validación; T11 secretos y sesión/JSON estricto, T12 rendimiento, T13 integración concurrente, T14 despliegue. Mantener pendientes de T05/T06 (locks/correlaciones, recuperación, equilibrio), rescate ordinario y GDD v0.33.0 parcial. No implementación hasta T15.

## Cierre T07 (v0.21.0)

209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. +1 columna outbox_events.public_uuid CHAR(36) NOT NULL UNIQUE; las dos columnas de conexión ya incorporadas v0.20.0. Recuento vigente: parte11 13 tablas/139 columnas, restantes partes iguales al checkpoint anterior (histórico). Total209/2149. Sin implementación ni DDL. Pendientes: T08 estado frontend, T09 UI, T10 administración/recuperación Outbox, T11 sesión/criptografía/JSON estricto, T12 rendimiento, T13 integración concurrente, T14 despliegue, T15 dependencias y plan. Preservar pendientes T05/T06, rescate ordinario y GDD v0.33.0 parcial. Referencia T07 reducida, no certificación de producción. [T07](realtime.md).

## Precisión T08.1–5 (v0.22.0)

209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Sin cambios en diccionarios; WalletSummary/WalletDetail son proyecciones, no tablas. [T08](frontend.md). Sin implementación ni DDL. Pendientes: T08.6–10; T09 interfaz y landing; T10 administración; T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan y dependencias, landing primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Pruebas reales de frontend y librerías pendientes.

## Precisión T08.6–10 (v0.23.0)

209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Sin cambios en diccionarios; idioma/preferencias reutilizan tablas existentes; proyecciones temporales y localizadas no añaden columnas. [T08](frontend.md). Sin implementación ni DDL. Pendientes: T09 interfaz, tokens y landing; T10 administración; T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan vertical y dependencias, landing primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Pruebas reales de frontend y librerías pendientes.

## Ampliación T11.4–6 — v0.32.0

212 tablas y 2177 columnas vigentes. +3 tablas MFA admin (7+7+13 columnas) y reauthenticated_at (1) en admin_sessions. [Diccionario 12](data-model/12-administration.md). account_sessions existente: expires_at deslizante7d para normal, absoluto para sanctions_only; admin absoluto. Sin nueva tabla sesión/refresh/WS. Recuentos anteriores históricos. No DDL. PK, timestamps y comentarios obligatorios.

## Ampliación T11.9 — v0.33.0

212 tablas y 2178 columnas vigentes. +1 columna nullable `event_resolution_runs.rng_seed CHAR(64)`; diccionario 12. Sin cambios en las 377 rutas REST, 119 cálculos o acciones WS. Recuentos anteriores son históricos. Ver [T11.9](security/09-cryptography-secrets.md).


## Cierre T11 — v0.34.0
213 tablas/2186 columnas. Parte 12: 25 tablas/296 columnas (24/288 en v0.33.0; +1/+8 security_rate_limits). Parte 2: mismos recuentos, tres campos de accounts nullable; parte 12 otros tres de admin_accounts nullable y estado retired. Sin nuevas columnas para cierre ni aceptación legal (T15 pendiente). 378 REST (210 juego,168 admin). Recuentos anteriores históricos. [T11.10](security/10-abuse-prevention.md), [T11.11](security/11-privacy-retention.md).

## Precisión T12.3 — v0.35.0

213 tablas/2186 columnas, sin cambios. [Registro de índices](performance/index-registry.md) inicia patrones prioritarios (operaciones, leases, eventos, Outbox, conocimiento, ubicación, economía, comunicaciones y cuotas). No equivale al listado físico definitivo de los índices ni al registro completo de FK/locks. Mantener índices únicos de integridad, validar candidatos secundarios y posibles prefijos redundantes con planes de ejecución y coste de escritura. Sin particiones ni réplicas iniciales. Histórico y retención T11 intactos. [T12.3](performance/03-database-indexes.md).



## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../consolidation/06-engine-consistency.md) y [registro](../consolidation/07-engine-registry.md) usan entidades existentes; jerarquía14 niveles, padres estables, correlation_key ≤100 ASCII aunque créditos/combustible128, event_key128. R01.5 snapshot canónico íntegro/digest, ECO-11 estructura por versión; exactitud de esquema/ordinales por tabla/FK, índices, DTO/auditoría y transiciones pendientes T13/T15. No nuevas tablas/columnas/endpoints: 213/2186/378.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

T15.4: account_terms_acceptances 8 columnas y system_runtime_state.required_terms_version +1. 214/2195; referencias previas a 213/2186 corresponden a checkpoints anteriores. T15.5: [modelo físico](implementation/05-physical-schema.md), matriz FK/orden/manifest/seed por vertical y banco ORM, no DDL. Retención y reset provisional según [T15.4](implementation/04-legal-terms.md), no resolver por inferencia.
