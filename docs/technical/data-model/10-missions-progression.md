# T03 — Parte 10/12 — NPC, misiones y progresión

**TDD v0.5.0 · 10 de diciembre de 2026 · Parte aprobada.** Diseño, no DDL ejecutable.

[Índice T03](../data-model.md) · [Reglas de cálculo](../calculation-rules.md) · [NPC y misiones](../../npcs-missions.md) · [Progresión](../../progression.md) · [Logros](../../achievement-catalog.md) · [Vestigios](../../lore/fragments.md)

Campos no marcados NULL se interpretan NOT NULL, pendientes de validación física. PK independiente autoincremental; PK compartida no autoincremental. Todas las tablas tienen los dos timestamps UTC y comentarios SQL en castellano. FK, tipos y acciones referenciales: ver schema-integrity.md y validación física posterior.

### `npc_roles`

**Comentario SQL de tabla:** Catálogo de profesiones y funciones de NPC.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de profesión |
| `code` | VARCHAR(32), NOT NULL | — | Código interno estable |
| `installation_type_id` | INT UNSIGNED, NOT NULL | — | Tipo de instalación donde ejerce |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `is_active` | BOOLEAN, NOT NULL | — | Profesión habilitada para generación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code), FK installation_types. Mercader/market, vendedor/shipyard, ingeniero/workshop, proveedor/supply, agente e informador/missions. Denominaciones UI ngx-translate. Bazar sin NPC.

### `npc_portraits`

**Comentario SQL de tabla:** Catálogo de retratos individuales y reutilizables de NPC.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de retrato |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización representada |
| `code` | VARCHAR(48), NOT NULL | — | Código interno estable |
| `image_path` | VARCHAR(255), NOT NULL | — | Ruta versionada WebP |
| `is_procedural` | BOOLEAN, NOT NULL | — | Puede reutilizarse en NPC procedurales |
| `is_active` | BOOLEAN, NOT NULL | — | Disponible para nuevas asignaciones |
| `revision` | BIGINT, NOT NULL | — | Revisión gráfica |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(race_id,code), FK races. 36 natales exclusivos, 72 genéricos reutilizables (6+12 por raza). No Nul ni reutilizar retratos natales. No regenerar identidad al reset.

### `npc_name_pool`

**Comentario SQL de tabla:** Catálogo de nombres para generar identidades NPC por civilización.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de entrada |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización del nombre |
| `name_part_type` | VARCHAR(20), NOT NULL | — | Nombre, apellido o nombre completo |
| `value` | VARCHAR(100), NOT NULL | — | Fragmento de nombre disponible |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso relativo de selección |
| `is_active` | BOOLEAN, NOT NULL | — | Entrada disponible para generación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(race_id,name_part_type,value), FK races. Nombres culturales, catálogo definitivo pendiente; nombre generado persistente, cambios del pool no retroactivos.

### `npcs`

**Comentario SQL de tabla:** Identidades persistentes de NPC responsables de instalaciones públicas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del NPC |
| `code` | VARCHAR(80), NULL | — | Código editorial estable de NPC manual |
| `installation_id` | BIGINT, NOT NULL | — | Instalación donde ejerce |
| `role_id` | INT UNSIGNED, NOT NULL | — | Profesión |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización |
| `portrait_id` | INT UNSIGNED, NOT NULL | — | Retrato asignado permanentemente |
| `name` | VARCHAR(100), NOT NULL | — | Nombre propio |
| `personality_code` | VARCHAR(24), NOT NULL | — | Personalidad narrativa |
| `is_procedural` | BOOLEAN, NOT NULL | — | Identidad procedural |
| `revision` | BIGINT, NOT NULL | — | Revisión de datos |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(installation_id,role_id), UNIQUE(code) cuando informado; FK public_installations/npc_roles/races/npc_portraits (misma raza), función compatible con instalación. Nombres no únicos. Personalidades friendly/professional/reserved/curious/proud/distrustful, sin efecto económico. Informador garantizado natal y 50% procedural; neutralidad política independiente de raza/arquitectura.

### `npc_translations`

**Comentario SQL de tabla:** Biografías y textos particulares traducibles de NPC persistentes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de traducción |
| `npc_id` | BIGINT, NOT NULL | — | NPC descrito |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `biography` | TEXT, NULL | — | Biografía individual |
| `greeting` | TEXT, NULL | — | Saludo particular |
| `farewell` | TEXT, NULL | — | Despedida particular |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(npc_id,language_id), FK npcs/languages. Natales específicos; procedural preferentemente plantillas. Nombre propio no traducido.

### `npc_dialogue_templates`

**Comentario SQL de tabla:** Plantillas narrativas adaptadas a NPC y relación diplomática.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de plantilla |
| `code` | VARCHAR(80), NOT NULL | — | Código interno estable |
| `npc_id` | BIGINT, NULL | — | NPC particular compatible |
| `race_id` | INT UNSIGNED, NULL | — | Civilización NPC compatible |
| `role_id` | INT UNSIGNED, NULL | — | Profesión compatible |
| `personality_code` | VARCHAR(24), NULL | — | Personalidad compatible |
| `relationship_code` | VARCHAR(24), NULL | — | Relación diplomática efectiva compatible |
| `dialogue_type` | VARCHAR(32), NOT NULL | — | Tipo saludo, consejo, despedida, historia u otro |
| `topic_code` | VARCHAR(48), NULL | — | Tema de conversación |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso relativo de selección |
| `is_active` | BOOLEAN, NOT NULL | — | Plantilla habilitada |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Código estable único por convención; FK npcs/races/npc_roles. Opciones cerradas, selección compatible, no chatbot/IA generativa ni revelación cartográfica/vestigios, créditos o reputación por diálogo. Informador accesible hostil. Texto pendiente.

### `npc_dialogue_translations`

**Comentario SQL de tabla:** Contenido traducible de plantillas de diálogo y opciones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de traducción |
| `dialogue_template_id` | INT UNSIGNED, NOT NULL | — | Plantilla traducida |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `option_label` | VARCHAR(150), NULL | — | Texto de opción de interacción |
| `body` | TEXT, NOT NULL | — | Texto narrativo mostrado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(dialogue_template_id,language_id), FK npc_dialogue_templates/languages.

### `mission_categories`

**Comentario SQL de tabla:** Categorías de encargos ordinarios y pesos de generación.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de categoría |
| `code` | VARCHAR(32), NOT NULL | — | Código interno estable |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso relativo de generación |
| `is_active` | BOOLEAN, NOT NULL | — | Categoría habilitada |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code) por convención; ocho categorías, denominaciones UI traducibles por código. No profesión o nivel del jugador.

### `mission_difficulties`

**Comentario SQL de tabla:** Dificultades y condiciones generales de recompensa y duración de misión.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de dificultad |
| `tier` | TINYINT UNSIGNED, NOT NULL | — | Nivel I–V |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso de generación |
| `min_reward_credits` | BIGINT, NOT NULL | — | Recompensa ordinaria mínima |
| `max_reward_credits` | BIGINT, NOT NULL | — | Recompensa ordinaria máxima |
| `deadline_duration_s` | INT UNSIGNED, NOT NULL | — | Plazo desde aceptación en segundos |
| `reputation_reward` | SMALLINT, NOT NULL | — | Reputación base contratante |
| `assistance_duration_s` | INT UNSIGNED, NOT NULL | — | Duración asistencia ordinaria |
| `min_assistance_reward` | BIGINT, NOT NULL | — | Recompensa mínima de asistencia |
| `max_assistance_reward` | BIGINT, NOT NULL | — | Recompensa máxima de asistencia |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(tier), min<=max, valores iniciales en reglas. Asistencia usa intervalo propio, no premio ordinario adicional.

### `mission_race_preferences`

**Comentario SQL de tabla:** Modificadores raciales de pesos de generación de encargos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de preferencia |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización contratante |
| `category_id` | INT UNSIGNED, NOT NULL | — | Categoría favorecida |
| `resource_type_filter` | VARCHAR(16), NOT NULL | — | Filtro mineral, gas o cualquier tipo |
| `weight_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador del peso |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(race_id,category_id,resource_type_filter), FK races/mission_categories. Afiliación del centro, no raza particular NPC o jugador. Neutral sin preferencia.

### `mission_objective_ranges`

**Comentario SQL de tabla:** Intervalos de cantidades, distancias y objetivos para generar misiones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de intervalo |
| `category_id` | INT UNSIGNED, NOT NULL | — | Categoría de misión |
| `difficulty_id` | INT UNSIGNED, NOT NULL | — | Dificultad |
| `parameter_code` | VARCHAR(40), NOT NULL | — | Magnitud del intervalo |
| `scope_code` | VARCHAR(40), NOT NULL | — | Ámbito específico del intervalo |
| `min_value` | BIGINT, NOT NULL | — | Valor mínimo |
| `max_value` | BIGINT, NOT NULL | — | Valor máximo |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(category_id,difficulty_id,parameter_code,scope_code); FK mission_categories/mission_difficulties; min<=max, combinaciones no admitidas no se generan. Tablas iniciales abajo.

### `mission_templates`

**Comentario SQL de tabla:** Plantillas configurables de misiones ordinarias, iniciación y especiales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de plantilla |
| `code` | VARCHAR(80), NOT NULL | — | Código interno estable |
| `mission_kind` | VARCHAR(24), NOT NULL | — | Clase ordinaria, iniciación o especial |
| `category_id` | INT UNSIGNED, NULL | — | Categoría funcional |
| `min_difficulty_id` | INT UNSIGNED, NULL | — | Dificultad mínima |
| `max_difficulty_id` | INT UNSIGNED, NULL | — | Dificultad máxima |
| `race_id` | INT UNSIGNED, NULL | — | Afiliación contratante específica |
| `objective_schema` | JSON, NOT NULL | — | Definición estructurada de objetivos admitidos |
| `generation_constraints` | JSON, NOT NULL | — | Restricciones de generación |
| `reward_configuration` | JSON, NULL | — | Excepciones autorizadas de recompensa |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso relativo de plantilla |
| `sequence_number` | INT UNSIGNED, NULL | — | Orden de iniciación o serie |
| `is_active` | BOOLEAN, NOT NULL | — | Plantilla habilitada |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code) por convención, FK categorías/dificultades/razas. JSON validado con esquema cerrado, no ejecución PHP/SQL/JS ni fórmulas arbitrarias admin. Nuevas mecánicas requieren código. Manuales narrativas con reglas propias, no campaña obligatoria.

### `mission_template_translations`

**Comentario SQL de tabla:** Textos localizados y variables narrativas de plantillas de misiones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de traducción |
| `template_id` | INT UNSIGNED, NOT NULL | — | Plantilla traducida |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `title` | VARCHAR(150), NOT NULL | — | Título localizado |
| `description` | TEXT, NOT NULL | — | Descripción con variables autorizadas |
| `completion_text` | TEXT, NULL | — | Texto al completar o entregar |
| `revision` | BIGINT, NOT NULL | — | Revisión del contenido |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(template_id,language_id), FK mission_templates/languages. Variables de objetivos estables, idioma no cambia misión. Snapshot de contenido/versiones para misiones contratadas.

### `mission_daily_catalogs`

**Comentario SQL de tabla:** Catálogos diarios personales de encargos ordinarios por centro.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de catálogo |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje destinatario |
| `installation_id` | BIGINT, NOT NULL | — | Centro de misiones |
| `cycle_date` | DATE, NOT NULL | — | Fecha UTC identificativa de ciclo |
| `generation_seed` | CHAR(64), NOT NULL | — | Semilla privada de generación |
| `rules_version` | BIGINT, NOT NULL | — | Versión de reglas |
| `generated_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de generación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK rules_version → game_rule_versions.id.

- UNIQUE(player_id,installation_id,cycle_date), FK players/public_installations. Primera consulta del ciclo 03:00 UTC genera/persiste cinco ofertas atómicamente; no reset de aceptadas, ni regenerar por consulta, reconexión, entrega/abandono. Semilla privada servidor, no predecible por cliente; alcance de reglas y retención pendientes.

### `player_missions`

**Comentario SQL de tabla:** Encargos personales y condiciones contratadas, recompensas y estado.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente de misión |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje destinatario |
| `daily_catalog_id` | BIGINT, NULL | — | Catálogo diario de origen |
| `offer_position` | TINYINT UNSIGNED, NULL | — | Posición dentro del catálogo |
| `template_id` | INT UNSIGNED, NOT NULL | — | Plantilla de origen |
| `rules_version` | BIGINT, NOT NULL | — | Versión efectiva de las reglas contratadas |
| `template_revision` | BIGINT, NOT NULL | — | Revisión utilizada |
| `mission_kind` | VARCHAR(24), NOT NULL | — | Clase de misión |
| `category_id` | INT UNSIGNED, NULL | — | Categoría funcional |
| `difficulty_id` | INT UNSIGNED, NULL | — | Dificultad |
| `contractor_npc_id` | BIGINT, NULL | — | NPC contratante |
| `contractor_race_id` | INT UNSIGNED, NULL | — | Civilización contratante, NULL neutral |
| `origin_installation_id` | BIGINT, NULL | — | Instalación de origen |
| `delivery_installation_id` | BIGINT, NULL | — | Instalación de entrega |
| `status` | VARCHAR(24), NOT NULL | — | Estado actual |
| `objective_digest` | CHAR(64), NOT NULL | — | Huella canónica de objetivos y condiciones |
| `narrative_snapshot` | JSON, NOT NULL | — | Textos y variables de misión |
| `rules_snapshot` | JSON, NOT NULL | — | Condiciones y parámetros fijados |
| `base_reward_credits` | BIGINT, NOT NULL | — | Recompensa monetaria ordinaria |
| `compensation_credits` | BIGINT, NOT NULL | — | Compensación de suministro |
| `deadline_duration_s` | INT UNSIGNED, NULL | — | Plazo contratado desde aceptación |
| `accepted_at` | DATETIME(3), NULL | — | Fecha UTC de aceptación |
| `expires_at` | DATETIME(3), NULL | — | Fecha UTC límite de entrega |
| `objectives_completed_at` | DATETIME(3), NULL | — | Fecha UTC de cumplimiento de objetivos |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de resolución definitiva |
| `resolution_reason` | VARCHAR(40), NULL | — | Motivo de resolución |
| `credit_movement_id` | BIGINT, NULL | — | Movimiento económico de recompensa |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de mercancías de entrega |
| `revision` | BIGINT, NOT NULL | — | Revisión de estado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK rules_version → game_rule_versions.id; unicidad condicional por personaje y plantilla para iniciación, no ordinarias.

- UNIQUE(daily_catalog_id,offer_position); FK players, catálogos, plantillas, categoría/dificultad, npcs/races, public_installations y movimientos. Catálogo/posición obligatorios ordinarias; otros tipos independientes. Cinco ordinarias activas+ready, bloqueo jugador; no objetivos/condiciones idénticos en oferta ni simultáneos activos, digest canónico. available/active/ready_to_deliver/completed/abandoned/expired/failed; oferta expira al ciclo sin contar caducidad de aceptada. Suministro puede regresar active si existencias cambian. Fijar recompensa y condiciones al aceptar, reloj real offline, no congelar plazo al cumplir. Entregar antes del vencimiento. Hostilidad posterior no impide entrega. Iniciación/especial sin límite ordinario.

### `player_mission_objectives`

**Comentario SQL de tabla:** Objetivos concretos, restricciones y progreso de misiones personales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de objetivo |
| `player_mission_id` | BIGINT, NOT NULL | — | Misión propietaria |
| `objective_order` | INT UNSIGNED, NOT NULL | — | Orden del objetivo |
| `objective_type` | VARCHAR(40), NOT NULL | — | Tipo de objetivo evaluado |
| `resource_id` | INT UNSIGNED, NULL | — | Recurso requerido |
| `system_id` | BIGINT, NULL | — | Sistema requerido |
| `body_id` | BIGINT, NULL | — | Cuerpo requerido |
| `ship_model_id` | INT UNSIGNED, NULL | — | Modelo enemigo requerido |
| `installation_id` | BIGINT, NULL | — | Instalación requerida |
| `target_quantity` | BIGINT, NOT NULL | — | Cantidad objetivo |
| `current_quantity` | BIGINT, NOT NULL | — | Progreso acumulativo confirmado |
| `conditions_snapshot` | JSON, NULL | — | Restricciones adicionales fijadas |
| `completed_at` | DATETIME(3), NULL | — | Fecha UTC de cumplimiento |
| `revision` | BIGINT, NOT NULL | — | Revisión del objetivo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_mission_id,objective_order), FK player_missions/resources/star_systems/celestial_bodies/ship_models/public_installations. Contexto según tipo; validar coherencia. No revelar objetivo oculto. Suministro existencias dinámicas, no acumulación ni reserva permanente. Acumulativos solo hechos elegibles posteriores a aceptación.

### `mission_objective_contributions`

**Comentario SQL de tabla:** Contribuciones confirmadas de acciones al progreso de objetivos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de contribución |
| `objective_id` | BIGINT, NOT NULL | — | Objetivo beneficiado |
| `distinct_subject_key` | VARCHAR(128), NULL | — | Clave canónica de sujeto distinto cuando el objetivo lo requiere |
| `event_key` | VARCHAR(128), NOT NULL | — | Identificador estable de acontecimiento original |
| `operation_id` | BIGINT, NULL | — | Operación temporal de origen |
| `quantity` | BIGINT, NOT NULL | — | Cantidad de progreso reconocida |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(objective_id,event_key), UNIQUE(objective_id,distinct_subject_key) cuando corresponda, FK objetivos/operations. Evento puede contribuir a varias compatibles, nunca dos veces a misma; objetivos de cuerpos/sistemas distintos exigen identidad de objeto y no solo evento. Entrega de recursos no usa este progreso acumulativo.

### `mission_reputation_effects`

**Comentario SQL de tabla:** Consecuencias diplomáticas contratadas y aplicadas por misiones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de consecuencia |
| `player_mission_id` | BIGINT, NOT NULL | — | Misión de origen |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización afectada |
| `planned_delta` | SMALLINT, NOT NULL | — | Variación fijada |
| `applied_delta` | SMALLINT, NULL | — | Variación realmente aplicada |
| `reputation_history_id` | BIGINT, NULL | — | Movimiento diplomático asociado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_mission_id,race_id), FK misiones/races/player_reputation_history. Aplicar solo al completar/entregar, limitar −100/+100; no duplicar historial. Neutral/iniciación/emergencia sin reputación. Reconciliación +10 directa sin cruzada.

### `mission_assistance_operations`

**Comentario SQL de tabla:** Operaciones temporales de asistencia vinculadas a encargos personales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal |
| `player_mission_id` | BIGINT, NOT NULL | — | Misión asociada |
| `installation_id` | BIGINT, NOT NULL | — | Instalación de asistencia |
| `assistance_type` | VARCHAR(24), NOT NULL | — | Ordinaria, económica o reconciliación |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva |
| `reward_snapshot` | JSON, NOT NULL | — | Condiciones de recompensa fijadas |
| `objective_contribution_id` | BIGINT, NULL | — | Contribución al objetivo al terminar |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations, FK player_missions/public_installations/mission_objective_contributions. Varios intentos si cancela, sin avance parcial; ocupa acción principal, persiste offline. Ordinaria entrega normal; económica/reconciliación resolución automática al terminar, propuesta aprobada.

### `mission_special_daily_usage`

**Comentario SQL de tabla:** Utilización diaria de encargos especiales limitados por personaje y civilización.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de registro |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje beneficiario |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización relacionada |
| `special_type` | VARCHAR(32), NOT NULL | — | Tipo de encargo especial |
| `cycle_date` | DATE, NOT NULL | — | Ciclo diario |
| `player_mission_id` | BIGINT, NOT NULL | — | Misión que usa disponibilidad |
| `status` | VARCHAR(20), NOT NULL | — | Estado reservado, consumido o liberado |
| `consumed_at` | DATETIME(3), NULL | — | Fecha UTC de utilización efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,race_id,special_type,cycle_date), FK players/races/player_missions. Inicialmente reconciliación, reservar al aceptar, consumir al éxito, cancelación permite reintento sin beneficio; marcar released y reutilizar fila con nueva referencia a misión al reservar de nuevo; conservar la misión cancelada; imputar al ciclo de inicio aunque termine tras 03:00 (T04.5.7), orden temporal T06. No imponer este límite a asistencia económica.

### `lore_fragments`

**Comentario SQL de tabla:** Catálogo de fragmentos históricos coleccionables.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador permanente de vestigio |
| `code` | VARCHAR(32), NOT NULL | — | Código editorial estable |
| `race_id` | INT UNSIGNED, NULL | — | Civilización relacionada, NULL historia común |
| `era_code` | VARCHAR(32), NOT NULL | — | Época narrativa |
| `collection_number` | INT UNSIGNED, NOT NULL | — | Número permanente de colección |
| `is_active` | BOOLEAN, NOT NULL | — | Disponible para nuevos hallazgos |
| `revision` | BIGINT, NOT NULL | — | Revisión editorial |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code), UNIQUE(collection_number), FK races incluye Nul. 6 por cada una de 7 razas y 8 comunes; 50 iniciales. Textos revisión editorial pendiente, no renumerar al ampliar. Sin objetos físicos, moneda, reputación o ventajas.

### `lore_fragment_translations`

**Comentario SQL de tabla:** Títulos y textos históricos traducibles de vestigios.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de traducción |
| `fragment_id` | INT UNSIGNED, NOT NULL | — | Vestigio traducido |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `title` | VARCHAR(150), NOT NULL | — | Título localizado |
| `body` | TEXT, NOT NULL | — | Fragmento histórico desbloqueable |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(fragment_id,language_id), FK lore_fragments/languages. No enviar texto no descubierto ni distribuirlo en JSON público de UI.

### `player_lore_fragments`

**Comentario SQL de tabla:** Vestigios históricos descubiertos permanentemente por personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del hallazgo |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje que encuentra vestigio |
| `fragment_id` | INT UNSIGNED, NOT NULL | — | Vestigio descubierto |
| `operation_id` | BIGINT, NOT NULL | — | Extracción que produjo hallazgo |
| `found_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de descubrimiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,fragment_id), UNIQUE(operation_id), FK players/lore_fragments/operations. 1% configurable por extracción completada, elegir uniformemente entre activos no poseídos, sin duplicados. Si colección completa no hallazgo. Automático, permanente, sin intercambio.

### `player_statistics`

**Comentario SQL de tabla:** Contadores acumulados y récords personales permanentes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje propietario |
| `systems_visited` | BIGINT, NOT NULL | — | Sistemas distintos visitados personalmente |
| `systems_discovered` | BIGINT, NOT NULL | — | Primeros descubrimientos globales de sistemas |
| `nul_systems_visited` | BIGINT, NOT NULL | — | Sistemas Nul distintos visitados |
| `planets_explored` | BIGINT, NOT NULL | — | Planetas distintos explorados personalmente |
| `moons_explored` | BIGINT, NOT NULL | — | Lunas distintas exploradas personalmente |
| `planets_discovered` | BIGINT, NOT NULL | — | Primeros descubrimientos globales de planetas |
| `moons_discovered` | BIGINT, NOT NULL | — | Primeros descubrimientos globales de lunas |
| `installations_discovered` | BIGINT, NOT NULL | — | Instalaciones distintas localizadas personalmente |
| `interstellar_travels` | BIGINT, NOT NULL | — | Número acumulado de viajes interestelares completados |
| `interstellar_jumps` | BIGINT, NOT NULL | — | Conexiones recorridas en viajes interestelares completados |
| `internal_travels` | BIGINT, NOT NULL | — | Viajes internos completados |
| `interstellar_distance_ly` | DECIMAL(24,6), NOT NULL | — | Distancia interestelar acumulada en años luz |
| `internal_distance_au` | DECIMAL(24,6), NOT NULL | — | Distancia interna acumulada en UA |
| `mineral_extractions` | BIGINT, NOT NULL | — | Extracciones minerales completadas |
| `gas_extractions` | BIGINT, NOT NULL | — | Extracciones gaseosas completadas |
| `minerals_extracted` | BIGINT, NOT NULL | — | Unidades minerales extraídas |
| `gases_extracted` | BIGINT, NOT NULL | — | Unidades gaseosas extraídas |
| `credits_earned` | BIGINT, NOT NULL | — | Créditos ingresados después de dotación inicial |
| `credits_spent` | BIGINT, NOT NULL | — | Créditos gastados o perdidos |
| `npc_purchases` | BIGINT, NOT NULL | — | Compras efectivas a NPC |
| `npc_sales` | BIGINT, NOT NULL | — | Ventas efectivas a NPC |
| `direct_trades` | BIGINT, NOT NULL | — | Intercambios directos completados |
| `bazaar_purchases` | BIGINT, NOT NULL | — | Compras efectuadas en bazar |
| `bazaar_sales` | BIGINT, NOT NULL | — | Ventas efectuadas en bazar |
| `mission_credits_earned` | BIGINT, NOT NULL | — | Créditos concedidos por misiones |
| `discovery_credits_earned` | BIGINT, NOT NULL | — | Créditos concedidos por descubrimientos |
| `combat_credits_earned` | BIGINT, NOT NULL | — | Créditos obtenidos en combate |
| `combat_credits_lost` | BIGINT, NOT NULL | — | Créditos perdidos en combate |
| `ships_purchased` | BIGINT, NOT NULL | — | Naves compradas |
| `ships_sold` | BIGINT, NOT NULL | — | Naves vendidas |
| `bases_built` | BIGINT, NOT NULL | — | Bases construidas históricamente |
| `repairs_completed` | BIGINT, NOT NULL | — | Reparaciones completadas |
| `veltrio_consumed` | DECIMAL(24,6), NOT NULL | — | Veltrio consumido acumulado |
| `astralio_consumed` | DECIMAL(24,6), NOT NULL | — | Astralio consumido acumulado |
| `max_credit_balance` | BIGINT, NOT NULL | — | Mayor saldo total alcanzado |
| `max_mineral_extraction` | BIGINT, NOT NULL | — | Mayor extracción mineral individual |
| `max_gas_extraction` | BIGINT, NOT NULL | — | Mayor extracción gaseosa individual |
| `max_mission_reward` | BIGINT, NOT NULL | — | Mayor recompensa individual de misión |
| `max_interstellar_jump_ly` | DECIMAL(18,6), NOT NULL | — | Salto interestelar individual más largo |
| `max_owned_ships` | INT UNSIGNED, NOT NULL | — | Máximo histórico de naves simultáneas |
| `revision` | BIGINT, NOT NULL | — | Revisión de estadísticas |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK players. No negativos. Inicio: systems_visited=1 (natal, no descubrimiento ni logro de salir), max_credit_balance=5000, max_owned_ships=1; resto contadores de acciones a cero. No sumar dotación a ingresos; récord saldo total incluye reservas. Salto múltiple cuenta 1 y distancia total; rescates/traslados no viajes motor. Conocidos, saldo actual, propiedad y nivel derivados de tablas existentes; natal preexplorado no acción. Distintos por conocimiento/autoría, no repetición. Actualizar con transacción de hecho confirmado.

### `player_resource_statistics`

**Comentario SQL de tabla:** Estadísticas acumuladas de extracción personal por recurso.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de estadística |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `resource_id` | INT UNSIGNED, NOT NULL | — | Recurso natural |
| `extractions_completed` | BIGINT, NOT NULL | — | Extracciones completadas de recurso |
| `total_quantity` | BIGINT, NOT NULL | — | Cantidad obtenida personalmente |
| `max_extraction_quantity` | BIGINT, NOT NULL | — | Mayor cantidad de extracción |
| `first_extracted_at` | DATETIME(3), NOT NULL | — | Fecha UTC primera extracción |
| `last_extracted_at` | DATETIME(3), NOT NULL | — | Fecha UTC última extracción |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,resource_id), FK players/resources. Solo extracción propia completada, no compra, regalos, botín, reserva o cancelación. Colección recurso derivada, no tabla aparte.

### `player_combat_statistics`

**Comentario SQL de tabla:** Estadísticas acumuladas de combate diferenciadas por modalidad.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de estadística |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `combat_type` | VARCHAR(16), NOT NULL | — | Modalidad pvp o nul (PvE) |
| `completed_combats` | BIGINT, NOT NULL | — | Combates finalizados |
| `victories` | BIGINT, NOT NULL | — | Victorias reales |
| `defeats` | BIGINT, NOT NULL | — | Derrotas |
| `own_escapes` | BIGINT, NOT NULL | — | Huidas propias exitosas |
| `opponent_escapes` | BIGINT, NOT NULL | — | Huidas de adversario |
| `timeouts` | BIGINT, NOT NULL | — | Combates sin vencedor por límite |
| `attacker_combats` | BIGINT, NOT NULL | — | Combates como agresor PvP |
| `defender_combats` | BIGINT, NOT NULL | — | Combates como defensor PvP |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Códigos internos pvp/nul; PvE solo etiqueta de interfaz.

- UNIQUE(player_id,combat_type), FK players. Porcentaje=100 victorias/finalizados, 0 si denominador 0. Huida ajena no victoria. Actualizar al finalizar incluso offline, no rankings PvP. Canon de códigos PvE/nul y resolución doble huida en parte 12/T06.

### `player_nul_statistics`

**Comentario SQL de tabla:** Resultados acumulados de combate contra cada modelo Nul.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de estadística |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `ship_model_id` | INT UNSIGNED, NOT NULL | — | Modelo enemigo Nul |
| `victories` | BIGINT, NOT NULL | — | Enemigos de modelo derrotados |
| `defeats` | BIGINT, NOT NULL | — | Derrotas sufridas contra modelo |
| `first_victory_at` | DATETIME(3), NULL | — | Primera victoria |
| `last_victory_at` | DATETIME(3), NULL | — | Última victoria |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,ship_model_id), FK players/ship_models, solo Nul. Logros y ranking por victorias reales.

### `player_mission_statistics`

**Comentario SQL de tabla:** Contadores de misiones por clase, categoría y dificultad.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de estadística |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `mission_kind` | VARCHAR(24), NOT NULL | — | Clase de misión |
| `category_id` | INT UNSIGNED, NULL | — | Categoría |
| `difficulty_id` | INT UNSIGNED, NULL | — | Dificultad |
| `completed_count` | BIGINT, NOT NULL | — | Misiones entregadas satisfactoriamente |
| `abandoned_count` | BIGINT, NOT NULL | — | Misiones abandonadas |
| `expired_count` | BIGINT, NOT NULL | — | Misiones caducadas |
| `failed_count` | BIGINT, NOT NULL | — | Misiones fracasadas |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players/mission_categories/mission_difficulties; una fila por combinación de dimensiones; UNIQUE con NULL no basta, claves normalizadas o equivalente por decidir, no IDs ficticios. Iniciación separada, oferta no aceptada expirada no cuenta. Completada significa recompensa confirmada.

### `player_ship_model_collection`

**Comentario SQL de tabla:** Colección histórica de modelos de nave poseídos alguna vez.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de colección |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `ship_model_id` | INT UNSIGNED, NOT NULL | — | Modelo adquirido |
| `first_acquired_at` | DATETIME(3), NOT NULL | — | Primera adquisición |
| `acquisition_count` | BIGINT, NOT NULL | — | Número histórico de adquisiciones |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,ship_model_id), FK players/ship_models. Incluye nave inicial, solo jugables, conserva tras venta; 36 originales, ampliable.

### `player_component_collection`

**Comentario SQL de tabla:** Modelos de componentes instalados históricamente.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de registro |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `component_model_id` | INT UNSIGNED, NOT NULL | — | Modelo instalado |
| `first_installed_at` | DATETIME(3), NOT NULL | — | Primera instalación efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,component_model_id), FK players/component_models. Incluye 10 iniciales, no cuenta reinstalación como nueva mejora, sin logro de mejora artificial. Estadística histórica, no nueva pantalla de colección comprometida.

### `achievement_definitions`

**Comentario SQL de tabla:** Catálogo configurable de logros y reconocimientos permanentes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador permanente de logro |
| `code` | VARCHAR(32), NOT NULL | — | Código interno estable |
| `category_code` | VARCHAR(32), NOT NULL | — | Categoría de progresión |
| `icon_code` | VARCHAR(48), NOT NULL | — | Identificador de icono vectorial |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `is_active` | BOOLEAN, NOT NULL | — | Habilitado para nuevas concesiones |
| `revision` | BIGINT, NOT NULL | — | Revisión de definición |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code). 42 logros, 7 grupos de 6; todos visibles, no XP, puntos, premio, ventaja, antigüedad, PvP, logros ocultos o repetibles.

### `achievement_translations`

**Comentario SQL de tabla:** Nombres, descripciones y requisitos localizados de logros.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de traducción |
| `achievement_id` | INT UNSIGNED, NOT NULL | — | Logro traducido |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado |
| `description` | TEXT, NOT NULL | — | Descripción de logro |
| `requirement_text` | TEXT, NOT NULL | — | Explicación visible de requisitos |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(achievement_id,language_id), FK achievement_definitions/languages.

### `achievement_conditions`

**Comentario SQL de tabla:** Condiciones estructuradas de desbloqueo de logros.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de condición |
| `achievement_id` | INT UNSIGNED, NOT NULL | — | Logro asociado |
| `condition_order` | INT UNSIGNED, NOT NULL | — | Orden de condición |
| `condition_type` | VARCHAR(48), NOT NULL | — | Tipo reconocido por evaluador |
| `target_value` | BIGINT, NOT NULL | — | Umbral exigido |
| `resource_id` | INT UNSIGNED, NULL | — | Recurso específico |
| `ship_model_id` | INT UNSIGNED, NULL | — | Modelo específico |
| `fragment_id` | INT UNSIGNED, NULL | — | Vestigio específico |
| `conditions_config` | JSON, NULL | — | Parámetros adicionales validados |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(achievement_id,condition_order), FK achievement_definitions/resources/ship_models/lore_fragments. AND de condiciones v1; evaluadores cerrados, no código arbitrario. Conjuntos originales 25 recursos, 50 vestigios, 5 Nul mediante una condición por elemento, no total dinámico. Todos los requisitos en achievement-catalog.md.

### `player_achievements`

**Comentario SQL de tabla:** Logros desbloqueados y evidencias de concesión.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de concesión |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje que desbloquea |
| `achievement_id` | INT UNSIGNED, NOT NULL | — | Logro concedido |
| `achievement_revision` | BIGINT, NOT NULL | — | Revisión de condición al conceder |
| `source_event_key` | VARCHAR(128), NULL | — | Acontecimiento que originó concesión |
| `unlocked_at` | DATETIME(3), NOT NULL | — | Fecha UTC de desbloqueo |
| `is_retroactive` | BOOLEAN, NOT NULL | — | Concedido retroactivamente |
| `evidence_snapshot` | JSON, NOT NULL | — | Evidencia mínima de cumplimiento |
| `revoked_at` | DATETIME(3), NULL | — | Revocación administrativa excepcional |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,achievement_id), FK players/achievement_definitions. Automático, permanente, sin duplicados, offline, salvo revocación auditada por error/fraude. Retroactividad solo evidencia suficiente; fecha de concesión real, hito histórico separado en evidencia si conocido. featured_achievement_id en player_preferences, validar propiedad y no revocado, limpiar destacado si revoca; no título separado.

### `player_activity_events`

**Comentario SQL de tabla:** Índice cronológico privado de acontecimientos relevantes del personaje.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de acontecimiento |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `event_key` | VARCHAR(128), NOT NULL | — | Identificador estable de acontecimiento |
| `category_code` | VARCHAR(32), NOT NULL | — | Categoría de registro |
| `event_type` | VARCHAR(48), NOT NULL | — | Tipo concreto de acontecimiento |
| `operation_id` | BIGINT, NULL | — | Operación relacionada |
| `summary_data` | JSON, NOT NULL | — | Información mínima de representación |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,event_key), índice (player_id,effective_at,id), FK players/operations. Proyección privada, no fuente de verdad ni Outbox; 30 iniciales, paginación/filtro, 90 días ordinarios visibles. Depurar no afecta estadísticas, logros, vestigios ni conservación legal/auditada.

### `leaderboard_runs`

**Comentario SQL de tabla:** Ejecuciones diarias de generación de clasificaciones públicas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de ejecución |
| `ranking_code` | VARCHAR(32), NOT NULL | — | Código de clasificación |
| `cycle_date` | DATE, NOT NULL | — | Ciclo diario |
| `status` | VARCHAR(20), NOT NULL | — | Estado de generación |
| `generated_at` | DATETIME(3), NULL | — | Fecha UTC de generación completa |
| `participant_count` | BIGINT, NOT NULL | — | Participantes considerados |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(ranking_code,cycle_date). Seis rankings, 03:00 UTC independiente de reset comercial, acumulados sin reinicio, publicar snapshot completo no parcial; retención técnica y sanciones pendientes.

### `leaderboard_entries`

**Comentario SQL de tabla:** Posiciones y valores de personajes en clasificaciones generadas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de posición |
| `leaderboard_run_id` | BIGINT, NOT NULL | — | Ejecución correspondiente |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje clasificado |
| `rank_position` | INT UNSIGNED, NOT NULL | — | Posición compartida en empate |
| `ranking_value` | BIGINT, NOT NULL | — | Valor acumulado clasificado |
| `display_order` | INT UNSIGNED, NOT NULL | — | Orden estable de presentación |
| `hidden_at` | DATETIME(3), NULL | — | Fecha UTC de exclusión pública anticipada |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(leaderboard_run_id,player_id), UNIQUE(leaderboard_run_id,display_order), FK leaderboard_runs/players. Máximo 100 filas, empate posición compartida, orden interno ID sin exponerlo. Nombre/avatar vigentes, no copia permanente. Desactivar oculta ya, reactivar próximo cálculo, no recalcular posiciones/llenar huecos antes del próximo ciclo. Consulta también verifica preferencia y exclusión, invalidar cachés, no perfil histórico público de excluido.

## Reglas e integración

### NPC y narrativa

36 NPC natales (6 por raza, mismos para todos; fichas raciales), 72 retratos reutilizables, 108 WebP; nombres y personalidad persistentes. Tierra: Elena Torres mercader amable, Marcus Chen vendedor orgulloso, Nadia Okafor ingeniera profesional, Daniel Reed proveedor amable, Sofia Rahman agente profesional, Gabriel Moreau informador curioso. Consultar fichas de todas las razas; biografías y catálogo de nombres/diálogos pendientes de redacción definitiva, no inventar textos. Identidad fijada al materializar sistema; informador 50% procedural y garantizado natal. Afiliación de instalación, raza NPC y arquitectura independientes en santuario. Informador cuenta historia, Gran Ruptura, consejos y teorías contradictorias sobre Nul, sin revelar origen definitivo, mapa, vestigios o recompensas. Opciones cerradas; personalidades solo narrativa.

### Parámetros iniciales de misiones

| Categoría | Peso |
|---|---:|
| Suministro | 25 |
| Extracción | 20 |
| Exploración | 15 |
| Cartografía | 10 |
| Transporte | 10 |
| Combate | 10 |
| Investigación | 5 |
| Asistencia | 5 |

Preferencias ×2 de afiliación: Humanos suministro/transporte, Nexari extracción mineral/suministro mineral, Varkhan combate/transporte, Aqualis extracción gaseosa/suministro gaseoso, Elyth exploración/cartografía, Kryon investigación/extracción mineral. Neutral ninguna. Multiplicar peso base por preferencia y entorno, normalizar elegibles (sin peso si inválido); no alterar automáticamente probabilidades marginales mineral/gas. Entorno/configuración pendiente. Cinco ofertas personales por centro y ciclo, al menos una I y al menos una accesible diplomáticamente salvo Hostil. No exigir categorías distintas, sí evitar objetivos/condiciones idénticos; descartar inválidos, probar alternativas sin generar sistemas nuevos. Generar en primera consulta, no tarea masiva 03:00; cinco aceptadas ordinarias max incl pendientes entrega, reset no altera activas. No reroll por cancelar/abandonar/entregar/reconectar. Catálogo y ofertas atómicos. Si no existen cinco válidas, política de fallback/generación por cerrar sin inventar destinos.

| Dificultad | Peso | Recompensa cr | Plazo h | Reputación | Asistencia min | Premio asistencia cr |
|---|---:|---:|---:|---:|---:|---:|
| I | 35 | 500–1500 | 24 | 2 | 5 | 250–500 |
| II | 30 | 1500–3500 | 48 | 4 | 10 | 500–1000 |
| III | 20 | 3500–7500 | 72 | 6 | 20 | 1000–2000 |
| IV | 10 | 7500–15000 | 120 | 8 | 30 | 2000–3000 |
| V | 5 | 15000–30000 | 168 | 10 | 45 | 3000–4500 |

| Nivel | Común | Poco común | Raro | Muy raro | Excepcional |
|---|---:|---:|---:|---:|---:|
| I | 20–50 | 10–20 | — | — | — |
| II | 50–150 | 30–80 | 10–30 | — | — |
| III | 150–350 | 80–200 | 30–80 | 10–25 | — |
| IV | 350–600 | 200–400 | 80–150 | 25–60 | 5–15 |
| V | 600–1000 | 400–600 | 150–300 | 60–120 | 15–40 |

| Nivel | Cuerpos | Sistemas | Carga | Conexiones de transporte | Combate |
|---|---:|---:|---:|---:|---|
| I | 1–2 | 1 | 10–40 | 0 | 1–2 Specter |
| II | 2–4 | 2–3 | 40–100 | 1–2 | 1–3 Stalker |
| III | 4–6 | 3–5 | 100–250 | 2–4 | 1–3 Ravager |
| IV | 6–10 | 5–8 | 250–500 | 4–6 | 1–3 Oblivion |
| V | 10–15 | 8–12 | 500–1500 | 6–10 | 1–3 Extinction |

Suministro hasta tres recursos distintos, adquiridos antes o después, todos en bodega activa disponibles y consumidos en una entrega, sin reserva permanente; recompensa base + 120% valor base fijado al aceptar, no precio pagado, redondear hacia abajo el importe conjunto una vez. Extracción un recurso, solo propia completada después de aceptar, restricciones reales y conocidas; acumular, conserva recursos. Exploración cuerpos personalmente nuevos tras aceptar, no exigir primer global; cartografía visita nueva/escaneo/región, mapa adquirido no cuenta. Transporte: origen/destino existentes, conocidos y alcanzables, distancia en conexiones; espacio al aceptar, carga especial 1 unidad capacidad por unidad, no good, vinculada bodega, no comercio/traslado/descarte; cambiar activa permite almacenarla, entregar con portadora; rescate ordinario conserva, derrota de portadora destruye y fracasa sin reputación adicional; abandono/caducidad elimina incluso inactiva; no vender nave con carga. FK inventory_mission_cargo.player_mission_id a player_missions. Combate solo victoria Nul tras aceptar, no PvP/huida/empate, recompensa de misión al entregar independiente botín. Investigación hallazgo específico nuevo después de aceptar, no revelar objetivo oculto o generar universo. Asistencia presencial ocupa acción principal, sin materiales, cancelar pierde avance, ordinaria entrega habitual. Especiales manuales configurables con condiciones/plazos propios, no campaña ni objetivos colectivos. No revelar información oculta con generación; validar rutas, objetivos, restricciones, rarezas, exclusividad Nul y viabilidad sin exigir nave óptima salvo capacidad transporte al aceptar.

### Ciclo, entrega y diplomacia

Ciclo=DATE(UTC−3h), nuevo ciclo 03:00 UTC; 02:59 aún previo. Hora configurable con transición controlada. Ofertas ordinarias expiran al final del ciclo si no aceptadas (no contabilizar caducidad de aceptada); cinco activas/ready, sin duplicar objetivo+condiciones. Aceptación no acción principal, fija condiciones/recompensa/plazo; objetivo acumulativo contabiliza hechos posteriores y no se repite por reintento, mismo hecho puede contribuir a múltiples compatibles. Suministro dinámico puede volver active. Entrega presencial origen salvo destino transporte/especiales, antes de expires_at, sin congelar al cumplir; permitir incluso hostilidad posterior. Transacción bloquea misión, verifica estado/plazo/ubicación/objetivos, consume mercancía/carga, concede créditos, aplica reputación, registra estado, estadísticas/logros y Outbox. Abandono/caducidad sin pérdidas de créditos/reputación, pierden progreso/oportunidad; no repetir oferta en ciclo. Caducidad se reconcilia antes de acción aunque worker tarde. Recompensa ordinaria R=2d de reputación inicial (en configuración), aliada +R/2, enemiga −R/2, demás 0, clamp personal −100/+100. Neutral sin consecuencias/restricción; propia relación efectiva E=clamp(personal+afinidad,−100,100). Hostil ≤−60 solo reconciliación/excepciones; −59..−21 I–II; −20..20 I–III; 21..59 I–IV; ≥60 I–V. Mostrar dirección y denominación, nunca puntos exactos ni barras que los revelen.

Asistencia económica natal: saldo <500 cr, 10 min, +500 cr, no rep/recursos/combustible/restricción diplomática; saldo total incl reservas, repetible sin límite diario si vuelve a cumplir al iniciar; conservar recompensa contratada aunque ingreso legítimo posterior; salvaguardas y recuperación efectiva T13. Reconciliación diaria por civilización hostil, 10 min, +10 personal directa, sin pago/cruce, validar hostilidad al aceptar; reservar disponibilidad diaria, consumir al éxito, cancelación reintento legítimo, fila released reutilizable; imputar al ciclo de inicio, nuevo ciclo disponible si sigue Hostil. Especiales recuperación fuera cinco ordinarias, resolución automática al terminar (aprobada), persistentes offline, cancelación sin avance/recompensa. No equiparar ayuda económica con reconciliación ni abuso de reservas. Ocho iniciación opcionales sin caducidad/rep, auto al cumplir, fuera huecos, inicializar por personaje y reconocer objetivos fuera de orden de presentación; respetar secuencia interna de objetivos compuestos. Un solo premio por plantilla/personaje, unicidad condicional según schema-integrity.md, DDL a validar. No repetir al reiniciar.

| Nº | Iniciación | Objetivo | cr |
|---:|---|---|---:|
| 1 | Un nuevo comienzo | Consultar nave e instalaciones natales | 250 |
| 2 | Más allá de casa | Viajar a otro cuerpo natal | 500 |
| 3 | Lo desconocido | Primera exploración | 500 |
| 4 | Los recursos del universo | Primera extracción | 750 |
| 5 | Primeros negocios | Venta mercancía NPC | 500 |
| 6 | Preparando el viaje | Repostar centro abastecimiento | 250 |
| 7 | Nuevos horizontes | Escanear conexiones y viajar a otro sistema | 1500 |
| 8 | Un hogar entre las estrellas | Regresar a natal y transferir mercancías al almacén | 750 |
| | Total | | 5000 |

### Vestigios, estadísticas, logros

1% por extracción propia válida completada, elegir uniforme de no descubiertos, nunca repetidos ni por compra/botín/cancelación. Colección 50 (42 por razas incl Nul, 8 comunes), contenido bloqueado no enviado al cliente. Probabilidad al menos un hallazgo tras n independientes=1−(1−p)^n (100:63,4%, 300:95,1%); esperanza de completar 50 a p=.01:5000 extracciones, no garantía. 50 textos requieren revisión editorial; no modificar historia ni origen Nul. Los vestigios son archivo, no mercancía/recompensa adicional.

Contadores no negativos, estado actual derivado; sumar solo hechos efectivos, estadísticas/colecciones/objetivos/logros en transacción de hecho original, no procesamiento por mensaje WS ni escaneo nocturno masivo. Primeras visitas/distintos por conocimiento, natal visita inicial 1 pero no exploración realizada/descubrimiento; natal conocido se deriva del mapa. Instalaciones localizadas personalmente no duplicar; instalaciones natales conocidas no cuentan como localizadas personalmente. Salto múltiple 1 viaje y N conexiones, contadores separados inicial0, total distancia y récord de conexión individual, rescate/traslado no cuenta; récord saldo total incluye reservas, inicio 5000, max naves 1. Saldo inicial no ingreso, reservas no gasto; reconciliación contable y desglose de operaciones/correcciones pendientes. Contar misiones ordinarias completadas al entregar, no objetivos satisfechos; iniciación aparte; caducidad de oferta no es misión aceptada. Colección naves 36 jugables incluyendo inicial, recursos 25 vía estadísticas, componentes 93 previstos registro histórico (no nueva pantalla obligatoria), vestigios 50. No XP/nivel/profesión, ranking patrimonial o PvP. 42 logros 7×6 según catálogo aprobado íntegro (umbrales enlazados en calculation-rules.md), automáticos y permanentes, sin premios, exigir conjuntos originales por elemento. Progreso de diplomacia no revelar números. Retroactivo con evidencia suficiente, fecha concesión real, fecha hito en snapshot si conocida. No retirar por cambio de umbral/pérdida de saldo; revocación solo error/fraude auditado. Reconocimiento destacado opcional, añadir featured_achievement_id a player_preferences, verificar logro concedido no revocado, retirar gratis; sin títulos independientes. Registro de a bordo 30 últimos, 90 días visibles, filtros/paginación privada, sin muro ni CSV/gráficas temporales v1.

### Clasificaciones

Seis criterios: Descubridores systems_discovered, Exploradores planets_explored, Mineros minerals_extracted, Recolectores gases_extracted, Combatientes suma victorias Nul, Aventureros suma ordinarias completadas. Diario 03:00 UTC independiente, solo valores positivos, máximo 100 filas, posición=1+cantidad de participantes con valor superior, empate comparte posición (1,2,2,4), ID interno orden estable y corte sin superar 100, no exponer ID. Participación activada por defecto (decisión expresa), exclusión inmediata comprueba ranking_enabled y hidden_at, invalidar caché y WS si procede; posiciones restantes sin recálculo ni relleno hasta siguiente ciclo, reactivación próximo cálculo, nombre/avatar vigentes. Publicar solo nombre, avatar, raza, posición y valor de ranking, no otros datos/ubicación, sin histórico público de excluidos; sanciones, privacidad legal y retención de snapshots pendientes. Sin premios/temporadas/ranking general ni PvP. Autoría histórica de descubrimientos independiente de rankings, visible solo con conocimiento autorizado.

### Pruebas y dependencias

Generación concurrente mismo centro/ciclo, reconexión no reroll, reset no altera aceptadas, objetivos cumplidos caducan, consumo único de suministro, evento repetido sin doble progreso, un hecho contribuye a múltiples, derrota carga, expiración carga inactiva, reconciliación cancelada, entrega hostil, vestigios únicos, reintento sin duplicar stats/logros, venta conserva colección, logro permanente tras gasto, catálogos crecen sin cambiar conjuntos, exclusión ranking inmediata, depuración de historial sin pérdida de contadores. FK de carga completada; NPC de instalaciones por npcs.installation_id/role_id, integrar transacciones y agente. Reglas globales versionadas, outbox, notificaciones y presencia completadas en 11/12; parámetros de generación, viabilidad y equilibrio de recuperación, orden temporal de reconciliación, validación física de unicidad NULL, logros retroactivos/revocación y casos límite, textos y revisión editorial pendientes. No migraciones ni motor probado todavía.

## Inventario de tablas

**37 tablas, 410 columnas.** `npc_roles`, `npc_portraits`, `npc_name_pool`, `npcs`, `npc_translations`, `npc_dialogue_templates`, `npc_dialogue_translations`, `mission_categories`, `mission_difficulties`, `mission_race_preferences`, `mission_objective_ranges`, `mission_templates`, `mission_template_translations`, `mission_daily_catalogs`, `player_missions`, `player_mission_objectives`, `mission_objective_contributions`, `mission_reputation_effects`, `mission_assistance_operations`, `mission_special_daily_usage`, `lore_fragments`, `lore_fragment_translations`, `player_lore_fragments`, `player_statistics`, `player_resource_statistics`, `player_combat_statistics`, `player_nul_statistics`, `player_mission_statistics`, `player_ship_model_collection`, `player_component_collection`, `achievement_definitions`, `achievement_translations`, `achievement_conditions`, `player_achievements`, `player_activity_events`, `leaderboard_runs`, `leaderboard_entries`.

## Precisiones aprobadas T04.5.7–8

Ver [NPC y misiones](../game-api/07-npcs-missions.md) y [progresión](../game-api/08-progression.md). Catálogo incompleto solo excepcional tras intentos acotados y alternativas válidas, persistir y registrar incidencia sin reroll. Identidad remota básica, diálogo presencial. Asistencia ordinaria fin programado estrictamente anterior al vencimiento, cancelar solo trabajo no misión; caducidad/abandono cancela pendiente. Recuperación aceptación e inicio atómicos; conservar condiciones contratadas. Iniciación primera consulta explícita de nave y del cuerpo natal, no bootstrap, evento idempotente; modo readonly pendiente. Selección destacada FK en preferencias, retirar al terminar; no nueva tabla. PAT-03 compra de otra instancia incluso mismo modelo; NPC transacción efectiva una vez, bazar ingresos netos, huida mutua solo huida propia por participante. Vestigios bloqueados sin título/raza/era/texto. player_statistics.revision incluye cambios de hijas/colecciones/vestigios/logros, otras proyecciones conservan revisiones propias. Contadores interstellar_travels/jumps inicial0. No DDL ni ejecución; validar FK featured_mission_id y orden migraciones por dependencia cruzada.

## Integración T04.6.5–7

Suspensión y cambio de nombre requerido ocultan ranking vigente mediante hidden_at y consulta autorizada, sin alterar preferencia/contadores; reincorporación próximo ciclo. Advertencia/social no excluyen. Compensaciones administrativas no cuentan como actividad legítima ni hito artificial; reconstruir estadísticas con evidencia suficiente, logros rectificables solo error/fraude, restauración usa fila única y auditoría; limpiar destacado si revocado. Métricas internas agregadas independientes de contadores individuales. [Moderación](../admin-api/05-moderation.md) · [Correcciones](../admin-api/06-operations-incidents-corrections.md) · [Estadísticas](../admin-api/07-statistics-balance-analysis.md).

## Precisión técnica T06.8–10 (v0.19.0)

[T06.8](../action-engine/08-daily-cycles.md): catálogo perezoso por jugador/instalación/ciclo, vencimiento estricto misión incluso lista para entregar, carga especial también nave inactiva, reconciliación por ciclo contratado, ranking conjunto snapshot real y sin snapshots ficticios omitidos.
