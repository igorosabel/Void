# R01.5–6 — Registro de contratos transversales

**TDD 0.39.0 · 14 de diciembre de 2026.** [R01.5](05-procedural-generation.md) · [R01.6](06-engine-consistency.md). Registro de diseño aprobado por familias y ejemplos; no sustituye diccionario, contratos específicos ni pruebas. Los marcadores `<id>`, I, J, N, M, B, TYPE, ROLE, CODE se sustituyen por valores canónicos; no se incluyen literalmente. Las identidades exactas aún no acordadas se indican como pendientes, no se inventan.

## Locks y padres estables

Familias 0–13 según R01.6. Clasificar entidades principales mutables (locks explícitos), dependientes (protección por padre + lock necesario), catálogos/versiones inmutables (lectura bajo referencia), movimientos/historiales nuevos (insert atomic, FK/UNIQUE). No bloquear todas las tablas. Matriz inicial, no lista de ordinales físicos por tabla.

| Dominio | Fila de protección / miembros relevantes | Dependencias específicas |
|---|---|---|
| Estado y publicación | system_runtime_state ID1; game_rule_versions, universe_generation_versions | Share negocio, exclusivo publicación/mantenimiento |
| Servicio/presencia | service_instances, accounts/account_sessions, players, player_connections, player_presence | Generaciones, expiraciones, revocación, múltiples instancias; replan si cambia conjunto |
| Idempotencia | accounts/admin_accounts y sesiones, idempotency_requests | Dos UNIQUE por realm, clave antes efectos |
| Ubicación/ocupación | players, player_locations, player_active_operations | Precursores de fin, rescate, ataque |
| Escáner | GET_LOCK, players, universe_nodes, system_connections, universe_expansion_corridors | Versiones, separación, frontera y conocimiento |
| Viaje/autoría sistema | players, universe_nodes destino, player_ships, fuel, operations, wallets | Primeras llegadas, materialización y recompensa |
| Viaje interno/exploración | players, celestial_bodies, player_ships, operations, wallet si premio | Posiciones mismo instante, primera exploración |
| Mercado/repostaje | players, npc_markets, npc_market_goods/npc_market_ship_models, ship/inventory, wallet | Stocks, resets, precio, conocimiento y reputación |
| Inventario/equipo | player_ships, player_ship_components, inventories, inventory_entries, reservas | Capacidad y entradas ausentes protegidas por inventario; diez slots |
| Hangar | players, player_hangars, player_ships, inventories, wallets, player_hangar_upgrades | Naves máximas, materiales/espacio |
| Yacimiento | body_resources, body_resource_reservations, inventories, inventory_capacity_reservations, operations | Reset antes de empate, reservas físicas/espacio |
| Cartera | player_wallets, credit_reservations | Saldo total, disponible, movimientos inmutables |
| Trade | direct_trades, direct_trade_participants/goods, ambos players, inventarios, wallets | Ambas aceptaciones misma revisión; expiración/desconexión/combate libera reservas; terceros por LockPlan |
| Bazar | bazaar_listings, bazaar_bids, bazaar_sales, bazaar_collections/claims, players, wallets, inventories | Cierre, pujas, recogida, custodia, liberaciones |
| Bases | players, celestial_bodies, player_bases, base_slot_reservations, inventories, wallets, operations | Plaza, construcción/ampliación, materiales |
| Combate | service_instances y sesiones pertinentes, players afectados, player_ships, combats, participantes, turnos, reservas | Presencia, trade terceros, huida/derrota/resultado, Nul/cooldown |
| Misión | players, public_installations, mission_daily_catalogs, player_missions, objectives/contributions, inventarios/wallets | UNIQUE jugador/instalación/ciclo, caducidad y carga especial |
| Rescate/emergencia | players, ubicación, nave, mercados locales, inventario/wallet, operations | Alternativas comprobables, Nul efectivo, déficit, asistencia |
| Social | players participantes, player_blocks, private_conversations, members/messages | Conversación protege secuencia; bloqueos/autorización y caducidad |
| Outbox | Evento/destinos nuevos en tx de negocio; claim individual fuera | Autorización contextual actual, no envío red bajo tx de negocio |
| Tasks / revisión | scheduled_task_runs, event_resolution_runs, system_incidents | Claim técnico sin locks de negocio; resolver con LockPlan; exclusiones nominales según T06 |

Orden dentro de cada familia fijo por tabla y clave, no por rol del solicitante. No fijar aquí ordinales no contrastados con esquema físico. El registro exhaustivo por tabla y FK/inserciones sigue pendiente; T15 lo materializa antes de implementar cada dominio y T13 prueba con MariaDB real. R01.9 verificará que no se pierda. No tratar la lista de miembros como secuencia de locks literal.

## Identidad de acontecimientos (máximo 128 ASCII)

| Tipo | Plantilla |
|---|---|
| Vencimiento trade | `ev1:trade:<id>:<expiresAt>` |
| Vencimiento bazar | `ev1:bazaar:<id>:<expiresAt>` |
| Caducidad misión | `ev1:mission:<id>:<expiresAt>` |
| Nul | `ev1:nul:<playerId>:<cycle>` |
| Reset natural | `ev1:resource:<id>:<cycleDate>` |
| Reset mercado | `ev1:market:<id>:<cycleDate>` |
| Invalidación generación | `ev1:epoch:<playerId>:<oldEpoch>` |

ID decimal positivo/canónico, fecha UTC `YYYY-MM-DDTHH:mm:ss.SSSZ`, ciclo `YYYY-MM-DD` a03UTC; comparación exacta case-sensitive, no collation que confunda identidades. Ejemplo ev1:trade:482:2026-12-14T12:05:00.000Z vs ...12:06:00.000Z, primera superseded tras extensión legítima; si mismo vencimiento no duplicar. Para presencia incluir generación conexión, revisión de vigencia observada y origen invalidación; formato exacto aún pendiente, no afirmar max longitud de todos. `event_resolution_runs` sólo preparación de vencidos, no temporizadores futuros. Reset no requiere fila por yacimiento/día, last_reset_date + scheduled_task_runs autoridad. Tasks UNIQUE(task_code,run_key) con ciclos/horas/intervalos UTC según T06.8. Identidad incidencia independiente del intento/claim. Comprobar longitudes/collation reales antes de DDL. Las muestras concretas del validador miden 56 ASCII máximo; el ejemplo de 104 del chat no constituye límite global verificado.

## Correlación permanente

Límites: inventory_movements100, credit_movements128, ship_fuel_movements128, outbox_events.event_key128. Adoptar claves nuevas de efecto ≤100 ASCII, estructuras cerradas. Para compuestas largas `m1:`+sha256 hex minúsculo de identidad tipada canónica completa (67 chars); construir identidad no ambigua y comprobar origen/equivalencia bajo unicidad, no INSERT IGNORE. Acordar representación exacta de cada composición al completar matriz de efectos; no confundir correlación de operación con unicidad de cada efecto/beneficiario/proyección. Si una operación genera varios efectos, discriminador estable por clase/beneficiario/línea cuando proceda.

| Efecto | Ejemplo |
|---|---|
| Dotación | `player:24:initial:credits` |
| Extracción | `operation:1050:extraction:inventory` |
| Salto consumo | `operation:1051:travel:fuel` |
| Descubrimiento sistema | `discovery:system:148` |
| Exploración cuerpo | `discovery:body:972` |
| Misión | `mission:680:reward` |
| Bazar | `bazaar:851:sale:credits` |
| Pérdida combate | `combat:290:loss:credits` |
| Corrección | `correction:72:effect:1` |

Otros efectos (NPC, recogidas, combustible, huida, reparaciones, estadísticas, contribuciones, logros, asistencia y Outbox) usan identidad persistente de origen y discriminador cerrado; matriz exacta de todos los efectos pendiente antes de implementación. Outbox `event_key` lógica por evento y variante audiencia/proyección; public_uuid v4 independiente, no exponer event_key/correlation_key/ID SQL. Retención de clave HTTP no borra unicidad de negocio, ni viceversa. No prometer que una compra voluntaria nueva tras purga sea reconocida sólo por correlación histórica.

## RNG — ámbitos topológicos nuevos

`topology.degree`, `topology.frontier.advance`, `topology.frontier.lateral`, `topology.optional.I.kind`, `topology.optional.I.new_order.J`, `topology.optional.I.existing_order.J`. I desde0, Fisher–Yates J descendente; orden base por X,Y numérico. Ver R01.5, contrato HMAC/contador/gramática T05.8B intacto.

## RNG — contenido histórico y extensiones

Referencia exacta: [simulate.py](../technical/universe-generation/validation/procedural/simulate.py), [RNG v1](../technical/universe-generation/validation/rng/README.md), [T05.7](../technical/universe-generation/07-materialization.md). Familias recuperadas de llamadas explícitas; preservar variantes/índices exactos en su contexto. El registro no sustituye las fórmulas físicas ni los ámbitos internos del helper de permutación. B identidad lógica del cuerpo (planet.N / planet.N.moon.M), códigos de catálogo exactos.

| Grupo | Ámbitos o sufijos recuperados |
|---|---|
| Sistema | system.type, system.race, system.nul_difficulty |
| Estrellas | stars.count, star.N.type/radius/temperature |
| Planetas | planets.count, planets.direction, planet.N.type/radius, orbit.radius y phase según referencia |
| Lunas | planet.N.moons.count, planet.N.moon.M.type/radius/orbit.radius/orbit.same_direction |
| Físico B | density, temperature.0/1, radiation, water, has_rings, toxicity, orbit.phase |
| Atmósfera B | atmosphere.exists, component_count, primary_gas, secondary_gases.I, primary_concentration, secondary_concentrations.CODE, pressure (todos bajo atmosphere) |
| Yacimiento B | resources.sterile, gas_count, mineral_count, mineral_selection.I.rarity/resource, abundance.CODE (bajo resources); respetar selecciones deterministas de gases de referencia |
| Instalaciones | installations.body_order (permutación), B.installations.* según referencia, eligible/count/selection.I, B.installation.TYPE.architecture |
| NPC | B.installation.TYPE.npc.informant.exists, B.installation.TYPE.npc.ROLE.race/portrait/personality |
| Mercado | B.installation.TYPE.catalog.product_count, product_selection.I.rarity/resource, base_quantity.CODE, price_coefficient.CODE |
| Abastecimiento | B.installation.supply.catalog.base_quantity.CODE, price_coefficient.CODE |
| Taller histórico | B.installation.workshop.catalog.category, product_count, repair_coefficient, ship_coefficient.CODE |
| Astillero | B.installation.TYPE.catalog.model_count, selección group/manufacturer/class_model según referencia, base_quantity.CODE, price_coefficient.CODE |
| Premios T05.7 | rewards.system, rewards.planet.N, rewards.planet.N.moon.M |

Añadir taller real `B.installation.workshop.catalog.product_selection.I.category/component`, `base_quantity.CODE`, `price_coefficient.CODE`; categoría primera pieza garantizada, no sorteo. No renombrar scopes de fixture sintético histórico. R01.8 ámbitos propuestos NPC `name.I`, `biography_template`, `dialogue_profile` bajo prefijo NPC; pendientes de catálogo cultural/editorial. Los nombres exactos de decisiones implícitas/no recuperadas se contrastarán con código histórico y se cerrarán por versión, no declarar exhaustividad falsa.

## RNG privado de acontecimientos

T06.10 conserva framing F(s) uint32BE longitud + ASCII [a-z0-9._:-] 1..256, raíz32B HMAC(`void-game-seed-v1`+NUL+F campos...), semilla32B, HMAC(`void-game-draw-v1`+NUL+F(scope)+counter8BE) primeros8B sin bit superior, rango0..2^63−1, rechazo x<2^63 mod n, resto x%n. Contador por scope desde0, consumir palabra rechazada y n=1, no overflow/fallback. No confundir scope procedural y RNG de juego. Identidades por familias aprobadas:

| Familia | Campos lógicos |
|---|---|
| HTTP | realm, cuenta, acción, UUIDv4 intención |
| Nul | personaje, cycle_number |
| Rescate derrota | combate origen |
| Misiones diarias | personaje, instalación, cycle_date |
| Acontecimiento externo aleatorio | tipo, event_key lógico |

**Precisión pendiente:** event_key contiene fecha UTC con T/Z mayúsculas, incompatible con gramática ASCII minúscula F(s) si se pasa literalmente; al implementar definir campos RNG canónicos separados (p.ej. identidad tipada con fecha numérica/encoding permitido) y vectores antes de uso, no cambiar claves de evento ni contrato binario histórico ni introducir conversión silenciosa. R01.8/R01.9 deberán cerrar orden y literales exactos de framing para nuevas familias. Semillas operations.rng_seed, event_resolution_runs.rng_seed y mission_daily_catalogs.generation_seed privadas persistidas; rotación T11.9 conserva compromisos. No resorteo después de confirmar. No exponer claves ni seeds; root privada fuera Git.

13 ámbitos recuperados: `extraction.quantity`, `lore.chance`, `lore.selection`, `combat.initiative`, `loss.credits`, `loss.parity`, `loss.items`, `reward.credits`, `loot.1.resource`, `loot.1.quantity`, `loot.2.chance`, `loot.2.resource`, `loot.2.quantity`. RNG de misiones diarias objetivos/categoría/dificultad/recompensa pendiente R01.8. No añadir ID de combate al scope si identidad ya incorporada en semilla según T06.10.

## Invariantes (16)

| Familia | Invariante |
|---|---|
| Saldo | No negativo |
| Reserva crédito | ≤ saldo total |
| Natural | 0 ≤ restante ≤ máximo |
| Reserva natural | ≤ restante |
| Combustible | No negativo; capacidad y reservas según transición validada |
| Inventario | No nuevas entradas incompatibles; conservar excesos legítimos |
| Equipamiento | Diez posiciones válidas |
| Nave activa | Una por jugador habilitado según reglas |
| Acción principal | Máximo una por jugador |
| Grafo | Sin duplicados ni grado >3; restricciones geométricas R01.5 |
| Combate terminal | Un resultado |
| Descubrimiento | Un primer autor/recompensa global |
| Operación terminal | Sin compromisos activos propios |
| Libro monetario | Suma deltas = emisión−retirada |
| Outbox | Ningún evento de tx revertida |
| Versiones | Contratos históricos inmutables |

Validar en servicios locales y tasks por lotes, no full scan por petición ni clamp para ocultar error. Incidencia/corrección específica autorizada, auditada, compensatoria. R01.9 rastrea fórmulas y pendientes; T13/14/15 validación real y esquema. No nuevos IDs de cálculo, tablas ni endpoints.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01.8–9 resuelve incompatibilidad T/Z: RNG externo campos event,eventType,sha256:<hex de event_key exacta>; catálogo mission.daily,playerId,installationId,cycleDate. No pasar fecha UTC con mayúsculas literalmente a framing. [Contenido](10-content-missions.md), [vectores](validation/r01-7-9/results.json). Rotación según T11.9, pendientes presencia/registro físico en auditoría.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.7 aprobado](../technical/testing/07-concurrency-recovery.md). Identidad TTL de vencimiento agregado aprobada T13.7: `ev1:presence:ttl:<playerId>:<gameplayEpoch>:<connectionEpoch>:<revision>:<effectiveAt>`, decimal canónico positivo, fecha UTC ms, ASCII case-sensitive, máximo112 bytes con INT UNSIGNED + tres BIGINT positivos y fecha24; límite128. Candidato, no prueba de desconexión; revalidar y conservar hueco histórico real, no descartar por revisión mayor sin comprobar. Cierres/revocación/generación no se fuerzan a este formato, identidades adicionales pendientes si requieren registro. R01.8 hash exacto de event_key para RNG externo si aplica; no T/Z literal. No cambio de correlaciones anteriores. T13.7: 24 CONC +14 REC aprobados/previstos; MariaDB real, conexiones/procesos independientes, barreras de prueba y fallos controlados, ambos órdenes, estado final e invariantes. Conservar 14 niveles/LockPlan, fechas efectivas, reservas, fencing, commit incierto, reintentos por paso y caída infra diferenciada, recuperaciones administrativas existentes. Matriz física por tabla/ordinal/FK/índice e identidades de efecto pendientes T15 antes de implementar cada dominio. No pruebas reales ejecutadas.
