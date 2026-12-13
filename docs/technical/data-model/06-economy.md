# T03 — Parte 6/12: Economía y comercio

**Estado:** aprobada · TDD 0.5.0 (T03 cerrado) · 10 de diciembre de 2026.

[Índice T03](../data-model.md) · [TDD](../../technical-design.md) · [Reglas de cálculo](../calculation-rules.md)

Fuentes: [economía](../../economy-trade.md), [instalaciones](../../installations.md), [interfaz](../../interface-ux.md), [social](../../social.md), [combate](../../combat.md), [progresión](../../progression.md). Libro económico inmutable, reservas, stocks NPC y comercio directo/bazar; todos comparten servicios de crédito e inventario.

## Diccionario de datos

Los campos indicados son especificaciones de diseño, no DDL ejecutable. `PK` indica clave primaria. Las FK, unicidades y reglas específicas figuran junto a cada tabla; las restricciones transversales y pendientes se recogen en el índice T03. Salvo indicación NULL, los campos se proponen obligatorios; los defaults técnicos no explicitados quedan para migraciones.

### `player_wallets`

**Comentario SQL de tabla:** Saldos monetarios persistentes de los personajes del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje propietario del saldo |
| `balance` | BIGINT, NOT NULL | — | Saldo total de créditos, incluidas las cantidades reservadas |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado económico |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK players; balance>=0. Alta a cero, dotación inicial 5.000 por movimiento económico en misma transacción de creación. Disponible=saldo−reservas activas; no contador duplicado inicialmente.

### `credit_movements`

**Comentario SQL de tabla:** Registro inmutable de las operaciones que modifican la circulación de créditos del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del movimiento |
| `movement_type` | VARCHAR(48), NOT NULL | — | Código del motivo del movimiento económico |
| `actor_player_id` | INT UNSIGNED, NULL | — | Personaje que origina la operación |
| `operation_id` | BIGINT, NULL | — | Operación temporal relacionada |
| `correlation_key` | VARCHAR(128), NOT NULL | — | Clave única de correlación e idempotencia |
| `issued_credits` | BIGINT, NOT NULL | — | Créditos nuevos incorporados a la economía |
| `burned_credits` | BIGINT, NOT NULL | — | Créditos retirados definitivamente de la economía |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva del movimiento |
| `metadata` | JSON, NULL | — | Información contextual de la operación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(correlation_key); FK players/operations. Emisión y retirada no negativas; suma de deltas=emitidos−retirados. Inmutable; correcciones compensatorias auditadas, no editar anterior.

### `credit_movement_lines`

**Comentario SQL de tabla:** Detalle de las modificaciones de saldo producidas por cada movimiento económico.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la línea |
| `movement_id` | BIGINT, NOT NULL | — | Movimiento económico al que pertenece |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje cuyo saldo se modifica |
| `balance_before` | BIGINT, NOT NULL | — | Saldo anterior al movimiento |
| `amount_delta` | BIGINT, NOT NULL | — | Variación positiva o negativa de créditos |
| `balance_after` | BIGINT, NOT NULL | — | Saldo resultante |
| `line_order` | INT UNSIGNED, NOT NULL | — | Orden de la línea dentro del movimiento |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK credit_movements/players. CHECK antes+delta=después, saldos no negativos; inmutable. Cabecera, líneas y saldos en misma transacción.

### `credit_reservations`

**Comentario SQL de tabla:** Créditos temporalmente comprometidos en operaciones, negociaciones y pujas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la reserva |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario de los créditos |
| `operation_id` | BIGINT, NULL | — | Operación temporal que origina la reserva |
| `trade_participant_id` | BIGINT, NULL | — | Participante de comercio directo que compromete los créditos |
| `bazaar_bid_id` | BIGINT, NULL | — | Puja del bazar asociada |
| `amount` | BIGINT, NOT NULL | — | Cantidad de créditos reservados |
| `status` | VARCHAR(20), NOT NULL | — | Estado actual de la reserva |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de consumo o liberación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Unicidad condicional de reserva activa por origen tipado y propietario (operación/trade/puja); preservar histórico de reaceptaciones, ver schema-integrity.md.

- FK players/operations/direct_trade_participants/bazaar_bids. Exactamente un origen no nulo; máximo una reserva activa por origen y propietario, permitir historia y reactivaciones. amount>0; reserved/consumed/released. Suma de activas<=saldo. Reservar/liberar no es movimiento monetario, consumir sí. Pérdida por derrota limitada a disponible.

### `npc_markets`

**Comentario SQL de tabla:** Configuración económica de las instalaciones públicas que ofrecen servicios comerciales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `installation_id` | BIGINT, NOT NULL | PK | Instalación pública |
| `repair_coefficient` | DECIMAL(12,6), NULL | — | Coeficiente particular del servicio de reparación |
| `last_reset_date` | DATE, NOT NULL | — | Fecha del último ciclo de reposición aplicado |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado comercial |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK `public_installations.id` (parte 9). Tipo instalación determina servicios; reset 03:00 UTC idempotente y reconciliación al consultar. Hangar no mercado NPC.

### `npc_market_goods`

**Comentario SQL de tabla:** Existencias base, existencias actuales y coeficientes comerciales de las mercancías de cada instalación.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la entrada comercial |
| `installation_id` | BIGINT, NOT NULL | — | Mercado propietario de las existencias |
| `good_id` | INT UNSIGNED, NOT NULL | — | Mercancía comercializada |
| `base_quantity` | BIGINT, NOT NULL | — | Cantidad de referencia para la reposición diaria |
| `current_quantity` | BIGINT, NOT NULL | — | Existencias actualmente disponibles |
| `price_coefficient` | DECIMAL(12,6), NOT NULL | — | Coeficiente comercial particular de la mercancía |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de las existencias |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(installation_id,good_id); FK npc_markets/goods. Cantidades no negativas; centro comercial 1–8 recursos habituales pero compra todos 25, representar 25 filas, no habituales base 0 (incluidos exclusivos Nul); taller equivalente para componentes. Reset íntegro a base, sin sorteo ni acumulación; existencias compartidas.

### `npc_market_ship_models`

**Comentario SQL de tabla:** Existencias y coeficientes comerciales de modelos de naves en astilleros y talleres.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la entrada |
| `installation_id` | BIGINT, NOT NULL | — | Astillero o taller asociado |
| `ship_model_id` | INT UNSIGNED, NOT NULL | — | Modelo de nave comercializado |
| `base_quantity` | INT UNSIGNED, NULL | — | Existencias base de naves nuevas |
| `current_quantity` | INT UNSIGNED, NULL | — | Existencias actuales de naves nuevas |
| `price_coefficient` | DECIMAL(12,6), NOT NULL | — | Coeficiente comercial del modelo |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de la entrada |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(installation_id,ship_model_id); FK npc_markets/ship_models. Astillero cantidades nuevas; taller solo valoración, cantidades NULL. Excluir Nul; vender usada no incrementa stock de astillero. Crear nave al completar compra.

### `player_market_knowledge`

**Comentario SQL de tabla:** Información comercial de referencia obtenida personalmente por cada personaje.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del conocimiento |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario de la información |
| `installation_id` | BIGINT, NOT NULL | — | Instalación comercial conocida |
| `first_known_at` | DATETIME(3), NOT NULL | — | Fecha UTC de primera adquisición |
| `last_observed_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última actualización presencial |
| `reference_snapshot` | JSON, NOT NULL | — | Información comercial de referencia conocida |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,installation_id); FK players/npc_markets. Snapshot autorizado de última visita, remoto solo referencia/catálogo base/fecha, no stock actual ni precio garantizado ni operación; no transferido con mapa.

### `npc_transactions`

**Comentario SQL de tabla:** Historial de transacciones económicas realizadas mediante comerciantes e instalaciones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la transacción |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje que realiza la transacción |
| `installation_id` | BIGINT, NULL | — | Instalación pública utilizada |
| `ship_id` | BIGINT, NULL | — | Nave implicada, cuando corresponda |
| `good_id` | INT UNSIGNED, NULL | — | Mercancía comercializada |
| `operation_id` | BIGINT, NULL | — | Operación temporal relacionada |
| `credit_movement_id` | BIGINT, NULL | — | Movimiento económico asociado |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de mercancías asociado |
| `transaction_type` | VARCHAR(40), NOT NULL | — | Tipo de compra, venta o servicio |
| `quantity` | DECIMAL(18,6), NULL | — | Cantidad adquirida, vendida o suministrada |
| `total_credits` | BIGINT, NOT NULL | — | Importe monetario efectivo |
| `pricing_snapshot` | JSON, NOT NULL | — | Parámetros de cálculo vigentes al realizar la transacción |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de ejecución |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK entidades indicadas; inmutable. Cantidad decimal para depósito, entera para mercancía. Compra/venta mercancías/naves, repostaje, abastecimiento emergencia, reparación pública/privada. No recalcular históricos con precios actuales.

### `direct_trades`

**Comentario SQL de tabla:** Negociaciones bilaterales de intercambio directo entre personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la negociación |
| `initiator_player_id` | INT UNSIGNED, NOT NULL | — | Personaje que inicia el intercambio |
| `status` | VARCHAR(24), NOT NULL | — | Estado actual de la negociación |
| `revision` | BIGINT, NOT NULL | — | Versión exacta de las ofertas |
| `state_revision` | BIGINT, NOT NULL | — | Revisión creciente del estado visible de la negociación |
| `credit_movement_id` | BIGINT, NULL | — | Movimiento monetario resultante |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de mercancías resultante |
| `last_activity_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última interacción |
| `completed_at` | DATETIME(3), NULL | — | Fecha UTC de ejecución efectiva |
| `cancelled_at` | DATETIME(3), NULL | — | Fecha UTC de cancelación |
| `cancellation_reason` | VARCHAR(48), NULL | — | Motivo de cancelación o rechazo |
| `gameplay_epoch` | BIGINT, NOT NULL | — | Generación global de validez jugable de la entidad |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC vigente de caducidad por inactividad |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players/credit_movements/inventory_movements. requested, negotiating, completed, cancelled, expired. Una negociación activa por personaje; caducidad por inactividad de 5 min configurable. Bloqueo transaccional del personaje para exclusividad.

- T06 (v0.19.0): Actualizar expiración sólo por interacción legítima; índices candidatos (status,expires_at,id), gameplay_epoch. Invalidación por transición global o vencimiento anterior; no prolongar por consultas/replays. Ver T06.8–10.

### `direct_trade_participants`

**Comentario SQL de tabla:** Participantes, ofertas monetarias, cartográficas y aceptaciones de las negociaciones comerciales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del participante |
| `trade_id` | BIGINT, NOT NULL | — | Negociación a la que pertenece |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje participante |
| `ship_id` | BIGINT, NOT NULL | — | Nave activa utilizada en el intercambio |
| `offered_credits` | BIGINT, NOT NULL | — | Créditos incluidos en su oferta |
| `offers_cartography` | BOOLEAN, NOT NULL | — | Indica si ofrece una copia de su mapa |
| `cartography_digest` | CHAR(64), NULL | — | Huella de la información cartográfica ofrecida |
| `accepted_revision` | BIGINT, NULL | — | Versión exacta de negociación aceptada |
| `accepted_at` | DATETIME(3), NULL | — | Fecha UTC de aceptación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(trade_id,player_id); FK direct_trades/players y compuesta de propiedad de nave. Exactamente dos distintos, validar servicio. Aceptación vincula revisión.

### `direct_trade_goods`

**Comentario SQL de tabla:** Mercancías ofrecidas por los participantes en los intercambios directos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la oferta |
| `participant_id` | BIGINT, NOT NULL | — | Participante que ofrece la mercancía |
| `good_id` | INT UNSIGNED, NOT NULL | — | Mercancía ofrecida |
| `quantity` | BIGINT, NOT NULL | — | Cantidad entera ofrecida |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(participant_id,good_id); FK direct_trade_participants/goods. quantity>0. Cualquier combinación mercancías/créditos/mapas; donación unilateral válida, sin comisión ni modificador diplomático.

### `bazaar_listings`

**Comentario SQL de tabla:** Lotes de mercancías publicados para venta directa o aceptación de pujas en el bazar universal.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la publicación |
| `seller_player_id` | INT UNSIGNED, NOT NULL | — | Personaje vendedor |
| `source_inventory_id` | BIGINT, NOT NULL | — | Bodega de la que procede la mercancía |
| `good_id` | INT UNSIGNED, NOT NULL | — | Mercancía publicada |
| `quantity` | BIGINT, NOT NULL | — | Cantidad entera total del lote |
| `starting_price` | BIGINT, NOT NULL | — | Importe mínimo admitido para las pujas |
| `buy_now_price` | BIGINT, NOT NULL | — | Precio de compra directa del lote completo |
| `commission_rate` | DECIMAL(9,6), NOT NULL | — | Porcentaje de comisión fijado en el momento de crear la publicación |
| `status` | VARCHAR(20), NOT NULL | — | Estado de la publicación |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC de caducidad |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de venta, cancelación o expiración |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de la publicación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players/inventories/goods; cantidad y salida>0, compra directa>salida; máximo inicial 72 h; una mercancía por lote. Comisión inmutable fijada al crear, inicial2%, copiar a bazaar_sales; rango porcentual válido según registro de reglas. Al publicar retirar de bodega activa; custodia representada por publicación activa. Estados activa/vendida/cancelada/caducada (códigos definitivos pendientes). No venta automática al vencer. Índice estado+caducidad.

### `bazaar_bids`

**Comentario SQL de tabla:** Pujas económicas realizadas por los personajes sobre publicaciones del bazar universal.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la puja |
| `listing_id` | BIGINT, NOT NULL | — | Publicación sobre la que se realiza |
| `bidder_player_id` | INT UNSIGNED, NOT NULL | — | Personaje que realiza la puja |
| `amount` | BIGINT, NOT NULL | — | Importe total ofrecido por el lote |
| `status` | VARCHAR(20), NOT NULL | — | Estado actual de la puja |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de la oferta |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de aceptación, retirada o rechazo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(listing_id,bidder_player_id); FK bazaar_listings/players. active, withdrawn, accepted, rejected, expired. Reserva total inmediata; modificación atómica, si no hay saldo conservar anterior. Retirar y reactivar reutilizando fila con nueva reserva e historial de modificación. No obligación de superar mayor puja; vendedor elige cualquiera válida.

### `bazaar_sales`

**Comentario SQL de tabla:** Ventas efectivas y liquidaciones económicas del bazar universal.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la venta |
| `listing_id` | BIGINT, NOT NULL | — | Publicación vendida |
| `buyer_player_id` | INT UNSIGNED, NOT NULL | — | Personaje comprador |
| `accepted_bid_id` | BIGINT, NULL | — | Puja aceptada, si corresponde |
| `sale_type` | VARCHAR(20), NOT NULL | — | Modalidad de venta, directa o mediante puja |
| `gross_price` | BIGINT, NOT NULL | — | Precio total pagado por el comprador |
| `commission_rate` | DECIMAL(9,6), NOT NULL | — | Porcentaje de comisión aplicado |
| `commission_amount` | BIGINT, NOT NULL | — | Créditos retirados como comisión |
| `net_seller_amount` | BIGINT, NOT NULL | — | Créditos abonados al vendedor |
| `credit_movement_id` | BIGINT, NOT NULL | — | Movimiento económico de liquidación |
| `sold_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de venta |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(listing_id); FK bazaar_listings/players/bazaar_bids/credit_movements. bruto=comisión+neto, comisión efectiva inmutable. Validar comprador/puja/lote coherentes.

### `bazaar_collections`

**Comentario SQL de tabla:** Mercancías del bazar pendientes de recogida por sus propietarios legítimos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la recogida |
| `listing_id` | BIGINT, NOT NULL | — | Publicación de origen |
| `owner_player_id` | INT UNSIGNED, NOT NULL | — | Personaje autorizado a recoger el lote |
| `good_id` | INT UNSIGNED, NOT NULL | — | Mercancía pendiente de entrega |
| `original_quantity` | BIGINT, NOT NULL | — | Cantidad inicial del lote pendiente |
| `remaining_quantity` | BIGINT, NOT NULL | — | Cantidad todavía no recogida |
| `collection_reason` | VARCHAR(24), NOT NULL | — | Origen de la recogida |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado de recogida |
| `completed_at` | DATETIME(3), NULL | — | Fecha UTC de recogida completa |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(listing_id); FK bazaar_listings/players/goods. 0<=restante<=original. purchase=>comprador; seller_cancelled/listing_expired=>vendedor. No caducidad. Custodia pasa atómicamente de publicación activa a recogida.

### `bazaar_collection_claims`

**Comentario SQL de tabla:** Entregas parciales o completas de las mercancías pendientes de recogida del bazar.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la entrega |
| `collection_id` | BIGINT, NOT NULL | — | Lote pendiente de recogida |
| `inventory_id` | BIGINT, NOT NULL | — | Bodega receptora de la mercancía |
| `quantity` | BIGINT, NOT NULL | — | Cantidad efectivamente entregada |
| `inventory_movement_id` | BIGINT, NOT NULL | — | Movimiento de inventario asociado |
| `claimed_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de recogida |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK bazaar_collections/inventories/inventory_movements; entrega positiva entera, decremento restante y aumento bodega atómicos. Solo bodega activa en propio natal, nunca hangar/base. Parciales permitidas según espacio, liberar plaza solo al recoger todo.

## Reglas y decisiones del dominio

### Libro monetario y reservas

Créditos enteros, BIGINT con signo, no negativos, comprobar overflow y usar aritmética exacta; API importes/IDs BIGINT como string. Límite individual SQL 9.223.372.036.854.775.807 (no mecánica); agregados pueden superar BIGINT, usar precisión suficiente. El saldo total incluye reservas; no son movimiento monetario hasta consumo. Sin presupuestos monetarios ni cuentas ficticias NPC. Emisión: dotación inicial, venta a NPC, exploración/misión/victoria Nul; circulación: comercio directo/donación/pérdida PvP; retirada: compra NPC, reparación, ampliaciones, derrota PvE, comisión. Suma deltas = emisión−retirada en toda cabecera; saldo y líneas atómicos, corrección compensatoria, nunca edición histórica. Invariante suma de saldos = emisión acumulada − retirada acumulada. Cada operación crítica tiene correlación idempotente permanente; no depender solo de expiración de clave HTTP.

### Comercio NPC

Centro comercial recursos; centro abastecimiento combustibles; taller componentes, compra de nave usada y reparación; astillero venta de nuevas; centro misiones no mercado. Hangar privado usa motor económico sin mercado. Stocks base y actuales, coeficiente fijo por mercancía/instalación; no habituales base 0, comprables si vendidos por jugadores y hasta agotar/reset. Taller análogo por categoría; Nul excluidos de stock base, comprables como recursos según GDD. Reset exacto a base 03:00 UTC, idempotente por last_reset_date y bloqueo mercado, reconciliar antes de consultar/operar; no resorteo ni acumulación. Precios base y coeficientes oficiales en GDD, no ejemplos de UI. Compra nave nueva equipada, envío/estreno según GDD; taller no revende nave usada. Consulta remota de información autorizada de última visita con fecha, no stock actual ni garantía de precio, no compartir conocimiento comercial mediante mapas.

Fórmulas ordinarias: M=E/100×0,10+R (E reputación efectiva, R racial); compra/u=ceil(V×C×1,20×(1−M)), venta/u=floor(V×C×0,80×(1+M)); V valor base, C coeficiente. Hostil E≤−60 bloquea salvo excepciones; santuario neutral sin modificador diplomático, mantener racial. No aplicar indiscriminadamente a reparación, reventa nave o transporte (fórmulas propias GDD). Aritmética exacta, precio unitario y total por cantidad; recalcular en confirmación. Si condiciones cambian, pedir nueva confirmación; no guardar todas las consultas. Históricos con pricing_snapshot. Abastecimiento emergencia según bloque 12; admite fracciones y redondeo ceil conjunto con tope500; autonomía/repetibilidad pendientes.

### Comercio directo

Presencial en ubicación exacta, ambos conectados, sin bloqueo social, naves activas, disponibilidad, una negociación activa por jugador; consulta/invitación no ocupación principal. Oferta editable sin reservar hasta aceptación de participante; reservar sus créditos y mercancía (ampliación de inventory_item_reservations parte 5). Cualquier modificación invalida ambas aceptaciones, incrementa revisión y libera reservas; al aceptar ambos, misma revisión exacta y validación de todo bajo bloqueo. Si cambia cartografía relevante, invalidar aceptación. Digest de mapa autorizado, mostrar conteo de sistemas/conexiones nuevos, fusionar conocimiento original de ambos sin visitas, cuerpos, descubrimientos, datos comerciales ni revelaciones desconocidas; no transferencias futuras. Capacidad final considera entradas y salidas simultáneas, permite intercambio con bodegas llenas si resultado válido. Sin impuestos/comisión/diplomacia; donación posible. Desconexión, salir de ubicación, combate, bloqueo social o acción incompatible cancelan y liberan reservas; no revertir completado. Inactividad 5 min desde última interacción comercial válida; GET/heartbeat no renuevan. DB revision identifica ofertas y state_revision todo estado; API offerRevision/revision. Aceptar no cambia versión de oferta, sí revisión visible. Revisión e idempotencia evitan dobles efectos.

### Bazar universal

Un único mercado, acceso presencial desde propio planeta natal; vendedor/comprador no tienen que coincidir online. Sin precios NPC, diplomacia ni reposición diaria. Publicar retira lote de una mercancía de bodega, salida positiva y compra directa mayor; duración inicial uniforme 72 h configurable. Pujas independientes reservan créditos, modificables/retirables mientras vigentes; no obligar a superar mayor, vendedor acepta cualquiera válida, no venta automática al caducar. Compra directa o aceptación de puja liquida una sola vez: bloquear publicación, saldos y pujas, verificar vigencia/propiedad/saldo/plazas, descontar comprador, abonar vendedor, registrar retirada de comisión fijada en el lote (inicial 2 %, floor, sin mínimo), crear sale y colección, liberar restantes y cerrar publicación + Outbox, todo atómico. Fecha >= expires_at impide venta aunque worker no haya expirado. Cancelar/caducar devuelve custodia como colección del vendedor, sin coste; venta colección comprador. No caducidad de recogida; parcial hasta agotar, a bodega activa en natal. Publicación activa y recogida nunca contienen simultáneamente el mismo lote; no almacén libre adicional.

Límite conjunto 10 = publicaciones activas + pujas activas + recogidas pendientes; no contador materializado inicialmente; bloquear personaje al comprobar y modificar. Publicar/puja nueva/compra directa sin puja +1, modificar 0, retirar/vender/perder puja/recoger completamente −1, ganar puja o cancelar/caducar publicación 0 (conversión a recogida), parcial 0. Compra directa sobre propia puja reutiliza plaza y reserva, pagar diferencia; revalidar bajo bloqueo. Validar partes y permisos conforme a las reglas funcionales. Historial de modificaciones de puja se concreta con auditoría y retención, no añadir tabla sin acuerdo.

### Integridad y administración

Saldos/stock no negativos; reservas<=saldo; movimiento para todo cambio, sumas exactas; publicación solo una venta y destino de custodia, cada puja activa con reserva; recoger nunca más de pendiente, comercio directo conserva moneda y mercancía; reset una vez por ciclo. Revalidación precio, estado, inventario, permisos y revisiones al confirmar. Bloqueos deterministas y transacción común, orden global T06. VoidAdmin analiza circulación, emisión, retirada, inflación, reservas, actividad bazar, fuentes/gastos, no ranking público de riqueza. Agregados parte 12. Valores de equilibrio bloque 16, precisión técnica de combustible de recuperación, retención y orden global pendientes. Las maquetas de precios/mercados no son datos iniciales.

## Inventario de tablas

**17 tablas**: `player_wallets`, `credit_movements`, `credit_movement_lines`, `credit_reservations`, `npc_markets`, `npc_market_goods`, `npc_market_ship_models`, `player_market_knowledge`, `npc_transactions`, `direct_trades`, `direct_trade_participants`, `direct_trade_goods`, `bazaar_listings`, `bazaar_bids`, `bazaar_sales`, `bazaar_collections`, `bazaar_collection_claims`.

## Integración T04.5.4

17 tablas, 166 columnas. Repostaje ordinario entero ECO-17, emergencia fraccional ECO-15, transporte ceil ECO-09; pérdida de venta confirmada exacta, carga misión permanece al estrenar. Trueque ECO-18; duración inicial uniforme bazar72h configurable. Compra directa convierte plaza/reserva previa si existe; confirmar recogida concreta. [Contratos](../game-api/04-resources-economy-trade.md).

## Integración T04.6.4 (v0.10.0)

17 tablas, 167 columnas. `bazaar_listings.commission_rate` DECIMAL(9,6) NOT NULL inmutable, porcentaje fijado al publicar lote, inicial2%; `bazaar_sales.commission_rate` copia valor aplicado. Cambiar regla global solo afecta nuevos lotes, no pujas ni ventas de lotes anteriores. ECO-08 usa tasa del lote. Stock/productos conservan ciclo diario; precios nuevos aplican a nuevas cotizaciones/operaciones. Revalidar alta si cambia versión/tasa entre preview y confirmación. Sin DDL ejecutado.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.6](../action-engine/06-reservations.md): sustitución atómica de reserva de puja, compra con reserva propia, límite bazar 10 y conversiones de plaza, liquidación neta del intercambio e invalidación de aceptaciones. [T06.7C](../action-engine/07c-combat-outcomes.md): pérdidas por saldo disponible tras resolver interrupciones, transferencia PvP, destrucción derrota Nul, emisión victoria floor. No cambiar reglas de admisión de pujas. Colusión pendiente T11.

## Cierre T11.11
Cuenta cerrada retira patrimonio activo sin eliminar libro ni redistribuir automáticamente. Resolver compromisos ya contratados, cancelar negociación directa según desconexión, bazar válido conserva obligaciones/vencimientos; no nueva acción ni aceptar manualmente pujas. Restante archivado e inaccesible, separar estadísticas activo/retirado; matriz exacta de liquidación/reservas/recogidas/plazas T13. Conservar movimientos y correlaciones necesarias aun tras anonimización parcial; no asumir anonimato. Sin nuevas fórmulas.
