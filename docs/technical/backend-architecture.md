# T04.1 — Estructura de ApiVoid

**TDD 0.6.0 · 2026-12-10 · Aprobado.** Diseño, no implementación. [TDD](../technical-design.md) · [Servicios](backend-services.md) · [HTTP](http-pipeline.md) · [Contrato](api-contract.md).

## Principios

Monolito modular de OFW, un backend autoritativo y una MariaDB por entorno. REST para comandos y consultas, WS para distribución/presencia; Game Worker y tasks reutilizan servicios. No microservicios, ORM/router/DI propios, CQRS, Event Sourcing, bus de comandos o eventos complejo, un paquete Composer por dominio, repositorio genérico obligatorio ni broker adicional. Crear clases cuando tengan una responsabilidad real, no por cada tabla. Código inglés, PHP estricto, variables y parámetros snake_case, métodos camelCase, clases PascalCase, constantes UPPER_SNAKE_CASE, indentación 4 espacios, PHPDoc completo de todos los métodos; documentos castellano. Excepción explícita: propiedades DTO que representan campos JSON camelCase (T04.4). Tipar atributos, parámetros y retornos. Conservar configuración, logger, caché y convenciones del skeleton OFW. No escribir código de producción antes de T15/plan de implementación.

## Estructura raíz

```text
ApiVoid/
├── database/
│   ├── migrations/    # SQL versionado
│   ├── seeds/         # contenido oficial JSON por códigos estables
│   └── fixtures/      # datos MariaDB de prueba, nunca producción
├── docs/              # documentación de implementación
├── public/            # entrada HTTP y recursos públicos
├── src/
│   ├── Component/
│   ├── Config/
│   ├── DTO/
│   ├── Domain/
│   ├── Exception/
│   ├── Infrastructure/
│   ├── Layout/
│   ├── Middleware/
│   ├── Model/
│   ├── Routes/
│   ├── Service/
│   ├── Task/
│   └── Utils/
├── tests/
├── vendor/            # Composer, no versionar ni parchear
├── composer.json
├── composer.lock
├── phpunit.xml
├── .editorconfig
├── .gitignore
├── README.md
└── CHANGELOG.md
```

Conservar otros archivos del skeleton vigente. PSR-4 `Osumi\\OsumiFramework\\App\\` → `src/`; en ejemplos `App` abrevia ese namespace. Correspondencia exacta de mayúsculas y nombres, Windows/Linux. Servicios y modelos en subdirectorios. `src/Service` en singular, igual a OFW. No crear carpetas vacías por obligación.

## 24 dominios lógicos

| Dominio | Responsabilidad |
|---|---|
| Auth | Cuentas, autenticación, sesiones |
| Player | Personaje, perfil y preferencias |
| Race | Civilizaciones, afinidades y reputación |
| Universe | Nodos, sistemas, conexiones y cuerpos |
| Exploration | Descubrimientos y conocimiento |
| Navigation | Viajes, saltos y rescates |
| Ship | Naves, equipamiento, hangares, combustible |
| Resource | Recursos naturales y extracción |
| Inventory | Inventarios, capacidad y reservas |
| Economy | Créditos, reservas monetarias y movimientos |
| Trade | Mercados NPC, comercio directo, bazar |
| Npc | Identidad, profesiones, diálogos |
| Mission | Generación, objetivos, recompensas |
| Combat | PvP, Nul, turnos y resultados |
| Installation | Instalaciones públicas y bases privadas |
| Social | Amistades, mensajes, bloqueos y denuncias |
| Progression | Estadísticas, vestigios, logros y rankings |
| Notification | Avisos persistentes |
| Catalog | Gestión transversal de catálogos |
| Operation | Ciclo de vida temporal |
| Administration | Gestión administrativa y correcciones |
| Audit | Auditoría |
| System | Estado, supervisión y tareas |
| Realtime | Presencia, Outbox y distribución |

Realtime se añade a los 23 dominios de T01. No son aplicaciones separadas. Domain/Service/Model no tienen por qué repetir exactamente la misma agrupación.

## Modelos

`Model/{Identity,Race,Universe,Ship,Resource,Inventory,Economy,Trade,Operation,Navigation,Combat,Installation,Npc,Mission,Progression,Social,Notification,Realtime,Administration,Audit,System}/`. Identity agrupa Account, AccountSession, AccountToken, Player, PlayerPreference. Ejemplos `Ship/PlayerShip.php`, `Universe/UniverseNode.php`. Modelos representan persistencia y accesos simples, no compras, combates u operaciones multidominio. No es obligatorio un modelo para cada una de las 206 tablas (p. ej. schema_migrations puede usar SQL directo). SQL físico fuente de verdad.

Clases singular PascalCase, tablas plural snake_case. OFW 9.12.1 deriva por defecto el nombre corto de la clase en snake_case singular; se propuso mapeo explícito mediante `protected static function getTableName(): string`. **No asumir que basta**: T04.2 detectó llamadas `self::getTableName()` en OModel, por lo que se requiere prueba de todas las operaciones (buscar, contar, insertar, modificar, borrar, relaciones), antes de generar modelos. Si no funciona, estudiar una mejora general de OFW en su conversación independiente (S05/S06), no parches en vendor ni pluralizador improvisado. Probar autoload PSR-4, PK compartidas, tipos exactos, timestamps y transacciones en MariaDB real.

## Servicios y motores

`Service/<Dominio>/` con nombres inequívocos globalmente mientras OFW use clave corta de inyección. Ejemplos: NavigationService, RoutePlanningService, RescueService, ShipService, EquipmentService, HangarService, ShipRepairService, ExtractionService, ResourceService, InventoryService, InventoryReservationService, WalletService, CreditReservationService, NpcMarketService, DirectTradeService, BazaarService, CombatService, NulEncounterService, MissionService, MissionGenerationService, MissionProgressService, InstallationService, BaseService, FriendshipService, PrivateMessageService, BlockService, ReportService, StatisticsService, AchievementService, LoreService, LeaderboardService, OperationService, OperationResolverService, PresenceService, OutboxService, AdminAccountService, SanctionService, CorrectionService, BalanceService. Nombres candidatos; no obligación de una clase por tabla.

`Domain/<Dominio>/`: motores, calculadores, políticas y entradas/resultados independientes de HTTP y ORM. Candidatos UniverseGenerator, StellarSystemGenerator, OrbitCalculator, TravelCalculator, FuelCalculator, RoutePlanner, ShipStatsCalculator, EquipmentPolicy, ExtractionCalculator, CapacityCalculator, RecoveryCalculator, PriceCalculator, CommissionCalculator, CombatEngine, DamageCalculator, FleeCalculator, MissionRewardCalculator, MissionObjectiveEvaluator, ReputationCalculator, AchievementEvaluator. Referenciar identificador de cálculo en PHPDoc/tests (ej. SOC-05, plazas amistades max(0,límite−actual)). Reutilizar motores en simulaciones. No implementar aún valores pendientes.

### Convención de inyección (precisión expresa del usuario)

Tanto componentes como servicios OFW declaran un atributo privado nullable de tipo del servicio, inicializado a null, y asignan `inject(Servicio::class)` en su constructor. Cada consumidor inyecta sus dependencias directas, incluso cuando es otro servicio; no se pasan innecesariamente a través de terceros. En componentes conservar inicialización requerida por OComponent. Ejemplo conceptual (no archivo listo para ejecutar):

```php
class NpcMarketService extends OService {
    private ?WalletService $ws = null;
    private ?InventoryService $is = null;

    /**
     * Initialize the service and inject its dependencies.
     */
    public function __construct() {
        $this->ws = inject(WalletService::class);
        $this->is = inject(InventoryService::class);
    }
}
```

OFW 9.12.1 `inject()` instancia con `new $item()` y carga servicio; no resuelve automáticamente parámetros de constructor obligatorios. OService no tiene constructor que haya que llamar en ese tag; ofrece loadService, getConfig, getLog, getCacheContainer. No usar logger del propio servicio antes de loadService. No usar ciclos de inyección. Clases puras/objetos/adaptadores no OFW pueden usar constructores ordinarios. `inject()` usa nombre corto sin Service como clave: dos RepairService de namespaces distintos colisionarían; usar nombres inequívocos (ShipRepairService, InstallationRepairService si existe). OFW-S09 propone FQCN, no asumir que ya se ha publicado. Verificar en tests de autocarga/DI.

## Componentes, DTO, rutas y tareas

`Component/{Auth,Game,Admin,Public}/`; Game/Admin por dominio y una carpeta por acción: `Component/Game/Navigation/StartInternalTravel/StartInternalTravelComponent.php`, GetLocation, PlanRoute, StartInterstellarTravel, RequestRescue. Un componente por acción, delega negocio. DTO en `DTO/{Auth,Game,Admin,Common}` con Request/Response por dominio cuando proceda; resultados de motores en Domain, no ODTO. No devolver ORM crudo.

`Routes/` plano: OCore::load de v9.12.1 usa scandir y archivos PHP de primer nivel. Archivos candidatos Auth.php, Public.php, GamePlayer.php, GameUniverse.php, GameExploration.php, GameNavigation.php, GameShips.php, GameInventory.php, GameResources.php, GameTrade.php, GameCombat.php, GameInstallations.php, GameMissions.php, GameSocial.php, GameProgression.php, GameNotifications.php, AdminAuth.php, AdminPlayers.php, AdminUniverse.php, AdminCatalog.php, AdminBalance.php, AdminModeration.php, AdminOperations.php, AdminAudit.php, AdminSystem.php. Distribución a ajustar con catálogo T04.5/6. S08 propone carga recursiva; no depender de ella hasta validación. Cinco ámbitos versionados `/api/v1/{auth,game,admin/auth,admin,public}`. Versión HTTP mayor independiente del juego y versión software, cambiar solo por incompatibilidad. Una versión inicial.

`Task/` entradas CLI, delegan lógica: startGameWorker, startWebsocketServer, recoverFailedOperations, replenishDailyMarkets (reposición de recursos también mediante tarea del ciclo), generateLeaderboards, generateGameStatistics, checkDataIntegrity, cleanupExpiredSessions, cleanupTemporaryData, migrateDatabase, importGameCatalogs. Nombres orientativos, protocolo T06/14. Tareas no duplican negocio ni hacen polling indiscriminado.

## Infrastructure y Utils

`Infrastructure/{Database,Clock,Random,Realtime,Worker,Cache,Storage,Mail,Http,Logging}`: adaptadores específicos, no reemplazos de OFW. `Database/Query/<Dominio>` para lecturas especializadas justificadas. `Utils` solo utilidades genéricas sin lógica de juego (formatos, unidades, normalización general), no CombatUtils/EconomyUtils como cajón de sastre. ClockInterface/SystemClock, TestClock en tests/Support, no manipulable por cliente. Random procedural, juego y criptografía separados. Exception para errores tipados.

Dependencias: Component → DTO, Service, HTTP; Task → Service e infraestructura ejecución; Service → Model, Domain, otros servicios e interfaces de infraestructura; Domain → objetos/contratos de cálculo; Model → ORM; Infrastructure → OFW/tecnologías y contratos correspondientes. Adaptadores WS llaman identidad/presencia/suscripción, no comandos de juego. Ningún motor llama HTTP/DB; ningún modelo envía WS; ningún servicio económico decide UI. No circularidad. Lecturas pueden atravesar dominios; modificaciones por propietario de invariantes.

## Tests y docs

`tests/Unit/<Dominio>` motores/políticas, `tests/Integration/{Database,Service,API,Concurrency,Realtime}`, `tests/Fixtures` auxiliares PHP, `tests/Support`, bootstrap.php. No duplicar fixtures SQL/JSON en PHP. PHPDoc y tests con referencia a fórmula cuando corresponda. Integración real MariaDB/WS, no sustituir por SQLite. T13 detalla plan.

GDD/TDD general en Void; ApiVoid docs propias: README, development, database, tasks, testing, realtime/, decisions/ (candidatos). Las especificaciones REST únicas se mantienen en public/openapi/ (OpenAPI 3.0.3 JSON), según [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md). Enlazar documentos normativos, no duplicar fórmulas. Código, contrato y pruebas mantendrán trazabilidad. El usuario realiza commits y publicaciones.

## Fuentes y pendientes

Revisión estática de [OFW 9.12.1](https://github.com/osumionline/framework/tree/v9.12.1): OCore, OModel, OService, Tools/functions.php; ejemplo [ApiKromoak](https://github.com/igorosabel/ApiKromoak). No reutilizar código antiguo de Void. Comprobar versión real al implementar, PSR-4, inyección en CLI/FPM, mapeo plural, nombres de rutas y tareas, compatibilidad del ORM. No código, pruebas ejecutadas ni modificaciones remotas en esta fase.

## Precisión T12.1–3 — rendimiento

[T12](performance.md) mantiene monolito modular, procesos actuales y BD autoritativa. Seleccionar por patrones de acceso, proyecciones explícitas autorizadas, paginación según contrato, índices registrados y consultas parametrizadas. Usar SortDirection nativo para ordenación dinámica, whitelist de columnas. Instrumentación ligera candidata por identificador estable de consulta/servicio y duración, sin parámetros privados; 100/500ms SQL y 1000ms transacción son señales, no timeouts. Medir CPU y tiempo de pared por separado, latencias P50/P95/P99, filas examinadas y esperas. Sin ajustes globales ni carga artificial del servidor compartido. T12.4 detalle de ORM, hidratación y consultas especializadas pendiente.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.5](implementation/05-physical-schema.md) añade database/schema; [T15.6](implementation/06-cross-cutting-foundations.md) FT-01–10, estructura T04.1 `Service/Task` singular, no carpetas vacías, rutas planas, DI acordada y ORM/SQL banco previo. No nuevo framework ni dependencias. 214 tablas tras T15.4, modelos según consumidor.
