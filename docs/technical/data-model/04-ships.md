# T03 — Parte 4/12: Naves y equipamiento

**Estado:** aprobada · TDD 0.5.0 (T03 cerrado) · 10 de diciembre de 2026.

[Índice T03](../data-model.md) · [TDD](../../technical-design.md) · [Reglas de cálculo](../calculation-rules.md)

Fuentes: [naves](../../ships-equipment.md), [catálogo](../../ship-catalog.md), [inventarios](../../inventory-storage.md), [combate](../../combat.md), [administración y equilibrio](../../administration-balance.md). Separación de modelo comercial, prestaciones, propiedad, equipamiento instalado, nave activa y hangar. Las estadísticas exactas del bloque 16 no recuperadas no se inventan.

## Diccionario de datos

Los campos indicados son especificaciones de diseño, no DDL ejecutable. `PK` indica clave primaria. Las FK, unicidades y reglas específicas figuran junto a cada tabla; las restricciones transversales y pendientes se recogen en el índice T03. Salvo indicación NULL, los campos se proponen obligatorios; los defaults técnicos no explicitados quedan para migraciones.

### `ship_classes`

**Comentario SQL de tabla:** Catálogo de clases funcionales de las naves jugables.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la clase |
| `code` | VARCHAR(40), NOT NULL | — | Código interno estable |
| `cargo_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de carga de referencia de la clase |
| `is_active` | BOOLEAN, NOT NULL | — | Disponibilidad de la clase |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code). Clase especializa, no restringe actividades; multiplicador referencia, no se aplica además del definitivo de modelo.

### `ship_class_translations`

**Comentario SQL de tabla:** Traducciones de los nombres y descripciones de las clases de naves.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `ship_class_id` | INT UNSIGNED, NOT NULL | — | Clase de nave traducida |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado de la clase |
| `description` | TEXT, NOT NULL | — | Descripción de su especialización |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(ship_class_id,language_id); FK ship_classes/languages.

### `ship_models`

**Comentario SQL de tabla:** Catálogo de modelos comerciales de naves y modelos enemigos Nul.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del modelo |
| `code` | VARCHAR(40), NOT NULL | — | Código comercial permanente del modelo |
| `name` | VARCHAR(100), NOT NULL | — | Nombre comercial del modelo |
| `manufacturer_race_id` | INT UNSIGNED, NOT NULL | — | Civilización fabricante |
| `ship_class_id` | INT UNSIGNED, NULL | — | Clase funcional, cuando corresponda |
| `image_path` | VARCHAR(255), NOT NULL | — | Ruta versionada de su ilustración WebP |
| `is_player_usable` | BOOLEAN, NOT NULL | — | Indica si el modelo puede pertenecer a jugadores |
| `is_purchasable` | BOOLEAN, NOT NULL | — | Indica si puede adquirirse comercialmente |
| `is_active` | BOOLEAN, NOT NULL | — | Modelo habilitado dentro del catálogo |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión del catálogo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code); FK races/ship_classes. 36 jugables, 5 Nul no adquiribles; no UNIQUE fabricante/clase para permitir expansión. Estadísticas Nul específicas en `nul_ship_stats` ([parte 8](08-combat.md)). Ejemplos HU-01 Pionero, HU-02 Horizonte, HU-03 Forja, NX-01 Nexus, NX-02 Vector, NL-01 Specter; catálogo oficial manda.

### `ship_model_translations`

**Comentario SQL de tabla:** Descripciones narrativas y comerciales traducibles de los modelos de naves.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `ship_model_id` | INT UNSIGNED, NOT NULL | — | Modelo de nave descrito |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `short_description` | VARCHAR(500), NOT NULL | — | Presentación comercial breve |
| `description` | TEXT, NOT NULL | — | Descripción completa del modelo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(ship_model_id,language_id); FK ship_models/languages; nombre comercial no traducido.

### `ship_model_stats`

**Comentario SQL de tabla:** Características estructurales y multiplicadores de los modelos de naves jugables.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `ship_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo de nave |
| `max_hull` | DECIMAL(18,6), NOT NULL | — | Integridad estructural máxima del casco |
| `base_price` | BIGINT, NOT NULL | — | Valor comercial base de la nave nueva equipada, en créditos |
| `pulse_speed_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de velocidad interna |
| `pulse_consumption_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de consumo de Veltrio |
| `warp_speed_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de velocidad interestelar |
| `warp_consumption_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de consumo de Astralio |
| `cargo_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de capacidad de almacenamiento |
| `mineral_extraction_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de extracción mineral |
| `gas_extraction_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de extracción gaseosa |
| `attack_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de capacidad ofensiva |
| `shield_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de capacidad de escudo |
| `armor_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de protección estructural |
| `revision` | BIGINT, NOT NULL | — | Revisión de las prestaciones del modelo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK ship_models; solo jugables. Multiplicadores neutros 1; recuperar números exactos del bloque 16. Valor de estructura derivable del valor equipado menos equipamiento inicial de referencia si inequívoco; fórmula/versionado económico pendiente. No aplicar doble multiplicador clase/modelo.

### `component_types`

**Comentario SQL de tabla:** Tipos funcionales de componentes y posiciones universales de equipamiento.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del tipo |
| `code` | VARCHAR(40), NOT NULL | — | Código interno estable |
| `cargo_units` | INT UNSIGNED, NOT NULL | — | Espacio que ocupa una pieza sin instalar |
| `is_active` | BOOLEAN, NOT NULL | — | Indica si el tipo está habilitado |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- 10 tipos y 10 huecos universales; no otra tabla de huecos. Variantes del mismo tipo ocupan igual inicialmente.

### `component_type_translations`

**Comentario SQL de tabla:** Nombres y descripciones traducibles de los tipos de componentes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `component_type_id` | INT UNSIGNED, NOT NULL | — | Tipo de componente traducido |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado |
| `description` | TEXT, NOT NULL | — | Descripción de su función |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(component_type_id,language_id); FK component_types/languages.

### `component_models`

**Comentario SQL de tabla:** Catálogo de modelos, categorías y variantes de componentes universales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del modelo de componente |
| `component_type_id` | INT UNSIGNED, NOT NULL | — | Tipo y hueco de equipamiento |
| `code` | VARCHAR(50), NOT NULL | — | Código comercial permanente |
| `name` | VARCHAR(100), NOT NULL | — | Nombre comercial del componente |
| `tier` | TINYINT UNSIGNED, NOT NULL | — | Categoría tecnológica de I a V |
| `variant_code` | VARCHAR(40), NOT NULL | — | Código de especialización de la variante |
| `base_price` | BIGINT, NOT NULL | — | Valor comercial base en créditos |
| `image_path` | VARCHAR(255), NULL | — | Ruta versionada de su ilustración |
| `is_active` | BOOLEAN, NOT NULL | — | Componente disponible en el catálogo |
| `is_purchasable` | BOOLEAN, NOT NULL | — | Puede incorporarse a ofertas comerciales |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración del componente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code); CHECK tier 1..5; FK component_types; clave candidata (component_type_id,id) para FK compuestas. Tecnología universal sin fabricante racial. Precio persistido; multiplicadores de categoría sirven para generar/validar catálogo, no recalcular cada compra. 93 previstos, equilibrio pendiente.

### `component_model_translations`

**Comentario SQL de tabla:** Descripciones traducibles de los modelos de componentes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `component_model_id` | INT UNSIGNED, NOT NULL | — | Modelo de componente descrito |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `short_description` | VARCHAR(500), NOT NULL | — | Descripción breve |
| `description` | TEXT, NOT NULL | — | Descripción completa |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(component_model_id,language_id); FK component_models/languages.

### `component_propulsion_stats`

**Comentario SQL de tabla:** Prestaciones base de los componentes de propulsión interna e interestelar.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `component_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo de motor |
| `speed` | DECIMAL(18,9), NOT NULL | — | Velocidad en UA/s para pulso o al/s para hipermotor |
| `fuel_consumption` | DECIMAL(18,9), NOT NULL | — | Consumo de combustible por UA o año luz |
| `max_jump_connections` | TINYINT UNSIGNED, NULL | — | Número máximo de conexiones por salto, solo hipermotores |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK component_models; max_jump_connections NULL en pulso, 1..3 hipermotor inicialmente.

### `component_capacity_stats`

**Comentario SQL de tabla:** Capacidades base de los componentes de almacenamiento y depósitos de combustible.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `component_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo de componente |
| `capacity` | DECIMAL(18,6), NOT NULL | — | Capacidad base expresada en unidades de combustible o carga |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK component_models; solo depósitos y almacenamiento. Capacidad de carga entera; depósitos admiten fracción.

### `component_extraction_stats`

**Comentario SQL de tabla:** Prestaciones base de los extractores minerales y gaseosos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `component_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo de extractor |
| `yield_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de rendimiento de extracción |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK component_models; no introducir modificadores de tiempo/consumo no aprobados.

### `component_weapon_stats`

**Comentario SQL de tabla:** Estadísticas ofensivas de los componentes de armamento.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `component_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo de arma |
| `base_attack` | DECIMAL(18,6), NOT NULL | — | Ataque base por turno |
| `shield_damage_factor` | DECIMAL(12,6), NOT NULL | — | Factor de daño aplicado a escudos |
| `hull_damage_factor` | DECIMAL(12,6), NOT NULL | — | Factor de daño aplicado al casco |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK component_models; equilibrada 1/1, rápida 1,20/0,90, pesada 0,90/1,20. Todas atacan una vez por turno; no frecuencia propia.

### `component_shield_stats`

**Comentario SQL de tabla:** Capacidad y regeneración pasiva de los generadores de escudo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `component_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo de generador |
| `base_capacity` | DECIMAL(18,6), NOT NULL | — | Capacidad base máxima de escudo |
| `regeneration_pct_per_minute` | DECIMAL(9,6), NOT NULL | — | Porcentaje de escudo máximo regenerado por minuto |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK component_models; equilibrado capacidad relativa 100 %, regen 10 %/min; reforzado 130 %, 7 %; rápido 80 %, 15 %. Espera global 60 s después de combate, no duplicada por modelo.

### `component_armor_stats`

**Comentario SQL de tabla:** Protección estructural proporcionada por los componentes de blindaje.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `component_model_id` | INT UNSIGNED, NOT NULL | PK | Modelo de blindaje |
| `damage_reduction_pct` | DECIMAL(9,6), NOT NULL | — | Porcentaje base de reducción de daño al casco |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK component_models. I..V: 15/25/35/45/55 %, tope efectivo 75 %. Sin HP, desgaste ni daño individual.

### `starter_components`

**Comentario SQL de tabla:** Equipamiento universal básico instalado en las naves nuevas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `component_type_id` | INT UNSIGNED, NOT NULL | PK | Tipo de componente |
| `component_model_id` | INT UNSIGNED, NOT NULL | — | Modelo básico instalado por defecto |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK component_types y compuesta (component_type_id,component_model_id) a component_models. Exactamente diez filas, categoría I y reglas iniciales; cambios afectan adquisiciones nuevas, no existentes.

### `player_ships`

**Comentario SQL de tabla:** Naves individuales en propiedad de los personajes y su estado estructural persistente.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente de la nave |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `ship_model_id` | INT UNSIGNED, NOT NULL | — | Modelo comercial de la nave |
| `name` | VARCHAR(100), NOT NULL | — | Nombre personalizado de la nave |
| `current_hull` | DECIMAL(18,6), NOT NULL | — | Integridad estructural actual |
| `shield_reference_value` | DECIMAL(18,6), NOT NULL | — | Puntos de escudo en su última actualización efectiva |
| `shield_reference_at` | DATETIME(3), NOT NULL | — | Fecha UTC de referencia de la regeneración |
| `shield_regeneration_at` | DATETIME(3), NULL | — | Fecha UTC a partir de la que puede regenerarse |
| `veltrio_amount` | DECIMAL(18,6), NOT NULL | — | Cantidad de Veltrio existente en el depósito |
| `astralio_amount` | DECIMAL(18,6), NOT NULL | — | Cantidad de Astralio existente en el depósito |
| `acquired_at` | DATETIME(3), NOT NULL | — | Fecha UTC de adquisición |
| `sold_at` | DATETIME(3), NULL | — | Fecha UTC de venta definitiva |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado de la nave |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Parte 12: sincronizar shield_reference_value/at y shield_regeneration_at con combate; no añadir current_shield redundante.

- FK players/ship_models; UNIQUE(player_id,id) para propiedad; índices propietario y sold_at. Vendidas conservadas históricamente, no reactivables ni cuentan para hangar. Nombres no únicos ni siquiera por propietario; cambio gratuito, validación de caracteres/contenido similar a personaje.

### `player_ship_components`

**Comentario SQL de tabla:** Equipamiento instalado en las diez posiciones universales de cada nave de jugador.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del registro de equipamiento |
| `ship_id` | BIGINT, NOT NULL | — | Nave en la que está instalado |
| `component_type_id` | INT UNSIGNED, NOT NULL | — | Posición universal de equipamiento |
| `component_model_id` | INT UNSIGNED, NOT NULL | — | Modelo de componente instalado |
| `installed_at` | DATETIME(3), NOT NULL | — | Fecha UTC de instalación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(ship_id,component_type_id); FK player_ships y FK compuesta tipo/modelo. Exactamente diez huecos ocupados por servicio transaccional; unidades equivalentes, no serie individual. Instalación desde inventario descuenta unidad; retirada y sustitución según reglas.

### `player_active_ships`

**Comentario SQL de tabla:** Selección de la nave utilizada actualmente por cada personaje.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje |
| `ship_id` | BIGINT, NULL | — | Nave seleccionada actualmente |
| `selected_at` | DATETIME(3), NULL | — | Fecha UTC de selección |
| `revision` | BIGINT, NOT NULL | — | Revisión de la selección |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players y compuesta (player_id,ship_id) a player_ships. Máximo una activa, NULL tras venta activa mientras elige otra; demás no vendidas en hangar natal. No duplicar ubicación.

### `player_ship_combat_settings`

**Comentario SQL de tabla:** Configuración individual de comportamiento automático durante los combates.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `ship_id` | BIGINT, NOT NULL | PK | Nave configurada |
| `flee_mode` | VARCHAR(30), NOT NULL | — | Condición de inicio automático de huida |
| `flee_hull_threshold_pct` | TINYINT UNSIGNED, NULL | — | Porcentaje de casco que activa la huida |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK player_ships; never (default), shield_empty, hull_threshold, immediate; umbral 10–90 % (pasos 5 en maqueta). Solo aplica según motor de combate. T04.5.3: fijar configuración automática al iniciar combate; modificaciones persistentes aplican al siguiente, no sustituyen acciones manuales. Detalle del snapshot T04.5.6/T06.

### `hangar_levels`

**Comentario SQL de tabla:** Niveles disponibles de ampliación de hangares natales y sus capacidades.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del nivel |
| `level` | INT UNSIGNED, NOT NULL | — | Nivel secuencial de ampliación |
| `ship_capacity` | INT UNSIGNED, NOT NULL | — | Número máximo de naves en propiedad |
| `storage_capacity` | BIGINT, NOT NULL | — | Capacidad del almacén en unidades de carga |
| `upgrade_price` | BIGINT, NOT NULL | — | Coste en créditos desde el nivel anterior |
| `is_active` | BOOLEAN, NOT NULL | — | Nivel disponible |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(level); catálogo ampliable sin modificar esquema. Activa cuenta como nave en propiedad.

### `hangar_level_requirements`

**Comentario SQL de tabla:** Recursos necesarios para adquirir cada nivel de ampliación del hangar.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del requisito |
| `hangar_level_id` | INT UNSIGNED, NOT NULL | — | Nivel que se desea adquirir |
| `resource_id` | INT UNSIGNED, NOT NULL | — | Recurso requerido |
| `quantity` | BIGINT, NOT NULL | — | Cantidad entera de recurso requerida |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(hangar_level_id,resource_id); FK hangar_levels/resources. Materiales exclusivamente de almacén natal.

### `player_hangars`

**Comentario SQL de tabla:** Hangares personales situados en los planetas natales de los personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del hangar |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `hangar_level_id` | INT UNSIGNED, NOT NULL | — | Nivel de ampliación actual |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado del hangar |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id); FK players/hangar_levels; ubicación derivada de raza y race_homeworlds; capacidades derivadas del nivel.

### `player_hangar_upgrades`

**Comentario SQL de tabla:** Historial de ampliaciones de los hangares personales y sus costes efectivos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la ampliación |
| `hangar_id` | BIGINT, NOT NULL | — | Hangar ampliado |
| `previous_level_id` | INT UNSIGNED, NOT NULL | — | Nivel anterior |
| `new_level_id` | INT UNSIGNED, NOT NULL | — | Nuevo nivel adquirido |
| `credits_paid` | BIGINT, NOT NULL | — | Créditos realmente consumidos |
| `materials_snapshot` | JSON, NOT NULL | — | Materiales y cantidades realmente consumidos |
| `completed_at` | DATETIME(3), NOT NULL | — | Fecha UTC de ampliación efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK player_hangars y hangar_levels. Historial inmutable, no recalcular costes actuales. Ampliación instantánea presencial secuencial transaccional.

## Reglas y decisiones del dominio

### Catálogos y valores de referencia

| Clase | Código | Multiplicador de carga de referencia |
|---|---|---:|
| Multipropósito | multipurpose | 1,00 |
| Exploración | exploration | 0,80 |
| Minería | mining | 1,25 |
| Recolección de gases | gas_collection | 1,25 |
| Transporte | transport | 2,50 |
| Combate | combat | 0,75 |

| Tipo de componente | Código propuesto | Ocupación sin instalar |
|---|---|---:|
| Motor de pulso | pulse_engine | 18 |
| Hipermotor | warp_engine | 20 |
| Depósito Veltrio | veltrio_tank | 12 |
| Depósito Astralio | astralio_tank | 14 |
| Almacenamiento | cargo_module | 25 |
| Extractor mineral | mineral_extractor | 10 |
| Extractor gaseoso | gas_extractor | 8 |
| Generador de escudo | shield_generator | 5 |
| Armamento | weapon | 16 |
| Blindaje | armor | 30 |

Categorías I/II/III/IV/V, multiplicadores comerciales 1/3/8/20/50; módulos carga 100/200/350/550/800. Los datos exactos de los 36 modelos jugables y 93 componentes deben recuperarse del bloque 16. No usar ejemplos de maquetas como seeds. Cada componente tiene exactamente el registro estadístico especializado que corresponde a su tipo, validado por servicio; no EAV ni JSON genérico para sus estadísticas.

### Estado efectivo

Prestaciones calculadas por ApiVoid: base de componente × multiplicador definitivo de modelo × modificadores de raza del personaje donde proceda, no del fabricante. No duplicar capacidad, ataque, alcance, consumo, etc. en player_ships. Snapshot para operaciones iniciadas. Escudo se calcula desde valor/fecha de referencia y comienzo de regeneración: no escrituras continuas; consolidar al impacto, inicio/fin de combate o cambio de equipo/parámetros. Al cambiar parámetros no aplicarlos retroactivamente, estrategia de cambios masivos y versionado pendiente. Ejemplo ilustrativo de escudo 150/500, 60 s de espera y 50 puntos/min; no seed. Casco no se regenera pasivamente. Diez piezas instaladas siempre, equipamiento sin desgaste/seriales; mercancías de piezas agrupadas por modelo. Cambiar nave y equipar solo bajo reglas de presencia/disponibilidad; la compra/venta conserva reglas del GDD (mínimo una nave, activa cuenta, envío instantáneo y coste, venta activa devuelve al natal y exige seleccionar otra; carga recuperada por orden, equipo y combustible en depósitos se venden). Carga especial impide venta. No almacenar coordenadas de naves inactivas.

### Hangares

| Nivel | Naves | Almacén | Precio ampliación cr |
|---:|---:|---:|---:|
|1|1|200|0|
|2|2|500|10.000|
|3|3|1.000|25.000|
|4|4|2.000|50.000|
|5|5|3.500|100.000|
|6|6|5.000|200.000|
|7|7|7.500|350.000|
|8|8|10.000|600.000|
|9|9|15.000|1.000.000|
|10|10|20.000|2.000.000|

Valores publicados de referencia hasta contraste con bloque 16. Nivel 2: 100 hierro, 50 cobre, 25 silicio, 10.000 cr; resto requisitos en GDD. Ampliación secuencial, presencial, instantánea; sin exclusivos Nul. Guardar costes efectivos. Administrable niveles futuros; capacidad no se duplica. Inventario separado (parte 5). Equipar, reparar o repostar inactivas presentes según GDD sin activarlas. Las cinco estadísticas Nul están definidas en [parte 8](08-combat.md).

Pendientes: catálogo exacto de equilibrio, fórmula de estructura versionada, imágenes no bélicas fase C, precisión y reglas de cambios administrativos de capacidades, compatibilidad ORM. Todas las tablas tienen los timestamps aunque sean inmutables.

## Inventario de tablas

**24 tablas**: `ship_classes`, `ship_class_translations`, `ship_models`, `ship_model_translations`, `ship_model_stats`, `component_types`, `component_type_translations`, `component_models`, `component_model_translations`, `component_propulsion_stats`, `component_capacity_stats`, `component_extraction_stats`, `component_weapon_stats`, `component_shield_stats`, `component_armor_stats`, `starter_components`, `player_ships`, `player_ship_components`, `player_active_ships`, `player_ship_combat_settings`, `hangar_levels`, `hangar_level_requirements`, `player_hangars`, `player_hangar_upgrades`.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.6](../action-engine/06-reservations.md): combustible entero en bodega, seis decimales en depósito, viajes consumo al iniciar, huida reserva propia; cambio voluntario de capacidad debe respetar ocupación y reservas. Cambios administrativos de depósitos pendientes T06.9. [T06.7A–C](../action-engine.md): snapshot combate, regeneración y restauración casco por rescate; catálogo final pendiente.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.9](../action-engine/09-maintenance-recovery.md): escudo por tramos de reglas, aumento máximos sin reparación/combustible gratuitos; reducción casco/depósito bloqueada si transición insegura; snapshot combate inmutable.


## Consolidación R01.1–3 y T13 — v0.38.0

[Naves](../../consolidation/01-ships-races.md) y [componentes](../../consolidation/02-components.md): 36 ship_model_stats, 5 nul_ship_stats, 10 tipos, 93 modelos y 93 estadísticas especializadas (33/15/10/15/15/5), 10 starter_components. Códigos comerciales aprobados, mapeo lógico a IDs/tipos/clases/variantes T15; no guardar segunda multiplicación por clase. Versionado económico de estructura R01.4. No DDL/tabla/columna nueva.
