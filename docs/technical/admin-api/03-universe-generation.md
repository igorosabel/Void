# T04.6.3 — Universo, cartografía y generación procedural

**Aprobado · TDD v0.10.0 · 10 de diciembre de 2026.** 24 endpoints, 21 GET, 1 POST de simulación, 2 PUT auditados. [Índice](../admin-api.md) · [Universo](../../universe.md) · [Cuerpos](../../celestial-bodies.md) · [Diccionario 3](../data-model/03-universe.md). Perspectiva global materializada y red reservada, distinta de conocimiento individual T04.6.2. Nunca crecer al consultar.

## Catálogo

| Método | Ruta | Componente | Acceso |
|---|---|---|---|
| GET | `/admin/universe/map` | GetAdminUniverseMapComponent | ADMIN |
| GET | `/admin/universe/nodes` | GetAdminUniverseNodesComponent | ADMIN |
| GET | `/admin/universe/nodes/:nodeId` | GetAdminUniverseNodeComponent | ADMIN |
| GET | `/admin/universe/connections` | GetAdminUniverseConnectionsComponent | ADMIN |
| GET | `/admin/universe/connections/:connectionId` | GetAdminUniverseConnectionComponent | ADMIN |
| GET | `/admin/universe/systems` | GetAdminSystemsComponent | ADMIN |
| GET | `/admin/universe/systems/:systemId` | GetAdminSystemComponent | ADMIN |
| GET | `/admin/universe/systems/:systemId/stellar-objects` | GetAdminStellarObjectsComponent | ADMIN |
| GET | `/admin/universe/systems/:systemId/bodies` | GetAdminSystemBodiesComponent | ADMIN |
| GET | `/admin/universe/bodies/:bodyId` | GetAdminCelestialBodyComponent | ADMIN |
| GET | `/admin/universe/bodies/:bodyId/explorations` | GetAdminBodyExplorationsComponent | ADMIN |
| GET | `/admin/universe/bodies/:bodyId/resources` | GetAdminBodyResourcesComponent | ADMIN |
| GET | `/admin/universe/resources/:bodyResourceId` | GetAdminBodyResourceComponent | ADMIN |
| GET | `/admin/universe/resources/:bodyResourceId/reservations` | GetAdminBodyResourceReservationsComponent | ADMIN |
| GET | `/admin/universe/installations` | GetAdminPublicInstallationsComponent | ADMIN |
| GET | `/admin/universe/installations/:installationId` | GetAdminPublicInstallationComponent | ADMIN |
| GET | `/admin/universe/npcs` | GetAdminNpcsComponent | ADMIN |
| GET | `/admin/universe/npcs/:npcId` | GetAdminNpcComponent | ADMIN |
| PUT | `/admin/universe/systems/:systemId/name` | AdminRenameSystemComponent | AWRITE + reauth reciente |
| PUT | `/admin/universe/bodies/:bodyId/name` | AdminRenameCelestialBodyComponent | AWRITE + reauth reciente |
| GET | `/admin/universe/generation-versions` | GetGenerationVersionsComponent | ADMIN |
| GET | `/admin/universe/generation-versions/:versionId` | GetGenerationVersionComponent | ADMIN |
| GET | `/admin/universe/generation-status` | GetGenerationStatusComponent | ADMIN |
| POST | `/admin/universe/generation-simulations` | SimulateUniverseGenerationComponent | ADMIN |

GET 200; renombrados 200, clave idempotente obligatoria y revisión/motivo; simulación 200 sin efectos jugables. Ambos roles, tres modos; límites de simulación. Consultas de estructura registro técnico, datos de personajes y patrimonio/compromisos individuales auditoría sensible. Nunca enviar datos reservados a Void.

## Mapa y topología

Map: minX/maxX/minY/maxY BIGINT string incluso negativos, includeReservedNodes, includeReservedConnections, systemType, raceId, generationVersionId. Capas natal/ordinario/santuario/Nul (dificultad), reservados, conexiones establecidas/reservadas, frontera de expansión y nombres. Sin polígonos rígidos de pertenencia racial. Límites y división espacial T12; indicar límite alcanzado, no truncar como si vacío; no materializar rectángulo. Nodes: lista/ficha, filtros de estado, versión, ámbito; posición inexistente sin fila, reservado `universe_nodes` con coordenadas/semilla/versión asignada, materializado `star_systems` PK/FK igual a nodo. Respuesta id/code/x/y/materializationState/generationVersionId/targetDegree nullable/establishedConnections/reservedConnections/connectionsResolved/system nullable. Sin exponer semilla procedural privada ni contenido futuro como hecho. La semilla visual es distinta. Connections: extremos canónicos, bidireccional una fila, estado reservado/establecido y fechas, distancia UNI-01 euclídea. Contar ambos estados para grado, hueco libre no garantiza destino viable ni expansión. Detectar duplicidad/distancia/separación/grado, nunca editar topología arbitrariamente. Expansión indefinida/unión regiones, compatibilidad de versiones T05.

## Sistemas y cuerpos

Sistemas materializados solamente. Filtros systemId/search nombre o código/systemType/raceId/nulDifficulty/discovererPlayerId/generationVersionId/discoveredFrom/To/page/pageSize/sort. Ficha: identidad/nombre/código, tipo/afiliación/dificultad, primer descubridor/fecha, versión/revisión, recuento objetos/planetas/lunas/instalaciones, conexiones y referencias a fichas relacionadas; personajes por `/admin/players` con distinción tránsito. Seis natales Sol/Tierra, Axiom/Nexum, Kharos/Varkara, Thalassa/Neridia, Aetheris/Elyria, Litharis/Krysal; 7 objetos estelares, 38 planetas, 54 lunas (92 cuerpos). Sol (0,0), otros cinco coordenadas T05. Los seis planetas natales preexplorados. Recuentos de diseño no datos desplegados.

Stellar-objects: tipos, dimensiones/temperatura de referencia cuando proceda, visual seed/version/parámetros; no visitables, no recursos ni daño directo. Distribución nominal 1/2/3 objetos 75/20/5 %. Bodies: jerarquía planeta/luna, filtros categoría/tipo/padre/exploración/instalación; misma pertenencia de luna al sistema, sin lunas de lunas. Detail: radio, gravedad, temperatura, presión, agua/radiación/toxicidad cuando proceda, atmósfera, órbita y parámetros visuales persistidos, primer explorador/fecha y referencias a recursos/instalaciones/bases. No regenerar. OrbitCalculator UNI-07: fase en tiempo dado, previsualizar sin cambiar reloj, sin escrituras por segundo. Explorar: perspectiva inversa, paginación cursor, personaje/fecha/operación/procedencia; natal concedido vs personal, no premios ni conocimiento por consulta. Primer explorador distinto de descubridor sistema.

## Recursos, instalaciones y NPC

Recursos por cuerpo y detalle: tipo/rareza/abundancia/reserva máxima/restante/comprometida/disponible, last_reset_date y diagnóstico vencido. RES-01/04, reset03 preserva reservas en curso; no reset al consultar. Si comprometido>restante, señalar inconsistencia, no ocultar con clamp. Atmósfera `body_atmospheric_components` no equivale a `body_resources`, porcentaje no multiplica directamente extracción. Reservas: id/operationId/playerId derivado/quantity/status/createdAt/resolvedAt, filtros estado/personaje/operación/fechas; vínculo natural y bodega por operation_id, no tabla puente. Cantidades exactas privadas de admin.

Instalaciones públicas: listado filtros tipo/sistema/cuerpo/raza/categoría taller/generación; ficha ubicación, arquitectura y afiliación diferenciadas, NPC/servicios/referencia comercial. Solo sólidos, no Nul, bazar propio natal, hasta cinco tipos distintos procedural, públicas no propiedad de jugadores. Bases privadas T04.6.2. Stock/transacciones T04.6.6; catálogo T04.6.4. NPC: lista/ficha con identidad/nombre, instalación, rol, civilización, retrato, personalidad, procedural/editorial y revisión; duplicidad de nombre permitida, cambiar pool no cambia NPC ya creado. Comprobar profesión/instalación/retrato compatibles, informador natal obligatorio, ausencia procedural puede ser válida. No CRUD de instancias.

## Renombrado y límites de intervención

PUT `{name,expectedRevision,reason}`, idempotencia obligatoria, AdminUniverseMutationService reutiliza validadores de UniverseService/CelestialBodyService. 100 caracteres máximo, nombres sistema únicos global, cuerpos únicos dentro de sistema, patrones automáticos reservados, código original/autoría/derechos/coordenadas/estructura/visuales inmutables, no renombrado en cascada. Sistemas y cuerpos natales protegidos ante renombrado ordinario; correcciones editoriales excepcionales con procedimiento controlado. Auditoría anterior/posterior y Outbox en misma transacción; no transferir derechos descubridor, nuevas infracciones vía moderación, no prohibición automática. Sin endpoints para crear/eliminar sistema, cambiar coordenadas, agregar/quitar conexiones, cambiar tipo/afiliación, CRUD de cuerpos/recursos/instalaciones. Correcciones técnicas justificadas T04.6.6. Cambio orbital excepcional mantiene fase vigente y nueva época; viajes contratados conservan tiempos/consumos/destinos, no retroactividad.

## Versionado procedural

`game_rule_versions` equilibrio vs `universe_generation_versions` algoritmo y parámetros completos inmutables. Cambio ajeno al generador no crea versión procedural. Nueva versión asignada al reservar nuevo nodo; reserva antigua mantiene asignada, materializado no se regenera. Conservar código de algoritmo compatible mientras necesario, no sustitución silenciosa; cruce versiones T05. Generation-version detail: id/rulesVersionId/algorithmCode/algorithmVersion/isActive/publishedAt/publishedByAdminId/configurationSnapshot/digest/usage counts reservados/materializados. Digest no reproduce sin parámetros/implementación. Status: versión activa, counts, dependencias de versiones antiguas, última integridad e incidencias; no barrido completo grafo por petición. Publicación conjunta T04.6.4.

## Laboratorio

POST `{generationVersionId,simulationType,sampleSize,seed}`; tipos `stellar_content`, `resources_installations`, `topology`. Semilla sintética, mismo motor, estado aislado, configuración/algoritmo/estado inicial/semilla reproducibles. Sin mutar producción, consumir recursos, reservar coordenadas reales, generar personajes, premios ni cambiar versión; no guardar todos los sistemas sintéticos. Sin tabla persistente inicial; ejecución técnica registrada. Síncrona y acotada por tiempo/memoria/cantidad/concurrencia, límites T12/T13; masivas vía tasks OFW en entornos no productivos. No código/expresiones/configuración no reconocidos. Resultados: distribuciones nominales vs observadas, validaciones, muestras acotadas. Topología nominal 1/2/3 conexiones 15/45/40%; restricciones tienen prioridad. Media nominal (no condicionada): objetos 1,30; planetas 4,83; lunas por planeta 1,28, lunas ~6,18, cuerpos ~11,01 por sistema (no incluye natales ni demás datos). Estas son estimaciones, no mediciones. Validar coordenadas únicas, separación mínima10 al, conexiones10–30 al, grado máximo3, protección de vecinos natales, jerarquía lunar, instalaciones/cuerpos, gases/atmósfera y reproducibilidad; una muestra finita no demuestra expansión indefinida. Tests de propiedades T05/T13.

## Clases, errores, pruebas

Routes AdminUniverse/AdminGeneration; AdminUniverseQueryService y AdminInstallationQueryService compartidos con 6.2; AdminTopologyQueryService, AdminCelestialBodyQueryService, AdminResourceQueryService, AdminNpcQueryService, AdminUniverseMutationService, AdminGenerationQueryService, UniverseSimulationService; motores UniverseGenerator, StellarSystemGenerator, OrbitCalculator, UniverseTopologyValidator, candidatos. Esquemas AdminUniverseMap/Node, AdminSystemConnection/Summary/Detail, AdminStellarObject, AdminCelestialBodyDetail, AdminBodyExploration/Resource, AdminResourceReservation, AdminPublicInstallation, AdminNpcDetail, GenerationVersion/Status/SimulationRequest/SimulationResult. Errores candidatos ADMIN_UNIVERSE_NODE_NOT_FOUND/ADMIN_SYSTEM_NOT_FOUND/ADMIN_CONNECTION_NOT_FOUND/ADMIN_BODY_NOT_FOUND/ADMIN_BODY_RESOURCE_NOT_FOUND/ADMIN_INSTALLATION_NOT_FOUND/ADMIN_NPC_NOT_FOUND/GENERATION_VERSION_NOT_FOUND 404; ADMIN_HOMEWORLD_PROTECTED/GENERATION_ALGORITHM_UNAVAILABLE 409; ADMIN_MAP_BOUNDS_INVALID/SIMULATION_PARAMETERS_INVALID/SIMULATION_LIMIT_EXCEEDED 422; SIMULATION_CAPACITY_EXCEEDED 429. Reutilizar revisión/nombres/auditoría/idempotencia. Pruebas: reserva/mapa/consulta vacía sin materializar, conexiones no establecer, grado con reserva, cuerpo no explorado, atmósfera, reset no ejecutar, reservas exactas, renombrado autoría/revisión/natal/rollback, versiones antiguas, algoritmo ausente, simulación determinista y aislada, límites, consulta durante expansión. No pruebas ejecutadas. Sin nuevas tablas/columnas/fórmulas; coordenadas natales, algoritmo, probabilidades espaciales y parámetros no recuperados pendientes.

## Precisión T05 (v0.13.0, recuperación)

[Checkpoint T05](../universe-generation.md): coordenadas natales fijadas, seis corredores y RNG determinista versionado. No exponer semillas privadas; simulaciones aisladas. Sin nuevos endpoints en este checkpoint. No dar por resuelto el algoritmo completo de reserva ni los detalles de restricciones físicas.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05](../universe-generation.md) concreta configuración de perfiles, matrices, catálogos y restricciones; editar borrador y publicar versión, no mutar sistemas/reservas previas. Protección natal no configurable. Laboratorio aislado; comprobaciones combinatorias no sustituyen simulaciones T05.8. No nuevos endpoints.

## Precisión T11.7 (v0.33.0)

Las rutas de esta parte marcadas `reauth reciente` requieren también AdminRecentAuthenticationMiddleware y revalidación definitiva bajo los locks pertinentes; no sustituyen ADMIN/AWRITE/OWNER, motivo, revisión, preview, confirmación ni auditoría. Ventana estricta de 5 minutos desde contraseña y TOTP. Las demás conservan su política explícita y los flujos de ambos factores directos de T11.5. [Matriz completa](../security/07-authorization.md).

