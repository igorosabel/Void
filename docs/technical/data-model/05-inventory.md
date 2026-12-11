# T03 — Parte 5/12: Recursos e inventarios

**Estado:** aprobada · TDD 0.5.0 (T03 cerrado) · 10 de diciembre de 2026.

[Índice T03](../data-model.md) · [TDD](../../technical-design.md) · [Reglas de cálculo](../calculation-rules.md)

Fuentes: [recursos](../../resources.md), [inventarios](../../inventory-storage.md), [instalaciones](../../installations.md), [economía](../../economy-trade.md). Catálogo común goods, inventarios físicos privados y reservas transaccionales. Las existencias comerciales y custodia del bazar se diseñan separadas en parte 6.

## Diccionario de datos

Los campos indicados son especificaciones de diseño, no DDL ejecutable. `PK` indica clave primaria. Las FK, unicidades y reglas específicas figuran junto a cada tabla; las restricciones transversales y pendientes se recogen en el índice T03. Salvo indicación NULL, los campos se proponen obligatorios; los defaults técnicos no explicitados quedan para migraciones.

### `resource_rarities`

**Comentario SQL de tabla:** Categorías de rareza de los recursos naturales y parámetros base de extracción.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la rareza |
| `code` | VARCHAR(32), NOT NULL | — | Código interno estable de la rareza |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso nominal de aparición procedural |
| `base_reserve` | BIGINT, NOT NULL | — | Capacidad base de las reservas naturales |
| `base_extraction_duration_s` | INT UNSIGNED, NOT NULL | — | Duración base de extracción en segundos |
| `min_extraction_quantity` | INT UNSIGNED, NOT NULL | — | Cantidad mínima base por extracción |
| `max_extraction_quantity` | INT UNSIGNED, NOT NULL | — | Cantidad máxima base por extracción |
| `color` | CHAR(7), NOT NULL | — | Color hexadecimal identificativo |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code), rango min<=max y no negativos. 5 rarezas. Cambios de capacidad base no recalculan yacimientos existentes.

### `resource_rarity_translations`

**Comentario SQL de tabla:** Nombres y descripciones traducibles de las categorías de rareza.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `rarity_id` | INT UNSIGNED, NOT NULL | — | Categoría de rareza traducida |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `name` | VARCHAR(80), NOT NULL | — | Nombre localizado de la rareza |
| `description` | TEXT, NOT NULL | — | Descripción localizada de la categoría |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(rarity_id,language_id); FK resource_rarities/languages.

### `resources`

**Comentario SQL de tabla:** Catálogo de minerales y gases naturales disponibles en el universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del recurso |
| `code` | VARCHAR(40), NOT NULL | — | Código interno estable del recurso |
| `resource_type` | VARCHAR(16), NOT NULL | — | Tipo de recurso, mineral o gas |
| `rarity_id` | INT UNSIGNED, NOT NULL | — | Rareza estructural del recurso |
| `base_price` | BIGINT, NOT NULL | — | Valor comercial base por unidad en créditos |
| `image_path` | VARCHAR(255), NOT NULL | — | Ruta versionada de su ilustración WebP |
| `is_nul_exclusive` | BOOLEAN, NOT NULL | — | Extracción natural exclusiva de sistemas Nul |
| `is_active` | BOOLEAN, NOT NULL | — | Recurso habilitado en el catálogo |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK resource_rarities; 25 recursos; código estable inglés. Exclusividad Nul de generación, no de transporte, botín, comercio ni almacenamiento; excluidos de stock base NPC.

### `resource_translations`

**Comentario SQL de tabla:** Nombres y descripciones traducibles de los recursos naturales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `resource_id` | INT UNSIGNED, NOT NULL | — | Recurso descrito |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado del recurso |
| `description` | TEXT, NOT NULL | — | Descripción física y narrativa del recurso |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(resource_id,language_id); FK resources/languages.

### `fuel_types`

**Comentario SQL de tabla:** Catálogo de combustibles utilizados por los sistemas de propulsión.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del combustible |
| `code` | VARCHAR(32), NOT NULL | — | Código interno estable |
| `name` | VARCHAR(80), NOT NULL | — | Nombre propio del combustible |
| `engine_type_id` | INT UNSIGNED, NOT NULL | — | Tipo de motor que utiliza el combustible |
| `base_price` | BIGINT, NOT NULL | — | Precio comercial base por unidad |
| `image_path` | VARCHAR(255), NULL | — | Ruta de su ilustración |
| `is_active` | BOOLEAN, NOT NULL | — | Combustible habilitado |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK component_types, 2 combustibles: Veltrio pulso (5 cr/u), Astralio hipermotor (20 cr/u). No extraíbles ni fabricables en v1.

### `fuel_type_translations`

**Comentario SQL de tabla:** Descripciones traducibles de los combustibles del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `fuel_type_id` | INT UNSIGNED, NOT NULL | — | Combustible descrito |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `description` | TEXT, NOT NULL | — | Descripción localizada del combustible |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK fuel_types/languages; nombres propios no traducidos.

### `resource_abundances`

**Comentario SQL de tabla:** Categorías de abundancia de los recursos presentes en los cuerpos celestes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la abundancia |
| `code` | VARCHAR(32), NOT NULL | — | Código interno estable |
| `capacity_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de capacidad del yacimiento |
| `generation_weight` | DECIMAL(12,6), NULL | — | Peso de generación, pendiente de equilibrio |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de menor a mayor abundancia |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Cinco categorías: muy escasa 0,25, escasa 0,50, normal 1, abundante 1,50, muy abundante 2. Traducción ngx-translate por código.

### `resource_body_sizes`

**Comentario SQL de tabla:** Categorías de tamaño de cuerpos celestes aplicadas a sus reservas de recursos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del tamaño |
| `code` | VARCHAR(32), NOT NULL | — | Código interno estable |
| `capacity_multiplier` | DECIMAL(12,6), NOT NULL | — | Multiplicador de capacidad según tamaño |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de menor a mayor tamaño |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Pequeño 0,75, mediano 1, grande 1,50. FK añadida a celestial_bodies.resource_body_size_id. Umbrales de radio T05.

### `body_resource_profiles`

**Comentario SQL de tabla:** Reglas de distribución y dificultad de extracción de minerales y gases según el tipo de cuerpo celeste.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del perfil |
| `body_type_id` | INT UNSIGNED, NOT NULL | — | Categoría física del cuerpo celeste |
| `resource_type` | VARCHAR(16), NOT NULL | — | Tipo de recurso, mineral o gas |
| `min_resource_types` | INT UNSIGNED, NOT NULL | — | Número mínimo nominal de recursos diferentes |
| `max_resource_types` | INT UNSIGNED, NOT NULL | — | Número máximo nominal de recursos diferentes |
| `difficulty_code` | VARCHAR(16), NULL | — | Código de dificultad de extracción |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(body_type_id,resource_type), FK celestial_body_types. 24 filas; gigantes cero minerales, dificultad NULL cuando no aplicable. Multiplicadores tiempo generales fácil 0,75, normal 0,90, difícil 1.

### `body_resource_compatibilities`

**Comentario SQL de tabla:** Compatibilidades y pesos relativos de generación de recursos naturales por categoría de cuerpo celeste.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la compatibilidad |
| `body_type_id` | INT UNSIGNED, NOT NULL | — | Categoría del cuerpo celeste |
| `resource_id` | INT UNSIGNED, NOT NULL | — | Recurso natural considerado |
| `is_allowed` | BOOLEAN, NOT NULL | — | Indica si el recurso es compatible |
| `relative_weight` | DECIMAL(12,6), NOT NULL | — | Peso relativo dentro de los candidatos compatibles |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(body_type_id,resource_id), FK celestial_body_types/resources. Hasta 300 combinaciones; no contradecir reglas estructurales gigantes/Nul/atmósfera. Valores T05/equilibrio.

### `body_resources`

**Comentario SQL de tabla:** Yacimientos naturales persistentes y reservas compartidas de los cuerpos celestes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del yacimiento |
| `body_id` | BIGINT, NOT NULL | — | Planeta o luna donde existe el recurso |
| `resource_id` | INT UNSIGNED, NOT NULL | — | Tipo de recurso presente |
| `abundance_id` | INT UNSIGNED, NOT NULL | — | Categoría de abundancia asignada |
| `max_quantity` | BIGINT, NOT NULL | — | Capacidad máxima persistente del yacimiento |
| `remaining_quantity` | BIGINT, NOT NULL | — | Unidades restantes, incluidas las comprometidas en reservas |
| `last_reset_date` | DATE, NOT NULL | — | Fecha del último ciclo de reposición diario aplicado |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado de las reservas |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(body_id,resource_id); FK celestial_bodies/resources/resource_abundances. 0<=restante<=máximo, reserva activa<=restante. Capacidad fijada al generar. Todos comparten incluso natales.

### `body_resource_reservations`

**Comentario SQL de tabla:** Reservas temporales de recursos naturales comprometidos en acciones de extracción.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la reserva |
| `body_resource_id` | BIGINT, NOT NULL | — | Yacimiento del que se reservan unidades |
| `operation_id` | BIGINT, NOT NULL | — | Operación de extracción propietaria de la reserva |
| `quantity` | BIGINT, NOT NULL | — | Cantidad efectiva reservada |
| `status` | VARCHAR(20), NOT NULL | — | Estado de la reserva |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de consumo o liberación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK body_resources/operations; UNIQUE(operation_id). quantity>0, reserved/consumed/released. No duplicar contador inicialmente; suma de activas.

### `goods`

**Comentario SQL de tabla:** Identificadores comunes de los bienes transportables y comercializables del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador común de la mercancía |
| `resource_id` | INT UNSIGNED, NULL | — | Recurso natural representado |
| `fuel_type_id` | INT UNSIGNED, NULL | — | Combustible representado |
| `component_model_id` | INT UNSIGNED, NULL | — | Componente representado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- CHECK exactamente una referencia no nula; UNIQUE individual de cada referencia; FK a resources/fuel_types/component_models. 120 previstos (25+2+93). Sin duplicar nombre, precio, descripción, imagen ni ocupación.

### `inventories`

**Comentario SQL de tabla:** Inventarios físicos asociados a naves, hangares natales y bases logísticas privadas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del inventario |
| `ship_id` | BIGINT, NULL | — | Nave propietaria de la bodega |
| `hangar_id` | BIGINT, NULL | — | Hangar propietario del almacén |
| `base_id` | BIGINT, NULL | — | Base logística propietaria del almacén |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del contenido y reservas |
| `next_entry_order` | BIGINT, NOT NULL | — | Siguiente posición de incorporación de mercancías |
| `closed_at` | DATETIME(3), NULL | — | Fecha UTC de cierre definitivo del inventario |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- CHECK exactamente un propietario no nulo; UNIQUE individual de cada FK (player_ships,player_hangars,player_bases (parte 9)). Capacidad derivada, no duplicada. No inventario físico adicional del personaje; no incluir stocks NPC ni custodia bazar.

### `inventory_entries`

**Comentario SQL de tabla:** Existencias agrupadas de mercancías en los inventarios físicos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la entrada |
| `inventory_id` | BIGINT, NOT NULL | — | Inventario propietario de la mercancía |
| `good_id` | INT UNSIGNED, NOT NULL | — | Mercancía almacenada |
| `quantity` | BIGINT, NOT NULL | — | Número entero de unidades existentes |
| `entry_order` | BIGINT, NOT NULL | — | Orden interno de incorporación de la mercancía |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(inventory_id,good_id); FK inventories/goods. Sin límite de pila. Añadir/retirar parcialmente conserva orden; vaciar elimina entrada (preservar reservas resueltas según schema-integrity.md); reintroducir recibe nueva posición de next_entry_order.

### `inventory_item_reservations`

**Comentario SQL de tabla:** Cantidades de mercancías comprometidas en operaciones pendientes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la reserva |
| `inventory_entry_id` | BIGINT, NULL | — | Entrada viva comprometida; obligatoria mientras reserved |
| `inventory_id` | BIGINT, NOT NULL | — | Inventario de origen permanente |
| `good_id` | INT UNSIGNED, NOT NULL | — | Mercancía reservada permanentemente identificada |
| `entry_reference_id` | BIGINT, NOT NULL | — | Identificador histórico de la entrada original |
| `operation_id` | BIGINT, NULL | — | Operación que ha solicitado la reserva |
| `trade_participant_id` | BIGINT, NULL | — | Participante de comercio directo que compromete mercancías (añadido parte 6) |
| `quantity` | BIGINT, NOT NULL | — | Unidades de mercancía comprometidas |
| `status` | VARCHAR(20), NOT NULL | — | Estado de la reserva |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de consumo o liberación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK inventory_entries/operations/direct_trade_participants; parte 6 amplía origen a uno de operación o participante (exactamente uno), antes era operation_id obligatorio. Unicidad condicional de reserva activa por origen tipado y entrada; nuevas reservas tras liberar. quantity>0; reserved/consumed/released. FK inventories/goods; conservar entrada original como referencia histórica sin FK. FK a entrada viva SET NULL tras resolver, nunca eliminar entrada con reserva activa. Ver schema-integrity.md.

### `inventory_capacity_reservations`

**Comentario SQL de tabla:** Espacio de almacenamiento comprometido para mercancías pendientes de recibir.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la reserva |
| `inventory_id` | BIGINT, NOT NULL | — | Inventario cuyo espacio se compromete |
| `operation_id` | BIGINT, NOT NULL | — | Operación propietaria de la reserva |
| `capacity_units` | BIGINT, NOT NULL | — | Unidades de capacidad comprometidas |
| `status` | VARCHAR(20), NOT NULL | — | Estado de la reserva |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de ocupación o liberación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(operation_id,inventory_id); FK inventories/operations; reserved/consumed/released. Capacidad comprometida para entrega pendiente.

### `inventory_mission_cargo`

**Comentario SQL de tabla:** Carga especial de transporte vinculada a misiones activas de los personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la carga especial |
| `inventory_id` | BIGINT, NOT NULL | — | Bodega de la nave que transporta la carga |
| `player_mission_id` | BIGINT, NOT NULL | — | Misión personal a la que pertenece |
| `capacity_units` | BIGINT, NOT NULL | — | Capacidad ocupada por la carga especial |
| `status` | VARCHAR(24), NOT NULL | — | Estado actual de la carga de misión |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de entrega, retirada o pérdida |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK inventories y player_missions (parte 10). Solo bodega, no goods, ocupa capacidad. No vender, transferir, descartar, depositar ni publicar; bloquea venta nave; puede almacenar nave, rescate ordinario conserva, derrota destruye y fracasa misión. Abandono/caducidad retira incluso inactiva.

### `inventory_movements`

**Comentario SQL de tabla:** Historial de operaciones que modifican las mercancías físicas de los personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del movimiento |
| `actor_player_id` | INT UNSIGNED, NULL | — | Personaje que origina la operación, cuando corresponda |
| `operation_id` | BIGINT, NULL | — | Operación temporal relacionada |
| `movement_type` | VARCHAR(40), NOT NULL | — | Tipo de movimiento de inventario |
| `correlation_key` | VARCHAR(100), NOT NULL | — | Identificador de correlación e idempotencia |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de la modificación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players/operations; correlación única en ámbito correspondiente (definir en T06). Inmutable; cabecera con varias líneas, no movimiento físico por mera reserva. Tipos extracción, compra, venta, transferencia, descarte, instalación, repostaje, construcción, recompensa, pérdidas, etc.

### `inventory_movement_lines`

**Comentario SQL de tabla:** Detalle de las modificaciones de cantidades realizadas en cada inventario.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la línea |
| `movement_id` | BIGINT, NOT NULL | — | Movimiento de inventario al que pertenece |
| `inventory_id` | BIGINT, NOT NULL | — | Inventario afectado |
| `good_id` | INT UNSIGNED, NULL | — | Mercancía ordinaria modificada |
| `mission_cargo_id` | BIGINT, NULL | — | Carga especial modificada |
| `quantity_before` | BIGINT, NOT NULL | — | Cantidad anterior al movimiento |
| `quantity_delta` | BIGINT, NOT NULL | — | Variación positiva o negativa |
| `quantity_after` | BIGINT, NOT NULL | — | Cantidad resultante |
| `cargo_units_per_item` | BIGINT, NOT NULL | — | Ocupación por unidad en el momento del movimiento |
| `line_order` | INT UNSIGNED, NOT NULL | — | Orden de la modificación dentro del movimiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK inventory_movements/inventories/goods/inventory_mission_cargo; exactamente una de good_id/mission_cargo_id. Carga especial presencia lógica 0/1 y ocupación total como unidad. Antes+delta=después, no negativos; inmutable. Transferencias balance neto cero.

## Reglas y decisiones del dominio

### Parámetros de referencia de recursos

| Rareza | Peso % | Reserva base | Tiempo s | Cantidad base |
|---|---:|---:|---:|---|
| Común |45|10.000|60|20–40|
| Poco común |30|5.000|120|15–30|
| Raro |15|2.000|180|8–16|
| Muy raro |8|500|240|4–8|
| Excepcional |2|100|300|1–5|

| Rareza | Minerales | Gases |
|---|---|---|
| Común | Hierro, Cobre, Silicio | Hidrógeno, Nitrógeno |
| Poco común | Aluminio, Titanio, Níquel | Oxígeno, Metano |
| Raro | Cobalto, Litio, Plata | Helio, Argón |
| Muy raro | Oro, Platino, Iridio | Neón, Xenón |
| Excepcional | Krysalita, Asterita, Umbracita | Eterión, Nihilium |

Umbracita y Nihilium exclusivos Nul para extracción natural; botín según reglas, transporte y comercio permitidos. Excluidos de catálogo base NPC, no de compra NPC. Rareza estructural vs abundancia local. Pesos normalizados entre candidatos compatibles. Capacidad máxima = reserva base × abundancia × tamaño, fijada al generar; redondeo pendiente. No cambios retroactivos de reservas máximas por parámetros de generación.

| Cuerpo | Minerales | Gases | Dificultad M/G |
|---|---|---|---|
| Rocoso |2–5|0–1|Fácil/Normal|
| Terrestre |3–6|2–4|Fácil/Fácil|
| Desértico |2–5|0–2|Fácil/Normal|
| Selvático |2–4|2–5|Normal/Fácil|
| Oceánico |1–3|2–5|Difícil/Fácil|
| Helado |1–4|0–3|Normal/Normal|
| Pantanoso |1–3|2–5|Difícil/Normal|
| Volcánico |3–6|1–3|Difícil/Normal|
| Tóxico |1–4|2–5|Normal/Difícil|
| Radiactivo |2–5|0–3|Difícil/Difícil|
| Gigante gaseoso |0|4–8|—/Fácil|
| Gigante helado |0|2–6|—/Normal|

Mantener catálogo/valores publicados, pendientes de equilibrio exacto bloque 16. Combustible en depósitos fraccionario, no carga ni extracción/fabricación; reserva transportada entera, 1 u. espacio, comerciable y utilizable para repostar, nunca conversión inversa.

### Extracción y ciclo diario

Restante incluye comprometido; disponible=restante−sum(reservas activas). Una extracción de un recurso fija duración y cantidad aleatoria al iniciar, limita por disponibilidad y capacidad según GDD, reserva yacimiento y espacio de bodega en transacción con operación. Entrega al completar, descuento de reserva natural, entrega física, sorteo de vestigio (1 % por acción completada, sin repetidos), estadísticas, resultado y eventos atómicos; cancelación libera ambos, sin progreso ni vestigio. Continúa offline. DTO no contiene resultado sorteado ni cifras de reservas que lo revelen; discrepancia documental intervalo esperado (bloque 06 no, interfaz posterior sí): aplicar provisionalmente más restrictivo, no mostrar ni cantidad ni intervalo hasta aclarar T09. No cambiar GDD de fondo.

Reset diario 03:00 UTC configurable: restaurar max_quantity, conservar reservas activas; last_reset_date identifica ciclo, idempotente, lotes y reconciliación al acceder. Resolver extracciones vencidas antes de cambio de ciclo en su orden efectivo; empate exacto reset primero y luego extracción (aprobado en parte 5, formalizar en T06). No restablecer dos veces por reinicio.

### Inventario y transacciones

Capacidad C derivada de módulo+modificadores, nivel hangar o nivel base. Ocupación O=sum(cantidad×espacio unidad)+carga misión activa. Libre=max(0,C−O−R), R reservas de capacidad. Recursos/combustibles 1 u., componentes según tipo; agrupados por modelo; equipamiento instalado/combustible depósito no cuentan. Mercancía reservada sigue ocupando espacio físico, disponible = cantidad−reservas activas. No duplicar contadores hasta medir. Cambios admin de capacidad conservan contenido y compromisos previos, permiten retirada y entrega ya comprometida, bloquean nuevas entradas que excedan; cambios voluntarios de módulo prohibidos si no cabe contenido+reservas. Ajustes de ocupación por tipo pendientes de política de cambios.

Transferencias ordinarias presenciales/disponible: nave↔hangar, naves propias presentes en hangar, nave activa↔base propia en su ubicación; no hangar↔base ni base↔base directos. Comercio directo autorizado nave↔otro jugador (parte 6). Orden de bloqueo de inventarios por ID creciente, revalidar bajo bloqueo, reintentos deadlock; orden global T06. No duplicar ni perder mercancías por repetición. Compra, venta, descarte, equipamiento, repostaje, entrega y pérdidas usan mismo motor. Movimientos cabecera/líneas; transferencia balance neto cero, extracción entrada y descarte salida. Mantener historial ordinario 90 días sin confundir con libro monetario/auditoría/contadores permanentes; retención detallada parte 12.

Venta nave: transferir automáticamente por entry_order al almacén natal, recuperar unidades que quepan, no dividir componentes; si una pieza no cabe saltar según GDD y seguir; perder exceso tras confirmación explícita. Simular y ejecutar con mismo cálculo, recalcular bajo bloqueo; si resultado cambió solicitar nueva confirmación. Nave con carga especial no vendible. Stocks comerciales y custodia bazar no inventarios físicos privados, aunque comparten goods.

Pendientes: pesos abundancia/compatibilidades, umbrales de radio, redondeos y equilibrio, verificación física de FK bases/misiones, validación física de reservas resueltas y borrado de entrada (solución en schema-integrity.md), exactitud de tipos ORM y estrategia de bloqueo global.

### Integración T04.5.3

Repostaje desde reserva comercial entera: Q=min(Q_disponible,max(0,floor(C−F_actual))); no desperdiciar fracciones ni convertir depósitos a mercancía. Abastecimiento comercial directo entero ECO-17; emergencia fraccional ECO-15. Sustitución evalúa ocupación final de todos los inventarios (INV-07); cantidad máxima transferible INV-08; modalidad all sin transferencia parcial si faltan capacidades o existen reservas impeditivas, confirmar conjunto y revisiones. Descarte exige confirmación. Cuando exista reserva oculta, API devuelve reserved/available null y hasHiddenReservations true; no revelar indirectamente mediante previews, eventos, errores, stock o totales. T04.5.4: no mostrar intervalo de rendimiento ni cantidad natural exacta; estado cualitativo, remoto desconocido. Identificar yacimiento con bodyResourceId y resourceId.

## Inventario de tablas

**20 tablas**: `resource_rarities`, `resource_rarity_translations`, `resources`, `resource_translations`, `fuel_types`, `fuel_type_translations`, `resource_abundances`, `resource_body_sizes`, `body_resource_profiles`, `body_resource_compatibilities`, `body_resources`, `body_resource_reservations`, `goods`, `inventories`, `inventory_entries`, `inventory_item_reservations`, `inventory_capacity_reservations`, `inventory_mission_cargo`, `inventory_movements`, `inventory_movement_lines`.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.6](../universe-generation/06-playable-content.md) y [B](../universe-generation/06b-resource-compatibilities.md): 300 combinaciones explícitas, pesos 0/1/2/4, allowed coherente; tamaño <2500/2500–10000/>10000 km, capacidad floor una vez. Mantener campos existentes y versión histórica. Abundancia y esterilidad D.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.6](../action-engine/06-reservations.md) fija reservas terminales, capacidad O+R, extracción reserva doble, historial entry_order y FK viva SET NULL tras resolver, comercio neto y excedentes administrativos. [T06.7C](../action-engine/07c-combat-outcomes.md) fija sorteo 50% unidades y reparto INV-03. No revelar resultado de extracción indirectamente; T07/T09. Unicidad/índices/FK por validar; sin DDL.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.8–9](../action-engine.md): reset natural conserva reservas y resuelve antecedentes, tarea y bajo demanda comparten lock; capacidad administrativa conserva compromisos. No modificar FK físicas sin pruebas.
