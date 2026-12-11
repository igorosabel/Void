# T03 — Parte 3/12: Universo y exploración

**Estado:** aprobada · TDD 0.5.0 (T03 cerrado) · 10 de diciembre de 2026.

[Índice T03](../data-model.md) · [TDD](../../technical-design.md) · [Reglas de cálculo](../calculation-rules.md)

Fuentes: [universo](../../universe.md), [cuerpos celestes](../../celestial-bodies.md), [navegación](../../time-actions-navigation.md), [economía](../../economy-trade.md), [recursos](../../resources.md). Se distinguen posición reservada, sistema materializado y conocimiento individual. Los timestamps omitidos se incorporan tras la revisión ORM; la parte 5 añade `resource_body_size_id` a celestial_bodies.

## Diccionario de datos

Los campos indicados son especificaciones de diseño, no DDL ejecutable. `PK` indica clave primaria. Las FK, unicidades y reglas específicas figuran junto a cada tabla; las restricciones transversales y pendientes se recogen en el índice T03. Salvo indicación NULL, los campos se proponen obligatorios; los defaults técnicos no explicitados quedan para migraciones.

### `universe_nodes`

**Comentario SQL de tabla:** Posiciones reservadas y materializadas que forman la red interestelar del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del nodo interestelar |
| `x` | BIGINT, NOT NULL | — | Coordenada horizontal en años luz |
| `y` | BIGINT, NOT NULL | — | Coordenada vertical en años luz |
| `target_degree` | TINYINT UNSIGNED, NULL | — | Número total de conexiones asignado al nodo, entre 1 y 3 |
| `generation_seed` | CHAR(32), NOT NULL | — | Semilla estable para la generación procedural |
| `generation_version` | INT UNSIGNED, NOT NULL | — | Versión del generador asignado |
| `connections_resolved_at` | DATETIME(3), NULL | — | Fecha UTC en que se determinaron todas sus conexiones |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de reserva de las coordenadas |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK generation_version → universe_generation_versions.id.

- UNIQUE(x,y); CHECK grado 1..3 o NULL; índices de región; coordenadas inmutables. Separación mínima 10 al incluso reservas; serialización inicial de generación, algoritmo T05.

### `star_systems`

**Comentario SQL de tabla:** Sistemas estelares materializados que forman parte del universo persistente compartido.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del sistema, coincidente con su nodo |
| `name` | VARCHAR(100), NOT NULL | — | Nombre público actual del sistema |
| `name_normalized` | VARCHAR(255), NOT NULL | — | Nombre normalizado para garantizar unicidad |
| `system_type` | VARCHAR(24), NOT NULL | — | Clasificación del sistema estelar |
| `race_id` | INT UNSIGNED, NULL | — | Civilización a la que pertenece, si procede |
| `nul_difficulty` | TINYINT UNSIGNED, NULL | — | Nivel de peligrosidad Nul, entre 1 y 5 |
| `first_discoverer_id` | INT UNSIGNED, NULL | — | Personaje que descubrió inicialmente el sistema |
| `discovered_at` | DATETIME(3), NULL | — | Fecha UTC del primer descubrimiento |
| `entry_x_au` | DOUBLE, NOT NULL | — | Coordenada horizontal del punto de entrada en UA |
| `entry_y_au` | DOUBLE, NOT NULL | — | Coordenada vertical del punto de entrada en UA |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de los datos del sistema |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de materialización |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK universe_nodes.id; UNIQUE(name_normalized); FK races/players. Tipos home (raza, sin combate), ordinary (raza, combate), sanctuary (neutral, sin combate), nul (raza Nul, dificultad 1..5). Reglas por tipo, no booleano redundante.

### `system_connections`

**Comentario SQL de tabla:** Conexiones bidireccionales entre nodos interestelares reservados o materializados.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador único de la conexión |
| `node_a_id` | BIGINT, NOT NULL | — | Identificador menor de los dos nodos conectados |
| `node_b_id` | BIGINT, NOT NULL | — | Identificador mayor de los dos nodos conectados |
| `distance_ly` | DOUBLE, NOT NULL | — | Distancia euclídea de la conexión en años luz |
| `established_at` | DATETIME(3), NULL | — | Fecha UTC en que quedó establecida definitivamente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación o reserva interna de la conexión |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(node_a_id,node_b_id), FK universe_nodes, CHECK a<b y distancia 10..30 al. Índices ambos extremos. Una fila bidireccional; establecida permanente. Reservas ocultas cuentan en grado.

### `race_homeworlds`

**Comentario SQL de tabla:** Sistemas estelares y planetas de origen de las civilizaciones jugables.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `race_id` | INT UNSIGNED, NOT NULL | PK | Civilización propietaria del sistema natal |
| `system_id` | BIGINT, NOT NULL | — | Sistema estelar natal de la civilización |
| `body_id` | BIGINT, NOT NULL | — | Planeta de origen de sus personajes |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de establecimiento del origen |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK races/star_systems; UNIQUE system_id y body_id; FK compuesta (system_id,body_id) a celestial_bodies. Seis, sin Nul; cuerpo planeta natal.

### `stellar_types`

**Comentario SQL de tabla:** Categorías de objetos estelares utilizadas por el generador del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la categoría estelar |
| `code` | VARCHAR(40), NOT NULL | — | Código interno estable de la categoría |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso nominal de aparición procedural |
| `visual_profile` | JSON, NOT NULL | — | Parámetros visuales base de la categoría |
| `is_active` | BOOLEAN, NOT NULL | — | Indica si está disponible para nuevas generaciones |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración de la categoría |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- 11 categorías iniciales. Pesos ajustables solo nuevas generaciones.

### `stellar_type_translations`

**Comentario SQL de tabla:** Nombres y descripciones traducibles de las categorías de objetos estelares.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `stellar_type_id` | INT UNSIGNED, NOT NULL | — | Categoría estelar traducida |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado de la categoría |
| `description` | TEXT, NOT NULL | — | Descripción localizada de la categoría |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(stellar_type_id,language_id); FK stellar_types/languages. 11 traducciones iniciales.

### `stellar_objects`

**Comentario SQL de tabla:** Objetos estelares materializados que componen los sistemas del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del objeto estelar |
| `system_id` | BIGINT, NOT NULL | — | Sistema estelar al que pertenece |
| `stellar_type_id` | INT UNSIGNED, NOT NULL | — | Categoría del objeto estelar |
| `name` | VARCHAR(100), NOT NULL | — | Nombre propio del objeto |
| `position_index` | TINYINT UNSIGNED, NOT NULL | — | Posición dentro del conjunto de objetos centrales |
| `radius_km` | BIGINT, NULL | — | Radio físico del objeto en kilómetros |
| `temperature_k` | INT UNSIGNED, NULL | — | Temperatura de referencia en kelvin, si procede |
| `visual_seed` | CHAR(32), NOT NULL | — | Semilla hexadecimal estable de su apariencia |
| `visual_version` | INT UNSIGNED, NOT NULL | — | Versión del generador gráfico utilizado |
| `visual_parameters` | JSON, NOT NULL | — | Parámetros visuales particulares persistentes |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de generación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(system_id,position_index); FK star_systems/stellar_types. 1–3 centrales agrupados, no órbitas estelares, navegación ni recursos; radio/temperatura informativos.

### `celestial_body_types`

**Comentario SQL de tabla:** Categorías físicas y visuales de los planetas y lunas del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la categoría de cuerpo celeste |
| `code` | VARCHAR(40), NOT NULL | — | Código interno estable de la categoría |
| `is_solid` | BOOLEAN, NOT NULL | — | Indica si el cuerpo posee superficie sólida según las reglas del juego |
| `allows_planets` | BOOLEAN, NOT NULL | — | Permite utilizar la categoría en planetas |
| `allows_moons` | BOOLEAN, NOT NULL | — | Permite utilizar la categoría en lunas |
| `planet_generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso nominal de generación planetaria |
| `moon_generation_weight` | DECIMAL(12,6), NULL | — | Peso nominal de generación de lunas, pendiente de equilibrio |
| `visual_profile` | JSON, NOT NULL | — | Configuración visual base de la categoría |
| `is_active` | BOOLEAN, NOT NULL | — | Habilitada para nuevas generaciones |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- 12 categorías planetarias, 10 lunares; gigantes gaseosos y helados no lunas. Modificadores de extracción en parte 5.

### `celestial_body_type_translations`

**Comentario SQL de tabla:** Nombres y descripciones traducibles de las categorías de planetas y lunas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `body_type_id` | INT UNSIGNED, NOT NULL | — | Categoría de cuerpo celeste traducida |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado de la categoría |
| `description` | TEXT, NOT NULL | — | Descripción localizada de sus características |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(body_type_id,language_id); FK celestial_body_types/languages. 12 traducciones iniciales.

### `celestial_bodies`

**Comentario SQL de tabla:** Planetas y lunas materializados, incluyendo propiedades físicas, orbitales y visuales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del cuerpo celeste |
| `system_id` | BIGINT, NOT NULL | — | Sistema estelar al que pertenece |
| `parent_body_id` | BIGINT, NULL | — | Planeta alrededor del que orbita, si es una luna |
| `body_kind` | VARCHAR(10), NOT NULL | — | Tipo de cuerpo, planeta o luna |
| `body_type_id` | INT UNSIGNED, NOT NULL | — | Categoría física y visual del cuerpo |
| `name` | VARCHAR(100), NOT NULL | — | Nombre público actual |
| `name_normalized` | VARCHAR(255), NOT NULL | — | Nombre normalizado para búsquedas y unicidad |
| `orbital_index` | TINYINT UNSIGNED, NOT NULL | — | Orden del cuerpo dentro de su conjunto orbital |
| `radius_km` | INT UNSIGNED, NOT NULL | — | Radio físico del cuerpo en kilómetros |
| `gravity_g` | DECIMAL(10,4), NOT NULL | — | Gravedad superficial relativa a la terrestre |
| `temperature_c` | DECIMAL(9,3), NOT NULL | — | Temperatura media en grados Celsius |
| `pressure_atm` | DECIMAL(12,6), NOT NULL | — | Presión atmosférica de referencia en atmósferas |
| `surface_water_pct` | DECIMAL(7,4), NULL | — | Porcentaje de superficie cubierta por agua |
| `radiation_level` | DECIMAL(12,6), NULL | — | Nivel informativo de radiación |
| `toxicity_level` | DECIMAL(12,6), NULL | — | Nivel informativo de toxicidad |
| `has_rings` | BOOLEAN, NOT NULL | — | Indica la presencia de anillos visuales |
| `first_explorer_id` | INT UNSIGNED, NULL | — | Primer personaje que completó su exploración |
| `first_explored_at` | DATETIME(3), NULL | — | Fecha UTC de la primera exploración global |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de los datos del cuerpo |
| `orbital_radius_au` | DOUBLE, NOT NULL | — | Radio de la órbita circular en unidades astronómicas |
| `orbital_period_ms` | BIGINT, NOT NULL | — | Duración de una órbita completa en milisegundos |
| `orbital_phase_rad` | DOUBLE, NOT NULL | — | Ángulo inicial de referencia en radianes |
| `orbital_direction` | TINYINT, NOT NULL | — | Sentido orbital, 1 o −1 |
| `orbital_epoch_at` | DATETIME(3), NOT NULL | — | Fecha UTC de referencia de la fase orbital |
| `visual_seed` | CHAR(32), NOT NULL | — | Semilla hexadecimal permanente de la apariencia |
| `visual_version` | INT UNSIGNED, NOT NULL | — | Versión del generador gráfico utilizado |
| `visual_parameters` | JSON, NOT NULL | — | Configuración visual particular del cuerpo |
| `resource_body_size_id` | INT UNSIGNED, NOT NULL | — | Categoría de tamaño aplicada a reservas naturales (añadida en parte 5) |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de generación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK star_systems, celestial_body_types, players, resource_body_sizes; UNIQUE(system_id,name_normalized), clave candidata (system_id,id) para FK compuestas. planet => parent NULL; moon => planeta del mismo sistema, sin lunas de lunas. CHECK sentido ±1, período positivo. Propiedades informativas, no riesgos ambientales. Unidades radiación/toxicidad pendientes.

### `body_atmospheric_components`

**Comentario SQL de tabla:** Gases presentes y sus concentraciones en las atmósferas de planetas y lunas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del componente atmosférico |
| `body_id` | BIGINT, NOT NULL | — | Cuerpo celeste cuya atmósfera se describe |
| `resource_id` | INT UNSIGNED, NOT NULL | — | Gas presente en la atmósfera |
| `concentration_pct` | DECIMAL(7,4), NOT NULL | — | Porcentaje de concentración del gas |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de generación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(body_id,resource_id); FK celestial_bodies/resources. Solo gases, suma 100 % si hay atmósfera, ninguna fila si no. Gas extraíble debe estar presente, no todo gas presente es extraíble. Concentración no multiplica automáticamente rendimiento.

### `player_system_knowledge`

**Comentario SQL de tabla:** Conocimiento cartográfico individual de los nodos y sistemas interestelares.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del registro de conocimiento |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario de la información |
| `node_id` | BIGINT, NOT NULL | — | Nodo interestelar conocido |
| `knowledge_level` | VARCHAR(20), NOT NULL | — | Nivel de conocimiento del destino |
| `first_known_source` | VARCHAR(24), NOT NULL | — | Origen de la primera información obtenida |
| `first_known_at` | DATETIME(3), NOT NULL | — | Fecha UTC de adquisición inicial |
| `charted_at` | DATETIME(3), NULL | — | Fecha UTC en que obtuvo información cartográfica completa del sistema |
| `first_visited_at` | DATETIME(3), NULL | — | Fecha UTC de primera visita personal |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del conocimiento individual |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,node_id); FK players/universe_nodes. detected, charted, visited; ausencia = desconocido. Progresión nunca disminuye; datos autorizados por nivel.

### `player_connection_knowledge`

**Comentario SQL de tabla:** Conexiones interestelares conocidas individualmente por cada personaje.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del conocimiento de conexión |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario de la información |
| `connection_id` | BIGINT, NOT NULL | — | Conexión interestelar conocida |
| `source` | VARCHAR(24), NOT NULL | — | Origen del conocimiento de la conexión |
| `known_at` | DATETIME(3), NOT NULL | — | Fecha UTC de adquisición del conocimiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,connection_id); FK players/system_connections. Planificador usa solo conexiones conocidas; no deducir conexión por conocer extremos.

### `player_body_explorations`

**Comentario SQL de tabla:** Exploraciones completadas y conocimiento individual de los cuerpos celestes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la exploración individual |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje que posee el conocimiento del cuerpo |
| `body_id` | BIGINT, NOT NULL | — | Planeta o luna explorado |
| `source` | VARCHAR(24), NOT NULL | — | Origen del conocimiento, exploración o inicialización natal |
| `operation_id` | BIGINT, NULL | — | Operación de exploración asociada |
| `explored_at` | DATETIME(3), NOT NULL | — | Fecha UTC de adquisición del conocimiento completo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,body_id); FK players/celestial_bodies/operations. Solo al completar o inicialización natal. Cancelación no concede conocimiento ni premio.

### `universe_expansion_corridors`

**Comentario SQL de tabla (redacción documental reconstruida):** Corredores de expansión protegidos y su frontera persistente.

| Campo | Tipo MariaDB | Clave | Comentario SQL (redacción propuesta) |
|---|---|---|---|
| `id` | INT UNSIGNED | PK | Identificador del corredor |
| `code` | VARCHAR(32) | — | Código estable del corredor |
| `home_node_id` | BIGINT | — | Nodo natal de origen |
| `direction` | VARCHAR(8) | — | Dirección cardinal hacia el exterior |
| `frontier_node_id` | BIGINT | — | Nodo de frontera actual |
| `revision` | BIGINT | — | Revisión del corredor |
| `created_at` | DATETIME(3) | — | Fecha UTC de creación |
| `updated_at` | DATETIME(3) | — | Fecha UTC de modificación |

Ocho campos recuperados. Aplican las convenciones NOT NULL, PK, timestamps y comentarios del índice T03. Los textos de comentarios son una redacción nueva, no el original recuperado. Las FK candidatas de ambos identificadores de nodo a `universe_nodes.id`, unicidad de `code`, límites y restricciones físicas exactas deberán contrastarse antes del DDL: no se presentan como acuerdos recuperados. Seis filas: `sol_outward` (south), `axiom_outward` (south), `kharos_outward` (east), `thalassa_outward` (north), `aetheris_outward` (north), `litharis_outward` (west). Véase [T05.2](../universe-generation.md#t052--circuito-natal-y-corredores-protegidos).

## Reglas y decisiones del dominio

### Red y generación

Sol (0,0), coordenadas enteras, mínimo 10 al entre nodos, conexiones 10–30 al permanentes. Grado 1/2/3: 15/45/40 % nominal; natal siempre 3. Contar reservas para límite; no cuarta conexión. Garantizar expansión y unión futura de regiones; hexágono conceptual, parejas aliadas próximas, vecinos a unos 20–30 saltos; coordenadas y algoritmo T05. Los seis sistemas iniciales se materializan por seeds, no sorteo; reservas internas no visibles ni materializadas. Materializar al llegar por primera vez, bloquear nodo y comprobar existencia; sistemas y cuerpos, recursos, instalaciones, autoría, premio, conocimiento y Outbox atómicos. Orden efectivo de llegadas, desempate por ID a precisar en T06; bloqueo solo garantiza unicidad, no orden.

Natales: Humanos Sol/Tierra, Nexari Axiom/Nexum, Varkhan Kharos/Varkara, Aqualis Thalassa/Neridia, Elyth Aetheris/Elyria, Kryon Litharis/Krysal. 6 sistemas, 7 objetos centrales, 38 planetas, 54 lunas (92 cuerpos, 86 premiables; 6 planetas natales excluidos). Composición exacta en celestial-bodies.md. Nul dificultad I Specter 40 %, II Stalker 30 %, III Ravager 15 %, IV Oblivion 10 %, V Extinction 5 %. Prestaciones Nul en [parte 8](08-combat.md).

Objetos centrales: 1/2/3 con 75/20/5 %. Pesos: O 1, B 3, A 5, F 8, G 16, K 22, M 38, gigante roja 3, enana blanca 2, neutrones 1, agujero negro 1 (%). Planetas: terrestre 4, desértico 15, helado 12, oceánico 5, volcánico 7, rocoso 20, selvático 3, pantanoso 3, tóxico 6, radiactivo 5, gigante gaseoso 12, gigante helado 8 (%). Condicionantes y pesos lunares T05. Estimación ilustrativa nominal: 1,30 objetos centrales, 4,83 planetas, 1,28 lunas/planeta, 6,18 lunas/sistema, 11,01 cuerpos/sistema; no benchmark ni tamaño real de DB.

### Nombres y órbitas

Nombre automático `S#132#-87` (reservar patrón); cuerpos `S#132#-87 I`, `II`, `II-a`…; nombres sistema únicos globales, cuerpos únicos en sistema; máximo 100, NFC, sin distinguir caso, con acentos. Renombrado gratuito solo descubridor del sistema (incluidos cuerpos), admin justificado y auditado; nombres natales protegidos; no renombrado en cascada. Actualizar denominación vigente de objetos suficientemente conocidos sin revelar nuevos datos.

Órbitas circulares 2D: theta(t)=fase+sentido×2π×(t−época)/período; x=r cos(theta), y=r sin(theta). Luna suma coordenadas del padre. Calcular bajo demanda, no persistir posición actual. Cambiar período consolida fase actual y nueva época para evitar saltos; viajes iniciados no varían. Apariencia SVG reconstruida en cliente con semilla, versión, parámetros persistentes, no guardar SVG completos; renombrar no altera apariencia. T09 define JSON gráfico.

### Visibilidad y autoría

Detectado: señal/coordenadas/conexiones reveladas, no afiliación/peligrosidad/cuerpos. Cartografiado: nombre, afiliación y clasificación compartidos cuando autorizados, no cuerpos. Visitado: estrellas y cuerpos con características físicas/visuales, no recursos/instalaciones hasta exploración personal. Mapas fusionan sistemas/conexiones y nivel cartográfico autorizado, no visitas personales ni derechos, cuerpos, datos comerciales, ni actualizaciones futuras del vendedor; nombre vigente de objetos conocidos. Premios globales únicos 2.000–4.000 cr sistema, 500–1.000 planeta, 200–500 luna, según GDD y revisión de equilibrio. Primer descubridor/explorador en entidad; libro económico registra premio. No guardar filas de desconocidos.

T04.5.2: escáner gratuito instantáneo desde punto de entrada, planeta o luna, nave activa y personaje disponible; solo desde ubicación real, nunca remotamente. Conocimiento por niveles, filtros sobre datos autorizados y semilla visual separada. Pendientes: coordenadas natales/entrada, unidades ambientales, pesos de luna, compatibilidad del generador, orden transaccional, validación ORM. No fijar nuevos parámetros por inferencia.

## Inventario de tablas

**15 tablas**: `universe_nodes`, `star_systems`, `system_connections`, `race_homeworlds`, `stellar_types`, `stellar_type_translations`, `stellar_objects`, `celestial_body_types`, `celestial_body_type_translations`, `celestial_bodies`, `body_atmospheric_components`, `player_system_knowledge`, `player_connection_knowledge`, `player_body_explorations`, `universe_expansion_corridors`.

## Integración T05.1–T05.3 (v0.13.0, recuperación)

[Especificación T05](../universe-generation.md) sustituye los pendientes de coordenadas natales y fija regiones de 32×32, restricciones cuadradas y la nomenclatura S#X#Y. Seis corredores protegidos, 153 nodos/153 conexiones iniciales, versión asignada al reservar. La geometría concreta del circuito, algoritmo completo y restricciones físicas quedan pendientes de recuperación. No DDL ejecutado.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.4/A](../universe-generation/04-stellar-content.md), [T05.5](../universe-generation/05-affiliation.md), [T05.6C](../universe-generation/06c-atmospheres.md) concretan campos existentes. Radiación/toxicidad índices 0–100, toxicidad NULL sin atmósfera, presión 0 o 1 de referencia gigantes; concentración exacta DECIMAL(7,4). Tipo/raza/dificultad invariantes, protección natal desde conexiones. No añadir columnas.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.7C](../action-engine/07c-combat-outcomes.md): encuentro individual, alerta/reparación, tránsito espera, reentrada/reconexión antes de contratación reinicia; ataque elegible usa instante efectivo salvo desconexión anterior a contratación. No materializar enemigo compartido ni cambiar dificultad. [T06.6](../action-engine/06-reservations.md): reset preserva reservas, orden causal detallado pendiente T06.8.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.8](../action-engine/08-daily-cycles.md): materialización con ciclo efectivo de creación, reconciliar antes de nuevas interacciones; no reponer retroactivamente sobre eventos anteriores pendientes, no reinicializar.
