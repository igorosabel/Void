# T04.5.2 — Universo, cartografía, exploración y navegación

**TDD v0.7.0 · Aprobada · 25 endpoints.** [Catálogo](../game-api.md) · [Universo](../../universe.md) · [Cuerpos](../../celestial-bodies.md) · [Navegación](../../time-actions-navigation.md) · [Diccionario universo](../data-model/03-universe.md) · [Operaciones](../data-model/07-operations.md) · [Fórmulas](../calculation-rules.md)

## 1. Catálogo de contratos

Prefijo /api/v1, acceso y protección según índice; DTO de acción correspondiente. IDs de nodos, sistemas, cuerpos, conexiones, operaciones, rutas y revisiones BIGINT string. Previews 200, no acción ni reservas. Confirmaciones revalidan condiciones. GET puede reconciliar trabajo vencido, no iniciar acciones voluntarias.

| # | Método y ruta | Componente | Servicio | Acceso / protección | Entrada pública | HTTP / data |
|---:|---|---|---|---|---|---|
| 1 | GET `/game/universe/map` | GetUniverseMapComponent | UniverseService | GAME/N | minX,maxX,minY,maxY,search,knowledgeLevel,raceId,systemType,cursor,limit opcionales query | 200 KnownUniverseMap |
| 2 | GET `/game/universe/nodes/:nodeId` | GetKnownNodeComponent | UniverseService | GAME/N | nodeId path | 200 KnownNode |
| 3 | GET `/game/universe/systems/:systemId` | GetSystemComponent | UniverseService | GAME/N | systemId path | 200 SystemDetail |
| 4 | GET `/game/universe/bodies/:bodyId` | GetCelestialBodyComponent | CelestialBodyService | GAME/N | bodyId path | 200 CelestialBodyDetail |
| 5 | POST `/game/universe/scan` | ScanSystemComponent | ExplorationService | WRITE/I | — | 200 originSystemId,newlyDetectedCount,connections nuevas |
| 6 | PUT `/game/universe/systems/:systemId/name` | RenameSystemComponent | UniverseService | WRITE/I/R | systemId path; name,expectedRevision | 200 sistema actualizado |
| 7 | PUT `/game/universe/bodies/:bodyId/name` | RenameCelestialBodyComponent | CelestialBodyService | WRITE/I/R | bodyId path; name,expectedRevision | 200 cuerpo actualizado |
| 8 | GET `/game/navigation/location` | GetLocationComponent | NavigationService | GAME/N | — | 200 PlayerLocation |
| 9 | POST `/game/navigation/routes/preview` | PreviewRouteComponent | RoutePlanningService | GAME/N | originNodeId,destinationNodeId,optimizationMode,avoidKnownNul | 200 RoutePreview |
| 10 | GET `/game/navigation/route` | GetSavedRouteComponent | RoutePlanningService | GAME/N | — | 200 SavedRoute o null |
| 11 | PUT `/game/navigation/route` | SaveRouteComponent | RoutePlanningService | WRITE/R | originNodeId,destinationNodeId,optimizationMode,avoidKnownNul,connectionIds,expectedRevision, identidad previa si sustituye | 200 SavedRoute |
| 12 | DELETE `/game/navigation/route` | DeleteSavedRouteComponent | RoutePlanningService | WRITE/R | identidad y revisión esperadas (fuente a concretar) | 204 |
| 13 | POST `/game/navigation/interstellar-travels/preview` | PreviewInterstellarTravelComponent | NavigationService | GAME/N | connectionIds | 200 TravelPreview |
| 14 | POST `/game/navigation/interstellar-travels` | StartInterstellarTravelComponent | NavigationService | WRITE/I | connectionIds,expectedShipId,expectedShipRevision,expectedLocationRevision,expectedRulesVersion,expectedFuel,expectedDurationMs | 201 operación |
| 15 | POST `/game/navigation/internal-travels/preview` | PreviewInternalTravelComponent | NavigationService | GAME/N | destinationBodyId | 200 TravelPreview |
| 16 | POST `/game/navigation/internal-travels` | StartInternalTravelComponent | NavigationService | WRITE/I | destinationBodyId,expectedShipId,expectedShipRevision,expectedLocationRevision,expectedRulesVersion,maximumFuel,maximumDurationMs | 201 operación |
| 17 | POST `/game/explorations/preview` | PreviewExplorationComponent | ExplorationService | GAME/N | bodyId | 200 ExplorationPreview |
| 18 | POST `/game/explorations` | StartExplorationComponent | ExplorationService | WRITE/I | bodyId, condiciones esperadas de duración, ubicación y reglas | 201 operación |
| 19 | POST `/game/navigation/emergency-recharges/preview` | PreviewEmergencyRechargeComponent | ShipFuelService | GAME/N | — | 200 recarga prevista, elegibilidad, duración |
| 20 | POST `/game/navigation/emergency-recharges` | StartEmergencyRechargeComponent | ShipFuelService | WRITE/I | condiciones esperadas | 201 operación |
| 21 | POST `/game/navigation/rescues/preview` | PreviewRescueComponent | RescueService | GAME/N | — | 200 RescuePreview (política pendiente) |
| 22 | POST `/game/navigation/rescues` | StartRescueComponent | RescueService | WRITE/I | condiciones esperadas, sin destino elegido | 201 operación (política pendiente) |
| 23 | GET `/game/operations/active` | GetActiveOperationComponent | OperationService | GAME/N | — | 200 OperationSummary o null |
| 24 | GET `/game/operations/:operationId` | GetOperationComponent | OperationService | GAME/N | operationId path | 200 OperationDetail |
| 25 | POST `/game/operations/:operationId/cancel` | CancelOperationComponent | OperationService | WRITE/I/R | operationId path; expectedRevision | 200 operación actualizada |

## 2. Universo conocido y proyecciones

Map parte de player_system_knowledge y player_connection_knowledge, no escanea universo real. KnownUniverseMap: nodes y connections; node id (nodeId en destino de scan), x,y string firmados, systemCode S#{X}#{Y}, knowledgeLevel, knowledgeRevision; conexión id,fromNodeId,toNodeId,distanceLy. Detectado no nombre, afiliación, clasificación ni materialización global. Cartografiado nombre vigente, afiliación/clasificación/peligrosidad solo conocidas, no interior. Visitado permite estrellas/planetas/lunas, propiedades físicas y visuales, no recursos/instalaciones hasta exploración personal. Nul detectado no revela peligro. Usar oneOf/discriminante, no enviar campos secretos nulos o completos para que UI los oculte. No distinguir ID inexistente de desconocido. Cartografía transferible solo conocimiento permitido, no visita personal, cuerpo explorado, derechos, stock, información oculta ni actualizaciones futuras del vendedor. Filtros únicamente sobre proyección autorizada. Map admite regiones y cursores, extremos conocidos de conexiones que cruzan región; no revelar arcos adicionales. Límites, consistencia y caché T07/T12, no nueva revisión global. Distinguir revisión del conocimiento de revisión de nombre global para evitar desactualización; protocolo T07.

GetKnownNode ficha contextual. GetSystem exige visita previa personal; identidad, autoría/fecha cuando autorizada, objetos centrales, cuerpos, órbitas, visuales, exploración, conexiones conocidas. GetCelestialBody exige sistema visitado; planeta/luna, resumen de lunas si planeta, no exigir explorar padre para consultarlas/viajarlas. Radio, gravedad, temperatura, presión, atmósfera según categoría; no peligros jugables ni inferir recursos extraíbles de gases atmosféricos. Recursos/instalaciones y sus contadores ausentes hasta exploración; no stock remoto. Semilla visual separada de semilla privada de generación, nunca exponer esta última.

## 3. Órbitas, escáner y nombres

UNI-07: theta(t)=theta0+s*2pi*(t-t0)/P; x=r*cos(theta), y=r*sin(theta). Luna suma vector relativo al planeta. OrbitalParameters ejemplo radiusAu:1.52,periodMs:"600000",phaseRad:0.785398,direction:1,epochAt:"2026-12-10T12:00:00.000Z" (valores ficticios). Angular calcula con hora del servidor, ApiVoid mismo motor; sin escritura/tick/eventos por posición. Escala visual no es distancia física.

Scan instantáneo, gratuito, desde ubicación real estacionaria (entrada, planeta o luna), nave activa y disponible; no viajando/extrayendo/explorando/en combate/rescate. Esta posibilidad planetas/lunas quedó expresamente aprobada en 5.2. Consulta de cartografía durante actividades sí. Primera vez fija conexiones/reservas procedurales concurrentemente y conocimiento personal, no materializa destino. Escaneos siguientes reutilizan conexiones; si todas conocidas count=0 y lista vacía. Lista de nuevas conexiones y contador coherentes; no revelar descartados ni candidatas privadas. Sin recompensa por scan. Recompensa al completar primera llegada global.

Renombrado gratuito del primer descubridor del sistema (también planetas/lunas de ese sistema); primer explorador del cuerpo no adquiere ese derecho. Natal no renombrable. Sistema nombre único global, cuerpo único por sistema, patrón S#X#Y reservado, no modificar código original, coordenadas, recursos, conexiones ni apariencia. No cambios en cascada, eventos solo autorizados; detectados no reciben nombre. Validar moderación y revisión de entidad, idempotencia. Nombres de instalaciones derivados según GDD. Ejemplo cambio S#37#84 a Nueva Esperanza conserva código/ID/coords.

## 4. Ubicación y rutas

PlayerLocation: systemId,systemName,systemCode,bodyId/bodyName nullable (punto entrada),isInTransit,arrivedAt,revision; en tránsito última ubicación confirmada y referencia de operación, no habilita interacción. Selección visual no mueve. Compartir texto voluntario en social, no unlock de cartografía.

Preview ruta entre nodos conocidos, grafo personal exclusivamente, optimizationMode fewest_connections o shortest_distance, avoidKnownNul boolean. Coste arco 1 o distancia; evitar solo Nul conocidos, no garantiza seguridad desconocida. Si no compatible, indicar sin ruta y eventualmente alternativa explícitamente peligrosa, nunca selección silenciosa. Ejemplo abstracto A-B-D 2 enlaces 56 al; A-C-D 2/40 con Nul; A-E-F-D 3/33 sin Nul. No grafo a escala ni parámetros del motor. Respuesta originNodeId,destinationNodeId,optimizationMode,avoidKnownNul,totalDistanceLy,connectionCount,knownNulCount,containsUnknownSystems,steps[{connectionId,fromNodeId,toNodeId,distanceLy}]. Ejemplo 15+22+18=55 al. No reserva combustible ni viaje automático; ruta puede precisar repostaje. Algoritmos T05.

Una ruta guardada por personaje en player_saved_routes/steps, guardar/sustituir/retirar con identidad de ruta y revisión (null significa espera ausencia). Secuencia conocida válida y continua, distancias desde servidor, no aceptar distancias del navegador. Revisión e identidad evitan borrar nueva ruta con petición antigua. Desvío conserva ruta sin recálculo ni eliminación; seguir manualmente. Formato de precondiciones DELETE se concreta T04.7 (no inventar contrato definitivo). 

## 5. Viajes interestelares e internos

NAV-01: D=sum(d_i), T=D/V (s), C=D*K; máximo según hipermotor 1–3 conexiones, continuas y conocidas; origen ubicación actual, intermedios visitados personalmente, último puede ser detectado. Ejemplo 15+22+18=55 al, velocidad .2 al/s, consumo .5 u/al, duración 275 s, Astralio 27.5 u, disponible60 queda32.5 (prestaciones ilustrativas). TravelPreview: canStart,connectionCount,totalDistanceLy,durationMs,fuel{type,required,available,remaining},conditions{shipId,shipRevision,locationRevision,rulesVersion},blockingReasons. No revelar destino desconocido en preview. No viabilidad por estado es 200 canStart false; iniciar inválido error. Inicio revalida condiciones, consume combustible íntegro, movimiento, operación/subtipo/pasos, acción principal y Outbox atómicos; reconciliación anterior puede ser independiente. No cancelable, continúa offline. No endpoint complete. Resolver llegada materializa destino con versión reservada, registra descubridor/recompensa global única, conocimiento, punto entrada, libera acción, Nul si corresponde, estadísticas/misiones/eventos. Intermedios no llegada/recompensa/activación Nul, una acción indivisible.

NAV-02: distancia interna euclídea entre posiciones reales a instante inicial, T=D/V y Veltrio=D*K; origen autoritativo, destino planeta/luna por bodyId. Máximos explícitos de combustible/duración aceptados en lugar de igualdad de distancia dinámica; verificar estado/revisión/nave/reglas. Ejemplo max10u/50000ms: 9.8/49000 y 10/50000 válidos si demás condiciones, 10.2/51000 exige nueva confirmación. Sin tolerancia oculta; UX de margen explícito pendiente T09. Fijar posiciones iniciales, distancia, velocidad, consumo unitario/total, duración y fechas en internal_travels; destino sigue moviéndose sin recalcular llegada, no interceptación física. Cancelación no permitida, consumo al inicio y persistencia offline.

## 6. Exploración, recarga y rescate

Exploración preview de cuerpo presente: canStart,bodyId,durationMs,creditCost "0",blockingReasons; NAV-05 clamp radio/tasa entre mínimo y máximo. Ejemplos solo orientativos: 100km/s,5–180s; 6200km→62s, Tierra6371→63.71s, Luna1737→17.37s, Júpiter69911→180s. No revelar recursos/instalaciones ni garantizar premio global. Inicio exige cuerpo actual, no explorado, disponible; gratuita, cancelable, continúa offline. Al finalizar player_body_explorations y recompensa global única si primero; sistema 2000–4000, planeta500–1000, luna200–500 cr; natal explorado sin premio inicial. Sorteo y orden simultáneo T06/balance, no semilla cliente.

Recarga solar NAV-06: solo Veltrio, depósito <10%, 600s, planeada 10% de capacidad, entrega limitada por espacio al completar, sin convertir sobrante en mercancía. Ejemplo 6/100→16, si repostó hasta97 solo entrega3. Gratuita, cancelable sin avance, ocupa acción, continúa offline. Excepción comercial aprobada durante recarga, no repostaje desde mercancía. No selección depósito. 

Rescate ordinario NAV-07: destino natal propio derivado, duración 3600s, no combustible ni reparación. Coste, cancelabilidad, protección, condiciones de elegibilidad/prevención de abuso pendientes; endpoints reservados, no activar hasta cerrar. Por derrota automático, gratis, 3600s, casco al 10%, sin combustible, no cancelable e inmune a ataques según GDD; no endpoint público de inicio por derrota. Nombres de planetas provienen de race_homeworlds, no codificar ejemplos gráficos como catálogo.

## 7. Operaciones comunes

OperationSummary: id,type,status,startedAt,scheduledEndAt,canCancel,context tipado según dominio,revision. Ejemplo exploration pending bodyId216/name Aurora; active null si ninguna acción principal. Detail solo participante autorizado; no datos técnicos worker, reservas secretas ni identificadores ajenos. Historial narrativo futuro registro de a bordo; no listado genérico duplicado. CancelOperation: expectedRevision, I; consultar resolver por tipo, solo antes de vencimiento, empate gana finalización incluso si worker retrasado. Cancelables exploración, extracción, recarga, reparación, construcción según reglas; no viajes, combate o rescate derrota. Ordinario pendiente. Liberar reservas y perder progreso sin resultado parcial; nunca cancelar por simple GET. Reconcilia misma lógica REST/worker.

## 8. Errores, pruebas y organización

404 NODE_NOT_FOUND,SYSTEM_NOT_AVAILABLE,BODY_NOT_AVAILABLE,ROUTE_NOT_FOUND,OPERATION_NOT_FOUND (no revelar existencia); 403 RENAME_NOT_ALLOWED; 422 INVALID_ROUTE; 409 SYSTEM_NAME_UNAVAILABLE,BODY_NAME_UNAVAILABLE,SHIP_REQUIRED,SCAN_NOT_AVAILABLE,JUMP_CAPACITY_EXCEEDED,INTERMEDIATE_SYSTEM_NOT_VISITED,INSUFFICIENT_FUEL,TRAVEL_CONDITIONS_CHANGED,BODY_ALREADY_EXPLORED,PLAYER_NOT_AT_BODY,EMERGENCY_RECHARGE_NOT_AVAILABLE,RESCUE_NOT_AVAILABLE,OPERATION_ALREADY_ACTIVE,OPERATION_NOT_CANCELLABLE. Comunes T04.4.

Tests: IDs desconocidos, escaneo repetido y simultáneo, Nul detectado secreto, cartografía transferida sin cuerpo, cuerpo sin explorar, renombre preserva identidad/natal rechazo, planificación sin arcos privados, desvío, salto proximidad inválido, triple con motor doble/intermedio no visitado, equipo cambiado, órbita dinámica con máximos, viaje no cancelable/offline, primera llegada simultánea única, cancelar exploración99%, solar exacto10% rechazo y repostaje comercial limita entrega, replay inicio único, operación ajena no disponible. Reloj/RNG controlados y MariaDB real para concurrencia.

Routes/GameUniverse.php,GameExploration.php,GameNavigation.php,GameOperations.php; UniverseService,CelestialBodyService,ExplorationService,NavigationService,RoutePlanningService,RescueService,ShipFuelService,OperationService; KnownUniverseQuery, UniverseGenerator,StellarSystemGenerator,OrbitCalculator,RoutePlanner,TravelCalculator,FuelCalculator,ExplorationCalculator. Motores puros; dependencias OFW. Esquemas DetectedNode/ChartedNode/VisitedNode,KnownConnection,KnownUniverseMap,SystemDetail,CelestialBodyDetail,OrbitalParameters,VisualParameters,PlayerLocation,RoutePreview,SavedRoute,TravelPreview,FuelConsumption,OperationSummary/Detail. OpenAPI T04.7. No tablas/columnas nuevas en 5.2.

## Integración T04.5.4–6

La consulta de yacimientos devuelve bodyResourceId y resourceId; los datos naturales exactos y el intervalo de rendimiento permanecen ocultos. Las previsualizaciones de viaje y extracción pueden advertir sobre vencimiento Nul; no bloquear únicamente por duración mayor a alerta. [Economía](04-resources-economy-trade.md) · [Combate](06-combat.md).


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](../../consolidation/03-navigation-recovery.md) cierra política conceptual de los dos endpoints rescues (gratis, 3600s, no cancelable, tránsito protegido, elegibilidad acotada, no destino libre), precisión viaje, exploración y aviso de retorno. Previews 200, revalidación WRITE/I, RESCUE_NOT_AVAILABLE existente, sin fuga de stock remoto ni datos desconocidos. Motivos de elegibilidad/DTO y locks R01.6, no añadir endpoint. No cambiar precedencia ni protección de derrota.
