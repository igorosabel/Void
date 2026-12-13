# T03 — Parte 7/12: Tiempo, navegación y operaciones

**Estado:** aprobada · TDD 0.5.0 (T03 cerrado) · 10 de diciembre de 2026.

[Índice T03](../data-model.md) · [TDD](../../technical-design.md) · [Reglas de cálculo](../calculation-rules.md)

Fuentes: [tiempo y navegación](../../time-actions-navigation.md), [combate](../../combat.md), [instalaciones](../../installations.md), [misiones](../../npcs-missions.md), [arquitectura](../architecture.md). Motor temporal persistente común, Game Worker independiente de WS, no un temporizador por jugador. El salto múltiple es una sola acción indivisible, precisión aprobada que sustituye la referencia anterior de T01 a rutas de múltiples pasos.

## Diccionario de datos

Los campos indicados son especificaciones de diseño, no DDL ejecutable. `PK` indica clave primaria. Las FK, unicidades y reglas específicas figuran junto a cada tabla; las restricciones transversales y pendientes se recogen en el índice T03. Salvo indicación NULL, los campos se proponen obligatorios; los defaults técnicos no explicitados quedan para migraciones.

### `operations`

**Comentario SQL de tabla:** Operaciones temporales persistentes, planificación de su ejecución y control de resolución.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente de la operación |
| `operation_type` | VARCHAR(40), NOT NULL | — | Código del tipo de operación |
| `status` | VARCHAR(24), NOT NULL | — | Estado actual de procesamiento |
| `priority` | TINYINT UNSIGNED, NOT NULL | — | Prioridad de resolución |
| `started_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de inicio |
| `scheduled_end_at` | DATETIME(3), NULL | — | Fecha UTC prevista de finalización |
| `next_run_at` | DATETIME(3), NULL | — | Fecha UTC de la siguiente ejecución necesaria |
| `completed_at` | DATETIME(3), NULL | — | Fecha UTC efectiva de finalización satisfactoria |
| `cancelled_at` | DATETIME(3), NULL | — | Fecha UTC efectiva de cancelación |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC real en que se procesó el resultado definitivo |
| `retry_count` | INT UNSIGNED, NOT NULL | — | Número de reintentos técnicos consumidos |
| `claim_token` | CHAR(64), NULL | — | Identificador exclusivo de la reclamación vigente |
| `claimed_by` | VARCHAR(100), NULL | — | Identificador de la instancia ejecutora |
| `claim_expires_at` | DATETIME(3), NULL | — | Fecha UTC de expiración de la reclamación |
| `rules_version` | BIGINT, NOT NULL | — | Versión de las reglas aplicadas al iniciar |
| `cancellation_reason` | VARCHAR(48), NULL | — | Código del motivo de cancelación |
| `last_error_code` | VARCHAR(64), NULL | — | Código del último fallo técnico |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado de la operación |
| `rng_seed` | CHAR(64), NOT NULL | — | Semilla privada inmutable del RNG de acontecimientos en hexadecimal |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK rules_version → game_rule_versions.id.

- Estados pending, processing, completed, failed, cancelled, requires_review. Índices candidatos (status,next_run_at,priority,id), (status,claim_expires_at); EXPLAIN posterior. Tipo/estado cerrado enum+CHECK; próxima ejecución NULL si no procede. Versionado de reglas/snapshots relevantes. 5 reintentos máximos, agotados revisión; no liberar compromisos sin resolución controlada.

- T06 (v0.19.0): RNG v1 T06.10, no exponer. Identidad de contratación estable antes de commit, no ID transitorio. Reintento administrativo distinguido por executor_type del intento vigente; fecha efectiva no es next_run_at técnico.

### `operation_participants`

**Comentario SQL de tabla:** Personajes y naves participantes en las operaciones temporales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del participante |
| `operation_id` | BIGINT, NOT NULL | — | Operación a la que pertenece |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje participante |
| `ship_id` | BIGINT, NULL | — | Nave implicada en la operación |
| `participant_role` | VARCHAR(32), NOT NULL | — | Función del participante dentro de la operación |
| `joined_at` | DATETIME(3), NOT NULL | — | Fecha UTC de incorporación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(operation_id,player_id); FK operations/players y compuesta (player_id,ship_id) a player_ships. Uno para ordinaria/Nul, dos PvP; reparar inactiva sin activarla. Nul no personaje ficticio.

### `player_active_operations`

**Comentario SQL de tabla:** Operación principal que ocupa actualmente a cada personaje.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje ocupado |
| `operation_id` | BIGINT, NOT NULL | — | Operación principal en curso |
| `occupied_at` | DATETIME(3), NOT NULL | — | Fecha UTC desde la que está ocupado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK players, FK compuesta (operation_id,player_id) a operation_participants. Ausencia=sin acción principal. Alta/baja atómica con acción; dos jugadores pueden compartir combate. Interrupción por combate sustituye ocupación y libera reservas atómicamente.

### `operation_attempts`

**Comentario SQL de tabla:** Historial técnico de intentos de procesamiento de operaciones temporales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del intento |
| `operation_id` | BIGINT, NOT NULL | — | Operación procesada |
| `attempt_number` | INT UNSIGNED, NOT NULL | — | Número secuencial del intento |
| `executor_type` | VARCHAR(20), NOT NULL | — | Origen de la ejecución, worker, API o administración |
| `executor_id` | VARCHAR(100), NOT NULL | — | Identificador de la instancia ejecutora |
| `scheduled_at` | DATETIME(3), NOT NULL | — | Fecha UTC en que debía ejecutarse |
| `processing_started_at` | DATETIME(3), NOT NULL | — | Fecha UTC de inicio real del procesamiento |
| `processing_finished_at` | DATETIME(3), NULL | — | Fecha UTC de finalización del intento |
| `outcome` | VARCHAR(24), NOT NULL | — | Resultado técnico del intento |
| `error_code` | VARCHAR(64), NULL | — | Código de error sanitizado |
| `duration_ms` | BIGINT, NULL | — | Duración real del procesamiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(operation_id,attempt_number), FK operations. Número de intentos incluye pasos exitosos, no equivale a reintentos fallidos. No tokens/contraseñas/peticiones completas ni excepciones sensibles.

### `idempotency_requests`

**Comentario SQL de tabla:** Identificadores de peticiones críticas destinados a impedir la repetición de sus efectos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del registro |
| `account_id` | INT UNSIGNED, NULL | — | Cuenta de jugador que origina la petición |
| `admin_account_id` | INT UNSIGNED, NULL | — | Cuenta administrativa que origina la petición |
| `action_code` | VARCHAR(80), NOT NULL | — | Código de la acción solicitada |
| `idempotency_key` | VARCHAR(80), NOT NULL | — | Identificador único de la petición dentro de su ámbito |
| `request_hash` | CHAR(64), NOT NULL | — | Huella del contenido autorizado de la petición |
| `operation_id` | BIGINT, NULL | — | Operación temporal creada, si corresponde |
| `response_status` | SMALLINT UNSIGNED, NULL | — | Código HTTP del resultado confirmado |
| `result_payload` | JSON, NULL | — | Información mínima necesaria para recuperar el resultado |
| `completed_at` | DATETIME(3), NULL | — | Fecha UTC de confirmación |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC hasta la que se conserva el registro |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_account_id → admin_accounts.id.

- Exactamente una cuenta no nula; FK accounts/administrativa parte 12/operations. Unicidad por identidad, acción, clave (dos índices según origen, no uno con NULL ambiguo). Repetición mismo hash devuelve resultado, diferente rechaza. Efectos y confirmación atómicos. Expiración no sustituye idempotencia de negocio permanente; retención T04/T11.

### `player_locations`

**Comentario SQL de tabla:** Ubicación espacial persistente de los personajes dentro del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje localizado |
| `system_id` | BIGINT, NOT NULL | — | Último sistema estelar en el que se confirmó su ubicación |
| `body_id` | BIGINT, NULL | — | Planeta o luna donde se confirmó su ubicación |
| `arrived_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de llegada |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de la ubicación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK players; FK star_systems, compuesta (system_id,body_id) a celestial_bodies. NULL body=entrada. Viaje conserva última ubicación, pero sin presencia interactiva durante tránsito; actualizar al confirmar llegada. No coordenadas de jugador, distinción superficie/órbita ni ubicación de cada nave inactiva.

### `player_saved_routes`

**Comentario SQL de tabla:** Rutas interestelares planificadas y guardadas por los personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la ruta |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario de la planificación |
| `origin_node_id` | BIGINT, NOT NULL | — | Nodo inicial de la ruta |
| `destination_node_id` | BIGINT, NOT NULL | — | Nodo final previsto |
| `optimization_mode` | VARCHAR(32), NOT NULL | — | Criterio principal de planificación |
| `avoid_known_nul` | BOOLEAN, NOT NULL | — | Evita sistemas Nul conocidos cuando sea posible |
| `total_distance_ly` | DOUBLE, NOT NULL | — | Distancia total planificada en años luz |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de la ruta |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id); FK players/universe_nodes. Una ruta guardada, editable/sustituible/eliminable, conservar si se desvía e indicar fuera de recorrido. Menos conexiones o menor distancia, evitar Nul conocidos como opción adicional (no garantiza desconocidos). No reserva/cola/acción principal.

### `player_saved_route_steps`

**Comentario SQL de tabla:** Tramos ordenados de las rutas interestelares planificadas por los personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del tramo |
| `route_id` | BIGINT, NOT NULL | — | Ruta planificada a la que pertenece |
| `step_number` | INT UNSIGNED, NOT NULL | — | Posición secuencial dentro de la ruta |
| `connection_id` | BIGINT, NOT NULL | — | Conexión interestelar utilizada |
| `from_node_id` | BIGINT, NOT NULL | — | Nodo de origen del tramo |
| `to_node_id` | BIGINT, NOT NULL | — | Nodo de destino del tramo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(route_id,step_number); FK player_saved_routes/system_connections/universe_nodes. Secuencia válida, conexión entre extremos y conocida por personaje, validar servicio.

### `interstellar_travels`

**Comentario SQL de tabla:** Viajes interestelares y prestaciones fijadas en el momento de su inicio.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal asociada |
| `origin_system_id` | BIGINT, NOT NULL | — | Sistema materializado de origen |
| `origin_body_id` | BIGINT, NULL | — | Planeta o luna desde donde se inicia |
| `destination_node_id` | BIGINT, NOT NULL | — | Nodo interestelar de destino |
| `connection_count` | TINYINT UNSIGNED, NOT NULL | — | Número de conexiones atravesadas |
| `total_distance_ly` | DOUBLE, NOT NULL | — | Distancia total del viaje en años luz |
| `effective_speed_ly_s` | DECIMAL(18,9), NOT NULL | — | Velocidad interestelar efectiva en años luz por segundo |
| `fuel_consumption_per_ly` | DECIMAL(18,9), NOT NULL | — | Consumo efectivo de Astralio por año luz |
| `fuel_amount` | DECIMAL(18,6), NOT NULL | — | Cantidad definitiva de Astralio consumida |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva del viaje en milisegundos |
| `drive_component_model_id` | INT UNSIGNED, NOT NULL | — | Hipermotor instalado al iniciar |
| `saved_route_id` | BIGINT, NULL | — | Ruta guardada utilizada como referencia |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations, FK star_systems/celestial_bodies/universe_nodes/component_models/player_saved_routes; destino puede no estar materializado. Origen cuerpo del sistema. Referencia a ruta opcional no impide editar/eliminarla (ON DELETE SET NULL candidato, no perder snapshot). Una acción irrevocable, consumo al inicio; 1..3 conexiones según motor.

### `interstellar_travel_steps`

**Comentario SQL de tabla:** Conexiones recorridas dentro de un viaje interestelar básico o múltiple.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del tramo |
| `operation_id` | BIGINT, NOT NULL | — | Viaje interestelar al que pertenece |
| `step_number` | TINYINT UNSIGNED, NOT NULL | — | Orden de la conexión dentro del salto |
| `connection_id` | BIGINT, NOT NULL | — | Conexión atravesada |
| `from_node_id` | BIGINT, NOT NULL | — | Nodo de origen de la conexión |
| `to_node_id` | BIGINT, NOT NULL | — | Nodo de destino de la conexión |
| `distance_ly` | DOUBLE, NOT NULL | — | Distancia fijada para este tramo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(operation_id,step_number); FK interstellar_travels/system_connections/universe_nodes. Snapshot independiente de ruta guardada; todas conocidas, intermedios visitados personalmente, no visitas/premios/ataques intermedios.

### `internal_travels`

**Comentario SQL de tabla:** Viajes internos y parámetros orbitales fijados en el momento de partida.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal asociada |
| `system_id` | BIGINT, NOT NULL | — | Sistema donde se realiza el desplazamiento |
| `origin_body_id` | BIGINT, NULL | — | Cuerpo de origen, NULL para punto de entrada |
| `destination_body_id` | BIGINT, NOT NULL | — | Planeta o luna de destino |
| `origin_x_au` | DOUBLE, NOT NULL | — | Coordenada X de origen al iniciar |
| `origin_y_au` | DOUBLE, NOT NULL | — | Coordenada Y de origen al iniciar |
| `destination_x_au` | DOUBLE, NOT NULL | — | Coordenada X del destino al iniciar |
| `destination_y_au` | DOUBLE, NOT NULL | — | Coordenada Y del destino al iniciar |
| `distance_au` | DOUBLE, NOT NULL | — | Distancia inicial fijada en unidades astronómicas |
| `effective_speed_au_s` | DECIMAL(18,9), NOT NULL | — | Velocidad efectiva del motor de pulso |
| `fuel_consumption_per_au` | DECIMAL(18,9), NOT NULL | — | Consumo efectivo de Veltrio por UA |
| `fuel_amount` | DECIMAL(18,6), NOT NULL | — | Cantidad definitiva de Veltrio consumida |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva en milisegundos |
| `drive_component_model_id` | INT UNSIGNED, NOT NULL | — | Motor de pulso instalado al iniciar |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations, FK star_systems/celestial_bodies/component_models; cuerpos mismo sistema, origen distinto de destino. Distancia euclídea inicial snapshot, no píxeles. Llega al cuerpo en su posición actual; irrevocable, consumo al inicio.

### `ship_fuel_reservations`

**Comentario SQL de tabla:** Combustible de depósitos comprometido en acciones pendientes de resolución.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la reserva |
| `ship_id` | BIGINT, NOT NULL | — | Nave cuyo combustible se compromete |
| `fuel_type_id` | INT UNSIGNED, NOT NULL | — | Tipo de combustible reservado |
| `operation_id` | BIGINT, NOT NULL | — | Operación a la que pertenece la reserva |
| `purpose_code` | VARCHAR(40), NOT NULL | — | Motivo de la reserva |
| `quantity` | DECIMAL(18,6), NOT NULL | — | Cantidad de combustible comprometida |
| `status` | VARCHAR(20), NOT NULL | — | Estado de la reserva |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de consumo o liberación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK player_ships/fuel_types/operations; Principalmente huida, reserved/consumed/released, quantity>0 y sumas<=depósito. Solo consumir si huida completa, liberar al cancelar/derrota/fin previo, nueva preparación nueva reserva. Unicidad de activa a precisar combate.

### `ship_fuel_movements`

**Comentario SQL de tabla:** Historial de entradas, consumos y correcciones de combustible en los depósitos de las naves.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del movimiento |
| `ship_id` | BIGINT, NOT NULL | — | Nave cuyo depósito se modifica |
| `fuel_type_id` | INT UNSIGNED, NOT NULL | — | Tipo de combustible afectado |
| `operation_id` | BIGINT, NULL | — | Operación temporal relacionada |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de reservas de bodega relacionado |
| `npc_transaction_id` | BIGINT, NULL | — | Transacción comercial asociada |
| `movement_type` | VARCHAR(40), NOT NULL | — | Motivo de la modificación |
| `quantity_before` | DECIMAL(18,6), NOT NULL | — | Cantidad de combustible anterior |
| `quantity_delta` | DECIMAL(18,6), NOT NULL | — | Variación positiva o negativa de combustible |
| `quantity_after` | DECIMAL(18,6), NOT NULL | — | Cantidad resultante |
| `correlation_key` | VARCHAR(128), NOT NULL | — | Clave única de correlación del movimiento |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva del movimiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(correlation_key); FK entidades indicadas. Antes+delta=después, no negativos. Consumo viaje, huida, repostaje, recarga, dotación, ajustes admin. Inmutable y atómico con depósito. No registros por segundo.

### `exploration_operations`

**Comentario SQL de tabla:** Parámetros fijados para las operaciones temporales de exploración de cuerpos celestes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal |
| `body_id` | BIGINT, NOT NULL | — | Planeta o luna que se está explorando |
| `body_radius_km` | INT UNSIGNED, NOT NULL | — | Radio físico utilizado para calcular la duración |
| `exploration_rate_km_s` | DECIMAL(18,6), NOT NULL | — | Tasa de exploración aplicada |
| `minimum_duration_ms` | BIGINT, NOT NULL | — | Duración mínima aplicable |
| `maximum_duration_ms` | BIGINT, NOT NULL | — | Duración máxima aplicable |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva contratada |
| `is_global_first` | BOOLEAN, NULL | — | Indica si el resultado fue el primer descubrimiento global |
| `reward_credit_movement_id` | BIGINT, NULL | — | Movimiento económico de recompensa, si procede |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations, FK celestial_bodies/credit_movements. Gratuita, cancelable, conocimiento y recompensa solo al completar; orden global de primeros descubrimientos T06.

### `extraction_operations`

**Comentario SQL de tabla:** Parámetros persistentes y resultados de las operaciones de extracción mineral y gaseosa.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal |
| `body_resource_id` | BIGINT, NOT NULL | — | Yacimiento natural explotado |
| `inventory_id` | BIGINT, NOT NULL | — | Bodega receptora de los recursos |
| `extractor_component_model_id` | INT UNSIGNED, NOT NULL | — | Extractor instalado al iniciar |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva de extracción |
| `extraction_parameters` | JSON, NOT NULL | — | Instantánea de los modificadores aplicados |
| `delivered_quantity` | BIGINT, NULL | — | Cantidad efectivamente entregada al completar |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de entrega de mercancías |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations, FK body_resources/inventories/component_models/inventory_movements; cantidad sorteada en body_resource_reservations y espacio en inventory_capacity_reservations, no duplicar. Entregar y resolver vestigio una vez incluso offline; cancelación libera reservas.

### `repair_operations`

**Comentario SQL de tabla:** Reparaciones temporales de casco y condiciones económicas contratadas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal |
| `installation_id` | BIGINT, NULL | — | Taller público donde se realiza |
| `hangar_id` | BIGINT, NULL | — | Hangar natal donde se realiza |
| `hull_before` | DECIMAL(18,6), NOT NULL | — | Integridad del casco al iniciar |
| `maximum_hull` | DECIMAL(18,6), NOT NULL | — | Integridad máxima aplicable al iniciar |
| `repair_amount` | DECIMAL(18,6), NOT NULL | — | Puntos de casco cuya reparación se contrata |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva de la reparación |
| `price` | BIGINT, NOT NULL | — | Precio total contratado en créditos |
| `pricing_snapshot` | JSON, NOT NULL | — | Parámetros de cálculo del precio |
| `hull_after` | DECIMAL(18,6), NULL | — | Integridad resultante al completar |
| `credit_movement_id` | BIGINT, NULL | — | Movimiento monetario de pago |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations; FK public_installations (taller)/player_hangars/credit_movements. Exactamente una ubicación no nula. Nave en participants, incluso inactiva presente. Reserva créditos, consumir al completar; cancelar/interrumpir sin progreso ni pago.

### `emergency_recharge_operations`

**Comentario SQL de tabla:** Operaciones gratuitas de recarga de emergencia del depósito de Veltrio.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal |
| `fuel_before` | DECIMAL(18,6), NOT NULL | — | Combustible existente al iniciar la recarga |
| `tank_capacity` | DECIMAL(18,6), NOT NULL | — | Capacidad máxima del depósito utilizada como referencia |
| `threshold_pct` | DECIMAL(9,6), NOT NULL | — | Umbral porcentual de acceso al servicio |
| `recharge_pct` | DECIMAL(9,6), NOT NULL | — | Porcentaje de capacidad que se pretende recuperar |
| `planned_quantity` | DECIMAL(18,6), NOT NULL | — | Cantidad prevista de combustible |
| `delivered_quantity` | DECIMAL(18,6), NULL | — | Cantidad efectivamente entregada |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva de la recarga |
| `fuel_movement_id` | BIGINT, NULL | — | Movimiento de combustible resultante |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations, FK ship_fuel_movements; solo Veltrio, <10 % inicial, +10 % capacidad, 600 s, gratis, cancelable, persiste offline. Repostaje comercial compatible durante recarga; entregar al final mínimo de previsto y hueco actual, nunca sobrecapacidad ni mercancía sobrante. Advertir antes de repostar.

### `rescue_operations`

**Comentario SQL de tabla:** Operaciones de rescate y traslado de personajes y naves a sus planetas natales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal de rescate |
| `rescue_type` | VARCHAR(24), NOT NULL | — | Motivo del rescate, ordinario o derrota |
| `origin_system_id` | BIGINT, NOT NULL | — | Sistema desde el que se realiza |
| `origin_body_id` | BIGINT, NULL | — | Cuerpo desde el que se realiza |
| `destination_system_id` | BIGINT, NOT NULL | — | Sistema natal de destino |
| `destination_body_id` | BIGINT, NOT NULL | — | Planeta natal de destino |
| `combat_id` | BIGINT, NULL | — | Combate que originó el rescate por derrota |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva del rescate |
| `hull_restore_pct` | DECIMAL(9,6), NULL | — | Porcentaje de casco que se restaura por derrota |
| `rescue_price` | BIGINT, NOT NULL | — | Coste contratado, si corresponde |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations; FK sistemas/cuerpos, `combats.operation_id` (parte 8). 3600 s al natal propio, no base, no combustible ni crédito. Derrota automático gratuito no cancelable e inmune, restaura casco al 10 %; ordinario no repara, condiciones/coste/cancelación/protección pendientes. Inicio rescate derrota atómico con resultado del combate y pérdidas.

## Reglas y decisiones del dominio

### Tiempo efectivo y resolución

UTC servidor, no reloj dispositivo. started_at / scheduled_end_at / next_run_at / completed_at (efectiva) / resolved_at (real). Progreso calculado bajo demanda, no escrituras por segundo; acciones ordinarias continúan offline, sin colas/repetición/inicio anticipado. Resultado indivisible automático, no reclamar manualmente. Cerrar navegador, detener PHP/WS/worker o reiniciar DB no reinicia fechas; recuperar vencidas en orden efectivo y dependencias, mantener futuras. Combate iniciado persiste offline; no inventar elecciones manuales. Una acción principal por personaje (PK player_active_operations), operación compartida PvP; aceptar misión, consultar, chat, planificar y bazar no ocupan. Resolver interrupción, reservas y nueva ocupación atómicamente.

Estados: pending espera, processing reclamada, completed efectos confirmados, cancelled legítima, failed fallo definitivo resuelto, requires_review bloqueo para intervención. Rechazo de petición por negocio no crea operación fallida. Tras paso correcto de operación multipaso, volver a pending con siguiente fecha; fallo recuperable conserva reservas y reintenta; máximo 5 reintentos automáticos, revisión si agotados, no marcar como completada sin efectos ni liberar indiscriminadamente. Diferenciar cantidad de pasos correctos e intentos fallidos. Reclamación temporal con token único/propietario/expiración; antiguo ejecutor no confirma tras perderla, verificar token bajo bloqueo en misma transacción de efectos; idempotencia permanente y unicidad además de lease. Duración/renovación lease y backoff/reintentos T06 (30 s de maqueta ilustrativos). Errores sanitizados, métricas/diagnóstico VoidAdmin, reintento controlado y auditado. Una operación `requires_review` conserva compromisos hasta resolución segura.

Game Worker inicial 1, secuencial, 5 s consulta en reposo, lotes hasta 100, recuperación cada 5 min, 5 reintentos, configurable. No recorrer jugadores ni universo. Prioridades 10 alta (combate/Nul/sensible), 20 normal (viajes, exploración, extracción, reparación), 30 baja (construcción, rescate); dentro prioridad más antiguo, evitar inanición; orden causal/efectivo prevalece sobre prioridad. Combate turnos 3 s requiere ajuste de intervalo antes de pruebas reales; T03.8 aprueba adaptar la espera a acontecimientos próximos conocidos, sin asumir aviso instantáneo de combate creado desde FPM. Intervalo base o aviso entre procesos por resolver en T06. Proveedores de trabajo separados dentro del mismo worker: operations, vencimientos bazar, negociación, misión, Nul; si fecha/estado ya existe no duplicar en operations. Expiración protecciones evaluable por fecha; reposición, estadísticas e integridad en tasks OFW. Outbox separado (5 s inicial) parte 11. No añadir procesos permanentes para combate. Selección/orden/locks/reintentos en T06.

API puede reconciliar vencidas antes de autorizar nueva acción con mismo servicio y bloqueo/orden/idempotencia; no cola. Si ataque Nul pendiente elegible al llegar, resolver antes de nueva acción. Cancelación solo si fecha efectiva estrictamente anterior al vencimiento, empate gana finalización; vencida con fallo técnico no pasa a cancelable. Para dos primeros descubrimientos ordenar por llegada efectiva, desempate por ID de operación a formalizar; no depender de quién obtuvo bloqueo primero. Al cruzar reset resolver anteriores, empate reset primero (parte 5). Caducidad bazar desde expires_at aunque worker retrasado. Idempotencia HTTP por identidad/acción/clave y hash del contenido, repetir resultado original tras pérdida de respuesta; no repetir efectos; retención T04/T11.

### Navegación

Ubicación única jugador + activa; inactivas en natal, durante tránsito no interacción/presencia ni ataques nuevos. Punto entrada body NULL, planeta/luna no NULL; no pilotaje, estrellas ni superficie/órbita separada. Salto desde entrada/cualquier cuerpo sin regresar, destino nodo reservado o materializado, llegada punto entrada. Planificador por red conocida, una ruta persistente editable/eliminable; criterio menos conexiones o menor distancia, opción evitar Nul conocidos. Desviarse conserva ruta; cada acción requiere confirmación manual. Salto múltiple máximo 1–3 según hipermotor, todas conexiones conocidas e intermedios visitados, suma distancias, una operación indivisible sin llegadas/premios/Nul intermedios. Destino final materializa si necesario, conocimiento/autoría, recompensa y ubicación atómicos. En interno, seleccionar cuerpo del sistema (luna sin visita al padre), posición orbital al partir determina distancia; guardar coordenadas y prestaciones; destino sigue moviéndose, llegar a su posición actual sin simulación de interceptación. Duración=distancia/velocidad; consumo=distancia×consumo unitario, UA/pulso/Veltrio y al/hipermotor/Astralio. Fijar tiempo y consumo al iniciar, descontar combustible íntegro al iniciar viaje irrevocable, no reservar hasta llegada; si insuficiente rechazar antes. Modificaciones de equipo/reglas posteriores no cambian viaje. Redondeo/mínimos/precisión y protección contra consumo cero artificial pendientes. Viajes no cancelables. Reservas depósito para huida (consume solo al completar), movimientos de todos los cambios, sin vaciar depósitos a mercancía.

### Trabajos y recuperación

Exploración gratuita: t=max(t_min,min(t_max,radio/tasa)); referencia orientativa 100 km/s, 5–180 s, no fijar equilibrio. Resultado solo final, premio global una vez. Extracción: ver parte 5; reservas natural/carga, snapshot de modificadores, cantidad oculta, no resultado parcial. Reparación: fracción f=casco contratado/máximo, B=0,10×valor estructura×f, pública ceil(B×R×(1−M)×N), R taller 0,80..1,20, M comercial, N Nexari 1,10 resto 1; privada ceil(B×N), sin R/M. Duración max(60 s,600 s×f), no iniciar f=0, reserva créditos y reparación íntegra al final; cancelar/ataque libera sin progreso; hostilidad bloquea pública no privada; inactiva presente reparable. No regeneración estructural pasiva ni reparación de escudo separada.

Recarga solar: Veltrio <10 %, gratuita 10 min, +10 puntos de capacidad, cancelable, permite comercio/repostaje comercial compatible. Al completar limitar entrega al hueco de depósito; no crear sobrantes ni superar capacidad, advertir en UI al repostar durante recarga. Rescate ordinario 60 min a natal sin rellenar depósitos ni casco, carga misión conservada; condiciones exactas de disponibilidad, coste, cancelabilidad/protección/interrupción y prevención de abuso pendientes; no dar por demostrado circuito de recuperación. Derrota: pérdidas/botín y rescate automático 60 min gratuito, no cancelable, inmune a nuevos ataques, casco al 10 % al llegar, no rellena combustible ni créditos, preservar otros bienes según GDD; sin intervalo disponible entre combate/rescate. Asistencia y construcción/ampliación se detallan en [partes 9](09-installations.md) y [10](10-missions-progression.md); cancelables, offline, reservas y sin progreso parcial. Combate no cancelable directamente, huida propia; reglas parte 8.

### Interfaz, observabilidad y tests

REST bootstrap/estado incluye hora servidor, ubicación (inTransit derivado), operación activa con tipo, inicio, fin, canCancel, contexto autorizado, IDs BIGINT strings. No exponer cantidad de extracción, reservas ocultas, reclamación, executor o reintentos; barra global progreso calculado, cero espera confirmación autoritativa; REST+WS obligatorios, resincronizar al reconectar. Historial privado en `player_activity_events` (parte 10), avisos parte 11, 90 días ordinario; notificación temporal conectado, resultado persistente offline. VoidAdmin monitoriza activas, vencidas, processing, revisión, salud worker, retraso, intentos y error; admin usa servicios, nunca completar a mano sin efectos. Métricas ficticias de maqueta no capacidad real.

Pruebas obligatorias con reloj controlado: dos dispositivos inician a la vez; desconexión viajando; reinicio extracción; worker muere tras reclamar; reclamación antigua intenta commit; REST/worker carrera; cancelar justo al vencimiento; primeros descubrimientos simultáneos; modificar motor durante viaje; reparación interrumpida por combate; huida cancelada; derrota→rescate atómico; cruce de reset; repetir petición tras pérdida de respuesta. Recuperar vencimientos sin alterar orden ni inventar decisiones manuales de combate. T06 define algoritmo de selección, reclamación, orden causal, deadlocks, backoff, precisión temporal y redondeos. No código ni migraciones todavía.

## Inventario de tablas

**18 tablas**: `operations`, `operation_participants`, `player_active_operations`, `operation_attempts`, `idempotency_requests`, `player_locations`, `player_saved_routes`, `player_saved_route_steps`, `interstellar_travels`, `interstellar_travel_steps`, `internal_travels`, `ship_fuel_reservations`, `ship_fuel_movements`, `exploration_operations`, `extraction_operations`, `repair_operations`, `emergency_recharge_operations`, `rescue_operations`.

## Integración T04.5.2

Viaje interno: recalcular al iniciar, respetar máximos explícitos de combustible/duración aceptados y revisiones; no igualdad exacta de distancia móvil ni tolerancia oculta. Rutas guardadas requieren identidad y revisión al sustituir/eliminar; no automatizar viajes. GET active/detail y POST cancel son contratos comunes, no endpoint complete; vencimiento gana cancelación. Escáner desde cualquier ubicación estacionaria (entrada/cuerpo) con nave y disponibilidad. Rescate ordinario sigue pendiente de política. Véase [catálogo](../game-api/02-universe-navigation.md).

## Integración T04.6.6–8

Reintento administrativo solo requires_review, un intento explícito con reclamación exclusiva, preservar contrato/sorteos/efectos confirmados e historial; no reset de contador. failed no agotamiento automático; precisión causal y recuperación T06. Cancelación administrativa ordinaria misma elegibilidad temporal que jugador, sin presencia; aborto técnico solo estrategia segura. Modo readonly/maintenance impide nuevas contrataciones, contratos vigentes conservados, resolver bajo orden causal al recuperar; barrera y limpieza T06/T07. [Operaciones](../admin-api/06-operations-incidents-corrections.md) · [Sistema](../admin-api/08-maintenance-system-audit.md).

## Precisión técnica T06.1–5 (v0.17.0)

[T06](../action-engine.md) es la especificación vigente de las precisiones técnicas. Seis estados sin nuevos campos; invariantes de claim/next_run_at/ocupación en [T06.2](../action-engine/02-operation-lifecycle.md). retry_count por paso actual (cinco adicionales), historial completo y catálogo de outcomes, lease30s/renovación10s, replay HTTP siete días en [T06.5](../action-engine/05-claims-idempotency.md). next_run_at es disponibilidad técnica, no sustituye fecha efectiva tras backoff; derivación exacta multipaso y recuperación de intentos pendientes. Barrera destino/cuerpo y orden efectivo en [T06.4](../action-engine/04-transactions-causality.md). Sin cambios físicos; comentarios y restricciones detalladas a validar antes de DDL.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.6](../action-engine/06-reservations.md): reservas no caducan por lease/revisión; terminal sin compromisos activos propios. [T06.7B](../action-engine/07b-combat-turns.md): calendario inmutable, fecha efectiva del siguiente paso=min(turno, huidas, límite), next_run_at técnico, agrupar mismo instante. [T06.7C](../action-engine/07c-combat-outcomes.md): resultado terminal y rescate atómicos, ciclos Nul sin operaciones ficticias, excepción presencia antes de contratación; rescate ordinario pendiente.

## Precisión T11.7–9 (v0.33.0)

Idempotencia bajo autorización actual, recuperar únicamente proyección permitida sin repetir efectos; no volver a exigir condiciones de negocio previas al efecto ya confirmado. `operations.rng_seed` inmutable, privada; no cambia en rotación de raíz. Eventos independientes usan columna nueva en diccionario 12, no nueva tabla. [T11.7](../security/07-authorization.md) · [T11.9](../security/09-cryptography-secrets.md).



## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](../../consolidation/03-navigation-recovery.md): distancias canónicas9, consumo ceil micro mín1, duración ceil ms mín1000, exploración tasa100 mín5 máx180, rescate ordinario precio0 duración3600000, hull_restore_pct NULL, no cancelable, destino natal, conserva carga, protegido en tránsito. No cambio de columnas, revisar persistencia del contrato/revalidación de rescate y suministro/auditoría en R01.6; precisión real T13.
