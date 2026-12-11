# T03 — Parte 9/12 — Instalaciones y construcción

**TDD v0.5.0 · 10 de diciembre de 2026 · Parte aprobada.** Diseño, no DDL ejecutable.

[Índice T03](../data-model.md) · [Reglas de cálculo](../calculation-rules.md) · [Instalaciones funcional](../../installations.md) · [Catálogo gráfico](../../installation-catalog.md) · [Inventarios](05-inventory.md)

Campos no marcados NULL se interpretan NOT NULL, pendientes de validación física. PK independiente autoincremental; PK compartida no autoincremental. Todas las tablas tienen los dos timestamps UTC y comentarios SQL en castellano. FK, tipos y acciones referenciales: ver schema-integrity.md y validación física posterior.

### `installation_types`

**Comentario SQL de tabla:** Catálogo de tipos de instalaciones públicas y privadas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del tipo |
| `code` | VARCHAR(40), NOT NULL | — | Código interno estable |
| `scope` | VARCHAR(16), NOT NULL | — | Ámbito público o privado |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso relativo de selección procedural |
| `is_active` | BOOLEAN, NOT NULL | — | Tipo habilitado |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(code). Cinco servicios procedurales, bazar natal y dos privados; capacidades estructurales en servicios, no permisos arbitrarios por instalación.

### `installation_type_translations`

**Comentario SQL de tabla:** Nombres y descripciones traducibles de tipos de instalaciones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de traducción |
| `installation_type_id` | INT UNSIGNED, NOT NULL | — | Tipo traducido |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado |
| `description` | TEXT, NOT NULL | — | Descripción localizada de servicios |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(installation_type_id,language_id); FK installation_types, languages. Nombre público compuesto con tipo localizado y nombre vigente del cuerpo; no duplicar nombre completo.

### `installation_architectures`

**Comentario SQL de tabla:** Recursos gráficos por tipo de instalación y estilo racial.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de estilo |
| `installation_type_id` | INT UNSIGNED, NOT NULL | — | Tipo representado |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización del estilo |
| `image_path` | VARCHAR(255), NOT NULL | — | Ruta versionada de ilustración cuadrada |
| `banner_path` | VARCHAR(255), NULL | — | Ruta versionada de cabecera apaisada |
| `revision` | BIGINT, NOT NULL | — | Revisión de recursos gráficos |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(installation_type_id,race_id), FK installation_types/races. 48 registros, 48 cuadradas + 18 cabeceras (taller/hangar/base), 66 WebP. No duplicar por nivel o categoría. Arquitectura independiente de afiliación y raza NPC en santuario.

### `installation_generation_profiles`

**Comentario SQL de tabla:** Parámetros procedurales de instalaciones públicas por contexto.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de perfil |
| `context_code` | VARCHAR(32), NOT NULL | — | Contexto de generación |
| `body_probability_pct` | DECIMAL(9,6), NOT NULL | — | Probabilidad positiva por cuerpo elegible |
| `max_system_installations` | INT UNSIGNED, NOT NULL | — | Límite procedural del perfil |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(context_code). Otros cuerpos natales 10%, máximo 3 adicionales; convencional 10%, santuario 15%, máximo 5. Natal principal seis garantizadas. Nul/gigantes gaseosos o helados prohibidos estructuralmente.

### `installation_generation_count_weights`

**Comentario SQL de tabla:** Distribución ponderada de cantidad de instalaciones por cuerpo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de regla |
| `installation_count` | INT UNSIGNED, NOT NULL | — | Cantidad de instalaciones seleccionadas |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso relativo de cantidad |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(installation_count). 1/2/3/4/5 con 60/25/10/4/1%; aplicar límite restante y candidatos, no forzar servicios.

### `workshop_categories`

**Comentario SQL de tabla:** Categorías tecnológicas de talleres y parámetros de catálogo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de categoría |
| `tier` | TINYINT UNSIGNED, NOT NULL | — | Categoría I–V |
| `generation_weight` | DECIMAL(12,6), NOT NULL | — | Peso de aparición de taller |
| `min_products` | INT UNSIGNED, NOT NULL | — | Mínimo de productos distintos en base |
| `max_products` | INT UNSIGNED, NOT NULL | — | Máximo de productos distintos en base |
| `min_stock_per_product` | INT UNSIGNED, NOT NULL | — | Existencias base mínimas por producto |
| `max_stock_per_product` | INT UNSIGNED, NOT NULL | — | Existencias base máximas por producto |
| `component_tier_weight` | DECIMAL(12,6), NOT NULL | — | Peso de selección de componentes de categoría |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(tier). Categoría limita solo catálogo base, no servicios, compra de piezas o reparación. Garantizar producto de nivel máximo en base; selección sin reemplazo. Taller natal I, todos los I, cinco unidades cada uno.

### `public_installations`

**Comentario SQL de tabla:** Instalaciones públicas persistentes en cuerpos celestes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente de instalación |
| `system_id` | BIGINT, NOT NULL | — | Sistema estelar |
| `body_id` | BIGINT, NOT NULL | — | Planeta o luna |
| `installation_type_id` | INT UNSIGNED, NOT NULL | — | Tipo público |
| `architecture_id` | INT UNSIGNED, NOT NULL | — | Estilo arquitectónico asignado |
| `workshop_category_id` | INT UNSIGNED, NULL | — | Categoría tecnológica solo para talleres |
| `generation_version` | INT UNSIGNED, NOT NULL | — | Versión de generación utilizada |
| `revision` | BIGINT, NOT NULL | — | Revisión de datos |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK generation_version → universe_generation_versions.id.

- UNIQUE(body_id,installation_type_id); FK compuesta cuerpo/sistema y arquitectura/tipo; FK workshop_categories. Solo cuerpos sólidos, no Nul, bazar solo seis natales. Categoría obligatoria solo taller. Afiliación derivada de star_systems; ningún propietario jugador. Adicionalmente preservar regla GDD de un tipo por sistema procedural (servicio transaccional); natal excepción, no segundo mercado ni bazar. No conquista, compra, destrucción o ampliación por jugadores.

### `player_installation_knowledge`

**Comentario SQL de tabla:** Instalaciones públicas conocidas personalmente por personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de conocimiento |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje que conoce instalación |
| `installation_id` | BIGINT, NOT NULL | — | Instalación conocida |
| `body_exploration_id` | BIGINT, NULL | — | Exploración personal que permitió conocerla |
| `source` | VARCHAR(24), NOT NULL | — | Origen del conocimiento |
| `known_at` | DATETIME(3), NOT NULL | — | Fecha UTC de adquisición |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,installation_id); FK players/public_installations/player_body_explorations, exploración del mismo jugador/cuerpo. exploration o home_initialization. Al completar exploración revelar todas; no transferencia por mapa ni revelación automática de instalaciones añadidas después. Buscador solo propias conocidas.

### `base_levels`

**Comentario SQL de tabla:** Niveles de construcción y ampliación de bases privadas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de nivel |
| `level` | INT UNSIGNED, NOT NULL | — | Nivel secuencial de desarrollo |
| `storage_capacity` | BIGINT, NOT NULL | — | Capacidad de almacenamiento en unidades de carga |
| `construction_price` | BIGINT, NOT NULL | — | Coste en créditos de adquirir nivel |
| `construction_duration_s` | INT UNSIGNED, NOT NULL | — | Duración de obra en segundos |
| `is_active` | BOOLEAN, NOT NULL | — | Nivel disponible para nuevas obras |
| `revision` | BIGINT, NOT NULL | — | Revisión de configuración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(level). Tres niveles iniciales, misma funcionalidad; parámetros de futuras obras, capacidad de nivel afecta existentes preservando contenido y compromisos.

### `base_level_translations`

**Comentario SQL de tabla:** Nombres y descripciones traducibles de niveles de bases privadas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de traducción |
| `base_level_id` | INT UNSIGNED, NOT NULL | — | Nivel traducido |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma |
| `name` | VARCHAR(100), NOT NULL | — | Nombre localizado del nivel |
| `description` | TEXT, NOT NULL | — | Descripción localizada |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(base_level_id,language_id), FK base_levels/languages. Nombre propio base no se traduce.

### `base_level_requirements`

**Comentario SQL de tabla:** Recursos naturales requeridos para adquirir cada nivel de base.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de requisito |
| `base_level_id` | INT UNSIGNED, NOT NULL | — | Nivel objetivo |
| `resource_id` | INT UNSIGNED, NOT NULL | — | Recurso natural requerido |
| `quantity` | BIGINT, NOT NULL | — | Cantidad entera necesaria |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(base_level_id,resource_id), FK base_levels/resources; relación a goods para reservas. 12 requisitos iniciales, positivos, sin exclusivos Nul.

### `player_bases`

**Comentario SQL de tabla:** Bases logísticas privadas de personajes en cuerpos celestes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente de base |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `body_id` | BIGINT, NOT NULL | — | Planeta o luna de ubicación |
| `base_level_id` | INT UNSIGNED, NOT NULL | — | Nivel de desarrollo actual |
| `name` | VARCHAR(100), NOT NULL | — | Nombre personalizado |
| `built_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de finalización inicial |
| `dismantled_at` | DATETIME(3), NULL | — | Fecha UTC de desmantelamiento definitivo |
| `revision` | BIGINT, NOT NULL | — | Revisión de estado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players/celestial_bodies/base_levels. Índices (player_id,dismantled_at), body_id. No UNIQUE jugador: límite configurable inicialmente 1. Propiedad privada, sin parcelas, nombre no único, solo sólidos convencionales/santuarios explorados personalmente; nunca natal/Nul. Desmantelada se conserva históricamente, no cuenta límite ni reutiliza.

### `base_slot_reservations`

**Comentario SQL de tabla:** Plazas de propiedad comprometidas en construcciones pendientes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de reserva |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje que reserva plaza |
| `operation_id` | BIGINT, NOT NULL | — | Operación de construcción |
| `status` | VARCHAR(20), NOT NULL | — | Estado reserved, consumed o released |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de consumo o liberación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(operation_id); FK players/operations. Bloquear jugador, verificar bases activas + plazas reservadas contra límite. Solo construcción inicial; consumir al crear base, liberar cancelación. Conservar reservas legítimas si baja límite.

### `base_construction_operations`

**Comentario SQL de tabla:** Operaciones temporales de construcción inicial y ampliación de bases.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `operation_id` | BIGINT, NOT NULL | PK | Operación temporal asociada |
| `construction_type` | VARCHAR(20), NOT NULL | — | Construcción inicial o ampliación |
| `body_id` | BIGINT, NOT NULL | — | Cuerpo donde se realiza obra |
| `base_id` | BIGINT, NULL | — | Base ampliada o creada al finalizar |
| `source_inventory_id` | BIGINT, NOT NULL | — | Inventario del que se consumen materiales |
| `previous_level_id` | INT UNSIGNED, NULL | — | Nivel previo, NULL en inicial |
| `target_level_id` | INT UNSIGNED, NOT NULL | — | Nivel objetivo |
| `base_name_snapshot` | VARCHAR(100), NOT NULL | — | Nombre previsto al iniciar |
| `credits_required` | BIGINT, NOT NULL | — | Coste monetario fijado |
| `materials_snapshot` | JSON, NOT NULL | — | Recursos y cantidades comprometidos |
| `duration_ms` | BIGINT, NOT NULL | — | Duración definitiva |
| `credit_movement_id` | BIGINT, NULL | — | Movimiento económico al completar |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de consumo de materiales |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK operations; FK cuerpo/base/inventario/niveles/movimientos. Inicial: base_id NULL hasta éxito, materiales de nave activa; ampliación secuencial: base existente, materiales exclusivamente almacén propio. Reservas de crédito/materiales y plaza inicial; consume al completar; crea base e inventario solo al éxito. Cancelación/ataque libera, sin progreso parcial. Persiste offline.

### `player_base_history`

**Comentario SQL de tabla:** Historial de construcción, ampliación, renombrado y desmantelamiento de bases.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de acontecimiento |
| `base_id` | BIGINT, NOT NULL | — | Base afectada |
| `operation_id` | BIGINT, NULL | — | Operación temporal relacionada |
| `event_type` | VARCHAR(32), NOT NULL | — | Tipo de modificación |
| `previous_level_id` | INT UNSIGNED, NULL | — | Nivel anterior |
| `new_level_id` | INT UNSIGNED, NULL | — | Nivel nuevo |
| `event_data` | JSON, NULL | — | Instantánea histórica relevante |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK player_bases/operations/base_levels. constructed/upgraded/renamed/dismantled. Snapshots de costes, materiales, nombres, capacidades; no repetir movimientos. Canceladas solo en historial de operaciones.

## Reglas e integración

### Generación y servicios públicos

Tipos/códigos: market 30, supply 25, workshop 20, missions 15, shipyard 10 (pesos); bazaar, hangar, outpost 0. Barajar cuerpos candidatos antes de sortear; sin modificadores por tamaño/condiciones. Probabilidad 10% por sólido elegible ordinario/natal adicional, 15% santuario; cantidad 1–5 con pesos 60/25/10/4/1. Máximo 5 por sistema procedural, **un tipo por sistema**; natal seis en planeta natal, hasta tres adicionales fuera de él sin segundo comercio de recursos ni bazar, no duplicar por cuerpo. Esta última precisión procede de installations.md §1 y evita interpretar UNIQUE(body_id,type) como permiso para duplicar servicios procedurales en diferentes cuerpos. Selección sin reemplazo y pesos normalizados entre elegibles. Fijar instalación, categoría, afiliación, arquitectura, NPC, coeficientes y catálogo base al generar, en transacción de materialización; no regenerar por cambios de parámetros. Santuarios neutrales, estilos equiprobables y raza NPC independiente. Informador garantizado natal, 50% procedural (parte 10). Nul sin instalaciones. Con seis cuerpos ordinarios P(sin instalaciones)=0,9^6≈53,14%, cálculo ilustrativo independiente previo a límites.

| Taller | Peso | Productos base | Stock/producto | Peso componente |
|---|---:|---:|---:|---:|
| I | 50 | 3–8 | 2–5 | 40 |
| II | 25 | 5–12 | 2–4 | 25 |
| III | 15 | 8–16 | 1–3 | 18 |
| IV | 8 | 10–20 | 1–2 | 12 |
| V | 2 | 12–25 | 1–2 | 5 |

Normalizar pesos hasta categoría máxima, garantizar al menos un producto de máxima. Compra/reventa cualquier categoría; taller instala/retira gratis y repara cualquier nave, compra usada (no reventa usada), astillero vende nuevas. Astillero procedural 1–6 modelos, 1–3 ejemplares, 70% fabricante afiliado/30% otros, clases equiprobables, neutral seis fabricantes iguales, redistribuir al agotarse; natal seis propios. Centro comercial 1–8 recursos, stock por rareza en GDD; Nul excluidos de base pero se compran. Abastecimiento ambos combustibles garantizados, 5/20 cr base; natal 10000/5000, procedural 5000–20000/2500–10000. Reset base completo 03:00 UTC, no cambiar identidad/catálogos. Bazar único compartido sin NPC ni reset de stock. Acceso presencial y gratuito, consulta compatible con trabajo, comercio durante recarga de emergencia según excepciones; sin inmunidad. Hostilidad bloquea servicios ordinarios, no consulta, informador/entrega aceptada/reconciliación ni servicios privados natales aprobados. Descubrimiento individual al explorar, buscador autorizado, no transferir conocimiento de instalaciones o stock actual; consulta remota de referencia comercial según parte 6. FK npc_markets.installation_id y player_market_knowledge/npc_transactions/repair_operations a public_installations; npc_market_goods y npc_market_ship_models a npc_markets.installation_id. No crear otras tablas de stock.

### Bases y hangares

Hangar ya definido (hangar_levels, hangar_level_requirements, player_hangars, player_hangar_upgrades), nivel 1 gratis natal, 10 niveles; consulta remota, transferencias presenciales, nave inactiva presente puede reparar/equipar/repostar sin activar, una acción principal para reparar. Base solo logística: no guardar/cambiar nave, equipo, reparación, mercado, bazar, emergencia, producción/mantenimiento, energía, defensa, NPC, ingresos, acceso ajeno, traslado ni rescate a base. No da inmunidad a nave ni cambia afiliación; varias bases de diferentes jugadores mismo cuerpo, invisibles a terceros. Almacén uno a uno inventories.base_id, conserva inventario al ampliar. Consulta remota; transferencias presenciales gratuitas con activa disponible; repostaje desde reservas propias, no vaciar depósitos a mercancía ni transferencias remotas entre almacenes.

| Nivel | Nombre | Capacidad | Créditos | Minutos |
|---|---|---:|---:|---:|
| I | Puesto avanzado | 500 | 50000 | 10 |
| II | Base logística | 1500 | 100000 | 20 |
| III | Centro logístico avanzado | 3000 | 250000 | 30 |

| Recurso | I | II | III |
|---|---:|---:|---:|
| Hierro | 100 | — | — |
| Aluminio | 50 | 200 | — |
| Silicio | 25 | — | — |
| Titanio | — | 100 | 500 |
| Níquel | — | 50 | — |
| Cobalto | — | — | 250 |
| Oxígeno | — | 50 | — |
| Plata | — | — | 100 |
| Oro | — | — | 25 |
| Helio | — | — | 100 |
| Total | 175 | 400 | 975 |

Coste acumulado 400000 cr + 1550 unidades, 60 min de obras; valor base ilustrativo 3100/15250/92750 cr, total 111100, equivalente 511100, no cotización real. Plazas libres max(0,límite−activas−reservadas). Construcción inicial reserva crédito/materiales/plaza en transacción, no base provisional; ampliación reserva crédito y materiales exclusivamente almacén base, mantiene nivel/capacidad previa hasta completar; sin nueva plaza. Ejemplo ampliación 475 ocupadas, 400 reservadas, al completar 75/1500 ocupadas, cancelar conserva 475/500. Cancelación o combate libera íntegro; pérdida posterior por derrota solo bodega según combate. Offline continúa. Cambios admin de coste/materiales/duración solo futuras obras; capacidad de nivel afecta existentes pero conserva mercancías y compromisos, permite retirada y bloquea entradas excesivas, no confundir con cambio voluntario de módulo; máximo rebajado no elimina bases ni plazas ya reservadas. No iniciar nuevos si se supera. Desmantelamiento presencial, disponible, vacío, sin reservas, confirmación irreversible, gratuito instantáneo sin reembolso; bloquear base/inventario y cerrar inventories.closed_at, marcar dismantled_at, evento, plaza libre, Outbox; no borrado físico ni traslado. Historial de construcciones canceladas en operations.

### Abastecimiento de emergencia y pruebas

Solo planeta natal propio, directamente a depósitos, instantáneo, sin stock ni restricción diplomática; mínimo combustible para ruta viable ir a extraer y retornar/vender o equivalente. Coste conjunto min(500, ceil(valor base de unidades necesarias)), sin márgenes/modificadores; registrar npc_transactions, ship_fuel_movements y credit_movement, snapshot de ruta y cantidades. No generar mercancía. No confundir recarga solar 10 min +10% Veltrio si <10%. Garantía cuantitativa con motores/depósitos, hostilidad/reconciliación, cantidades viables y repetición pendientes; servicio especial admite fracciones. Admin: número instalaciones por tipo/categoría, bases por nivel/capacidad/ocupación, obras y consumo, evaluar escasez y equilibrio. Tests: materialización simultánea/fallo, máximos, prohibiciones, taller I compra V, reset stock, construcción sin exploración, dos reservas misma plaza, reinicio/ataque/cancelación/duplicación, cambios precio/capacidad durante obra, acceso ajeno, desmantelar con transferencia concurrente, nueva tras desmantelar; no producción pasiva. FK bases/mercados/reparaciones completadas conceptualmente; NPC parte 10.

## Inventario de tablas

**15 tablas, 130 columnas.** `installation_types`, `installation_type_translations`, `installation_architectures`, `installation_generation_profiles`, `installation_generation_count_weights`, `workshop_categories`, `public_installations`, `player_installation_knowledge`, `base_levels`, `base_level_translations`, `base_level_requirements`, `player_bases`, `base_slot_reservations`, `base_construction_operations`, `player_base_history`.

## Integración T04.5.5

[14 endpoints](../game-api/05-installations-bases.md). Sin entrada/salida persistente de instalación; nombre derivado del cuerpo y sincronización de dependencia. Bases colección privada, renombrado remoto incluso durante obra sin restaurar nombre anterior; desmantelamiento preview/confirmación, vacío sin reservas y cierre histórico. Obra inicial reserva plaza, ampliación no; conservar compromisos y exceso ante rebalanceo. No nuevas columnas.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.6](../action-engine/06-reservations.md): construcción reserva plaza/material/crédito; ampliación sólo materiales almacén propio y créditos, sin plaza nueva, capacidad aumenta al terminar. Cancelación por ataque libera compromisos, no daña base. Excesos administrativos conservan bienes y compromisos; no nuevas entradas incompatibles.
