# T03 — Parte 8/12 — Combate

**TDD v0.5.0 · 10 de diciembre de 2026 · Parte aprobada.** Diseño, no DDL ejecutable.

[Índice T03](../data-model.md) · [Reglas de cálculo](../calculation-rules.md) · [Combate funcional](../../combat.md) · [Operaciones](07-operations.md)

Campos no marcados NULL se interpretan NOT NULL, pendientes de validación física. PK independiente autoincremental; PK compartida no autoincremental. Todas las tablas tienen los dos timestamps UTC y comentarios SQL en castellano. FK, tipos y acciones referenciales: ver schema-integrity.md y validación física posterior.

### `nul_ship_stats`

**Comentario SQL de tabla:** Características de combate y valores económicos de referencia de modelos enemigos Nul.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `ship_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo Nul, clave primaria |
| `difficulty_level` | TINYINT UNSIGNED, NOT NULL | — | Nivel de dificultad I–V |
| `base_attack` | DECIMAL(18,6), NOT NULL | — | Potencia ofensiva por turno |
| `max_shield` | DECIMAL(18,6), NOT NULL | — | Capacidad máxima de escudo |
| `max_hull` | DECIMAL(18,6), NOT NULL | — | Integridad estructural máxima |
| `armor_pct` | DECIMAL(9,6), NOT NULL | — | Porcentaje de reducción de daño al casco |
| `relative_pulse_speed` | DECIMAL(12,6), NOT NULL | — | Velocidad relativa al pulso de referencia |
| `shield_damage_factor` | DECIMAL(12,6), NOT NULL | — | Factor ofensivo contra escudo |
| `hull_damage_factor` | DECIMAL(12,6), NOT NULL | — | Factor ofensivo contra casco |
| `reference_value` | BIGINT, NOT NULL | — | Valor económico de referencia para recompensa |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK ship_models; UNIQUE(difficulty_level), nivel 1–5, solo Nul. Sin componentes intercambiables ni modificadores raciales de jugador. Cambios futuros no alteran combates iniciados.

### `nul_loot_rules`

**Comentario SQL de tabla:** Reglas de generación de lotes materiales por victoria Nul.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la regla |
| `ship_model_id` | INT UNSIGNED, NOT NULL | — | Modelo enemigo derrotado |
| `rarity_id` | INT UNSIGNED, NOT NULL | — | Rareza del recurso seleccionable |
| `probability_pct` | DECIMAL(9,6), NOT NULL | — | Probabilidad de generar lote en porcentaje |
| `min_quantity` | INT UNSIGNED, NOT NULL | — | Cantidad mínima de unidades |
| `max_quantity` | INT UNSIGNED, NOT NULL | — | Cantidad máxima de unidades |
| `loot_order` | INT UNSIGNED, NOT NULL | — | Orden de generación y recuperación |
| `is_active` | BOOLEAN, NOT NULL | — | Regla habilitada |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(ship_model_id,loot_order); FK ship_models y resource_rarities. Dos lotes por modelo inicialmente; principal garantizado, adicional según probabilidad; selección uniforme de recurso y cantidad entera. Snapshot de reglas aplicables.

### `combats`

**Comentario SQL de tabla:** Enfrentamientos PvP y PvE y planificación del motor de combate.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal de combate |
| `combat_type` | VARCHAR(16), NOT NULL | — | Modalidad pvp o nul |
| `system_id` | BIGINT, NOT NULL | — | Sistema del enfrentamiento |
| `body_id` | BIGINT, NULL | — | Planeta o luna, NULL en punto de entrada |
| `initiative_slot` | TINYINT UNSIGNED, NOT NULL | — | Posición del combatiente que ataca primero |
| `initiative_tie` | BOOLEAN, NOT NULL | — | Indica iniciativa decidida por sorteo |
| `turn_duration_ms` | INT UNSIGNED, NOT NULL | — | Duración fijada de turno en milisegundos |
| `max_rounds` | INT UNSIGNED, NOT NULL | — | Máximo de rondas completas |
| `completed_turns` | INT UNSIGNED, NOT NULL | — | Turnos ya resueltos |
| `next_turn_at` | DATETIME(3), NULL | — | Fecha UTC de siguiente turno ofensivo |
| `combat_parameters` | JSON, NOT NULL | — | Instantánea de reglas generales aplicables |
| `revision` | BIGINT, NOT NULL | — | Revisión del combate |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Códigos internos pvp/nul, coherentes con estadísticas.

- PK/FK operations; FK compuesta cuerpo/sistema; dos combatientes. Estado y fechas principales en operations. next_run_at es siguiente acontecimiento, no necesariamente turno. 3 s turno, 6 s ronda, 20 rondas/120 s.

### `combat_participants`

**Comentario SQL de tabla:** Combatientes, instantáneas de prestaciones y estado individual.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del combatiente |
| `combat_id` | BIGINT, NOT NULL | — | Combate al que pertenece |
| `participant_slot` | TINYINT UNSIGNED, NOT NULL | — | Posición 1 o 2 |
| `operation_participant_id` | BIGINT, NULL | — | Participante jugador de la operación, NULL Nul |
| `ship_model_id` | INT UNSIGNED, NOT NULL | — | Modelo de nave utilizado |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización del combatiente |
| `participant_role` | VARCHAR(24), NOT NULL | — | Agresor, defensor o enemigo Nul |
| `display_name_snapshot` | VARCHAR(100), NOT NULL | — | Nombre público al iniciar |
| `ship_name_snapshot` | VARCHAR(100), NOT NULL | — | Nombre de nave al iniciar |
| `effective_attack` | DECIMAL(18,6), NOT NULL | — | Potencia ofensiva fijada |
| `max_shield` | DECIMAL(18,6), NOT NULL | — | Capacidad efectiva máxima de escudo |
| `max_hull` | DECIMAL(18,6), NOT NULL | — | Integridad máxima de casco |
| `effective_armor_pct` | DECIMAL(9,6), NOT NULL | — | Blindaje efectivo aplicado al casco |
| `effective_pulse_speed` | DECIMAL(18,9), NOT NULL | — | Velocidad relativa a referencia común |
| `shield_damage_factor` | DECIMAL(12,6), NOT NULL | — | Factor ofensivo contra escudo |
| `hull_damage_factor` | DECIMAL(12,6), NOT NULL | — | Factor ofensivo contra casco |
| `economic_reference_value` | BIGINT, NOT NULL | — | Valor económico fijado para pérdidas o recompensa |
| `initial_shield` | DECIMAL(18,6), NOT NULL | — | Escudo al comenzar |
| `initial_hull` | DECIMAL(18,6), NOT NULL | — | Casco al comenzar |
| `current_shield` | DECIMAL(18,6), NOT NULL | — | Escudo actual |
| `current_hull` | DECIMAL(18,6), NOT NULL | — | Casco actual |
| `flee_mode` | VARCHAR(30), NULL | — | Protocolo automático de huida fijado |
| `flee_hull_threshold_pct` | TINYINT UNSIGNED, NULL | — | Umbral de casco de huida automática |
| `revision` | BIGINT, NOT NULL | — | Revisión de estado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(combat_id,participant_slot), FK combats(operation_id), operation_participants del mismo combate, ship_models y races. Dos jugadores en PvP; en PvE uno y Nul sin cuenta/nave de jugador. Escudo/casco del jugador se sincronizan con player_ships en misma transacción; no cambios externos durante combate.

### `combat_equipment_snapshots`

**Comentario SQL de tabla:** Instantáneas de equipamiento de jugadores al iniciar enfrentamiento.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de instantánea |
| `combat_participant_id` | BIGINT, NOT NULL | — | Combatiente cuyo equipo se registra |
| `component_type_id` | INT UNSIGNED, NOT NULL | — | Posición de equipamiento |
| `component_model_id` | INT UNSIGNED, NOT NULL | — | Componente instalado al inicio |
| `component_revision` | BIGINT, NOT NULL | — | Revisión de componente utilizada |
| `stats_snapshot` | JSON, NOT NULL | — | Prestaciones relevantes al comienzo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(combat_participant_id,component_type_id); FK combat_participants, component_types y component_models. Diez piezas por jugador, ninguna para Nul; privado servidor/admin, no rival. Motor utiliza valores efectivos fijados.

### `combat_turns`

**Comentario SQL de tabla:** Turnos ofensivos, impactos y modificaciones de escudo y casco.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del turno |
| `combat_id` | BIGINT, NOT NULL | — | Combate asociado |
| `turn_number` | INT UNSIGNED, NOT NULL | — | Número secuencial de turno |
| `attacker_participant_id` | BIGINT, NOT NULL | — | Combatiente al que corresponde atacar |
| `defender_participant_id` | BIGINT, NOT NULL | — | Combatiente receptor del ataque |
| `turn_outcome` | VARCHAR(24), NOT NULL | — | Ejecutado u omitido por huida |
| `attack_power` | DECIMAL(18,6), NOT NULL | — | Potencia ofensiva utilizada |
| `shield_before` | DECIMAL(18,6), NOT NULL | — | Escudo anterior del defensor |
| `shield_damage` | DECIMAL(18,6), NOT NULL | — | Puntos de escudo eliminados |
| `shield_after` | DECIMAL(18,6), NOT NULL | — | Escudo posterior |
| `hull_before` | DECIMAL(18,6), NOT NULL | — | Casco anterior del defensor |
| `hull_damage` | DECIMAL(18,6), NOT NULL | — | Daño efectivo al casco |
| `hull_after` | DECIMAL(18,6), NOT NULL | — | Casco posterior |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC programada del turno |
| `resolved_at` | DATETIME(3), NOT NULL | — | Fecha UTC real de procesamiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(combat_id,turn_number); ambos participantes del mismo combate y distintos. Ronda derivada del turno, no tabla adicional. Resolución transaccional e idempotente; no atacar después de derrota.

### `combat_events`

**Comentario SQL de tabla:** Acontecimientos persistentes y ordenados de los enfrentamientos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del acontecimiento |
| `combat_id` | BIGINT, NOT NULL | — | Combate asociado |
| `participant_id` | BIGINT, NULL | — | Combatiente relacionado |
| `turn_id` | BIGINT, NULL | — | Turno asociado |
| `event_sequence` | INT UNSIGNED, NOT NULL | — | Orden secuencial dentro del combate |
| `event_type` | VARCHAR(40), NOT NULL | — | Código del acontecimiento |
| `event_data` | JSON, NULL | — | Información contextual persistente |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(combat_id,event_sequence); FK a combate y referencias del mismo combate. Historial, no cola WS. Tipos iniciales combat_started, turn_resolved, flee_started, flee_cancelled, flee_completed, combat_finished, rescue_started; no duplicar datos matemáticos de turnos.

### `combat_flee_attempts`

**Comentario SQL de tabla:** Intentos manuales y automáticos de huida durante combate.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del intento |
| `combat_participant_id` | BIGINT, NOT NULL | — | Combatiente que intenta huir |
| `attempt_number` | INT UNSIGNED, NOT NULL | — | Número secuencial del intento |
| `trigger_type` | VARCHAR(24), NOT NULL | — | Origen manual o automático |
| `status` | VARCHAR(20), NOT NULL | — | Estado del intento |
| `started_at` | DATETIME(3), NOT NULL | — | Fecha UTC de inicio |
| `scheduled_end_at` | DATETIME(3), NOT NULL | — | Fecha UTC prevista de finalización |
| `duration_ms` | INT UNSIGNED, NOT NULL | — | Tiempo de preparación fijado |
| `fuel_quantity` | DECIMAL(18,6), NOT NULL | — | Veltrio necesario |
| `fuel_reservation_id` | BIGINT, NOT NULL | — | Reserva de combustible |
| `fuel_movement_id` | BIGINT, NULL | — | Movimiento de consumo si tiene éxito |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de resolución |
| `resolution_reason` | VARCHAR(32), NULL | — | Motivo de finalización o cancelación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Unicidad condicional de intento activo por combatiente; conservar intentos resueltos.

- UNIQUE(combat_participant_id,attempt_number); FK combat_participants, ship_fuel_reservations y ship_fuel_movements. Solo un preparing por jugador; estados preparing/completed/cancelled/interrupted. Acción interna, no otra operation principal. Reserva por intento, consumo solo al éxito.

### `player_combat_protections`

**Comentario SQL de tabla:** Protecciones temporales de personajes frente a nuevos enfrentamientos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de protección |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje protegido |
| `protection_type` | VARCHAR(16), NOT NULL | — | Protección PvP o Nul |
| `source_combat_id` | BIGINT, NOT NULL | — | Combate de origen |
| `starts_at` | DATETIME(3), NOT NULL | — | Fecha UTC de inicio |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC de expiración |
| `revoked_at` | DATETIME(3), NULL | — | Fecha UTC de pérdida anticipada |
| `revocation_reason` | VARCHAR(40), NULL | — | Motivo de revocación |
| `revision` | BIGINT, NOT NULL | — | Revisión de estado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,protection_type); FK players/combats. Vigencia por fecha y no revocada, sin escritura al vencer. Historial en combat_events. Voluntariamente atacar revoca protección; no confundir con inmunidad natal, santuario, tránsito, offline, rescate.

### `pvp_pair_cooldowns`

**Comentario SQL de tabla:** Bloqueos temporales bidireccionales de parejas PvP.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del bloqueo |
| `player_a_id` | INT UNSIGNED, NOT NULL | — | Identificador menor de la pareja |
| `player_b_id` | INT UNSIGNED, NOT NULL | — | Identificador mayor de la pareja |
| `source_combat_id` | BIGINT, NOT NULL | — | Último combate de origen |
| `starts_at` | DATETIME(3), NOT NULL | — | Fecha UTC de inicio |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC de expiración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_a_id,player_b_id), CHECK a<b; FK players y combats. 30 min para ambos tras cualquier resultado PvP. Independiente de nave, ubicación y bloqueo social.

### `player_nul_encounters`

**Comentario SQL de tabla:** Ciclo individual de alerta, intercepción y autorreparación Nul.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje del encuentro |
| `system_id` | BIGINT, NULL | — | Sistema Nul del ciclo |
| `ship_model_id` | INT UNSIGNED, NULL | — | Modelo enemigo del sistema |
| `status` | VARCHAR(24), NOT NULL | — | Estado individual del ciclo |
| `cycle_number` | BIGINT, NOT NULL | — | Identificador creciente del ciclo |
| `started_at` | DATETIME(3), NULL | — | Fecha UTC de inicio del ciclo |
| `scheduled_at` | DATETIME(3), NULL | — | Fecha UTC de próxima transición |
| `active_combat_id` | BIGINT, NULL | — | Combate Nul iniciado |
| `last_combat_id` | BIGINT, NULL | — | Último enfrentamiento resuelto |
| `revision` | BIGINT, NOT NULL | — | Revisión del encuentro |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK players; FK star_systems, ship_models y combats. Un ciclo actual, no por sistema visitado. inactive/alert/pending_attack/combat/repairing. cycle_number invalida reclamaciones antiguas tras salida o reconexión. Índice candidato status,scheduled_at.

### `pvp_reputation_grants`

**Comentario SQL de tabla:** Evaluaciones de ganancias positivas PvP y límites antiabuso.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de evaluación |
| `combat_id` | BIGINT, NOT NULL | — | Combate que origina ganancia |
| `attacker_player_id` | INT UNSIGNED, NOT NULL | — | Personaje agresor |
| `defender_player_id` | INT UNSIGNED, NOT NULL | — | Personaje atacado |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización beneficiada |
| `requested_delta` | SMALLINT, NOT NULL | — | Ganancia prevista por regla diplomática |
| `allowed_delta` | SMALLINT, NOT NULL | — | Ganancia autorizada tras límites |
| `applied_delta` | SMALLINT, NOT NULL | — | Ganancia real tras límite de reputación |
| `reputation_history_id` | BIGINT, NULL | — | Movimiento de reputación asociado |
| `restriction_reason` | VARCHAR(40), NULL | — | Motivo de limitación |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC de evaluación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(combat_id,race_id), FK combats, players, races, player_reputation_history. Índices atacante/defensor/fecha y atacante/raza/fecha. Una ganancia por pareja dirigida/24h y máximo 10 puntos positivos por raza/24h; ventana y consumo en saturación pendientes. Pérdidas no limitadas, misiones independientes.

### `combat_results`

**Comentario SQL de tabla:** Resolución definitiva y consecuencias generales de enfrentamientos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `combat_id` | BIGINT, NOT NULL | PK | Combate resuelto |
| `result_type` | VARCHAR(24), NOT NULL | — | Derrota, huida, huida mutua o límite temporal |
| `winner_participant_id` | BIGINT, NULL | — | Combatiente vencedor |
| `defeated_participant_id` | BIGINT, NULL | — | Combatiente derrotado |
| `escaped_participant_id` | BIGINT, NULL | — | Combatiente que completó huida |
| `duration_ms` | BIGINT, NOT NULL | — | Duración efectiva |
| `credit_movement_id` | BIGINT, NULL | — | Movimiento económico resultante |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de mercancías resultante |
| `rescue_operation_id` | BIGINT, NULL | — | Operación de rescate iniciada |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de finalización |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK combats; FK participantes del mismo combate, movimientos y rescue_operations. Solo un resultado definitivo. Resolver circularidad con rescue_operations.combat_id mediante inserciones/referencias nulas temporales en transacción. Resultado mutual_flee: dos intentos completed simultáneos con ambos vivos tras impacto, ganador/derrotado/escapado único NULL; ambos consumen reserva y reciben protección.

### `combat_credit_results`

**Comentario SQL de tabla:** Cálculos y resultados monetarios individuales de combate.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del resultado monetario |
| `combat_id` | BIGINT, NOT NULL | — | Combate de origen |
| `participant_id` | BIGINT, NOT NULL | — | Combatiente afectado |
| `result_type` | VARCHAR(24), NOT NULL | — | Pérdida, transferencia recibida o recompensa Nul |
| `reference_value` | BIGINT, NULL | — | Valor económico del sorteo |
| `random_percentage` | TINYINT UNSIGNED, NULL | — | Porcentaje entero sorteado |
| `calculated_amount` | BIGINT, NOT NULL | — | Importe teórico antes de límites |
| `available_balance` | BIGINT, NULL | — | Saldo disponible utilizado para limitar pérdida |
| `applied_amount` | BIGINT, NOT NULL | — | Importe realmente perdido o recibido |
| `credit_movement_line_id` | BIGINT, NULL | — | Línea del libro económico asociada |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(combat_id,participant_id,result_type), FK participantes del mismo combate y credit_movement_lines. Cantidades no negativas; signo en libro. Valor fijado al inicio, saldo disponible al resolver; PvP transferencia, derrota PvE destrucción, victoria PvE emisión.

### `combat_loot_lines`

**Comentario SQL de tabla:** Mercancías perdidas, generadas, recuperadas y destruidas en combate.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de línea |
| `combat_id` | BIGINT, NOT NULL | — | Combate asociado |
| `good_id` | INT UNSIGNED, NOT NULL | — | Mercancía afectada |
| `source_inventory_id` | BIGINT, NULL | — | Inventario del derrotado |
| `destination_inventory_id` | BIGINT, NULL | — | Inventario receptor |
| `nul_loot_rule_id` | INT UNSIGNED, NULL | — | Regla de generación Nul |
| `origin_type` | VARCHAR(24), NOT NULL | — | Origen por pérdida o generación Nul |
| `lost_quantity` | BIGINT, NOT NULL | — | Unidades retiradas al derrotado |
| `generated_quantity` | BIGINT, NOT NULL | — | Unidades nuevas de botín Nul |
| `recovered_quantity` | BIGINT, NOT NULL | — | Unidades entregadas al vencedor |
| `destroyed_quantity` | BIGINT, NOT NULL | — | Unidades eliminadas |
| `cargo_units_per_item` | BIGINT, NOT NULL | — | Ocupación unitaria usada en reparto |
| `line_order` | INT UNSIGNED, NOT NULL | — | Orden de procesamiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(combat_id,line_order); FK combats/goods/inventories/nul_loot_rules; cantidades no negativas; perdido+generado=recuperado+destruido; origen mutuamente excluyente. Movimientos reales en inventarios; carga especial no es good.

## Reglas e integración

### Catálogo Nul (referencias iniciales aprobadas)

| Nivel/modelo | Ataque | Escudo | Casco | Blindaje % | Pulso relativo | Arma | Valor cr | Peso entre Nul |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| I NL-01 Specter | 70 | 240 | 500 | 10 | 1,10 | Equilibrada | 10000 | 40% |
| II NL-02 Stalker | 140 | 650 | 1000 | 25 | 1,20 | Rápida | 25000 | 30% |
| III NL-03 Ravager | 230 | 1000 | 1600 | 35 | 0,95 | Pesada | 50000 | 15% |
| IV NL-04 Oblivion | 350 | 1800 | 2200 | 45 | 0,80 | Equilibrada | 100000 | 10% |
| V NL-05 Extinction | 520 | 2600 | 3000 | 55 | 1,00 | Pesada | 200000 | 5% |

| Modelo | Principal (100%) | Adicional | Probabilidad adicional | Exclusivos Nul antes de capacidad | Créditos victoria |
|---|---|---|---:|---:|---:|
| Specter | 20–40 poco comunes | 3–6 raros | 25% | 0% | 1000–5000 |
| Stalker | 12–24 raros | 2–4 muy raros | 25% | 0% | 2500–12500 |
| Ravager | 8–15 muy raros | 1–2 excepcionales | 15% | 6% | 5000–25000 |
| Oblivion | 15–25 muy raros | 2–4 excepcionales | 35% | 14% | 10000–50000 |
| Extinction | 25–40 muy raros | 3–6 excepcionales | 100% | 40% | 20000–100000 |

No escalado por jugador; dificultad fijada en sistema. Nul empieza a máximo casco/escudo, nunca huye; sin cuentas ficticias, equipo Nul ni planos como botín. Lotes uno por tipo de recurso, uniforme entre cinco de rareza; 2 de 5 excepcionales exclusivos. Principal antes de adicional. Sin reputación directa por Nul.

### Inicio, turnos y huida

Motor único PvP/PvE sobre operations. Validar misma ubicación exacta, conectividad efectiva REST+WS, casco positivo, no tránsito/rescate/combate, agresor libre, protección y pareja, sistema elegible (no natal/santuario), prioridad de Nul pendiente. Confirmación de ataque, cancelar trabajos cancelables y negociación directa pendiente del defensor, liberar reservas, consolidar escudo, fijar estadísticas, iniciativa, equipo y reglas, ocupar participantes, aplicar reputación al agresor y Outbox en una transacción. No se revierte comercio ya confirmado ni bazar. PvP no exige consentimiento del defensor. Iniciativa por velocidad de pulso, empate 50/50 único; turno primero a 3 s y alternancia fija. Daño al escudo primero y casco remanente; fórmula en catálogo. No críticos/fallos ni regeneración de escudo durante combate. Cada turno transacción corta, claim vigente y unicidad; actualizar casco/escudo real y snapshot, siguiente evento, no mantener transacción entre turnos. Regeneración posterior tras 60 s de espera según catálogo. Sin contraataque tras derrota. Huida manual/automática (hasta final, escudo agotado, casco umbral 10–90%, desde inicio), sin atacar durante preparación, cancelable sin consumo, no desplazamiento, mismo lugar; falta combustible sigue luchando. Tiempo 10–40 s limitado, 20/v; coste 5% depósito básico I ajustado eficiencia de pulso. Coincidencia: ataque, derrota, huida, límite. T04.5.6: cancelar manualmente suprime reactivación automática hasta fin del combate, persistir por intento y resolution_reason; permite manual posterior. Dos huidas exactas tras impacto con ambos vivos son exitosas, mutual_flee sin vencedor, ambos consumen y reciben protección.

### Protecciones y Nul

120 s PvP para ambos tras cualquier resultado; huida propia 120 s también Nul; iniciar agresión revoca protección. Pareja PvP 30 min. Rescate por derrota inmune por su propia operación. Nul: alerta 5 min al entrar conectado; victoria 30 min autorreparación; huida/empate alerta 5 min (protección 120 s concurrente); derrota rescate 60 min. Salida/reentrada o desconexión efectiva/reconexión reinician alerta 5 min incluso durante reparación, excepto combate iniciado que sigue offline. Cierre de un dispositivo no desconecta si queda otra conexión viable; llegada offline alerta al reconectar. No nuevo ataque offline; espera durante viaje interno/otro combate/protección y ataca al ser elegible sin plazo adicional. Salto de salida invalida ciclo; intermedios sin parada no activan. Ataque interrumpe trabajo cancelable; Nul pendiente elegible prioritario. No alterar regla por abusos sin decisión expresa. Al acabar reparación vuelve a condiciones de ataque según GDD.

### Resolución y economía

Agresor PvP al inicio: −10 raza atacada, −5 aliada, +5 enemiga, resto 0, incluso propia raza; defensor sin cambios. Pérdida de créditos = min(saldo disponible, floor(precio base nave nueva equipada × porcentaje entero uniforme 10..50 /100)); PvP transferencia al ganador, PvE derrota destruye, victoria crea créditos sobre referencia Nul. No deuda ni consumo de reservas ajenas. Mercancías: 50% unidades comerciales, no volumen ni valor; total impar redondeo arriba/abajo equiprobable. Selección uniforme sin reemplazo, muestreo agrupado equivalente pendiente. Recuperar por orden de entrada de origen, parciales apilables, saltar piezas indivisibles que no caben; destruir resto. PvE derrota destruye todo lo seleccionado. Carga especial de nave derrotada se destruye y misión fracasa sin reputación adicional; las demás misiones conservan progreso. Conservar propiedad, equipo instalado, depósitos, otras naves, almacenes, cartografía y vestigios. Huida/timeout no botín ni pérdidas monetarias/materiales, sí daño. Derrota→rescates gratuito 60 min, casco 10% máximo al llegar natal, sin combustible/créditos, no cancelable. Resolución final atómica con turnos, reservas, movimientos, misiones, estadísticas, protección, Nul, resultado, ocupación de rescate, eventos. No intervalo atacable con casco cero.

### Worker, informes y pruebas

5 s reposo configurable; propuesta aprobada de espera adaptada a eventos próximos conocidos; detección de nuevo combate PHP-FPM puede tardar ciclo base, reducir intervalo o aviso entre procesos en T06; no Redis inicial. Recuperar desde siguiente turno persistente, sin repetir iniciativa o impactos. Interrupción total servidor y oportunidades manuales pendientes T06/T14, no equiparar a desconexión voluntaria. Informes privados: fecha/ubicación, participantes, naves, agresor, iniciativa, turnos, daños, duración, resultados, botín, consecuencias propias, rescate y protección. No exponer equipo, carga, combustible, saldo o puntos reputación del adversario; en combate sí casco/escudo actual/máximo. Admin consulta snapshots, incidencias, tasas de victoria, duración y economía; no rankings PvP. Tests: ataques simultáneos/mutuo, desconexión antes/durante, intercepción Nul en tránsito/contra PvP, turno repetido, huida coincide con daño/límite, cancelación, cambio admin en curso, falta espacio, reservas monetarias, carga misión, fallo transacción/reinicio, resultado repetido, ciclo Nul invalidado. Precisión/rounding, límites positivos y ventanas PvP, recuperación global y balance pendientes.

## Inventario de tablas

**15 tablas, 197 columnas.** `nul_ship_stats`, `nul_loot_rules`, `combats`, `combat_participants`, `combat_equipment_snapshots`, `combat_turns`, `combat_events`, `combat_flee_attempts`, `player_combat_protections`, `pvp_pair_cooldowns`, `player_nul_encounters`, `pvp_reputation_grants`, `combat_results`, `combat_credit_results`, `combat_loot_lines`.

## Integración T04.5.6

[12 endpoints](../game-api/06-combat.md), sin cambios de columnas. Configuración de huida fijada en combat_participants; validar códigos de resultado e intentos. Secuencia eventos persistente por combate, proyecciones privadas por destinatario y REST de recuperación, Outbox no historial. No enviar equipo, coste de huida, combustible ni saldo adversario.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.7A–C](../action-engine.md) fija slots, snapshot, iniciativa, reputación autorizada, calendario/precedencia y agrupación atómica de acontecimientos del mismo ms, estados/motivos de huida, ciclo Nul con excepción de desconexión antes de contratación, pérdida/recompensa/selección y rescate. next_run_at es disponibilidad técnica, fecha efectiva derivada. Protección no se acorta. [Referencias](../action-engine/validation/README.md). No campos nuevos; recuperar fechas y validar constraints/locks/RNG/presencia antes de implementar.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.9–10](../action-engine.md): no nuevos Nul en modos restrictivos; retorno presencia jugable nueva alerta salvo combate activo; event_resolution_runs por ciclo y revalidación; RNG semilla operación privada; no modificar referencias combate.
