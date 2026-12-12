# T04.5.3 — Naves, equipamiento, hangares e inventarios

**TDD v0.7.0 · Aprobada · 29 endpoints.** [Catálogo](../game-api.md) · [Naves](../../ships-equipment.md) · [Inventarios](../../inventory-storage.md) · [Instalaciones](../../installations.md) · [Diccionario naves](../data-model/04-ships.md) · [Diccionario inventarios](../data-model/05-inventory.md) · [Fórmulas](../calculation-rules.md)

## 1. Catálogo de contratos

Prefijo /api/v1; DTO correspondiente a acción. Accesos y protección en índice. ID modelo/tipo/good INT; nave/inventario/operación/revisión BIGINT string. Previews 200, no mutan ni reservan; condiciones esperadas se revalidan. No crear endpoints de compra/venta de naves/componentes aquí (5.4) ni base (5.5). Cancelación reparación mediante operaciones comunes 5.2.

| # | Método y ruta | Componente | Servicio | Acceso / protección | Entrada pública | HTTP / data |
|---:|---|---|---|---|---|---|
| 1 | GET `/game/catalog/ship-models` | GetShipModelsComponent | ShipCatalogService | GAME/N | fabricante, clase, filtros query | 200 ShipModelSummary[] |
| 2 | GET `/game/catalog/ship-models/:modelId` | GetShipModelComponent | ShipCatalogService | GAME/N | modelId path | 200 ShipModelDetail |
| 3 | GET `/game/catalog/component-models` | GetComponentModelsComponent | ComponentCatalogService | GAME/N | componentTypeId,tier,variantCode,search,cursor,limit query | 200 ComponentModel[] |
| 4 | GET `/game/catalog/component-models/:modelId` | GetComponentModelComponent | ComponentCatalogService | GAME/N | modelId path | 200 ComponentModel |
| 5 | GET `/game/ships` | GetOwnedShipsComponent | ShipService | GAME/N | — | 200 OwnedShipSummary[] |
| 6 | GET `/game/ships/active` | GetActiveShipComponent | ShipService | GAME/N | — | 200 OwnedShipDetail o null |
| 7 | GET `/game/ships/:shipId` | GetOwnedShipComponent | ShipService | GAME/N | shipId path | 200 OwnedShipDetail |
| 8 | PUT `/game/ships/active` | SelectActiveShipComponent | ShipService | WRITE/I/R | shipId,expectedActiveShipRevision | 200 selección y nave |
| 9 | PUT `/game/ships/:shipId/name` | RenameShipComponent | ShipService | WRITE/R | shipId path; name,expectedRevision | 200 nombre y revisión |
| 10 | POST `/game/ships/compare` | CompareShipsComponent | ShipComparisonService | GAME/N | reference,candidate tipados | 200 comparación |
| 11 | GET `/game/ships/:shipId/equipment` | GetShipEquipmentComponent | EquipmentService | GAME/N | shipId path | 200 diez posiciones |
| 12 | POST `/game/ships/:shipId/equipment/replacements/preview` | PreviewEquipmentReplacementComponent | EquipmentService | GAME/N | shipId path; componentTypeId,newComponentModelId,sourceInventoryId,serviceContext,removedComponentDestination | 200 EquipmentReplacementPreview |
| 13 | POST `/game/ships/:shipId/equipment/replacements` | ReplaceEquipmentComponent | EquipmentService | WRITE/I | mismos + revisiones nave/inventarios/reglas y precio venta si procede | 200 estado actualizado |
| 14 | GET `/game/ships/:shipId/combat-settings` | GetShipCombatSettingsComponent | ShipCombatSettingsService | GAME/N | shipId path | 200 ShipCombatSettings |
| 15 | PUT `/game/ships/:shipId/combat-settings` | UpdateShipCombatSettingsComponent | ShipCombatSettingsService | WRITE/R | shipId path; fleeMode,fleeHullThresholdPct,expectedRevision | 200 ShipCombatSettings |
| 16 | POST `/game/ships/:shipId/repairs/preview` | PreviewShipRepairComponent | ShipRepairService | GAME/N | shipId path; repairHullPoints,serviceContext | 200 ShipRepairPreview |
| 17 | POST `/game/ships/:shipId/repairs` | StartShipRepairComponent | ShipRepairService | WRITE/I | mismos + expectedShipRevision,expectedRulesVersion,expectedPrice,expectedDurationMs | 201 operación |
| 18 | GET `/game/hangar` | GetHangarComponent | HangarService | GAME/N | — | 200 HangarSummary |
| 19 | POST `/game/hangar/upgrades/preview` | PreviewHangarUpgradeComponent | HangarService | GAME/N | siguiente nivel derivado | 200 HangarUpgradePreview |
| 20 | POST `/game/hangar/upgrades` | UpgradeHangarComponent | HangarService | WRITE/I | nivel destino, revisión hangar, condiciones esperadas | 200 hangar ampliado |
| 21 | GET `/game/inventories` | GetOwnInventoriesComponent | InventoryService | GAME/N | — | 200 InventorySummary[] |
| 22 | GET `/game/inventories/:inventoryId` | GetInventoryComponent | InventoryService | GAME/N | inventoryId path; filtros y paginación de mercancías | 200 InventoryDetail |
| 23 | GET `/game/inventories/:inventoryId/movements` | GetInventoryMovementsComponent | InventoryService | GAME/N | inventoryId path; cursor,limit,tipo | 200 InventoryMovement[] |
| 24 | POST `/game/inventories/transfers/preview` | PreviewInventoryTransferComponent | InventoryService | GAME/N | sourceInventoryId,destinationInventoryId,mode,items si selected | 200 InventoryTransferPreview |
| 25 | POST `/game/inventories/transfers` | TransferInventoryComponent | InventoryService | WRITE/I | mismos + revisiones ambos y cantidades autorizadas | 200 movimiento/estado |
| 26 | POST `/game/inventories/:inventoryId/discards/preview` | PreviewInventoryDiscardComponent | InventoryService | GAME/N | inventoryId path; mercancías/cantidades | 200 descarte previsto |
| 27 | POST `/game/inventories/:inventoryId/discards` | DiscardInventoryGoodsComponent | InventoryService | WRITE/I | mismos + revisión y cantidades confirmadas | 200 movimiento/estado |
| 28 | POST `/game/ships/:shipId/refuels/preview` | PreviewShipRefuelComponent | ShipFuelService | GAME/N | shipId path; fuelType,sourceInventoryId,mode,quantity si quantity | 200 RefuelPreview |
| 29 | POST `/game/ships/:shipId/refuels` | RefuelShipComponent | ShipFuelService | WRITE/I | mismos + condiciones/revisiones y cantidad confirmada | 200 movimiento/estado |

## 2. Patrimonio y catálogo

Personaje: créditos, cartografía, vestigios y progreso; no inventario físico. Nave activa o almacenada tiene diez componentes, dos depósitos, bodega independiente y daños propios. Hangar natal almacén propio y plazas de propiedad (activa cuenta), base almacén sin plazas. No transferencias por cambio de activa. Catálogo 36 modelos jugables, 6 clases multipurpose,exploration,mining,gas_collection,transport,combat; todas pueden realizar actividades compatibles con equipo. 5 Nul no adquiribles/excluidos de catálogo ordinario; información solo por conocimiento/combate autorizado. 93 componentes previstos, no usar maquetas como seeds. Modelo INT con nombre comercial, fabricante, clase, imagen, estructura, precio base vs nave BIGINT con propietario, nombre personalizado, equipo/estado. Catálogo no revela ofertas, localización, stock, precios efectivos desconocidos. Tecnología universal sin requisito XP ni raza, categorías I–V y variantes. ComponentModel type discriminante y stats tipadas, no decenas de null. Ejemplo warp_engine tier3 variant multijump, cargoUnits "20", stats speedLyPerSecond:"0.250000000",fuelConsumptionPerLy:"0.400000000",maximumConnections:2 (ficticios); cargo_module III baseCapacity:"350", cargoUnits:"25" (referencias aprobadas). Usar datos exactos del catálogo futuro. 

## 3. Naves y comparación

GET colección propias no vendidas, consultable remotamente aun viajando/extrayendo; vendidas en historial/colección modelos poseídos (5.8). GET active data:null si sin selección tras venta. OwnedShipDetail: id,name,model{id,name,manufacturerRaceId,classCode},hull{current,maximum},shield{current,maximum,referenceAt,regenerationStartsAt},fuel{veltrio/astralio:{current,maximum}},inventoryId,revision,rulesVersion,prestaciones y diez piezas. Ejemplo hull475/500, shield350/500, veltrio80/100, astralio60/100 solo ficticios. Referencia temporal y política regeneración autorizada; no current_shield persistido redundante. Selección tiene su propia revisión, incluirla donde corresponda (bootstrap/resumen/response; detalle T07). 

SHIP-01 prestación=base componente×multiplicador definitivo modelo×modificador raza personaje donde corresponda; no multiplicar clase y modelo dos veces, no raza fabricante. SHIP-02 floor de capacidad final: módulo I–V 100/200/350/550/800, clase referencia 1/.8/1.25/1.25/2.5/.75. Ejemplo transporte III 875 nominal, minería III 437. No asumir prestaciones individuales finales. Compare reference/candidate discriminados {type:"owned_ship",shipId} o {type:"ship_model",modelId}; compara naves propias o una propia frente a modelo nuevo con equipo I. Igual raza y versión reglas, prestaciones efectivas, desglose y diferencias direccionales (menos consumo mejor); no puntuación global. Común a hangar/astillero/terminal. 

Select active instantánea, propietario, planeta natal, disponible, revisión player_active_ships; no is_active redundante ni coordenadas de inactivas. Conservar bodega, daños, combustible, equipo de ambas, carga especial permanece original. No convocar remotamente; comercio pendiente con reservas exige resolver/impedir cambio según 5.4. Rename gratis, remoto incluso inactiva, nombre no único, máximo100 caracteres, validación contenido T11; no cambia modelo. No cambiar raza/modelo vía DTO. 

## 4. Equipamiento

Diez huecos: pulse_engine,warp_engine,veltrio_tank,astralio_tank,cargo_module,mineral_extractor,gas_extractor,shield_generator,weapon,armor. Siempre diez ocupados; sin retirada independiente, daños individuales ni desgaste. Pieza nueva desde inventario, mismo tipo; sustituir gratuita/instantáneamente. Taller público presente, activa, disponible, desde bodega, categoría limita catálogo no instalación; aplicar hostilidad y restricciones de servicio. Hangar natal presente, cualquier nave presente activa/inactiva, pieza de almacén o bodega presente, retirada a almacén o bodega presente con espacio. No intercambio directo instalado↔instalado, no taller base. 

Ejemplo solicitud: componentTypeId:5,newComponentModelId:42,sourceInventoryId:"371",serviceContext:{type:"workshop",installationId:"98"},removedComponentDestination:{type:"inventory",inventoryId:"371"}. Destino alternativo venta al taller explícita y precio confirmado, nunca perder pieza. Previsualizar todas las capacidades y prestaciones, saldo/precio si venta; confirmar revisiones relevantes, reglas y destino. Validar existencia no reservada y compatibilidad, consumir pieza nueva, cambiar equipo, depositar/vender anterior, movimientos, progresión, revisiones y Outbox en una transacción. Fallo de venta revierte sustitución. 

INV-07 (derivada): O_final=O_inicial+sum(delta O) por inventario; O_final+reservas<=C_final para capacidad reducida voluntariamente y entradas nuevas. Ejemplo módulo nuevo de ocupación25 ya en bodega de O=180, se consume; si viejo vuelve bodega O_final=180, si se conserva en otro inventario o vende O_final=155; capacidad nueva200 válida si reservas y demás inventarios admiten. No usar solo O inicial ni perder reservas. Si reducción administrativa previa dejó excedente, preservar contenido, permitir salidas que no agraven exceso (INV-05); política detallada de sustitución en excedente pendiente. Depósito nuevo no menor que combustible actual (y compromisos aplicables), nunca derramar. SHIP-04 consolidar escudo antes del cambio; conservar puntos absolutos hasta nuevo máximo y espera de regeneración: 400/750→400/1100 o 300/300. No recarga gratis al cambiar. 

## 5. Configuración de combate

Por nave player_ship_combat_settings, no global. fleeMode never (default),shield_empty,hull_threshold,immediate. fleeHullThresholdPct null salvo hull_threshold, entero10..90; pasos5 solo UI ilustrativa. PUT revisión propia. Configuración remota de nave propia, fija snapshot al iniciar enfrentamiento; cambios persistentes aplican siguiente combate, no sustituyen acciones manuales de iniciar/cancelar huida en combate. Precisión aprobada 5.3, integración T04.5.6/T06, sin añadir columna ahora. Sin combustible sigue luchando según motor.

## 6. Reparaciones

Hangar natal presente cualquier nave propia presente; taller público activa, afiliación/hostilidad, disponibilidad. No reparación de escudo. Parcial o completa; 0 inválido; repairHullPoints DECIMAL string, máximo daño real, serviceContext hangar o workshop con installationId. COM-13 f=puntos/max; B=.10*valor_estructura*f; hangar ceil(B*N), público ceil(B*R*(1-M)*N), Nexari N1.10 resto1, R.80..1.20, M fraccional, sin margen bienes1.20. COM-14 t=max(60s,600s*f). Ejemplo estructura28000, casco50/500, reparar450 f.9: 2520cr, 540s; Nexari2772; tallerR1.1 M.05 Nexari2897. Parámetros ilustrativos salvo fórmulas. Confirmar precio/duración/revisión/reglas y revalidar. Reserva créditos, operación temporal única incluso reparación inactiva; consume al completar y aplica íntegra; cancelación previa libera sin reparación parcial; combate interrumpe según regla global; continúa offline. Worker/resolver común. No endpoint separado cancelación/complete. 

## 7. Hangar

GET propio remoto id,level,shipCapacity,ownedShipCount,freeShipSlots,warehouseInventoryId,warehouseCapacity,isPlayerPresent,nextLevel nullable,revision. Activa cuenta incluso lejos; niveles administrables, no hardcode10. SHIP-05 plazas libres max(0,capacidad-posesión-compromisos aplicables); compra instantánea comprueba bajo bloqueo. Capacidades aprobadas 200/500/1000/2000/3500/5000/7500/10000/15000/20000, plazas1..10, créditos 0/10000/25000/50000/100000/200000/350000/600000/1000000/2000000; requisitos completos inventory-storage.md §3. Nivel I→II 100hierro+50cobre+25silicio+10000cr. Preview requisitos/carencias y capacidad resultante, solo materiales disponibles no reservados del almacén natal, no ninguna bodega. Ampliación secuencial presencial, disponible, instantánea irreversible, no modificadores; consumo total créditos/materiales, nivel, player_hangar_upgrades snapshot, estadísticas/logros/outbox en transacción, sin worker ni descuento parcial. 

## 8. Inventarios y privacidad de reservas

InventoryDetail id,owner discriminado ship/ hangar/base con ID,capacity{maximum,occupied,reserved,available,hasHiddenReservations},items[{goodId,type,name,quantity,reservedQuantity,availableQuantity,cargoUnitsPerItem}],missionCargo[{id,missionId,name,capacityUnits}],revision. Paginación/orden visual no altera totales ni entry_order; agrupar mercancías por good exacto. Ejemplo 50hierro+1 hiper20+2 misión=72 ocupadas, C100,Rcap8→20 disponibles; 10hierro reservados siguen dentro de50, disponibles40. INV-01/02. Depósitos e instalado no ocupan. Carga misión separada, no vender/transferir/descartar, reglas entrega/fracaso; cambiar nave conserva. Inventario remoto consultable, mutaciones presenciales. Otros jugadores ni amigos no acceso; comercio directo separado. 

Reserva oculta extracción: no comunicar cantidad ni deducibles (también preview, errores, filtros, bootstrap, WS, stock recurso); `reserved:null,available:null,hasHiddenReservations:true` mientras oculta. Maximum/occupied autorizados si no revelan; no barras proporcionales ni sondeo de cantidad por previews incompatibles, devolver ocupado antes de calcular capacidad. T04.5.4 resuelve discrepancia: no mostrar intervalo de cantidad ni reservas naturales exactas. 

Historial GET movements con cursor/filtro, 90 días ordinarios, solo líneas del inventario autorizado (no contrapartida privada), quantity before/delta/after y mercancía/carga especial, tiempo efectivo. Usa inventory_movements/lines; distinto del registro a bordo. Histórico de nave vendida/inventario cerrado sujeto a política de acceso histórico, sin confundir con actual; retención interna T11. No persistir cada consulta. 

## 9. Transferencias y descarte

Presentes y disponibles: nave↔almacén hangar, nave↔nave propias presentes, activa↔base propia en su ubicación; no hangar↔base ni base↔base, no inventarios terceros. Gratis instantáneas. Preview sourceInventoryId,destinationInventoryId,mode selected con items[{goodId,quantity}] enteras positivas, o all. Carga especial excluida. Si reserva impide toda carga comercial, all no parcial, indicar carencia. INV-08 Qmax=min(Qdisponible,floor(espacioLibre/ocupaciónUnidad)); ejemplo 12 blindajes con2 reservados, espacio75, ocupación30→2, quedan15. Para múltiples artículos validar suma y no duplicados; confirmación exige ambas revisiones, cantidades/autorización previa para all, no transferir nuevas entradas sin consentimiento. Bloquear por ID creciente según orden global T06, revalidar; una transacción, neto0, ninguna transferencia parcial si no cabe. No aprovechar capacidad reservada. 

Descarte preview mercancía/cantidad, pérdida exacta y espacio liberado, 0 créditos, confirmación obligatoria, irreversible, sin objetos recuperables. No piezas instaladas, misión o reservas; no descarte remoto de inactivas/almacenes. Aplicar presencia/disponibilidad del inventario; no perder automáticamente exceso administrativo. Ejemplo 2 hiper×20=40 liberadas. Confirmar revisión/cantidades, I, movimiento histórico. 

## 10. Repostaje desde mercancías

fuelType veltrio/astralio, sourceInventoryId, mode quantity con quantity BIGINT string positiva o maximum; servidor deriva depósito y calcula máximo. Gratis instantáneo, disponible, activa desde propia bodega en ubicación válida; hangar natal almacén o bodegas presentes a cualquier nave propia presente; base propia almacén o activa a activa. No comercial ni solar en estos endpoints. No repostaje desde reserva durante recarga solar/otra acción principal. INV-04 completada en 5.3: Q=min(QreservaDisponible,max(0,floor(C-Factual))); transferir exclusivamente unidades enteras completas, no consumir desperdiciando fracción. Ejemplo C100,F87.650000,Qreserva20→12, F99.650000, quedan8; si hueco<1 no hay transferencia. Considerar reservas y política de capacidad, exactitud decimal. No vaciar depósitos a carga, no comercializar recarga solar. Abastecimiento comercial y emergencia precisión pendiente 5.4. Confirmar cantidad y condiciones esperadas, consumo de inventario y movimiento combustible atómicos. 

## 11. Errores, pruebas y organización

404 SHIP_NOT_FOUND,INVENTORY_NOT_FOUND (inexistente/ajeno indistinguibles); 409 SHIP_NOT_AVAILABLE,HANGAR_PRESENCE_REQUIRED,WORKSHOP_REQUIRED,COMPONENT_NOT_AVAILABLE,CARGO_CAPACITY_EXCEEDED,FUEL_TANK_CAPACITY_EXCEEDED,SHIP_REPAIR_NOT_REQUIRED,HANGAR_UPGRADE_NOT_AVAILABLE,HANGAR_REQUIREMENTS_NOT_MET,INVENTORY_ACCESS_REQUIRED,INVENTORY_FULL,INSUFFICIENT_GOODS,MISSION_CARGO_RESTRICTED,REFUEL_NOT_AVAILABLE; 422 COMPONENT_INCOMPATIBLE,REMOVED_COMPONENT_DESTINATION_INVALID,REPAIR_AMOUNT_INVALID,INVALID_QUANTITY. Comunes de diplomacia/concurrencia/idempotencia. 

Tests: propia remota/ajena rechazada; cambio lejos rechazo y carga conserva; V en taller I; tipo incorrecto; hueco vacío imposible; reducir carga/depósito rechazo; pieza anterior sin destino o venta falla rollback; escudo superior no rellena/espera conserva; reparar inactiva/cancelar libera; ampliar desde bodega rechazo/dos simultáneas; pieza no cabe rechazo íntegro; reservas/carga misión no transferibles; resultado oculto no inferible; repostar viajando rechazo e inactiva presente válido; replay transferencia única; fracción 0.35 sobrante sin pérdida; probar las reglas nuevas con MariaDB real. 

Routes/GameCatalog.php,GameShips.php,GameHangar.php,GameInventory.php. ShipService,ShipComparisonService,EquipmentService,ShipFuelService,ShipRepairService,ShipCombatSettingsService,HangarService,ShipCatalogService,ComponentCatalogService,InventoryService,InventoryReservationService. Motores ShipStatsCalculator,EquipmentPolicy,ShipRepairCalculator,ShieldCalculator,CapacityCalculator,TransferCalculator,RecoveryCalculator (venta nave y botín comparten INV-03). Esquemas ShipModelSummary,OwnedShipSummary/Detail,EffectiveShipStats,ShieldState,FuelTankState,ComponentModel,EquipmentReplacementPreview,ShipCombatSettings,ShipRepairPreview,HangarSummary,HangarUpgradePreview,InventorySummary/Capacity/Item,MissionCargo,InventoryTransferPreview,InventoryMovement,RefuelPreview. DTO/servicios inyección acordada. No tablas nuevas; dos fórmulas derivadas y una completada. Próxima parte 5.4.

## Complemento T04.5.7

GET /game/ships/active deliberado satisface parte de iniciación «Un nuevo comienzo» (idempotente; bootstrap no cuenta). No precargar para simular cumplimiento. Concesión del premio único solo en modo normal; política exacta solo lectura pendiente T06/T11. Ver 07-npcs-missions.md.

## Precisión T08.6–10 (v0.23.0)

[T08.6/10](../frontend/06-time-and-timers.md): ShieldState debe definir puntos consolidados a referenceAt, tasa efectiva y elegibilidad; sumar sólo desde max(referenceAt,regenerationStartsAt), cap máximo, no regen durante combate ni casco pasivo. Confirmar contrato preciso al implementar; no doble conteo ni cambio de SHIP-04. Cliente sólo proyección visual.
