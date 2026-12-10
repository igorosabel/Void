# T04.5.5 — Instalaciones, bases y construcción

**Aprobada · TDD v0.8.0 · 14 endpoints.** [Índice](../game-api.md) · [Instalaciones](../../installations.md) · [Diccionario](../data-model/09-installations.md) · [Fórmulas](../calculation-rules.md). Prefijo `/api/v1` omitido; I=idempotencia, R=revisión, N=no clave. No duplicar mercados, hangar, inventario, taller ni operaciones comunes.

| Método | Ruta | Componente | Servicio | Acceso/idempotencia | HTTP |
|---|---|---|---|---|---|
| GET | `/game/catalog/installation-types` | GetInstallationTypesComponent | InstallationService | GAME/N | 200 |
| GET | `/game/installations` | GetKnownInstallationsComponent | InstallationService | GAME/N | 200 |
| GET | `/game/universe/bodies/:bodyId/installations` | GetBodyInstallationsComponent | InstallationService | GAME/N | 200 |
| GET | `/game/installations/:installationId` | GetInstallationComponent | InstallationService | GAME/N | 200 |
| GET | `/game/catalog/base-levels` | GetBaseLevelsComponent | BaseService | GAME/N | 200 |
| GET | `/game/bases` | GetOwnBasesComponent | BaseService | GAME/N | 200 |
| GET | `/game/bases/:baseId` | GetOwnBaseComponent | BaseService | GAME/N | 200 |
| POST | `/game/bases/constructions/preview` | PreviewBaseConstructionComponent | BaseConstructionService | GAME/N | 200 |
| POST | `/game/bases/constructions` | StartBaseConstructionComponent | BaseConstructionService | WRITE/I/R | 201 |
| POST | `/game/bases/:baseId/upgrades/preview` | PreviewBaseUpgradeComponent | BaseConstructionService | GAME/N | 200 |
| POST | `/game/bases/:baseId/upgrades` | StartBaseUpgradeComponent | BaseConstructionService | WRITE/I/R | 201 |
| PUT | `/game/bases/:baseId/name` | RenameBaseComponent | BaseService | WRITE/R | 200 |
| POST | `/game/bases/:baseId/dismantle/preview` | PreviewBaseDismantleComponent | BaseService | GAME/N | 200 |
| POST | `/game/bases/:baseId/dismantle` | DismantleBaseComponent | BaseService | WRITE/I/R | 200 |

## Instalaciones públicas

Catálogo tipos market, shipyard, workshop, supply, missions, bazaar, hangar, outpost; nombres/arte/descripcion, no probabilidades ni ubicaciones. Buscador solo player_installation_knowledge, filtros typeCode, raceId, systemId, workshopTier (mínimo), search nombre instalación/cuerpo/sistema, cursor/limit. Planificador anterior para viajar. Ficha cuerpo exige exploración personal, colección vacía solo si explorado sin instalaciones, no revelar desconocido ni bases ajenas. Identidad, tipo, nombre derivado, categoría taller, afiliación y arquitectura independientes, ubicación y revision; NPC separado 5.7. Detail agrega isPlayerPresent y services[{code,available}], códigos tipados por tipo, ej. component_trade/equipment/ship_repair/ship_sale; disponibilidad contextual no autorización definitiva. Nombre público derivado de tipo localizado + nombre vigente cuerpo, no actualizar filas al renombrar; sincronización de dependencia body revision T07. Consulta remota de conocimiento, no stock vivo. No enter/exit persistentes: pantalla no cambia ubicación ni protege PvP; servicios validan presencia, disponibilidad y diplomacia. Consultas compatibles durante otras acciones; compra/venta ordinaria y repostaje comercial excepción recarga solar, no equipar/reparar/transferir/construir durante acciones incompatibles.

## Bases

Privadas, solo almacenamiento y logística, sin producción pasiva, ataques, saqueos, mantenimiento, acceso compartido ni protección de nave. Catálogo base_levels/translations/requirements, niveles publicados administrables; no máximo codificado en frontend. I 500u,50000cr,10min; II 1500u,100000cr,20min; III 3000u,250000cr,30min. Materiales I hierro100 aluminio50 silicio25; II aluminio200 titanio100 níquel50 oxígeno50; III titanio500 cobalto250 plata100 oro25 helio100. Totales niveles 175/400/975, acumulado 1550u/400000cr/60min. Consultar catálogo para valores vigentes.

GET bases colección incluso si límite inicial 1, capacity{maximumBases,activeBases,reservedSlots,availableSlots}, bases[{id,name,level,systemId,systemName,bodyId,bodyName,inventoryId,storageCapacity,occupiedCapacity,revision}]. Solo activas propias, consulta remota; obra pendiente ocupa plaza no crea base todavía; /operations/active. Detail incluye siguiente nivel y disponibilidad presencial, inventario común. No revelar existencia/ubicación/nivel/nombre/construcción a otros, mapas/WS local no incluyen base, eventos privados. Administración auditada.

## Construcción

Elegible cuerpo sólido (planeta/luna) en convencional o santuario, personalmente explorado y presente; no natal, Nul, gigantes gaseosos/helados, entrada o tránsito. No requiere primer descubridor ni exclusividad de terreno. Varios jugadores independientes en un cuerpo. Preview `{bodyId}`; targetLevel, storageCapacity, durationMs, canStart, credits{required,available,missing}, materials con resourceId/code y required/available/missing, blockingReasons y conditions sourceInventoryId/inventoryRevision/walletRevision/locationRevision/rulesVersion. Sin reserva ni sorteo. Material inicial exclusivamente bodega activa. Inicio `{bodyId,name,expectedTargetLevel,expectedSourceInventoryId,expectedInventoryRevision,expectedWalletRevision,expectedLocationRevision,expectedRulesVersion,expectedCreditCost,expectedDurationMs}` y condiciones de materiales aceptadas (forma final T04.7). Nombre máx100 no único. Bloquear elegibilidad, nave/disponibilidad, catálogo, plazas; crear operación, reservar plaza base_slot_reservations, créditos y materiales, acción principal y Outbox. INS-05 max(0,L−B−R). Al finalizar consumir compromisos, crear player_bases e inventario, consumir plaza, historial/progreso/Outbox; atómico. No base utilizable antes del fin.

## Ampliación

Preview siguiente nivel secuencial habilitado, no saltar desactivados. Materiales exclusivamente almacén de esa base. Inicio expectedCurrentLevel/expectedTargetLevel/expectedBaseRevision/expectedInventoryRevision/expectedWalletRevision/expectedRulesVersion/expectedCreditCost/expectedDurationMs y requisitos confirmados. Misma tabla base_construction_operations, construction_type construction/upgrade, base_id NULL inicial/existente ampliación, source_inventory_id bodega/almacén, previous_level_id NULL/anterior, target_level_id; plaza solo inicial. Capacidad anterior durante obra, reserva física incluida en ocupación; ejemplo 475/500, reserva400, fin 75/1500 con mismo inventario. Cancelar endpoint común antes vencimiento, libera créditos/materiales/plaza inicial, pierde progreso; offline continúa. Ataque válido interrumpe, libera antes de pérdidas: materiales de bodega pueden perderse, almacén protegido. T06 orden exacto ataque/vencimiento. No obra parcialmente aprovechable.

## Renombrado y desmantelamiento

PUT name `{name,expectedRevision}`, gratuito, remoto, no único, historial; durante ampliación conserva nuevo nombre al finalizar. Dismantle preview requisitos: propia, presente, disponible, almacén completamente vacío, sin reservas ni obras; no reembolso, libera plaza. Confirmar `{expectedBaseRevision,expectedInventoryRevision,confirmDismantle:true}`; revalidar bajo bloqueo frente a transferencias concurrentes. Marca dismantled_at e inventories.closed_at, no borrar histórico ni reutilizar ID; inventario cerrado no recibe bienes, nueva base independiente. No recuperación automática del contenido, usar transferencia/descarte antes. Reducciones admin capacidad: conservar exceso, no entradas ordinarias hasta capacidad, respetar reservas contratadas; límites propiedad reducidos no destruyen ni cancelan, no nuevas plazas hasta cumplir. Sin cambios de tablas/columnas.

## Organización y pruebas

Routes GameCatalog.php / GameInstallations.php planos; Service/Installation InstallationService, BaseService, BaseConstructionService; Domain/Installation InstallationGenerator (materialización T05, no GET), InstallationAccessPolicy, BaseConstructionPolicy, BaseCapacityCalculator. Reutilizar Wallet, Inventory, reservas, OperationService y TransactionManager. Esquemas InstallationType, KnownInstallationSummary, InstallationDetail, InstallationServiceAvailability, BaseLevel, BaseOwnershipCapacity, PlayerBaseSummary, PlayerBaseDetail, ConstructionMaterialRequirement, BaseConstructionPreview, BaseUpgradePreview, BaseDismantlePreview.

Errores 404 INSTALLATION_NOT_AVAILABLE, BASE_NOT_FOUND; 422 DISMANTLE_CONFIRMATION_REQUIRED; 409 INSTALLATION_PRESENCE_REQUIRED, INSTALLATION_SERVICE_NOT_SUPPORTED, BODY_NOT_EXPLORED, BASE_LOCATION_NOT_ALLOWED, BASE_CAPACITY_EXCEEDED, BASE_PRESENCE_REQUIRED, BASE_UPGRADE_NOT_AVAILABLE, INSUFFICIENT_MATERIALS, CONSTRUCTION_CONDITIONS_CHANGED, BASE_STORAGE_NOT_EMPTY, BASE_HAS_ACTIVE_RESERVATIONS, BASE_HAS_ACTIVE_CONSTRUCTION. No revelar ajena.

Tests: cuerpo desconocido, cartografía no desbloquea instalación, nombre derivado, stock remoto oculto; natal/Nul rechazo, santuario válido, múltiples bases privadas, dos inicios una plaza, cancelación/offline/rollback almacén; origen materiales correcto, no salto niveles, capacidad anterior, renombrado durante obra, ataque temporal, privacidad, reducción admin, desmantelar vacío/reservas/carrera transferencia, replay finalización. Pendientes T06/T07, no DDL ni tests ejecutados.

Integración: carga de misión permanece en nave portadora al almacenarla o estrenar otra; venta portadora prohibida, entregar requiere recuperar nave. Consulta de yacimiento ambos bodyResourceId/resourceId. Estas precisiones no añaden columnas.

## Complemento T04.5.7

GET /game/universe/bodies/:bodyId/installations del planeta natal propio cuenta como hecho informativo de iniciación tras consulta válida, no bootstrap, idempotente; premio único según 07-npcs-missions.md. No modificar acceso a instalaciones desconocidas.
