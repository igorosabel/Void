# T04.2 — Servicios, motores y persistencia

**TDD 0.6.0 · 2026-12-10 · Aprobado.** [Arquitectura backend](backend-architecture.md) · [Integridad T03](schema-integrity.md) · [Fórmulas](calculation-rules.md). Diseño no implementación; nombres de clases/métodos candidatos.

## Servicios y responsabilidades

Seis responsabilidades posibles, no obligatorias en cada dominio: coordinador de acción completa (NpcMarketService), servicio de dominio (WalletService), motor (CombatEngine), calculador (FuelCalculator), política (EquipmentPolicy), consulta especializada (KnownUniverseQuery). Servicios OFW extienden OService; inyección según convención expresa del usuario (atributo privado nullable null, inject en constructor propio, cada consumidor sus dependencias directas). Motores y objetos puros no necesitan OService ni contenedor. Sin ciclos de inyección. Servicios reutilizados por PHP-FPM, worker y WS **sin estado mutable del jugador**: no guardar entidades ORM, actor, sesión, nave, saldo, transacción ni operación en propiedades entre ejecuciones. Solo dependencias, configuración técnica estable y cachés controladas. Pasar datos/contextos explícitamente.

Cada dominio posee sus mutaciones; lecturas cruzadas permitidas. No modificar saldo desde Combat/Mission/Bazaar directamente. WalletService controla player_wallets, credit_movements, credit_movement_lines, coordinado con CreditReservationService. Métodos candidatos getBalance, getAvailableBalance, issueCredits, burnCredits, transferCredits, settleReservedCredits. No setBalance de negocio. Causas autorizadas y libro económico; compensaciones auditadas, no borrar movimientos. Inventario/mercancías y reservas → InventoryService/InventoryReservationService; combustible → ShipFuelService; naves/equipo → Ship; ubicación → Navigation; reputación → ReputationService; ciclo operaciones → OperationService; estadísticas → StatisticsService; logros → AchievementService; notificaciones → NotificationService; eventos → OutboxService. Todos preservan invariantes T03.

Saldo disponible = saldo total − reservas activas; max(0, ...) para representación defensiva, sin ocultar inconsistencia real de reservas > saldo, que genera incidencia. Compra ordinaria solo si importe positivo ≤ disponible. Ejemplo 25.000−8.000=17.000 disponibles; pago 12.000 → total 13.000, reserva 8.000, disponible 5.000. Liquidación de reserva sigue su procedimiento propio. Regla única para todos los dominios. No nuevos valores de equilibrio.

Consultas especializadas `Infrastructure/Database/Query/{Universe,Ship,Social,Administration}` (KnownUniverseQuery, ActiveShipQuery, ConversationListQuery, PlayerOverviewQuery). JOIN/proyecciones tipadas para evitar N+1, autorizadas por servicio, sin exponer ORM crudo. No CQRS ni modelo persistente duplicado.

## Coordinación transaccional

Revisión estática OFW 9.12.1: [ODB](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/ODB.php), [ODBContainer](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/ODBContainer.php), OModel; ODB::getInstance devuelve PDO, contenedor reutiliza conexiones por configuración y ORM usa esa API. Puede permitir ORM+SQL en misma transacción; **probar identidad de conexión y rollback real antes de confiar**. No añadir ORM propio.

`Infrastructure/Database/TransactionManager.php` y `TransactionContext.php`: frontera única por acción, conexión compartida, commit/rollback y propagación de errores. Contexto candidato: PDO, correlación, instante de referencia y datos mínimos de ejecución. No persistir contexto entre ejecuciones. Un coordinador es dueño de confirmación, colaboradores participan sin abrir/confirmar transacción independiente; no savepoints automáticos salvo necesidad posterior. Verificar que los caminos ORM usan misma conexión y no reconectan silenciosamente. El diseño API concreto depende de versión OFW real. Mantener coordinación lo bastante genérica para evaluar eventual incorporación a OFW (S04), sin reglas del juego.

Ejemplo compra: revalidar stock, plaza de hangar, saldo; cobrar mediante WalletService, crear nave y bodega, modificar stock, estadísticas y Outbox en una transacción. Orden ilustrativo, no orden global de locks (T06). Si falla cualquier paso antes de commit, no quedan cambios. Ejemplo 80.000 cr, dos naves, precio 50.000: éxito 30.000 cr/3 naves/1 movimiento/nueva bodega; fallo en inventario o Outbox: 80.000 cr/2 naves/0 movimientos/nueva bodega no creada. Auditoría/notificaciones/efectos obligatorios también en misma transacción.

| Situación | Tratamiento |
|---|---|
| Rechazo de negocio (saldo, capacidad, compatibilidad) | No retry técnico |
| Deadlock | Reintento completo controlado, recargar estado y validar |
| Conexión perdida antes de commit | Recuperación segura según estado conocido |
| Commit de resultado desconocido | Verificar idempotencia persistente, no asumir rollback |
| Operación temporal recuperable | Política T06/worker |

No reutilizar modelos cargados antes de rollback. Sin reintentar indiscriminadamente excepciones. Número/esperas para conflictos de transacción T06; no confundir con cinco reintentos automáticos de resolución temporal T01/T03. No efectos externos en callback reintentable. Envío WS después de commit vía Outbox; correo después de commit, diseño persistencia/reintentos T11. Diagnóstico técnico según naturaleza y sin exponer secretos. No mantener transacción esperando red.

## Motores puros

Entradas/resultados tipados, inmutables/readonly cuando aporte valor, sin ODTO ni ORM. Ejemplo ShipStatsCalculator recibe modelo, componentes, modificadores raciales y reglas; devuelve prestaciones (pulso, salto, consumo, carga, extracción, ataque, escudo, reducción). No accede a MariaDB, sesión ni WS. Ejemplo Combat/{CombatEngine,DamageCalculator,FleeCalculator,CombatantStats,CombatRoundInput,CombatRoundResult,DamageInput,DamageResult}; DamageResult campos shield_damage, hull_damage, remaining_shield, remaining_hull, is_defeated. Nombres ilustrativos, reglas exactas en T03 y GDD. No una clase por fórmula; PHPDoc/test enlaza identificador de catálogo. Los calculadores no inventan parámetros de equilibrio pendientes.

Créditos/unidades enteros exactos; coeficientes económicos y combustible DECIMAL exacto (BCMath donde necesario), daño/escudos según escala/redondeo definitivo; coordenadas interestelares enteras, geometría DOUBLE/trigonometría con tolerancias, duraciones ms enteras. No usar BCMath indiscriminadamente ni float en dinero. Redondear según regla, no cada producto intermedio: 45 × 1,15 × 1,20 = 62,10 → ceil=63 cr (ejemplo sin modificador diplomático/racial, ECO correspondiente). Evitar overflow intermedio. T05/T06/T13 consolidan precisión pendiente.

ClockInterface/SystemClock UTC, DateTimeImmutable e intervalos enteros ms. Instante de referencia por ejecución, revalidar vencimientos sensibles después de adquirir locks cuando proceda; no hora cliente ni hora obsoleta. Reloj monotónico para duración técnica, no fecha persistida. TestClock en tests/Support. RNG procedural reproducible por semilla y versión, azar de juego impredecible para cliente, RNG criptográfico separado para credenciales. Mantener resultados aleatorios comprometidos entre intentos (extracción reservó 38, no volver a sortear 25); diseño de tiradas no comprometidas y reintentos T06. Simulaciones con mismos motores y entradas/semillas controladas. Ejemplo ilustrativo esperanza N×p de tiradas favorables de vestigio: 1.000×0,01=10, no número garantizado de vestigios distintos ni aplicación del límite por personaje. Fórmula matemática de ejemplo, no regla nueva de recompensa. T13 combate, especialización, consumo, economía, universo y misiones.

## Persistencia híbrida

ORM para recuperar/crear/actualizar modelos sencillos, catálogos y relaciones ordinarias; SQL parametrizado para SELECT FOR UPDATE, agregados, vencimientos, actualizaciones atómicas, proyecciones complejas, migraciones. Mismo PDO, no ORMs paralelos. T03 tipos/PK/timestamps/comentarios; mapeo plural requiere verificar `self::getTableName()` y restantes llamadas antes de generar modelos. Actualización atómica cuando apropiada: 1000+30+45=1075, lectura/guardado concurrente ingenuo puede dar 1045 o 1030. Para saldos/reservas/carga, incrementos solos no bastan: invariantes y movimientos en transacción. Orden de locks T06.

## Comunicación interna y efectos

Evitar dependencia circular CombatService ↔ MissionService. Separar MissionProgressService para evaluar contribuciones a partir del resultado sin volver a ejecutar combate; consultas de lectura compartidas cuando necesarias. Coordinación explícita de efectos mediante objetos tipados internos (ExtractionCompleted, BodyExplored, CombatCompleted, ShipPurchased, MissionCompleted, BaseConstructed). Sin bus de listeners automático inicial. Extracción: resultado → StatisticsService, MissionProgressService, LoreService, AchievementService → avisos y Outbox, efectos obligatorios antes de commit. Evitar duplicar contribuciones y recursión de eventos. Los eventos internos no equivalen a eventos WS; seleccionar payload por audiencia/autorización, no enviar resultado oculto. Outbox atómico, distribución posterior, REST resync. Mail y otras comunicaciones externas no dentro de transacción; política T11. No notificar efectos no confirmados.

## Game Worker

`Infrastructure/Worker/{GameWorker,WorkProviderInterface,OperationWorkProvider,BazaarWorkProvider,MissionWorkProvider,NulEncounterWorkProvider}`; añadir proveedor de vencimientos sociales donde proceda según T03/T06. `Service/Operation/{OperationService,OperationResolverService,OperationResolverInterface,Resolver/…}`. Registro explícito enum tipo→resolutor: internal_travel→InternalTravelResolver; interstellar_travel→InterstellarTravelResolver; exploration→ExplorationResolver; extraction→ExtractionResolver; repair→RepairResolver; construction→ConstructionResolver; rescue→RescueResolver; combat→CombatResolver; demás subtipos según catálogo T03. No almacenar nombres PHP ejecutables en MariaDB. WorkProvider para entidades con vencimiento que no son operations, no duplicar filas. Worker busca vencimientos, reclama y delega; no reglas de negocio propias. REST bajo demanda usa mismo resolutor. Reconciliación previa puede confirmar transacción independiente de nueva petición para no revertir efectos ya debidos si se rechaza nueva acción. T06 define orden causal, prioridad, leases, reclamación, reintentos, cancelación, tiempos efectivos/reales y recuperación; 5 s inicial configurable no definitivo para turnos 3 s. No duplicar operación por proceso.

## Idempotencia y errores

Tres niveles: HTTP idempotency_requests (cuenta, acción, clave y huella), identidad/estado/reclamación y pasos temporales, unicidad de efectos (movimientos, resultado combate, contribuciones, etc.). Ejemplo compra de 50.000 desde 80.000 confirmada pero respuesta perdida: mismo identificador recupera resultado, 30.000 cr y una adquisición, no nuevo cobro. Verificar identidad y autorización actuales antes de replay; no reevaluar primero precondiciones mutables que acción original ya alteró; no devolver información ya no autorizada. Efectos y confirmación de clave atómicos. Retención/contrato en api-contract.md, T06/T11. 

Excepciones candidatas BusinessRuleException, ValidationException, AuthorizationException, EntityNotFoundException, ConcurrencyException, PersistenceException, InvariantViolationException. Códigos funcionales tipados, parámetros autorizados, no clase por error. Servicios/motores no conocen HTTP ni traducción. Adaptador HTTP mapea, worker clasifica retry/revisión, CLI código de salida. Políticas de compatibilidad pueden devolver resultado negativo tipado sin lanzar excepción por caso esperado. No filtrar consultas, secretos o trazas.

## Pruebas y pendientes

Autocarga/DI subdirectorios, nombre plural en todos métodos ORM, ORM+SQL rollback conjunto y mismo PDO, colaboradores sin commit independiente, fallo último paso de compra, dos incrementos concurrentes, servicios reutilizados sin contaminación, reloj simulado, RNG determinista, cantidad reservada invariable, petición repetida sin duplicado, REST+worker carrera con una resolución, rollback sin Outbox. Pruebas reales MariaDB y WS donde proceda; no ejecutadas durante diseño. 206 tablas existentes suficientes para propuesta, no nuevas tablas. No código ni commits. S08/S09 y detalle mapeo plural se consolidan en ofw-suggestions.md.

## Precisión técnica T06.1–5 (v0.17.0)

[T06.1–5](action-engine.md) consolida ClockInterface, coordinadores, registro de resolutores, separación claim/resolución, WorkItem, polling adaptativo y prioridades. TransactionManager/Context y LockPlan, LockManager y CausalReconciliationService orientativos. READ COMMITTED, mismo PDO ORM/SQL, rollback completo y verificación de COMMIT incierto. Reintentos por paso y reglas HTTP en [T06.5](action-engine/05-claims-idempotency.md). No nuevas dependencias ni código.

## Precisión técnica T06.6–7C (v0.18.0)

[T06.6](action-engine/06-reservations.md) define servicios especializados de reservas y coordinación por TransactionContext/LockPlan. [T06.7A–C](action-engine.md) separa CombatEngine puro, admisión, snapshot, protección, reputación, encuentros y query; mismos resolutores REST/worker/admin. Nombres orientativos. Proyecciones privadas, RNG histórico pendiente. No código ni nuevas dependencias.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.8–10](action-engine.md): DailyCycleService, ScheduledTaskService, ResourceResetService, MarketResetService, MissionExpirationService, MissionDailyCatalogService, BazaarExpirationService, DirectTradeExpirationService, LeaderboardService; nombres orientativos, compartir resolutores entre task/REST/worker, EventResolutionService con registro cerrado y lease; RNG privado v1 independiente del procedural. Sin nuevos paquetes ni código.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.1–5](realtime.md): PresenceService, SubscriptionService, RealtimeAuthorizationService, EventAudienceService, OutboxService, OutboxDispatchService; adaptador estrecho RealtimeTransportInterface/OfwWebsocketTransport. No red dentro de negocio, no dependencia de APIs futuras; nombres orientativos.

## T11.4–6 — Responsabilidades de seguridad

Candidatos Security/SessionCredentialService, SessionCookieService, SessionPolicyService, AccountSessionService, AdminSessionService, TotpService, AdminMfaService, AdminRecoveryCodeService, AdminReauthenticationService, WebsocketTicketService, ConnectionProofService; Realtime/WebsocketAuthenticationService, PresenceService, ChannelAuthorizationService, EventAudienceService, RealtimeDeliveryService. Reutilizar servicios ya diseñados, nombres no definitivos, OConfig y DI, no duplicar lógica, no mezclar ámbitos. Tareas initializeAdministrator y recoverAdministrator CLI. [T11](security.md). Locks T06, autorización T11.7, claves T11.9; no implementación.

## Precisiones T11.7–9 (v0.33.0)

Candidatos Security/AccessPolicyService, EntityOwnershipService, AccountScopePolicy, AdminAccessPolicy, SecureRandomService, SecretEncodingService, CryptographicKeyService, AuthenticatedEncryptionService; reutilizar servicios de dominio, no duplicar motores. Middleware AdminRecentAuthenticationMiddleware (15 candidatos totales). Contexto interno explícito para worker/CLI/WS, sin cuenta humana ficticia. `SortDirection` PHP8.6; listas cerradas de campos de SQL. Validación original antes de coerción y autorización transaccional. UniverseRng y GameRng contratos T05/T06; no RNG determinista inyectable en generación de credenciales de producción. [Seguridad](security.md).


## Cierre T11.10–12 (v0.34.0)
Reutilizar RateLimitMiddleware existente; servicios candidatos RateLimitService, RateLimitPolicyRegistry, RateLimitSubjectService, AuthenticationThrottleService, AccountClosureService, PersonalDataMinimizationService, RetentionPolicyService, SecurityLogSanitizer. Cuota atómica independiente de negocio, no locks durante Argon2id, política por ruta; sesión esperada no secreto. CleanupTechnicalData y CleanupPersonalData por lotes, dependencias/retención, privilegio mantenimiento separado. Cierre/revocación atómicos y liquidación persistente; resolutores históricos autorizados pueden leer deleted_at sin reactivar. Retired admin procedimiento excepcional, no endpoint. [T11](security.md).

## Precisión T12.4–6 — v0.36.0

[REST](performance/04-rest-performance.md): ORM nativo para entidad simple, proyecciones SQL PDO especializadas y agrupación (lote candidato100 IDs), sin repositorio genérico obligatorio. Misma conexión y transacción, validar rollback e identidad. OModel where/all cachean filas y rehidratan, riesgo de obsolescencia y crecimiento; OFW-S15 desactivar resultados, mantener metadatos; lecturas autoritativas SQL hasta mejora validada. S16 instrumentación opcional PDO, conteo y duración saneados, indicar cobertura parcial mientras no cubra ORM/PDO. [Caché](performance/05-cache-strategies.md): VersionedCacheService y CacheMetricsService candidatos en Services/Infrastructure/Cache; versiones inmutables, límites/LRU, barrera global T06, estado mutable no cacheado como autoridad; OCache sólo regenerables. S17 no bloquea. [Worker](performance/06-game-worker-performance.md): reutilizar WorkScheduler/WorkProviderInterface/WorkItem/WorkResolverRegistry, AdaptiveWaitPolicy/WorkerMetricsService candidatos, refresh250ms entre resoluciones bajo carga, un proceso secuencial, no nueva cola. No datos de jugador retenidos en servicios.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[FT-01–10](implementation/06-cross-cutting-foundations.md) organizan fundamentos incrementales: OConfig, ODB/TransactionManager/Context/LockPlan, HTTP estricto, seguridad/T15.4, Clock/RNG, idempotencia, worker/scheduler, WS/Outbox, Angular y diagnóstico. AccountTermsService nuevo candidato; no implementación ni nuevos registros de sugerencias. Resolver precisión antes de consumidor, conservar pendientes T05–T14/R01.
