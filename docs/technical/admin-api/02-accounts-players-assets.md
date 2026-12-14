# T04.6.2 — Cuentas, personajes y consulta de patrimonio

**Aprobado · TDD v0.10.0 · 10 de diciembre de 2026.** 30 endpoints GET, ADMIN ambos roles, cualquier modo operativo, personaje conectado o no. [Índice](../admin-api.md) · [Diccionarios](../data-model.md). Consultas de inspección, no intervención; sanciones T04.6.5, correcciones T04.6.6. No reconciliar al leer, incluso operación vencida; worker continúa normalmente. Auditoría sensible obligatoria sin efectos de juego.

## Rutas y servicios

| Método | Ruta | Componente | Servicio |
|---|---|---|---|
| GET | `/admin/accounts` | GetPlayerAccountsComponent | AdminPlayerAccountQueryService |
| GET | `/admin/accounts/:accountId` | GetPlayerAccountComponent | AdminPlayerAccountQueryService |
| GET | `/admin/accounts/:accountId/sessions` | GetPlayerAccountSessionsComponent | AdminPlayerAccountQueryService |
| GET | `/admin/players` | GetAdminPlayersComponent | AdminPlayerQueryService |
| GET | `/admin/players/:playerId` | GetAdminPlayerComponent | AdminPlayerQueryService |
| GET | `/admin/players/:playerId/name-history` | GetPlayerNameHistoryComponent | AdminPlayerQueryService |
| GET | `/admin/players/:playerId/connections` | GetPlayerConnectionsComponent | AdminPresenceQueryService |
| GET | `/admin/players/:playerId/wallet` | GetAdminPlayerWalletComponent | AdminEconomyQueryService |
| GET | `/admin/players/:playerId/credit-movements` | GetAdminPlayerCreditMovementsComponent | AdminEconomyQueryService |
| GET | `/admin/players/:playerId/ships` | GetAdminPlayerShipsComponent | AdminShipQueryService |
| GET | `/admin/players/:playerId/ships/:shipId` | GetAdminPlayerShipComponent | AdminShipQueryService |
| GET | `/admin/players/:playerId/ships/:shipId/fuel-movements` | GetAdminShipFuelMovementsComponent | AdminShipQueryService |
| GET | `/admin/players/:playerId/hangar` | GetAdminPlayerHangarComponent | AdminShipQueryService |
| GET | `/admin/players/:playerId/bases` | GetAdminPlayerBasesComponent | AdminInstallationQueryService |
| GET | `/admin/players/:playerId/inventories` | GetAdminPlayerInventoriesComponent | AdminInventoryQueryService |
| GET | `/admin/players/:playerId/inventories/:inventoryId` | GetAdminPlayerInventoryComponent | AdminInventoryQueryService |
| GET | `/admin/players/:playerId/inventories/:inventoryId/movements` | GetAdminInventoryMovementsComponent | AdminInventoryQueryService |
| GET | `/admin/players/:playerId/location` | GetAdminPlayerLocationComponent | AdminUniverseQueryService |
| GET | `/admin/players/:playerId/map` | GetAdminPlayerMapComponent | AdminUniverseQueryService |
| GET | `/admin/players/:playerId/explorations` | GetAdminPlayerExplorationsComponent | AdminUniverseQueryService |
| GET | `/admin/players/:playerId/reputations` | GetAdminPlayerReputationsComponent | AdminReputationQueryService |
| GET | `/admin/players/:playerId/reputation-history` | GetAdminPlayerReputationHistoryComponent | AdminReputationQueryService |
| GET | `/admin/players/:playerId/missions` | GetAdminPlayerMissionsComponent | AdminMissionQueryService |
| GET | `/admin/players/:playerId/missions/:missionId` | GetAdminPlayerMissionComponent | AdminMissionQueryService |
| GET | `/admin/players/:playerId/statistics` | GetAdminPlayerStatisticsComponent | AdminProgressionQueryService |
| GET | `/admin/players/:playerId/collections` | GetAdminPlayerCollectionsComponent | AdminProgressionQueryService |
| GET | `/admin/players/:playerId/achievements` | GetAdminPlayerAchievementsComponent | AdminProgressionQueryService |
| GET | `/admin/players/:playerId/lore` | GetAdminPlayerLoreComponent | AdminProgressionQueryService |
| GET | `/admin/players/:playerId/activity` | GetAdminPlayerActivityComponent | AdminProgressionQueryService |
| GET | `/admin/players/:playerId/operations` | GetAdminPlayerOperationsComponent | AdminOperationQueryService |

Todas 200, proyecciones explícitas, comprobar asociación al padre en rutas anidadas. IDs internos visibles. BIGINT string, DECIMAL string, UTC ms. `observedAt` y revisiones donde proceda, lectura consistente por consulta, no snapshot abierto mientras navega por pestañas. Si otra acción altera estado entre consultas, revalidar en futura corrección.

## Cuentas e identidad

- Cuentas: filtros accountId, email exacto normalizado, status, emailVerified, hasPlayer, createdFrom/To, page/pageSize/sort. Página 30 máx100 y total; correo parcialmente oculto en listado, completo solo ficha auditada. Búsqueda email sensible auditada. Cuenta sin personaje válida. pending_verification/active/closed según diccionario; suspensión derivada sanción, no cuarto estado. Ficha: id, email, estado, fechas verificación/creación/último acceso, activeSessionCount, player nullable (id/name/raceId/avatarId), accessRestrictions. Sin email_normalized, contraseñas, hashes, tokens. Sesiones: creación/último uso/vencimiento/revocación y motivo, dispositivo orientativo, no presencia ni renovación automática; retención T11, revocar por acciones separadas.
- Personajes: playerId, accountId, search coincidencia parcial normalizada mínimo3 (ID exacto sin mínimo), raceId, connected, systemId/bodyId última ubicación confirmada, operationType, sanctionType, createdFrom/To, página/total/sort. Tránsito diferenciado de presencia física. Medir índice especializado T12. Ficha cabecera identidad, civilización/avatar, cuenta, creación, restricciones, presencia, ubicación, nave activa, operación principal, resúmenes patrimoniales y misiones; pestañas cargan detalle por dominio. No formulario general de edición. Nombre público 6–32 tras trim, espacios interiores, no emojis; corregir referencia antigua 3–32 en diccionario; normalización T11. Historial player_name_history: nombres anterior/nuevo, fechas, origen, auditoría si administrativo. Conexiones: player_connections/presence/session/service_instances, tiempos de confirmación REST/WS, vencimientos, última transición y cierre; al menos una instancia conjunta válida = conectado; no secretos ni renovación por inspección.

## Patrimonio

- Wallet: balance, reservedCredits, availableCredits, reservas id/estado/cantidad/fechas/origen, revision, observedAt. Disponible diagnóstico = saldo − reservas vigentes, mostrar incluso negativo como anomalía (no ocultar con clamp). No reparación automática. Credit-movements une cabecera/líneas, saldo anterior/delta/posterior, referencias; filtros movementType, from/to, operationId, correlationKey, direction, cursor/limit. No editar/borrar, correcciones compensatorias; detalle global movimiento T04.6.6.
- Ships: owned/sold/all, derivar active/stored/sold de sold_at y selección, no campo redundante. Vendidas conservan identidad, no ocupan plaza ni reactivación; no confundir recálculo de prestaciones vigentes con histórico. Ficha: modelo/fabricante/clase, diez componentes, stats base/efectivas, modificadores, casco/escudo y referencia temporal, depósitos/reservas/disponible, configuración combate, inventario/revisión/versión; ShipStatsCalculator común, separar snapshot de combate. Fuel-movements: ship_fuel_movements, tipo combustible/operación/fechas, anterior/delta/posterior, reserva distinta de consumo. Extracción no consume combustible (corrección de ejemplo previo).
- Hangar: nivel, capacidad naves (activa incluida), almacén, ampliaciones históricas; no edición directa. Bases activas/desmanteladas, filtro, plazas comprometidas por obras, ubicación/nombre/nivel/fecha/inventario/obra. No revelar al juego. Inventories: bodegas, hangar, bases, cerrados incluidos por filtro; custodia bazar por separado con referencias a publicaciones/recogidas, detalle T04.6.6; no inventario general de personaje. Detail: mercancía disponible, reservada física, carga de misión, capacidad futura reservada, origen de cada reserva, capacidad y ocupación. Comprometido=ocupación física+capacidad reservada; mercancía reservada ya ocupa, no sumar dos veces. Exceso por rebalanceo permitido, conservar bienes/compromisos y permitir salida; distinguir de corrupción. Administrador ve cantidad de extracción sorteada, reserva natural y de capacidad antes de terminar; DTO juego no. Movements: inventory_movements/lines, filtros mercancía/tipo/dirección/fechas/operación, origen/destino/motivo/cantidad; unidades fungibles, sin número de serie.

## Universo y reputación

- Location: origen confirmado, inTransit/isLocallyPresent, operationId/type/startedAt/scheduledEndAt, destino body/system o node aún no materializado, no inventar sistema. Ruta guardada distinta de viaje contratado. Map: conocimiento personal, autoría, procedencia, niveles, límites espaciales; superponer mapa global T04.6.3, nunca materializar ni conceder. Explorations: sistemas/cuerpos/instalaciones conocidos y fechas/procedencia, distinguir natal concedido de personal; no incrementar contadores por consulta. Reputations: por seis razas, personal/afinidad/efectiva (clamp −100..100) y denominación, revisión; motor compartido, números solo admin. History: player_reputation_history, anterior, solicitado, aplicado, posterior, operación/corrección y límites, cero cuando política exige registro. No setter arbitrario.

## Misiones y progresión

- Missions: ordinarias/iniciación/especiales, incluidas ofertas ya generadas no aceptadas; filtros modalidad/categoría/dificultad/centro/estado/ciclo/fechas, sin generar al leer. Detail: condiciones contractuales, objetivos, contribuciones idempotentes paginadas cuando extensas, recompensas/reputación/caducidad/carga vinculada; dinámicos suministro según existencias autorizadas, no progreso ficticio. No conceder/reevaluar recompensa al consultar.
- Statistics: agrupaciones T04.5.8, contadores y récords persistidos, referencias/revisiones y anomalías detectables; no recalcular todo. Collections: modelos nave, recursos extraídos, componentes instalados (histórico), tipo y paginación; ampliaciones no alteran conjuntos de logros originales. Achievements: definición/condiciones, concesión/fecha, retroactiva/evidencia, revocación, progreso y destacado; no retirar legítimo tras gastar saldo. Lore: vestigios descubiertos, fecha, extracción, unicidad; sin nuevo sorteo; textos catálogo editorial. Activity: filtros categoría/tipo/fechas/origen, acceder solo a histórico realmente conservado y autorizado, no prometer recuperaciones de datos borrados. Operations: propias y como participante (PvP defensor incluido), tipo/estado persistido y temporal derivado, fechas/intentos/incidencia; detalle T04.6.6, sin finalizar al consultar.

## Privacidad, paginación, auditoría

Listados/panel: registro técnico ordinario, datos privados individuales (incluido correo exacto): auditoría de acceso en admin_audit_events; evidencia de denuncia: acceso protegido obligatorio según moderación. Registrar actor, entidad/sección y momento, no duplicar contenido ni exigir motivo redactado por pestaña; si falla auditoría protegida, no devolver datos. Nunca hashes, tokens, secretos, suplantación ni explorador general de mensajes privados; únicamente evidencia autorizada. Página+total para cuentas/personajes; patrimoniales según volumen; históricos cursor, 30/100, sort enum y desempate, sin SQL arbitrario. No introducir tablas/columnas/fórmulas.

Routes AdminPlayerAccounts, AdminPlayers, AdminPlayerAssets, AdminPlayerProgression. Servicios según tabla, motores de negocio compartidos y proyecciones distintas, ORM/SQL específico. Esquemas AdminPlayerAccountSummary/Detail, AdminPlayerSession, AdminPlayerSummary/Detail, AdminPlayerConnection, AdminWalletDetail, AdminCreditMovement, AdminOwnedShipDetail, AdminFuelMovement, AdminHangarDetail, AdminBaseSummary, AdminInventoryDetail, AdminPlayerMap, AdminReputationDetail, AdminMissionDetail, AdminAchievementDetail, AdminOperationSummary. Errores candidatos ADMIN_PLAYER_NOT_FOUND/ADMIN_PLAYER_ACCOUNT_NOT_FOUND/ADMIN_SHIP_NOT_FOUND/ADMIN_INVENTORY_NOT_FOUND/ADMIN_MISSION_NOT_FOUND 404; ADMIN_INVALID_FILTER/ADMIN_INVALID_SORT/ADMIN_INVALID_DATE_RANGE 422; ADMIN_PROTECTED_ACCESS_FAILED 503. Anomalía puede devolverse 200 con advertencia. Tests: cuenta sin personaje/cerrada/suspendida, privacidad/roles, cambios nombre, conexión parcial, asociación IDs, vendidas/cerrados, exceso capacidad, extracción oculta solo admin, mapas sin efectos, cálculos, contribuciones duplicadas, logros históricos, no nuevos vestigios, operación vencida sin resolver, auditoría fallida, no secretos/mensajes y consistencia concurrente. Sin ejecución ni benchmarks; retención T11, índices T12, reconstrucción T04.6.6/T06.

## Cierre T11.11–12
Inspecciones autorizadas deben contemplar referencias históricas de cuentas cerradas (email y hash retirados, nunca hash en DTO) y personajes retirados, sin reactivar ni otorgar acceso jugable. Patrimonio activo/retirado separado, no confiscación automática. Proyecciones minimizadas y acceso auditado, datos legalmente bloqueados fuera de API ordinaria. DTO nullable y filtros exactos a validar T13, sin rutas nuevas.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

GET /admin/accounts/:accountId (existente) amplía AdminPlayerAccountDetail con estado contractual e historial mínimo (versión, idioma, fecha, huella cuando necesaria para evidencia) según [T15.4](../implementation/04-legal-terms.md). Permisos/minimización/auditoría, no aceptar por jugador ni editar historial. 168 REST admin sin cambio, 379 total. No implementación.
