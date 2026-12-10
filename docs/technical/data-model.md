# T03 — Modelo de datos y persistencia

**Versión técnica:** TDD 0.4.0 · 10 de diciembre de 2026  
**Estado:** partes 1–10 aprobadas (10/12, 83,3 %); 174 tablas definidas. T03 sigue abierto.  
**Siguiente:** parte 11/12 — Social y comunicaciones.  
**Alcance:** especificación de diseño; no migraciones, modelos PHP ni código de producción.

[Volver al TDD](../technical-design.md) · [Arquitectura T01](architecture.md) · [Tecnologías T02](technologies.md) · [GDD](../void-universe-gdd.md) · [Continuidad](../continuity.md)

## 1. Organización y estado

| Parte | Documento | Tablas | Estado |
|---|---|---:|---|
| 1 | Fundamentos y convenciones (este documento) | 0 | Aprobada |
| 2 | [Cuentas, personajes y civilizaciones](data-model/02-identity.md) | 14 | Aprobada |
| 3 | [Universo y exploración](data-model/03-universe.md) | 14 | Aprobada |
| 4 | [Naves y equipamiento](data-model/04-ships.md) | 24 | Aprobada |
| 5 | [Recursos e inventarios](data-model/05-inventory.md) | 20 | Aprobada |
| 6 | [Economía y comercio](data-model/06-economy.md) | 17 | Aprobada |
| 7 | [Tiempo, navegación y operaciones](data-model/07-operations.md) | 18 | Aprobada |
| 8 | [Combate](data-model/08-combat.md) | 15 | Aprobada |
| 9 | [Instalaciones y construcción](data-model/09-installations.md) | 15 | Aprobada |
| 10 | [NPC, misiones y progresión](data-model/10-missions-progression.md) | 37 | Aprobada |
| 11 | Social y comunicaciones | — | Siguiente |
| 12 | Administración e integración final | — | Pendiente |
| **Total definido** | | **174** | **10/12** |

Esta pausa documental conserva los acuerdos del chat y las precisiones aprobadas después de las primeras propuestas. El progreso es por número de partes, no esfuerzo de desarrollo. T01/T02 son los únicos bloques técnicos cerrados (2/15). Las partes 11–12 no se adelantan ni se crean tablas de esos dominios por suposición. El GDD y documentos funcionales mantienen sus reglas; las propuestas numéricas de ejemplo, maquetas y estimaciones no constituyen nuevos parámetros de equilibrio. La consolidación funcional v0.33.0 sigue parcial: faltan los textos completos de partes 1–3 y tablas exactas de partes 4–5 del bloque 16, como indica [su continuidad](../block-16-continuity.md). Recuperarlas antes de fijar los valores pendientes o sembrar catálogos definitivos.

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
- Integridad transaccional: servicios compartidos para saldos/inventario/combustible/operaciones, idempotencia, reserva vs propiedad, bloqueos y revalidación; histórico monetario y auditoría inmutables y correcciones compensatorias. No eventos sensibles antes de commit. Resultados y Outbox en misma transacción; detalle Outbox parte 11. No nuevos ataques offline; sesión no implica presencia; REST y WSS necesarios. La ubicación confirmada no permite interacción durante tránsito. T06 define orden global y causal, no confiar solo en FIFO de worker, prioridades o primero en obtener bloqueo.
- Los cambios de balance/versiones no recalculan viajes en curso ni snapshots de coste. Preservar mercancías ante capacidad rebajada administrativamente; cambios voluntarios respetan contenido y reservas. Parámetros gráficos persistentes; posiciones orbitales/escudo calculables sin actualización continua. Cambios globales de reglas requieren política de aplicación que mantenga los estados coherentes.

- Parte 8: motor común PvP/Nul, `combats.operation_id` PK/FK, dos combatientes, snapshots de los diez componentes de jugadores, turnos y huida idempotentes, resultados, botín, protecciones, parejas y ciclos Nul. `rescue_operations.combat_id` referencia combate; combustible de huida usa reservas existentes. Adaptar espera del worker a eventos conocidos, sin asumir detección inmediata de nuevos combates; T06. No duplicar estadísticas de equipo ni exponer datos privados al rival.
- Parte 9: `public_installations` y `player_bases` completan FK de mercados/reparaciones/inventarios. Procedurales máximo cinco y un tipo por sistema (GDD instalaciones §1); UNIQUE por cuerpo no sustituye esta regla. Natal seis garantizadas y hasta tres adicionales, sin segundo mercado/bazar. Base privada logística, una inicial configurable, reserva de plaza, crea base/inventario al finalizar, ampliación mismo inventario, cancelación libera, desmantelamiento histórico. Cambios de capacidad conservan mercancía y compromisos. Se conserva regla explícita funcional omitida en el resumen de la propuesta; sin cambiar GDD.
- Parte 10: NPC persistentes, informador 50% procedural/garantizado natal, catálogos diferidos por jugador/centro/ciclo 03:00, misiones y objetivos con idempotencia, carga especial FK a player_missions; estadísticas y logros junto a transacción de origen. Se añade `player_preferences.featured_achievement_id` (1 columna, no tabla) y se comprueba concesión vigente. Registro de a bordo 90 días visible, seis rankings con snapshots diarios, exclusión inmediata, reentrada siguiente ciclo. No XP, ranking PvP/riqueza ni recompensas por logro. Catálogo de vestigios privado hasta descubrir.
- Por petición expresa del usuario, [calculation-rules.md](calculation-rules.md) centraliza fórmulas recuperadas de los acuerdos y fuentes, unidades, parámetros, redondeos, ejemplos esperados y pendientes. No convertir simuladores o referencias en datos definitivos. Cada bloque posterior debe actualizarlo cuando cambie o complete reglas.

## 5. Relaciones pendientes con las partes aún no diseñadas

| Parte futura | Referencias y temas que debe completar |
|---|---|
| 11 Social y comunicaciones | Presencia real y expiración REST+WS, amistades, bloqueos sociales/negociaciones, mensajes, denuncias, avisos, Outbox, revisión y sincronización. |
| 12 Administración e integración | idempotency_requests.admin_account_id; cuentas administrativas (Administrador único y colaboradores, permisos acordados), configuración versionada de reglas/parametrización, auditoría, agregados, retención, FK/índices/checks, revisión global de esquema y diagramas. |

No se asignan nombres o tipos definitivos a tablas futuras por inferencia. Las FK indicadas se completan cuando se diseñe el dominio correspondiente; no son migraciones ejecutables aún. `rules_version` se enlazará con el mecanismo de versión que se acuerde en parte 12.

## 6. Pendientes técnicos y de equilibrio que no deben perderse

| Tema | Dónde resolver |
|---|---|
| Coordenadas natales/entrada, alcance escáner, garantías de expansión, condicionantes y pesos de generación, tamaños/atmósfera/unidades ambientales, compatibilidades | T05 y recuperación bloque 16 |
| Valores de 36 naves, 93 componentes, estadísticas y equilibrio exacto, capacidades/consumos, precios, recompensas, órbitas y abundancias | Bloque 16 pendiente de consolidación, T05/T06/T13 |
| Rescate ordinario: condiciones, coste, cancelabilidad/protección/interrupciones y evitar abuso; autonomía y recuperación viable con asistencia 500 cr | GDD/bloque 16, T06/T13; no declarar cerrado |
| Milisegundos, tipos ORM, precisiones, redondeos y tiempos mínimos; no consumir cero por redondeo, aritmética exacta | T03/T06/T13 |
| Reclamación/lease, intentos, política de reintento, orden causal global, llegadas simultáneas, reset, vencimientos, bloqueos/deadlocks, proveedores de trabajo | T06 |
| Retención de operaciones y reservas resueltas, integridad al eliminar entradas, FKs históricas, revisión administrativa y compensaciones, auditoría | Partes 11/12, T06/T11 |
| Sesiones/tokens, email, nombre normalizado y collation, seguridad, privacidad/cierre de cuenta, idempotencia y caducidad | T04/T11 |
| Negociaciones: caducidad inactividad, reservas ante reaceptación, huella cartográfica/versionado, historial de pujas y política de precio/capacidad cuando cambian reglas | T06/parte 12 |
| Cambio administrativo de capacidades/escudos/órbitas y parámetros versionados; coherencia sin actualizaciones retroactivas | T05/T06/parte 12 |
| Discrepancia intervalo visible de extracción: resources.md no mostrar, interface-ux.md menciona intervalo estimado; mantener temporalmente restricción de parte 5 | T09, consultar antes de resolver |
| Fase C arte de componentes no bélicos y revisión editorial de vestigios | Independientes; no bloquean este checkpoint |

### Pendientes adicionales de partes 8–10

- Combate: precisión interna/empates de velocidad, huida simultánea, reactivación de protocolo automático tras cancelación, criterio exacto de ventana 24h y puntos autorizados vs aplicados; recuperación de combate durante interrupción total del servidor, intervalo base/aviso del worker, equilibrio y algoritmo agrupado de pérdidas.
- Instalaciones: generación y restricciones globales por sistema, ajuste de capacidad y compromisos, autonomía de emergencia, precio/consumo/redondeo, parámetros definitivos de catálogo. Los 66 WebP ya existentes se referencian, sin nuevo arte.
- Misiones: cinco ofertas válidas cuando faltan candidatos, modificadores de entorno, reglas de seeds/snapshots y plazos, digest y unicidad de objetivos distintos, asistencia económica (saldo total/disponible, repetición/abuso), reconciliación atraviesa reset y liberación de reserva diaria, garantía de una iniciación por plantilla/personaje, parámetros de compensación y exactitud, catálogo de nombres/diálogos. No inventar nuevos destinos ni contenido.
- Progresión: unicidad con NULL en estadísticas de misiones, inicio de contador de instalaciones natales, clasificación de créditos y correcciones auditadas, evidencia/fecha de logro retroactivo, PAT-03 modelo vs instancia, reconocimiento destacado y misión destacada de interfaz, sanciones y retención técnica de rankings, privacidad y caché. Los datos no pueden contradecir exclusión inmediata ni revelar puntos diplomáticos o conocimiento oculto. Los cambios de catálogo preservan conjuntos originales.
- Parte 12: revisar integridad de todas las FK, referencias compuestas, PK compartidas, ciclos (combate/rescate, movimientos/operaciones), códigos y tipos coherentes (`pve`/`nul`), restricciones NULL y CHECK, retención de históricos y reservas, índices y orden de migraciones. Verificar OFW y DATETIME(3), no afirmar DDL probado. Diferenciar revisiones de catálogo y versión global de reglas. No crear tablas futuras por suposición.

## 7. Reanudación

**T03 — Parte 11/12: Social y comunicaciones.** Leer primero [social.md](../social.md), [interfaz](../interface-ux.md), [arquitectura](architecture.md), [identidad](data-model/02-identity.md), [economía](data-model/06-economy.md), [operaciones](data-model/07-operations.md), [combate](data-model/08-combat.md) y [progresión](data-model/10-missions-progression.md). Diseñar presencia efectiva REST+WebSocket, amistades/solicitudes, bloqueo social independiente de PvP, mensajes privados y límites/retención, denuncias/evidencias y moderación, notificaciones persistentes, Outbox transaccional y comunicación/revisiones. Sin organizaciones o mecánicas colectivas en v1. Parte 12 cerrará administración, auditoría, configuración/versionado, agregados, revisión integral de modelo/relaciones/índices/migraciones y consistencia ORM. Todas las tablas PK/timestamps/comentarios. Mantener catálogo de fórmulas. Continuar con aprobación expresa antes de cada parte y checkpoint final de T03; no iniciar código o DDL ejecutable hasta acordar diseño y planificación. El usuario realiza commits y publicaciones.

## 8. Auditoría documental

Checkpoint previo v0.3.0: main `ead923c1e4cfc28e9356bda00f6a6c58d8084129`, comparado TDD/T01/T02. Checkpoint actual: árbol main `f800242ec98cc13901c543ffd07fa4c7284caf96`, los diez Markdown técnicos de ZIP v0.3.0 coinciden exactamente con hashes Git blob remotos antes de editar. Partes 8–10 recuperadas de conversación actual y contrastadas con GDD y fuentes funcionales; no recuperar datos numéricos faltantes del bloque 16 por inferencia. Las fórmulas consolidadas incluyen ejemplos matemáticos, no pruebas de motor. Campos, comentarios y restricciones de diseño, con normalización editorial; sin DDL validado, migraciones, ejecución MariaDB/OFW o cambios remotos. No cambios de versión GDD ni gráficos.

### Cobertura del diccionario

| Parte | Tablas | Columnas documentadas |
|---|---:|---:|
| 2 | 14 | 125 |
| 3 | 14 | 144 |
| 4 | 24 | 184 |
| 5 | 20 | 172 |
| 6 | 17 | 165 |
| 7 | 18 | 204 |
| 8 | 15 | 197 |
| 9 | 15 | 130 |
| 10 | 37 | 407 |
| **Total** | **174** | **1728** |

Comprobación estructural de fichas: nombres únicos, PK y timestamps presentes, comentarios no vacíos en todos los campos. Incluye nueva columna de reconocimiento destacado de parte 2. No equivale a validación de DDL ni ejecución ORM.
