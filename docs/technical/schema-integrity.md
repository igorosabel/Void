# T03 — Integridad transversal del esquema

**TDD v0.5.0 · 10 de diciembre de 2026 · Parte 12 aprobada.** Diseño, no DDL ejecutado.

[Diccionario](data-model.md) · [Administración](data-model/12-administration.md) · [Migraciones](database-migrations.md) · [Sugerencias OFW](ofw-suggestions.md)

## 1. Correcciones aprobadas

| Tabla | Cambio | Integridad |
|---|---|---|
| accounts | status representa ciclo de vida pending_verification/active/closed | Suspensión derivada de sanción vigente, revocar sesiones; T11 resuelve acceso antes de personaje y cierre/anonimización. |
| inventory_item_reservations | inventory_entry_id nullable tras resolución; inventory_id y entry_reference_id nuevos BIGINT, good_id INT UNSIGNED | Entrada obligatoria mientras reserved, FK a inventario y goods, referencia histórica sin FK; FK a entrada con SET NULL solo tras validar resolución. No cascada de historial. |
| public_installations | generation_version pasa BIGINT a INT UNSIGNED | FK universe_generation_versions.id, coherente con universe_nodes. |
| player_missions | rules_version BIGINT | FK game_rule_versions.id para condiciones efectivas incluidas especiales e iniciación. |
| mission_objective_contributions | distinct_subject_key VARCHAR(128) NULL (longitud candidata) | UNIQUE(objective_id, distinct_subject_key) cuando objetivo requiere sujeto distinto; event_key sigue idempotente. |
| mission_special_daily_usage | status admite released | Reutilizar fila de disponibilidad diaria, no borrar misión cancelada; nuevo vínculo al reservar de nuevo; imputación a ciclo de inicio aprobada; orden temporal T06. |
| player_combat_statistics / combats | códigos pvp/nul | PvE es denominación visible, no código alternativo. |
| player_ships | sin nueva columna | Usar shield_reference_value/at, shield_regeneration_at y estado de participante durante combate; sincronizar en transacción. Regeneración según COM. |

Ubicación compartida: nombre público y código original derivado de coordenadas S#{X}#{Y}; no nueva columna ni cambio de visibilidad cartográfica. Véase SOC-08 y social.md.

## 2. Relaciones interdominio completadas en partes 11–12

| Origen | Campo | Destino |
|---|---|---|
| idempotency_requests | admin_account_id | admin_accounts.id |
| player_reports | resolved_by_admin_id | admin_accounts.id |
| operations | rules_version | game_rule_versions.id |
| mission_daily_catalogs | rules_version | game_rule_versions.id |
| player_missions | rules_version | game_rule_versions.id |
| universe_nodes | generation_version | universe_generation_versions.id |
| public_installations | generation_version | universe_generation_versions.id |
| player_connections | server_instance_uuid | service_instances.instance_uuid (UNIQUE) |
| player_connections | account_session_id | account_sessions.id, validar propietario |
| player_sanctions | report_id | player_reports.id (opcional) |
| admin_corrections | incident_id | system_incidents.id (opcional) |
| admin_correction_effects | credit_movement_id / inventory_movement_id / fuel_movement_id / reputation_history_id | credit_movements.id / inventory_movements.id / ship_fuel_movements.id / player_reputation_history.id |
| admin_correction_effects | affected_operation_id | operations.id |
| game_metric_snapshots | task_run_id | scheduled_task_runs.id |
| system_runtime_state | active_rules_version_id / active_generation_version_id | game_rule_versions.id / universe_generation_versions.id |

Conservar FK anteriores, entre otras inventarios-bases, mercados-instalaciones, misiones-carga, rescate-combate, inventario-movimientos, preferencias-logros. Revisiones de entidad no son FK de versión global. Referencias históricas polimórficas y contexto JSON no se confunden con FK de propiedad. Antes de DDL, construir matriz exhaustiva origen/columnas → destino/columnas, nulabilidad, índice y acción de borrado; validar contra information_schema. Los diccionarios contienen relaciones de diseño, no catálogo físico exhaustivamente verificado.

## 3. Unicidad condicional y NULL

MariaDB permite varias filas con NULL en UNIQUE. Estrategia aprobada: columnas generadas indexadas cuando sea apropiado, no sustituir FK ausentes por registros ficticios. Nombres/tipos físicos de auxiliares aún candidatos; todas deberán tener COMMENT. No contar como tablas nuevas. Probar soporte MariaDB 12.3.3 y que ORM no intente escribirlas. Usar expresiones deterministas sin reloj actual; reconciliar estado vencido antes de insertar, bajo bloqueo. Ejemplos conceptuales:

| Entidad | Garantía física propuesta |
|---|---|
| admin_accounts | UNIQUE de CASE WHEN role='administrator' THEN 1 ELSE NULL END; instalación garantiza existencia; servicio no permite eliminar/cambiar rol único. |
| player_friend_requests | Pareja canónica min/max de remitente/destinatario con clave condicional solo para pending; expiradas se resuelven antes de nueva alta. |
| combat_flee_attempts | Identificador de combatiente solo para estado activo; UNIQUE; conservar intentos históricos. |
| credit_reservations | Un origen (operación/trade/puja) por reserva; clave activa por origen tipado + propietario, no colisión entre IDs de distintos dominios. |
| inventory_item_reservations | Clave activa por origen tipado y entrada; nuevas reservas tras liberar, histórico permanece. |
| player_mission_statistics | category_key=COALESCE(category_id,0), difficulty_key=COALESCE(difficulty_id,0), UNIQUE(player_id,mission_kind,category_key,difficulty_key); cero técnico, nunca FK de catálogo. |
| player_missions | UNIQUE condicional por personaje y plantilla solo para initiation; ordinarias repetibles. |
| mission_objective_contributions | UNIQUE objetivo/evento y objetivo/sujeto distinto nullable; sin segundo progreso por volver a visitar mismo sistema. |
| system_incidents | Una agrupación activa por clave de deduplicación, nueva fila al reaparecer tras resolución (restricción física candidata). |

Historial de reservas: marcar consumed/released primero, comprobar no existen activas, eliminar entrada solo a continuación y conservar inventario/good/entry_reference_id. SET NULL sobre referencia viva no implica cambiar evidencia histórica. Si la estrategia CHECK/FK/columnas generadas resulta incompatible en MariaDB, probar alternativa transaccional equivalente sin cambiar invariante; no desactivar restricciones globalmente.

## 4. FK y borrado

Tipos exactos compatibles, incluida signación, longitud/collation cuando sea texto. PK compartida no autoincremental; FK compuestas requieren clave candidata y orden compatible. Ejemplos: (player_id,ship_id) → player_ships(player_id,id); (system_id,body_id) → celestial_bodies(system_id,id); raza/avatar; planeta padre mismo sistema; tipo/modelo componente; tipo/arquitectura; combate/participante; operación/ocupación. Verificar nombres finales en cada ficha. FK nullable compuesta no basta para validar todas combinaciones: CHECK y servicio complementarios. Exactamente dos combatientes/miembros y diez componentes son invariantes interfilas, no un CHECK simple.

RESTRICT por defecto en patrimonio, movimientos e historial; catálogo referenciado se retira lógicamente. CASCADE solo en dependencias puramente temporales o traducciones de catálogo realmente eliminable. SET NULL solo en referencia histórica opcional si se conserva contexto. No cascada de auditoría, libro económico, progresión o universo al cerrar cuenta. T11 anonimización y derechos de datos, no retención indefinida por suposición. Claves de ciclos combate/rescate y movimientos/operaciones podrán añadirse tras crear tablas; comprobar altas sin valores circulares obligatorios.

## 5. Índices candidatos y validación

| Patrón | Índice candidato (ajustar nombres y orden al DDL) |
|---|---|
| Operaciones vencidas | status,next_run_at,priority,id |
| Leases abandonados | status,claim_expires_at |
| Outbox | status,available_at,id |
| Propiedad naves | player_id,sold_at (o campo de retirada real) |
| Bodega | inventory_id,good_id |
| Conexiones interestelares | ambos extremos |
| Ubicación | system_id,body_id,player_id |
| Mensajes | conversation_id,message_sequence; sender_player_id,sent_at; sent_at |
| Notificaciones | player_id,read_at,id; expiración |
| Actividad | player_id,effective_at,id |
| Solicitudes | cada extremo,status,expires_at |
| Subastas | estado y vencimiento |
| Nul | status,fecha siguiente alerta según ficha |
| Auditoría | entidad, actor, fecha |

No indexar indiscriminadamente. EXPLAIN con datos representativos, medir lecturas/escrituras y espacio. Prioridad de vencimientos no garantiza orden causal; T06. Dos centenas de tablas no implican trabajo continuo; volumen/consultas/concurrencia importan, catálogos pequeños y temporales depurables.

## 6. Invariantes y concurrencia

- Cartera total ≥0 y reserva activa ≤ saldo; créditos emitidos/retirados/transfers coherentes, compensaciones inmutables. Inventario cantidad ≥0, reserva ≤ existencias, capacidad y compromisos; combustible disponible coherente; tras reducir capacidad no destruir mercancía. No retirar recursos reservados.
- Máximo una acción principal por jugador; nave activa del propietario; equipamiento diez piezas compatibles; combate dos participantes y resultado único; base propiedad/ubicación/plaza válida. No recompensas duplicadas; eventos solo tras commit y misma transacción de origen.
- Amistades y conversaciones parejas ordenadas sin autorrelación; solicitudes activas únicas; bloqueos revalidados junto con comercio y mensajes; presencia REST y WS válida en misma instancia, transiciones idempotentes; no PvP nuevo offline.
- Versiones inmutables y activas existentes; snapshots conservan contrato; historial admin obligatorio y saneado; alertas no sancionan ni corrigen patrimonio automáticamente.
- Bloquear personajes implicados por ID ascendente. Orden global entre dominios, reclamaciones, expiraciones, reset, resolución simultánea y reintentos de deadlock T06; no fingir que el orden parcial elimina todo deadlock. Transacción compartida entre servicios, rollback completo; no operaciones de red dentro de bloqueos largos; idempotencia persistente y comprobación del estado.

## 7. Conservación

Persistente: universo materializado, propiedad, conocimiento, estadísticas, logros/vestigios. Historial económico y auditoría protegidos. Versiones publicadas mientras necesarias para trazabilidad, reproducción y referencias. Mensajes 90 días desde envío (mantener identidad y secuencia de conversación); actividad ordinaria 90 días visibles, no confundir con eliminación de libro. Solicitudes conservar para ventana de rechazo y amistad vigente; conexiones/sesiones y Outbox resuelto retención técnica limitada; incidencias pendientes hasta resolución; evidencias, denuncias, notificaciones, reservas históricas y operaciones resueltas política específica T06/T11. Eliminar en lotes, nunca romper FK ni evidencia, nunca modificar contadores acumulados por depuración. No fijar plazos legales por inferencia. Depurar instancia solo cuando no referenciada. Datos de autoría de colaboradores conservados.

## 8. Verificación pendiente de implementación

Probar MariaDB real: PK y timestamps, comentarios, FK simples/compuestas, tipo/unsigned, CHECK, NULL, claves generadas y collation, round-trip BIGINT/DECIMAL/DATETIME(3)/JSON/DOUBLE, transacciones multi-servicio, propiedad, leases, deduplicación, migraciones y datos iniciales. OFW 9.12.1 validación estática confirma OPK y exactamente un OCreatedAt y OUpdatedAt; save() usa segundos. Revisar OFW10 antes de elegir adaptador; véase sugerencias. No confundir revisión de diccionario con DDL probado. Pruebas T06/T11/T13, rendimiento T12. Recuperar parámetros pendientes bloque16 antes de sembrar catálogos o certificar equilibrio.

## Integración T04.5.1–3

Token de cambio de correo vinculado al target_email y cuenta, verificar unicidad al consumir; revision de preferencias aumenta en toda modificación. Revisiones e identidad de ruta/selección no se confunden con revisión de nave. Sustitución de equipo atómica con destino pieza retirada, revisar todos los inventarios y depósitos bajo bloqueo; transferencias all no parciales; reservas de extracción no se exponen ni por inferencia. Ver [catálogo](game-api.md).

## Integración T04.5.4–6

`direct_trades.state_revision` BIGINT NOT NULL, revisión visible separada de `revision` contractual de ofertas. Inicializar ambas coherentemente y actualizar estado en toda mutación visible; aceptación conserva revisión de oferta. Validar `mutual_flee` (dos intentos completados, ganador/derrotado/escapado único nulos), supresión automática derivada del intento cancelado manualmente; no columna adicional. Pruebas de unicidad y referencias al implementar.

## Checkpoint T04.5.7–9 (v0.9.0)

| Origen | Campo | Tipo | Destino / condición |
|---|---|---|---|
| player_preferences | featured_mission_id | BIGINT NULL | FK player_missions.id BIGINT; verificar misión propia activa/ready, NULL inicial y limpiar al cerrar; revision++ |
| player_statistics | interstellar_travels | BIGINT NOT NULL | inicial0, contador no negativo; interstellar_jumps ahora conexiones recorridas, no viaje completo |

Ambas con COMMENT en castellano, sin tablas nuevas. Añadir FK en fase posterior a creación de ambas tablas si es necesario por dependencias cruzadas; política física final en migraciones, no cascada de historial. Nombre VARCHAR(32), mínimo6 post-trim, sin emoji, espacios interiores, unicidad name_normalized; collation/Unicode T11. Serialización de inserción de avisos y corte confirmado por jugador T06, no MAX(id) ingenuo. Revisar orden común entre bloqueos/trade/mensajería/solicitudes. No DDL ejecutado.

## Checkpoint T04.6.1–4 (v0.10.0)

| Origen | Campo | Tipo | Destino / condición |
|---|---|---|---|
| admin_tokens | target_email | VARCHAR(254) NULL | Obligatorio solo cambio de correo, NULL resto; unicidad admin comprobada al confirmar |
| game_rule_drafts | base_rules_version_id / published_rules_version_id | BIGINT NOT NULL / NULL | FK game_rule_versions.id |
| game_rule_drafts | base_generation_version_id / published_generation_version_id | INT UNSIGNED NOT NULL / NULL | FK universe_generation_versions.id |
| game_rule_drafts | created_by_admin_id / updated_by_admin_id | INT UNSIGNED NOT NULL | FK admin_accounts.id |
| bazaar_listings | commission_rate | DECIMAL(9,6) NOT NULL | Tasa inmutable; igualdad con bazaar_sales.commission_rate al liquidar |

PK/timestamps/comentarios en 13 campos del borrador, status cerrado draft/published/discarded y referencias publicadas ambas presentes solo published; no cascadas destructivas de versiones/cuentas. Revisiones monotónicas y finalizados inmutables, JSON cerrado en servicio. Nueva versión, actualizaciones catálogo, punteros, cierre y auditoría+Outbox en una transacción. Revalidar versión al contratar nuevas operaciones; locks/aislamiento y transición T06. No DDL ni comprobación física ejecutada.

## Checkpoint v0.11.0

account_sessions.scope CHECK normal|sanctions_only, normal inicial; restringida no autoriza WS/juego ni eleva automáticamente. player_sanctions.revision BIGINT NOT NULL inicial1, levantar/cumplir bajo bloqueo; vigencia temporal derivada. Resolución+sanción/aviso atómicos, evidencia auditada antes de acceso. Corrección con referencias y efectos únicos, no compensación doble entre claves, reservas legítimas intactas. Métricas coherentes con cobertura/versiones, no dato faltante=0. Barrera de modo, invalidación conexiones, cancelación trade, reclamaciones y reintentos de tareas por ciclo requieren protocolo T06/T07; no asumir nuevas columnas hasta diseñarlo. 207 tablas/2114 columnas, 119 reglas. Pruebas físicas pendientes.

## Checkpoint v0.13.0 (recuperación)

208 tablas, 2122 columnas y 370 endpoints REST; se conservan los 119 IDs anteriores de cálculo. [universe_expansion_corridors](data-model/03-universe.md): ocho campos, seis filas, identificadores de origen/frontera y revisión. Invariante grado_comprometido + grado_protegido <= 3; reservas cuentan en el grado y separación. Serializar cambios topológicos; FK/UNIQUE y bloqueo físico exactos pendientes de contraste y validación. Véase [T05](universe-generation.md).

## Precisión técnica T06.1–5 (v0.17.0)

[T06.4](action-engine/04-transactions-causality.md) fija READ COMMITTED por conexión, lock de entidad padre, jerarquía inicial y LockPlan; exclusión topológica GET_LOCK previa a transacción, barrera global compartida/exclusiva, reintento completo y causalidad por ámbito. [T06.5](action-engine/05-claims-idempotency.md): fencing, identidad HTTP y unicidad permanente complementarias. Registro exhaustivo por tabla, índices EXPLAIN, límites y pruebas concurrentes pendientes; sin cambios de DDL.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.6](action-engine/06-reservations.md) detalla seis reservas, unicidad condicional, terminales y no liberación automática, integridad cuantitativa, exceso administrativo y locks padre; [T06.7A–C](action-engine.md) garantiza un combate por jugador, resultado único, conservación de botín, sustitución atómica por rescate. Registro exhaustivo de locks, FK/índices condicionales y pruebas MariaDB pendientes.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.8–10](action-engine.md): marcadores de ciclo monotónicos por entidad, dependencias antes de reset, unicidad de event_key, fencing, coherencia estados/lease y attempt_mode, gameplay_epoch nunca reutilizado, expiración trade persistente, rng_seed privada inmutable. Validación física y registro exhaustivo de locks/FK/correlaciones antes de implementación.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.3–5](realtime.md): player_connections añade ws_ticket_hash y rest_proof_hash CHAR(64) NOT NULL; nunca secretos originales. UNIQUE(connection_uuid) asegura consumo único mientras ticket admisible; FK sesión/instancia y vinculación propia, no resucitar vigencia vencida, generaciones monotónicas. Presencia agregada no sustituye autoridad; bloqueo service_instances relevante antes de cuenta/jugador (T06.4). Sin tablas de canales. Pruebas físicas pendientes.

## Integridad T11.4–6

Sesión deslizante solo si vigente, revocaciones/last_used_at atómicos; MFA un autenticador y un enrollment por cuenta, origen único según propósito, FK y titularidad, revisión, paso TOTP estrictamente creciente y consumo de recovery code bajo locks. Mantener administrador único; cuenta activa requiere MFA confirmada. No revivir credenciales; invalidar antes de cerrar socket. Claves y constraints físicos T11.9/T13; 212 tablas/2177 columnas, sin DDL. [Diccionario 12](data-model/12-administration.md).

## Precisión T11.9 (v0.33.0)

`event_resolution_runs.rng_seed CHAR(64) NULL` hex minúscula de 32 bytes, inmutable después de asignar, presente cuando el evento requiere RNG antes del primer intento; condición según registro de work_type, validación de aplicación y restricciones físicas donde viables. Persistencia bajo identidad lógica única; reintentos conservan, jamás proyectar secreto. 212 tablas/2178 columnas vigentes. [Diccionario 12](data-model/12-administration.md). No DDL ejecutado.


## Cierre T11.10–11 (v0.34.0)
security_rate_limits UNIQUE(policy_code,subject_hash), índice expires_at, cuota recuperada entera y atómica independiente de negocio; HMAC seudónimo, sin FK polimórfica. accounts campos email/email_normalized/password_hash NULL exclusivamente closed, admin_accounts exclusivamente retired; demás estados no nulos, UNIQUE nullable, CHECK coherencia pendiente DDL; retired terminal colaborador únicamente. FK históricas/PK preservadas, no cascada destructiva. Cierre/revocación atómicos, no nuevas operaciones, liquidación según contrato; no borrar referencias necesarias a efectos. Matriz de purga T13 (conexión antes de sesión/instancia, destinos antes de Outbox padre, auditoría/evidencia/operaciones), no FK desactivadas; privacidad/bloqueo legal fuera de app. 213/2186; no DDL ejecutado.

## Precisión T12.3 — v0.35.0

[Registro de índices](performance/index-registry.md) y [política SQL](performance/03-database-indexes.md): mantener PK/FK/UNIQUE por integridad y justificar índices secundarios por patrón real. No duplicar prefijos sin necesidad; comprobar dependencias de FK antes de eliminar. Conservar causalidad, locks, fencing y permisos; selección de candidatos no implica autorización ni reclamación. EXPLAIN con datos sintéticos representativos, ANALYZE FORMAT=JSON ejecuta la sentencia: SELECT en pruebas, no DML sobre producción. Revisar filas estimadas/reales, ordenación, esperas, coste escritura y espacio, no prohibir filesort/ALL en tablas pequeñas. Cursores conforme contrato, sin inferir orden de commit de autoincremental. No DDL nuevo, no cambio de recuentos. Matriz FK y registro exhaustivo pendientes T13/migraciones.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

[T13.4 aprobado](testing/04-database-integration.md): 20 DBINT previstos. Manifiesto independiente por hito, banco ORM/PDO y rollback, FK/constraints, DDL parcial, hashes y seeds. Grafo físico/exclusión T15/T14, no DDL ejecutado. Aclaración expresa del usuario (T13.4): OFW 10 busca mantener retrocompatibilidad sin breaking changes que obliguen a reescribir aplicaciones existentes; si hay ajustes necesarios, utilizar su sistema de migraciones. Las pruebas verifican regresiones y capacidades de la versión realmente instalada, no presuponen una reescritura. No confundir migración del framework con migraciones SQL de ApiVoid; mantener sus contratos y 18 sugerencias existentes.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

T15.4 FK account_terms_acceptances.account_id→accounts.id, UNIQUE(account_id,terms_version) collation exacta, hash/idioma/manifiesto y fecha UTC; no nueva FK a versión editorial estática, required_terms_version en runtime. RESTRICT candidato y limpieza hijo/retención, reset provisional pendiente de mecanismo. T15.5 grafo FK y matriz física exhaustiva por vertical, ciclos DDL/DML, manifest independiente e información_schema; T15.6 FT-02/06 locks e identidades. 214/2195, no DDL.
