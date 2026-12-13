# T04.5.4 — Recursos, extracción, economía y comercio

**Aprobada · TDD v0.8.0 · 43 endpoints.** [Índice y convenciones](../game-api.md) · [Recursos](../../resources.md) · [Economía](../../economy-trade.md) · [Diccionario](../data-model/06-economy.md) · [Fórmulas](../calculation-rules.md). Prefijo `/api/v1` omitido; I=idempotencia, R=revisión, N=no clave. GET y previews GAME, mutaciones WRITE con I y condiciones relevantes salvo indicación. Ejemplos y nombres de clases no constituyen OpenAPI ni seeds.

## Catálogo de contratos

| Método | Ruta | Componente | Servicio | Acceso/idempotencia | HTTP |
|---|---|---|---|---|---|
| GET | `/game/catalog/resources` | GetResourceCatalogComponent | ResourceService | GAME/N | 200 |
| GET | `/game/catalog/resources/:resourceId` | GetResourceDetailComponent | ResourceService | GAME/N | 200 |
| GET | `/game/universe/bodies/:bodyId/resources` | GetBodyResourcesComponent | ResourceService | GAME/N | 200 |
| POST | `/game/extractions/preview` | PreviewExtractionComponent | ExtractionService | GAME/N | 200 |
| POST | `/game/extractions` | StartExtractionComponent | ExtractionService | WRITE/I | 201 |
| GET | `/game/wallet` | GetWalletComponent | WalletService | GAME/N | 200 |
| GET | `/game/wallet/movements` | GetCreditMovementsComponent | WalletService | GAME/N | 200 |
| GET | `/game/markets` | GetKnownMarketsComponent | MarketKnowledgeService | GAME/N | 200 |
| GET | `/game/markets/:installationId/reference` | GetMarketReferenceComponent | MarketKnowledgeService | GAME/N | 200 |
| GET | `/game/markets/:installationId` | GetLocalMarketComponent | NpcMarketService | GAME/N | 200 |
| POST | `/game/markets/:installationId/goods-transactions/preview` | PreviewNpcGoodsTransactionComponent | NpcMarketService | GAME/N | 200 |
| POST | `/game/markets/:installationId/goods-transactions` | ExecuteNpcGoodsTransactionComponent | NpcMarketService | WRITE/I/R | 200 |
| POST | `/game/markets/:installationId/ship-purchases/preview` | PreviewShipPurchaseComponent | ShipPurchaseService | GAME/N | 200 |
| POST | `/game/markets/:installationId/ship-purchases` | PurchaseShipComponent | ShipPurchaseService | WRITE/I/R | 200 |
| POST | `/game/markets/:installationId/ship-sales/preview` | PreviewShipSaleComponent | ShipSaleService | GAME/N | 200 |
| POST | `/game/markets/:installationId/ship-sales` | SellShipComponent | ShipSaleService | WRITE/I/R | 200 |
| POST | `/game/markets/:installationId/refuels/preview` | PreviewCommercialRefuelComponent | FuelSupplyService | GAME/N | 200 |
| POST | `/game/markets/:installationId/refuels` | CommercialRefuelComponent | FuelSupplyService | WRITE/I/R | 200 |
| POST | `/game/markets/:installationId/emergency-fuel/preview` | PreviewEmergencyFuelComponent | FuelSupplyService | GAME/N | 200 |
| POST | `/game/markets/:installationId/emergency-fuel` | SupplyEmergencyFuelComponent | FuelSupplyService | WRITE/I/R | 200 |
| GET | `/game/direct-trades/active` | GetActiveDirectTradeComponent | DirectTradeService | GAME/N | 200 |
| POST | `/game/direct-trades` | RequestDirectTradeComponent | DirectTradeService | WRITE/I | 201 |
| GET | `/game/direct-trades/:tradeId` | GetDirectTradeComponent | DirectTradeService | GAME/N | 200 |
| POST | `/game/direct-trades/:tradeId/respond` | RespondDirectTradeComponent | DirectTradeService | WRITE/I/R | 200 |
| PUT | `/game/direct-trades/:tradeId/offer` | UpdateDirectTradeOfferComponent | DirectTradeService | WRITE/I/R | 200 |
| POST | `/game/direct-trades/:tradeId/accept` | AcceptDirectTradeComponent | DirectTradeService | WRITE/I/R | 200 |
| POST | `/game/direct-trades/:tradeId/revoke-acceptance` | RevokeDirectTradeAcceptanceComponent | DirectTradeService | WRITE/I/R | 200 |
| POST | `/game/direct-trades/:tradeId/cancel` | CancelDirectTradeComponent | DirectTradeService | WRITE/I | 200 |
| GET | `/game/bazaar/listings` | GetBazaarListingsComponent | BazaarListingService | GAME/N | 200 |
| GET | `/game/bazaar/listings/:listingId` | GetBazaarListingComponent | BazaarListingService | GAME/N | 200 |
| GET | `/game/bazaar/my-listings` | GetOwnBazaarListingsComponent | BazaarListingService | GAME/N | 200 |
| GET | `/game/bazaar/my-bids` | GetOwnBazaarBidsComponent | BazaarBidService | GAME/N | 200 |
| GET | `/game/bazaar/collections` | GetBazaarCollectionsComponent | BazaarCollectionService | GAME/N | 200 |
| GET | `/game/bazaar/listings/:listingId/bids` | GetBazaarListingBidsComponent | BazaarBidService | GAME/N | 200 |
| POST | `/game/bazaar/listings/preview` | PreviewBazaarListingComponent | BazaarListingService | GAME/N | 200 |
| POST | `/game/bazaar/listings` | CreateBazaarListingComponent | BazaarListingService | WRITE/I/R | 201 |
| PUT | `/game/bazaar/listings/:listingId/bid` | SaveBazaarBidComponent | BazaarBidService | WRITE/I/R | 200 |
| DELETE | `/game/bazaar/listings/:listingId/bid` | WithdrawBazaarBidComponent | BazaarBidService | WRITE/I/R | 200 |
| POST | `/game/bazaar/listings/:listingId/accept-bid` | AcceptBazaarBidComponent | BazaarSettlementService | WRITE/I/R | 200 |
| POST | `/game/bazaar/listings/:listingId/buy-now` | BuyBazaarListingComponent | BazaarSettlementService | WRITE/I/R | 200 |
| POST | `/game/bazaar/listings/:listingId/cancel` | CancelBazaarListingComponent | BazaarListingService | WRITE/I | 200 |
| POST | `/game/bazaar/collections/:collectionId/claim-preview` | PreviewBazaarCollectionComponent | BazaarCollectionService | GAME/N | 200 |
| POST | `/game/bazaar/collections/:collectionId/claim` | ClaimBazaarCollectionComponent | BazaarCollectionService | WRITE/I/R | 200 |

HTTP de mutaciones instantáneas y nombres de DTO por convención de T04.4; concretar detalles no ejemplificados en T04.7. No añadir endpoints de finalización/cancelación de extracción: operaciones comunes.

## Recursos

Catálogo 15 minerales/10 gases, ID INT, código/nombre/tipo/rareza/arte/descripción, sin ubicaciones ni desbloqueo personal; combustibles no extraíbles. Ficha por resourceId. Consulta de cuerpo personalmente explorado, ambos `bodyResourceId` BIGINT y `resourceId` INT, rareza, abundancia, duración contextual y availability available/depleted/unknown (remoto unknown). No comunicar contador exacto natural ni intervalo de rendimiento previo, ni capacidad oculta inferible por previews, errores, filtros o WS. Catálogo de cuerpo no equivale a conocimiento recibido por cartografía. Duración RES-02, extractor/modelo/raza afectan cantidad, no tiempo. Preview `{bodyResourceId}` sin sorteo ni reserva; confirmar con expectedShipId, expectedLocationRevision, expectedRulesVersion, expectedDurationMs. Ejemplo 927,184,8,1,45000 (strings BIGINT). Validar equipo, presencia, exploración, disponibilidad; reconciliar reset diario, sortear y limitar Q=min(sorteada,natural disponible,espacio), reservar recurso natural y capacidad, operación + Outbox atómicos. Si Q<1 no iniciar. Gratis, sin combustible/desgaste. Fin consume y entrega, cancelar libera sin progreso, offline continúa. Reset 03 UTC conserva reservas activas (10000−120=9880 disponibles). Vestigio 1% al completar según reglas aprobadas, no al iniciar/previsualizar/cancelar. Aviso Nul contextual sin bloquear acción por duración mayor a alerta si aún elegible.

## Cartera

GET wallet: balance, reservedCredits, availableCredits, reservations[{type,amount,referenceId}], revision; todos importes string. Ejemplo 80000 saldo, 20000 pujas+5000 reparación, 55000 disponible. Reservar no gasta. GET movements cursor, límite, fechas/categoría; líneas propias, fecha efectiva, concepto, delta, saldo posterior, nunca contraparte privada. credit_movements/lines; sin endpoint de ajuste de saldo. Reutilizar WalletSummary (sin reservations) en bootstrap y wallet.changed; GET wallet devuelve WalletDetail (incluye reservations).

## Mercados

Mercados conocidos: tipo/sistema/afiliación/mercancía de catálogo base conocido; reference último conocimiento autorizado, fecha, catálogo base/precios de referencia no stock vivo ni garantía. Local exige presencia y conocimiento: identidad, stock actual, buyUnitPrice/sellUnitPrice, acceso, revisiones y ciclo; consultas compatibles con hostilidad, no transacciones ordinarias. No comunicar puntos ni desgloses privados. Centro comercial recursos, taller componentes, abastecimiento reservas, astillero naves. Precio compra ceil(V*C*1.20*(1-M)), venta floor(V*C*0.80*(1+M)); en neutral sin factor diplomático, conserva racial; hostilidad bloquea ordinario, no cambios de reputación por comercio ni precios por demanda. Preview `{direction:'buy'|'sell',goodId,quantity}`; nave activa determinada servidor. Devuelve canExecute, unitPrice, quantity, totalPrice, availableCredits, remainingCredits, blockingReasons, condiciones marketEntryRevision/inventoryRevision/walletRevision/rulesVersion. Ej. 100 Titanio a49=4900. Confirmar precio y revisiones bajo bloqueo, todo o nada, inventario/stock/cartera/movimientos/Outbox atómicos. Venta de recurso compatible fuera de stock base se admite hasta reset. Reset 03 UTC reemplaza por base sin acumular ni sortear coeficientes. Sin compra directa al almacén; excepción de comercio ordinario compatible durante recarga solar, no viajes/combate/extracción.

## Naves

Compra astillero: `{shipModelId,deliveryMode:'send_to_hangar'|'activate_new_ship'}`. Plaza disponible siempre; preview precio, transporte, modalidad, estado final; confirmar revisiones y precio. ECO-09 transporte=0 natal propio, resto max(1000,ceil(valor base nueva*0.03)), no depende distancia. Crear nave con diez I básicos, depósitos llenos, bodega vacía, selección si estreno; nave anterior conserva todo, incluida carga especial (precisión 5.5: no bloquear solo por misión activa), no cambiar modalidad silenciosamente. Validar negociación pendiente. Sin worker, registros colección/progreso. Venta taller: shipId, preview y confirmar importe, pérdidas exactas, condiciones de nave/bodega/almacén, traslado si activa. ECO-10 base=0.5*(estructura*casco actual/max+Σ valor componentes instalados), precio=floor(base*C*(1+M)), sin margen 0.8 adicional. Combustible en depósitos se entrega sin valor añadido. No vender última nave ni portadora carga misión. INV-03 recuperación por orden persistente de incorporación, máximo entero por entrada, saltar indivisibles que no caben; exceso perdido previa confirmación expresa, no transporte remoto general. Si cambio de capacidad/resultado, nueva confirmación; vender activa traslada inmediatamente a natal y deja selección vacía. Usada desaparece del universo jugable, no stock. Propiedad/servicio/presencia conforme GDD.

## Abastecimiento

Compra reservas por goods-transactions; repostaje directo mismo stock y precio unitario, destino depósito, no mercancía. Preview fuelType, cantidad o máximo; resultado concreto, precio, condiciones; confirmación cantidad exacta y revisiones. T04.5.4: solo unidades enteras completas, Qmax=min(max(0,floor(C−F)),stock,floor(saldoDisponible/precioUnidad)), sin desperdicio ni stock decimal. Repostaje desde reserva y solar conservan endpoints previos. Emergencia natal propia: preview sin cantidad arbitraria, elegibilidad y mínimo combustible para ruta viable ir/extraer/volver/vender o equivalente, fracciones permitidas, coste min(500,ceil(ΣQ_i*V_i)), directo a depósitos sin stock ni diplomacia. Confirmar condiciones; registrar movimientos y ruta. No garantía de viabilidad con500 hasta catálogo/algoritmo; repetibilidad y casos especiales pendientes. Asistencia económica 500 cr/10 min en 5.7.

## Comercio directo

Active devuelve negociación propia o null; detail participante autorizado. Request `{targetPlayerId}`, ambos conectados misma ubicación exacta, nave activa, disponibles, sin otra negociación ni bloqueo social, no requiere instalación ni afinidad. requested → respond aceptar/rechazar → negotiating; aceptar solicitud no oferta. Oferta PUT `{expectedOfferRevision,credits,goods:[{goodId,quantity}],offersCartography}`; solo editar propia, bienes desde activa, no naves, instalado, depósitos, vestigios, reputación ni carga misión. Donación/trueque/venta mixtos, sin comisión. No reservar hasta aceptar versión exacta; cualquier modificación invalida ambas aceptaciones y libera reservas. accept con offerRevision vigente; segundo acepta y liquida en transacción única sin tercer botón. revoke aceptación propia libera sus compromisos según reglas; cancel libera todas. Estado, ofertas y aceptación visible solo participantes. Validar saldo/mercancía y capacidad final simultánea O'=O−saliente+entrante incluyendo otras reservas; bodegas llenas pueden intercambiar si final cabe. Copia cartográfica: solo resumen de novedades (nodos/conexiones) antes de aceptar, digest de oferta; si cambios alteran contenido o resumen invalidar aceptación. Fusionar estados previos al intercambio, no autoría, cuerpos, recursos, instalaciones, visita/exploración personal ni derechos renombrado. Desconexión efectiva, salida, acción incompatible, combate o bloqueo cancelan sin revertir ejecutado; 5 min inactividad configurable desde última interacción comercial válida, no GET/heartbeat. Dos revisiones: DB revision versión ofertas → JSON offerRevision; nueva state_revision → JSON revision estado completo, incrementa en cada cambio visible. Sin operación principal temporal adicional; no revelar datos terceros.

## Bazar

Un único mercado universal, propio natal presencial para consultas y mutaciones, disponible para modificar, resultados/avisos remotos. Listado cursor/filtros mercancía,tipo,rareza,categoría,precio/orden autorizada. Detalle lote, mis publicaciones, mis pujas, recogidas, capacidad compartida. Pujas completas solo vendedor, compradores información limitada. Publicación preview `{goodId,quantity,startingPrice,buyNowPrice}`; una mercancía, cantidad positiva entera, precio salida >0, compra directa >salida; confirmar condiciones, bodega a custodia, gratis, 72h uniforme configurable. No comprar parte ni venta automática al vencer. PUT bid `{amount,expectedBidRevision,expectedBuyNowPrice}`; null si nueva, salida<=amount<compra directa, no superar mayor puja obligatorio; única activa por jugador/lote, reserva se ajusta atómicamente, si falla conserva anterior. DELETE retira, libera crédito y plaza; concretar transporte revisión T04.7. Accept-bid vendedor `{bidId,expectedBidRevision,expectedAmount}`; buy-now comprador `{expectedBuyNowPrice,expectedListingRevision}`. Ambos settlement común; bloquear publicación/participantes, vigencia estricta t<expiresAt, comprobar crédito/plaza, consumir reserva ganadora o cobrar directo, abonar vendedor incluso offline, retirar floor(precio×tasa porcentual fijada en publicación/100), inicial2%, liberar otras pujas, venta única, recogida comprador. No entrega directa. 9500→190 comisión,9310 vendedor; 49→0. Cancel/vencimiento devuelven custodia a recogida vendedor, liberan pujas, nunca venta automática. 10 plazas conjuntas activas+pujas+recogidas; ganar puja o cancelar/expirar publicación convierte plaza, vender libera vendedor, retirar/perder puja libera. Compra directa si ya puja puede convertir plaza y aplicar reserva cobrando diferencia, no undécima plaza nueva. Claim-preview cantidad o máximo; claim cantidad concreta, revisiones recogida/inventario, registrar claims, destino solo bodega activa en natal, parcial mantiene plaza, total libera, no caduca ni coste. No duplicar custodia. No relación diplomática ni reset NPC.

## Organización, esquemas, errores y pruebas

Routes planos GameResources.php, GameEconomy.php, GameMarkets.php, GameDirectTrade.php, GameBazaar.php. Service/Resource, Economy, Trade; CartographyTradeService, BazaarSettlementService, Wallet/CreditReservation/Inventory/TransactionManager comunes; Domain/Resource ExtractionCalculator, Domain/Economy PriceCalculator, ShipValuationCalculator, CommissionCalculator, FuelSupplyCalculator. Inyección OFW por constructor. Esquemas ResourceSummary, BodyResource, ExtractionPreview, WalletSummary, WalletDetail, CreditMovement, MarketSummary, MarketReference, MarketGoodsEntry, GoodsTransactionPreview, ShipPurchasePreview, ShipSalePreview, CommercialRefuelPreview, DirectTrade, DirectTradeOffer, CartographyOfferSummary, BazaarListing, BazaarBid, BazaarCollection, BazaarCapacity.

Errores candidatos 404 RESOURCE_NOT_AVAILABLE, MARKET_NOT_AVAILABLE, BAZAAR_COLLECTION_NOT_AVAILABLE; 403 DIPLOMATIC_ACCESS_DENIED; 422 BAZAAR_BID_INVALID; 409 RESOURCE_DEPLETED, EXTRACTION_NOT_AVAILABLE, MARKET_PRESENCE_REQUIRED, MARKET_STOCK_CHANGED, PRICE_CHANGED, HANGAR_FULL, LAST_SHIP_SALE_FORBIDDEN, SHIP_SALE_CONDITIONS_CHANGED, EMERGENCY_FUEL_NOT_AVAILABLE, DIRECT_TRADE_ALREADY_ACTIVE, TRADE_PARTICIPANT_UNAVAILABLE, TRADE_OFFER_CHANGED, TRADE_CAPACITY_EXCEEDED, BAZAAR_PRESENCE_REQUIRED, BAZAAR_CAPACITY_EXCEEDED, BAZAAR_LISTING_NOT_ACTIVE, BAZAAR_BID_NOT_ACTIVE; generales de saldo/capacidad/revisión. No fuga por errores o sondeo de reservas ocultas.

Tests: dos extracciones últimas unidades, reset con reserva, cancelación, no inferencia; compras simultáneas, venta fuera base y reset; hangar lleno, última nave, cambios de pérdida, hueco fraccional; invalidar aceptaciones, desconexión, trueque lleno, donación, cartografía sin autoría; dos buy-now o aceptación simultánea, vendedor offline, igualdad caducidad, cancelación y reservas, diez plazas/conversión, recogida parcial, replay; conservación mercancía/moneda y comisiones. No pruebas ejecutadas. Pendientes: ruta de recuperación 500cr, precisión técnica y orden causal T06, sincronización T07, OpenAPI T04.7. Una columna nueva direct_trades.state_revision; ECO-17/18 derivadas.

## Precisión aprobada T04.6.4 (v0.10.0)

Comisión inmutable por publicación, `bazaar_listings.commission_rate` DECIMAL(9,6). Preview de alta informa tasa aplicable; confirmación revalida versión/tasa y solicita nueva confirmación si difiere; campo exacto DTO T04.7. Liquidación usa tasa del lote y conserva en bazaar_sales; nueva tasa solo afecta altas nuevas. Ficha del vendedor muestra condiciones de su publicación. No endpoints nuevos. [Equilibrio](../admin-api/04-catalogs-rules-balance.md).

## Precisión T08.1–5 (v0.22.0)

[T08.3](../frontend/03-state-management.md): WalletSummary/WalletDetail, mismos campos existentes. Revisión común sólo permite comparar representaciones equivalentes; detalle obsoleto se invalida, no se pierden reservas por resumen. WalletState nombre de servicio Angular. No nueva ruta.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](../../consolidation/03-navigation-recovery.md) precisa emergency-fuel: ruta de referencia, déficit disponible, tarifa min500, directo depósitos, fracciones, sin cantidad libre, solo propio natal, sin stock ni diplomacia, verificar alternativa ordinaria/ingresos. No nuevos endpoints, no reserva de trayectos ni revelar instalación/afiliación/stock privado. DTO/auditoría exacta, concurrencia, liveness y prevención de abuso R01.4/6/T13. RES-03 pendiente R01.4.
