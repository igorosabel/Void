# T01 — Arquitectura general y separación de aplicaciones

**TDD:** 0.2.0 · 9 de diciembre de 2026  
**Estado:** aprobado en cinco partes.  
[Documento maestro](../technical-design.md) · [GDD](../void-universe-gdd.md) · [Continuidad](../continuity.md)

Este documento consolida las decisiones de T01. Los nombres de clases, rutas, campos y eventos son ilustrativos hasta diseñar los contratos de los bloques correspondientes. Los parámetros técnicos iniciales aprobados son configurables; no representan una medición de rendimiento. Las precisiones de implementación y los valores aún no fijados quedan expresamente pendientes.

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. Arquitectura física prevalente: [T14](infrastructure/12-operational-validation-closure.md). Cinco proyectos, desarrollo público y acceso jugable restringido; cinco familias de secretos según T11.9, no cuatro.

## 1. Parte 1/5 — Aplicaciones y repositorios

### 1.1. Tres aplicaciones (incluido backend) y dos bibliotecas propias

- **Void** (`igorosabel/Void`, `void.osumi.es` landing, `void-dev.osumi.es` juego privado): frontend del jugador. Registro, identidad, universo, navegación, exploración, extracción, gestión de naves y equipamiento, economía, misiones, combate, comunicaciones, animaciones, temporizadores, notificaciones y PWA. No decide resultados autoritativos.
- **VoidAdmin** (`igorosabel/VoidAdmin`, `voidadmin.osumi.es`): frontend administrativo independiente. Jugadores, incidencias, sanciones, universo, catálogos, equilibrio, estadísticas, auditoría, mantenimiento y estado del sistema. El repositorio está creado y vacío; SSL configurado según el usuario. No requiere más configuración hasta el hito correspondiente.
- **ApiVoid** (`igorosabel/ApiVoid`, `apivoid.osumi.es`): backend común de ambos frontends. Servicios y motores de negocio, persistencia, API HTTP, comunicación en tiempo real y tareas internas. No duplicar reglas ni crear un backend separado de administración.

- **Void UI** (`osumionline/void-ui`, `voidui.osumi.dev`): biblioteca Angular independiente `@osumi/void-ui`, utilizada por Void y VoidAdmin; showcase público, sin lógica de juego ni backend propio. Véase [T02](technologies.md).

- **Void Utils** (`osumionline/void-utils`, previsto): [biblioteca TypeScript compartida](void-utils.md), independiente de Angular y sin backend ni dominio propios.

```mermaid
flowchart TD
  UI[Void UI] --> V
  UI --> D
  V[Void] --> A[ApiVoid]
  D[VoidAdmin] --> A
  A --> M[(MariaDB)]
```

> Diagrama original T01: Void Utils se incorporó posteriormente en T10.5 y es consumida por Void y VoidAdmin.

Despliegue por aplicación según [T14](infrastructure.md), sin despliegue permanente de Void Utils. Documentación propia al implementar; GDD y TDD generales permanecen en Void `docs/`. Cinco proyectos principales; generadores y bibliotecas auxiliares independientes, sin añadir proyectos de aplicación sin necesidad.

### 1.2. Infraestructura y datos

Una base MariaDB por entorno (desarrollo, pruebas, producción), compartida por todas las funciones del juego y la administración. Datos y credenciales aislados entre entornos. Cuentas de administración independientes de las de jugadores. Mantener el Administrador único y los Colaboradores según el cierre funcional del bloque 16; no añadir otros roles por decisión técnica. Validación de permisos en backend, no solo en el frontend.

Cinco dominios iniciales según T14: landing, juego privado, API, administración y showcase Void UI. Una instalación backend inicialmente; dominio público definitivo por decidir. Separación lógica no implica separación física. Frontends Angular compilados a archivos estáticos; SSR no necesario. La API se organizará en `/api/v1/auth/`, `/api/v1/game/`, `/api/v1/admin/auth/`, `/api/v1/admin/`, `/api/v1/public/` (T04.1 aprobado). Contratos concretos en T04.5–7.

### 1.3. Recursos gráficos

- Elementos propios de interfaz, iconos y marcas: frontend correspondiente.
- Imágenes de catálogo (naves, avatares, recursos, NPC, instalaciones y otros): almacenamiento servido por ApiVoid, URLs devueltas por API y gestión de catálogo independiente de recompilar Angular.
- Originales, documentación artística y recursos de referencia: `docs/` de Void. 388 recursos gráficos aprobados/publicados (383 WebP y 5 PNG), fases A/B/C cerradas; la verificación de 330 del 8/12 es histórica. [Arte](../interface-art.md). No nueva inspección de binarios ni traslado de archivos.
- Nginx servirá archivos estáticos sin pasar por PHP cuando proceda. Los accesos a archivos no públicos deberán respetar permisos; las URLs no deben revelar datos de exploración ocultos. Política base de publicación, almacenamiento y URLs versionadas aprobada en [T02](technologies.md); concreción en T03/T09/T14.

## 2. Parte 2/5 — Arquitectura del servidor

### 2.1. Monolito modular y dominios

Usar OFW para infraestructura HTTP, rutas, middleware, DTO, configuración, componentes, modelos, templates y tasks. La lógica del juego reside en servicios y motores, compartidos por HTTP, CLI, pruebas y simulaciones. No crear un framework dentro de OFW ni capas que dupliquen su ORM sin aportar valor.

División lógica inicial (nombres orientativos):

| Dominio | Responsabilidad |
|---|---|
| Auth | Autenticación y sesiones |
| Player | Cuentas, personajes, perfiles |
| Race | Razas y reputación |
| Universe | Sistemas, conexiones y cuerpos celestes |
| Exploration | Descubrimientos y cartografía personal |
| Navigation | Viajes, órbitas y combustible |
| Ship | Naves, hangares y equipo |
| Resource | Reservas, recursos y extracción |
| Inventory | Carga, almacenes y transferencias |
| Economy | Créditos, precios y movimientos |
| Trade | Mercados, comercio directo y bazar |
| NPC | Personajes no jugables |
| Mission | Misiones, objetivos y recompensas |
| Combat | Combate PvE, PvP y Nul |
| Installation | Instalaciones, bases y construcción |
| Social | Amistades, mensajes y bloqueos |
| Progression | Estadísticas, logros y rankings |
| Notification | Avisos y notificaciones |
| Catalog | Gestión y publicación de catálogos |
| Operation | Planificación y resolución de acciones |
| Administration | Operaciones de administración |
| Audit | Registros y trazabilidad |
| System | Mantenimiento y configuración global |
| Realtime | Presencia, Outbox y distribución (añadido en T04.1) |

No se obliga a crear un paquete por dominio ni una estructura idéntica en todos. 24 dominios lógicos tras T04.1. Árbol y convenciones en [backend-architecture.md](backend-architecture.md).

### 2.2. Servicios y motores

Los componentes HTTP validan el formato (DTO), reciben el contexto autenticado, llaman al servicio y devuelven una respuesta. Los servicios verifican permisos y reglas, coordinan transacciones, consultan modelos y persisten resultados. Ejemplos: `NavigationService`, `ExtractionService`, `ShipService`, `InventoryService`, `MarketService`, `MissionService`, `ReputationService`.

Los motores calculan resultados sin depender de HTTP y, siempre que sea posible, sin acceder a persistencia ni a OFW. Ejemplos: `UniverseGenerator`, `CelestialBodyGenerator`, `OrbitCalculator`, `NavigationCalculator`, `ShipStatsCalculator`, `ExtractionCalculator`, `CombatEngine`, `PriceCalculator`, `RewardCalculator`, `MissionGenerator`.

Ejemplo de extracción: el servicio valida ubicación, operación activa, equipo, capacidad y recursos; el calculador determina rendimiento y duración; el servicio reserva recursos y carga, registra la operación y posteriormente la resuelve. No se devuelve al jugador el rendimiento oculto antes del momento permitido por el GDD.

Ejemplo de combate: `CombatService` recupera participantes y reglas aplicables, y `CombatEngine` calcula la ronda a partir de sus entradas y decisiones. El servicio persiste el resultado, daños, historial y siguiente paso. No se delega el resultado en el cliente.

Los dominios cooperan a través de servicios responsables de sus propios datos. Una misión puede coordinar economía, inventario, reputación, progreso, notificación y auditoría en una transacción común si corresponde. No confirmar cambios de forma independiente cuando una operación exige atomicidad. No introducir CQRS, bus de comandos o mensajería interna compleja inicialmente; eventos internos si están justificados.

### 2.3. Reloj, azar y pruebas

Abstracción de reloj común, con tiempo real del servidor en UTC en producción y reloj controlable en pruebas. Las pruebas podrán avanzar tiempo sin esperar realmente por viajes, rescates o reposiciones. Los clientes representan tiempos, no deciden resultados. Detalles de precisión y almacenamiento en T03/T06.

Abstracción de aleatoriedad: semillas reproducibles para generación procedural y simulación, valores controlados para tests, azar del servidor para recompensas y combate. Semillas y estado que permitan predecir resultados permanecen privados. Tokens y secretos usan generador criptográficamente seguro, separado del azar de juego. Versionado de algoritmos y persistencia necesarios para reproducibilidad sin alterar el universo ya descubierto se concretan en T05.

### 2.4. Configuración y datos

Configuración técnica por entorno (credenciales, CORS, rutas, correo, logs, intervalos); secretos fuera de Git. Parámetros de juego (precios, recompensas, velocidades, probabilidades, capacidades, multiplicadores) en MariaDB y gestionables desde VoidAdmin con control de publicación y auditoría. Reglas estructurales permanecen en código. No convertir toda regla en parámetro.

Las operaciones iniciadas conservan los valores relevantes de inicio y referencias de versión; las nuevas utilizan parámetros vigentes. No copiar catálogos completos por operación. Precisar snapshots necesarios por dominio según GDD; no alterar retrospectivamente un viaje o combate mediante un cambio de equilibrio. Las reglas de catálogo aún no recuperadas del bloque 16 se consolidarán antes de implementar los valores afectados.

Modelos OFW para persistencia habitual; SQL específico para consultas complejas, búsqueda espacial, concurrencia y agregados. Encapsular SQL especializado fuera de componentes HTTP; no exigir un repositorio genérico que solo replique ORM. Tipado estricto, código inglés, documentación general castellano, PHPDoc completo en todos los métodos, fórmulas centralizadas y tests desde el primer hito.

### 2.5. OFW y plugin WebSocket

Base acordada OFW 9.12.1. Actualizar a OFW 10 cuando esté disponible y validado con el proyecto; objetivo de compatibilidad sin cambiar lógica de negocio, no garantía sin pruebas. No esperar al soporte nativo de WebSocket previsto inicialmente para OFW 10.3.

Usar [osumionline/plugin-websocket](https://github.com/osumionline/plugin-websocket) **2.0.0**, publicado el 9 de diciembre de 2026, como solución inicial. Sustituye la propuesta de v1.1.0. PHP >=8.5 y OFW ^9.12.1; 240 tests según informe aportado, incluyendo compatibilidad probada con OFW 10-dev pero no declarada en Composer. Validar OFW 10 estable antes de cambiar restricciones, no forzar instalación. La infraestructura de timers, hooks, canales, autenticación/revocación, heartbeat, límites, logging y fuentes externas está disponible. Integración concreta en T07. [Informe del plugin](websocket-v2.0.0.md) · [T02](technologies.md). No introducir mecánicas de juego en el plugin.

ApiVoid tendrá una interfaz/adaptador de publicación de eventos (por ejemplo, `RealtimePublisherInterface`), sin llamadas directas al plugin desde motores ni servicios de negocio. La publicación persistente respeta la transacción Outbox; no emitir antes de confirmar. Adaptar el transporte cuando el soporte nativo sea adecuado, sin modificar reglas del juego. Ratchet/ReactPHP y detalles de implementación corresponden al plugin, no se reimplementan en ApiVoid.

## 3. Parte 3/5 — Comunicación entre aplicaciones

### 3.1. REST y WebSocket

REST para consultas, operaciones, comandos, mensajes salientes y decisiones de combate. WebSocket para eventos, presencia, recepción de mensajes y autenticación de conexión persistente. No duplicar comandos REST como acciones WebSocket sin una necesidad. API y WS son dos procesos del mismo backend, no dos fuentes de verdad.

**Corrección expresa aprobada por el usuario:** REST y WebSocket constituyen conjuntamente la conectividad del juego. Si cualquiera deja de estar disponible, la aplicación del jugador se considera desconectada. No hay modo degradado solo REST.

| REST | WebSocket | Estado |
|---|---|---|
| Disponible | Disponible y autenticado | Conectado |
| Disponible | No disponible | Desconectado |
| No disponible | Disponible | Desconectado |
| No disponible | No disponible | Desconectado |

Bloquear interacción de juego y mostrar reconexión ante pérdida efectiva de cualquiera; permitir únicamente las consultas técnicas necesarias para recuperar sesión, estado y conexión. Un error de negocio (por ejemplo saldo insuficiente) no es desconexión. La detección no es instantánea: heartbeat, señales de salud REST y caducidad de presencia se definirán en T07. La detección debe estar vinculada a cada conexión o instancia del cliente y no marcar como desconectado un personaje que conserve otra conexión efectiva válida. No se cambia la regla de que jugadores desconectados no reciben nuevos ataques ni el comportamiento de combates ya iniciados y temporizadores Nul del GDD.

### 3.2. Eventos y canales

Catálogo centralizado de eventos en inglés, por dominio; identificador único, tipo, versión de contrato, fecha UTC y datos. Ejemplo orientativo:

```json
{
  "id": "evt_012548",
  "type": "navigation.travel.completed",
  "version": 1,
  "timestamp": "2026-12-09T10:15:30Z",
  "data": {"operationId": 1548, "systemId": 25, "celestialBodyId": 352}
}
```

Tipos ilustrativos: `navigation.travel.started/completed`, `exploration.completed`, `system.discovered`, `extraction.completed`, `ship.updated`, `ship.damaged`, `inventory.updated`, `economy.balance.updated`, `trade.requested/completed`, `market.auction.outbid/completed`, `combat.started/round/finished`, `nul.attack.warning/started`, `mission.updated/completed`, `social.friend.requested`, `social.message.received`, `presence.player.entered/left`, `progression.achievement.unlocked`, `system.maintenance.started/finished`. Contrato final en T07; no imponer estas cadenas hasta allí.

Ámbitos: global, sistema, ubicación (planeta/luna/etc.), operación compartida (combate/intercambio) y privado (personaje). Canales autorizados y asignados por servidor; no permitir suscripciones arbitrarias. Filtrar datos de exploración, combate, economía y mensajes según visibilidad. Canales administrativos separados de los del juego. Autenticación independiente y namespaces de identidad para no confundir identificadores de jugadores y administradores.

### 3.3. Transactional Outbox

MariaDB comunica PHP-FPM, worker, tasks y servidor WebSocket. El cambio persistente y el registro de los eventos asociados se confirman juntos. Si la operación revierte, no se publica; si el WS está caído, las operaciones persistentes que las reglas permitan pueden finalizar y conservar su evento pendiente. No significa que la aplicación del jugador pueda jugar sin WS: se mantiene la regla de conectividad conjunta.

```mermaid
flowchart TD
  HTTP[API REST] --> S[Servicios de negocio]
  WK[Game Worker y tasks] --> S
  S --> DB[(Estado y Outbox en una transacción)]
  DB --> WS[Consumidor Outbox / WebSocket]
  WS --> C[Conexiones autorizadas]
```

Inicialmente un consumidor Outbox y lotes máximos de 100 eventos, intervalo de 5 segundos en desarrollo (acuerdo final, sustituye los 250 ms propuestos originalmente). Configuración independiente del Game Worker. Eventos técnicos de heartbeat o conexión pueden ser locales sin Outbox. No Redis inicialmente. Entrega no garantizada exactamente una vez; un envío al socket no equivale a recepción por el navegador. Definir reclamación, reintentos, retención, deduplicación, control de eventos obsoletos y revalidación de destinatarios en T06/T07; no depender de una cola infinita de eventos offline. La persistencia de notificaciones visibles es independiente del Outbox.

### 3.4. Sincronización de clientes

- Angular calcula la cuenta atrás a partir de fechas de inicio/fin y hora del servidor, corrigiendo diferencias de reloj. Al llegar a cero espera evento autoritativo o consulta REST. No concede recompensas localmente.
- Endpoint de inicialización orientativo `GET /api/v1/game/bootstrap`: personaje, raza, reputación, nave activa, prestaciones, créditos, ubicación, operación activa, avisos, estado del servicio y hora. Cargar el resto por terminal según necesidad.
- Arranque: restaurar sesión, autenticar WS, almacenar eventos temporalmente, obtener snapshot REST, reconciliar y aplicar los eventos posteriores. Evitar pérdida de eventos durante la carga mediante revisiones de estado/mecanismo de corte a concretar en T07.
- Reconexión con backoff base 1, 2, 4, 8, 16, 30 s y jitter; máximo 30 s entre reintentos como valor inicial, salvo autenticación o condiciones que exijan otro tratamiento. Resincronización REST al recuperar ambos transportes. No asumir historial completo de eventos offline.
- Indicadores de conectado, reconectando, desconectado y mantenimiento. Distinción técnica de causas para diagnóstico sin ofrecer modo degradado al jugador.
- Un personaje puede estar abierto en varias pestañas/dispositivos. Una conexión WS por instancia Angular, todas reciben eventos privados autorizados. El backend controla concurrencia, no botones deshabilitados. La presencia efectiva se mantiene mientras al menos una conexión válida siga activa y cumpla conectividad conjunta; al perder la última se aplica desconexión según reglas.
- Presencia compartida accesible desde todos los procesos, en MariaDB con caducidad. Objetos de conexión y canales en memoria del WS, reconstruibles. Distinguir última actividad de presencia efectiva; heartbeat, caducidad y tratamiento de reinicios se especificarán en T07.
- Identificar eventos duplicados, descartar revisiones antiguas y recuperar estados inconsistentes por REST. Pueden llegar eventos antes de la respuesta HTTP. Preferir estado absoluto con revisión (saldo actual, por ejemplo) a incrementos que podrían aplicarse dos veces.
- Eventos técnicos temporales y notificaciones de usuario persistentes son distintos. Un combate puede producir múltiples actualizaciones técnicas y una notificación resumida.

### 3.5. Frontends y administración

Void y VoidAdmin dispondrán de servicio HTTP centralizado, servicio realtime único por instancia y servicios de estado por dominio basados en signals. Los componentes no abrirán sockets propios. Angular moderno standalone, zoneless y signals; detalles en T02/T08. VoidAdmin usa REST para cambios administrativos, auditoría y consultas históricas; WS para presencia, alertas, mantenimiento, incidencias y estado de tareas si procede. No exponer información administrativa a cuentas de jugadores.

## 4. Parte 4/5 — Persistencia y procesamiento de operaciones

### 4.1. Procesos y estado

```mermaid
flowchart TD
  N[Nginx] --> F[PHP-FPM / REST]
  N --> W[WebSocket CLI]
  G[Game Worker CLI] --> S[Servicios y motores compartidos]
  T[Tasks programadas] --> S
  F --> S
  W --> S
  S --> DB[(MariaDB)]
```

Todos son ejecutores del mismo ApiVoid, no microservicios. PHP-FPM atiende HTTP; WS mantiene conexiones y distribuye eventos; Game Worker procesa operaciones temporales; tasks programadas gestionan reposiciones, mantenimiento y estadísticas. WS y worker supervisados por systemd. Nombres de tasks orientativos `startWebsocketServer` y `startGameWorker`. WSS en `wss://apivoid.osumi.es/ws`, Nginx termina TLS y reenvía a socket local no expuesto (puerto 8080 solo ilustrativo). Configuración final en T14.

MariaDB es fuente de verdad para cuentas, personajes, universo, naves, inventarios, créditos, operaciones, combates, misiones, subastas, eventos pendientes y presencia con caducidad. Memoria exclusivamente para conexiones, canales, datos de caché reconstruibles y estado temporal no autoritativo. Los temporizadores gráficos viven en cliente. Reiniciar procesos no pierde progreso persistente; la desconexión se aplica conforme al GDD.

### 4.2. Game Worker y planificación

Game Worker permanente e independiente del event loop WS. Evita bloquear comunicaciones con SQL o generación procedural y permite procesar actividades pasivas cuando WS esté detenido. No escanea todos los jugadores ni mantiene temporizadores por personaje. Busca operaciones cuya fecha de próxima ejecución haya llegado, con índices y lotes limitados.

Operaciones de un paso: extracción, exploración, construcción, recarga de emergencia, rescate, viaje interno y viaje interestelar básico o múltiple. Precisión aprobada en T03.7: el salto múltiple atraviesa varias conexiones como una sola acción indivisible; persistir sus tramos como snapshot, resolver solo llegada final, sin paradas ni acciones automáticas de ruta. Combate sí tiene múltiples pasos; persiste cada resolución y programa la siguiente según reglas. T03.8: espera adaptada a acontecimientos de combate próximos conocidos; el polling de reposo de 5 s no garantiza detectar a tiempo un nuevo combate creado por PHP-FPM. Ajustar intervalo base o mecanismo de aviso en T06; sin nuevo proceso ni Redis por esta necesidad. Ataques Nul, vencimientos de subastas y demás actividades temporales pueden obtenerse de proveedores del Game Worker que consulten sus propias fechas de dominio, sin duplicarlas necesariamente en operations. Respetar presencia y desconexión; no simular decisiones de jugadores ni reiniciar actividades injustificadamente. Véase [T03.7](data-model/07-operations.md).

Registro central `operations` aprobado en T03.7, con tipo, estado, fechas de inicio/fin, próxima ejecución, prioridad, reclamaciones e intentos. Datos específicos en tablas del dominio (viajes/rutas, extracción/reservas, combate/rondas, construcción/materiales, etc.). No concentrar toda la información específica en un gran JSON. [Diccionario parcial T03](data-model.md) y [catálogo de fórmulas](calculation-rules.md); índices físicos y ciclo de vida exactos en T03/T06.

### 4.3. Configuración inicial y prioridad

| Parámetro | Valor inicial de desarrollo |
|---|---:|
| Game Workers | 1 |
| Consulta Game Worker en reposo | 5 s |
| Máximo inicial de operaciones por lote | 100 |
| Procesamiento por worker | Secuencial |
| Consumidores Outbox | 1 |
| Consulta Outbox en reposo | 5 s |
| Máximo inicial de eventos por lote | 100 |

Ambos intervalos configurables por entorno y de forma independiente. A 5 s cada uno, una consulta por ciclo supondría 12 consultas/minuto por proceso, 17.280/día cada uno, 34.560/día en conjunto (95 % menos que ambos a 250 ms). Estimación de comprobaciones en reposo, no medición de CPU ni total de consultas. La prioridad es no afectar a otras aplicaciones durante el desarrollo privado. Los intervalos largos toleran retrasos; los combates de tres segundos requieren intervalos adecuados cuando se valide su cadencia. No prometer latencia de procesamiento igual al intervalo de consulta.

Prioridades iniciales: alta (combates, Nul, acciones compartidas sensibles al tiempo), normal (viajes, exploración, extracción, subastas), baja (construcción, rescates y procesos largos). Dentro de prioridad, primero los vencimientos más antiguos; evitar inanición de prioridades inferiores. Solo ejecutar trabajos vencidos. Estrategia exacta de selección, límites y equidad en T06.

### 4.4. Atomicidad, idempotencia y recuperación

- Bloqueos de filas dentro de transacciones y actualizaciones condicionales atómicas de MariaDB cuando proceda. Validar y reservar bajo la misma garantía de concurrencia; memoria de PHP no sustituye exclusión mutua. Aplicable a existencias, saldo, inventario, reservas de extracción, compras/ventas, comercio, combate, recompensas y descubrimientos simultáneos.
- Identificadores de idempotencia para operaciones críticas: si la respuesta HTTP se pierde tras commit, consultar/repetir la misma petición con la misma clave sin repetir sus efectos. La desconexión no demuestra fallo. Delimitar claves por identidad/operación, validar coincidencia de solicitud y conservar resultado necesario; contrato final en T04/T06.
- Estados de operación aprobados: `pending`, `processing`, `completed`, `failed`, `cancelled`, `requires_review`. Distinguir fallo técnico recuperable de rechazo de negocio y cancelación legítima. Máximo cinco reintentos automáticos; agotados, revisión administrativa. No dar por completada o eliminar una operación silenciosamente.
- Reclamar trabajo en exclusiva mediante transacción/reserva temporal. Recuperar reservas expiradas tras caída sin doble ejecución; la resolución debe ser idempotente y comprobar propiedad/validez de la reclamación para que un worker antiguo no confirme tras perderla. Detalles técnicos de reclamación y recuperación en T06, incluso para futura concurrencia de workers.
- Un viaje previsto para las 10:05, iniciado a las 10:00 y con servidor caído 10:02–10:07, se resolverá al recuperar el servicio sin volver a iniciar el viaje. Registrar fecha efectiva prevista y fecha de procesamiento cuando corresponda. Para combate, Nul y acciones sensibles a presencia, aplicar sus reglas específicas, no el mismo tratamiento indiscriminado.
- Resolución bajo demanda: si un viaje ya venció al llegar una petición para extraer, la API puede resolverlo primero con el mismo servicio y los mismos controles transaccionales que el worker, cuando la operación lo permita. No repetir efectos por carrera entre REST y worker.

### 4.5. Tasks y monitorización

| Task / responsabilidad | Frecuencia inicial |
|---|---|
| Reposición mercados y recursos | Diaria, 03:00 UTC |
| Renovación misiones | Diaria, respetando renovación diferida y otras reglas |
| Clasificaciones | Diaria, 03:00 UTC |
| Recuperar operaciones bloqueadas | 5 min |
| Comprobación integridad y estadísticas | Cada hora |
| Limpieza de sesiones | Cada hora |
| Limpieza de eventos y datos temporales | Diaria |

Las tasks de procesamiento por minuto planteadas en el bloque funcional 16 pasan normalmente al Game Worker para resolver a tiempo; mantener comprobaciones periódicas de recuperación según necesidad. Las reposiciones diarias son idempotentes por ciclo; coordinar concurrencia y orden con operaciones que atraviesen el reset según GDD. Evitar ejecuciones solapadas peligrosas. Frecuencias concretas según T14 y acuerdos funcionales.

VoidAdmin mostrará salud de API REST, WS, worker y MariaDB, señales periódicas de procesos, operaciones activas, vencidas, combates, revisiones requeridas, eventos pendientes, presencia y retraso de procesamiento. Los ejemplos de métricas mostrados en conversación eran ficticios. El panel no tendrá autoridad para alterar estado sin servicios de negocio, permisos y auditoría.

## 5. Parte 5/5 — Escalabilidad y evolución

### 5.1. Premisa aprobada

Hasta publicar v1, solo se prevé el usuario desarrollador y posibles amigos/colaboradores puntuales: carga prácticamente nula. Los recursos se dimensionan para ese uso real. No planificar inversión ni infraestructura masiva como requisito previo. Tras completar y publicar v1, monitorizar recursos y decidir escalado por evidencia. Conservar integridad, atomicidad, seguridad, concurrencia y recuperación desde el principio. Ajustar intervalos al probar la cadencia real del juego; antes de publicar v1 validar requisitos funcionales y una carga inicial razonable, no imponer pruebas de miles de usuarios ni arquitectura distribuida.

### 5.2. Arquitectura mínima

Un servidor Debian/Plesk compartido con otras aplicaciones, Nginx, PHP-FPM, MariaDB, un WS, un Game Worker y tasks programadas. Frontends estáticos, sin SSR (A0 landing independiente dentro de Void; sin backend jugable). No microservicios, Docker como requisito, Kubernetes, Redis, RabbitMQ/Kafka, Elasticsearch, CDN, base distribuida, regiones, fragmentación del universo, Node permanente para servir frontends, ni procesamiento continuo de todos los personajes. Redis, CDN y otros recursos pueden introducirse más adelante si aportan valor.

Configuración técnica por entorno: intervalos, lotes, límites de conexiones, comprobaciones de sesión, heartbeat y retención; independiente del equilibrio de juego en VoidAdmin. Ajustar progresivamente, proteger otras aplicaciones en el servidor y medir el efecto. Valores de seguridad y latencia pendientes de T07/T12/T14.

### 5.3. Calcular solo lo necesario

Posiciones orbitales calculadas bajo demanda a partir de parámetros persistentes y tiempo. Sistemas generados según descubrimientos; cuerpos/recursos se generan y persisten según sus reglas. Naves estacionadas y personajes inactivos no requieren actualización continua. Viajes y acciones se resuelven por vencimientos, misiones por eventos y vencimientos, mercados por operaciones y resets, rankings periódicamente. El tamaño del universo aumenta almacenamiento y coste de consultas, no obliga a recorrerlo en cada ciclo.

### 5.4. Evolución de procesos

Preparar la reclamación transaccional desde el primer worker para permitir varios en el futuro. Si se justifica, workers especializados por tipo: general, combate, economía, construcción, generación; mismo código fuente y misma base de datos. No desarrollar infraestructura distribuida inicialmente.

Una instancia WS inicialmente. Si hubiera varias, implementar distribución adecuada entre instancias y presencia compartida. Redis Pub/Sub puede servir como transporte futuro (no fuente de verdad ni entrega duradera); conservar Outbox persistente y resincronización REST. No usar una cola que entregue solo a una instancia si hay destinatarios conectados a otras. No instalar Redis hasta que exista necesidad.

### 5.5. Base de datos y caché

Universo y estado actual persistentes; movimientos económicos y auditoría protegidos; operaciones activas indexadas; históricos archivables según GDD; eventos técnicos, presencia y sesiones con conservación/caducidad adecuadas. No definir retenciones nuevas de datos funcionales hasta T03/T11. Primero índices, consultas y estructuras eficientes; no particionar ni separar bases inicialmente.

Caché local de catálogos y parámetros versionados (razas, naves, componentes, recursos, instalaciones). Invalidar al publicar y comprobar versión vigente aunque se pierda un evento; no confirmar decisiones económicas o de juego utilizando estado obsoleto. Saldos, existencias, inventarios y operaciones no tienen caché como fuente de verdad. Caché de cada proceso reconstruible y compatible con vida corta de PHP-FPM y vida larga de CLI. Detalles en T12.

### 5.6. Gráficos y frontend

WebP para ilustraciones, SVG para elementos gráficos procedurales y de interfaz, carga diferida de imágenes, caché HTTP, compresión de texto y URLs versionadas. Lazy loading de terminales Angular. Paginación y virtualización de listas; mapa por regiones/área visible sin dibujar todo el universo. SVG frente a Canvas para el mapa interestelar se decide en T09. No CDN inicialmente.

### 5.7. Medir antes de escalar

Observar CPU, memoria y fugas de procesos permanentes, latencias REST (incluido p95), SQL lento, bloqueos/deadlocks, retraso de operaciones, tamaño de backlog, eventos pendientes, conexiones, reconexiones, disco y carga de otras aplicaciones. Contar jugadores no basta para decidir infraestructura; importar también su patrón de actividad.

Pruebas reproducibles de motores, concurrencia y recuperación desde el desarrollo. Escenarios progresivos ilustrativos de 1, 10, 50, 100, 500 y 1.000 jugadores simulados; no son capacidades verificadas ni metas obligatorias antes de v1. Usar entorno independiente y limitar impacto en servicios compartidos. Validar también universos con muchos objetos para el mapa/consultas cuando resulte útil.

Fases de crecimiento no comprometidas: A (infraestructura mínima), B (optimizar intervalos, consultas, caché y trabajadores), C (especialización, Redis, varias instancias WS o servidor dedicado), D (separación física de DB/backend y distribución). Es válido permanecer en A o B indefinidamente.

### 5.8. Despliegues y recuperación

Cuando proceda: activar mantenimiento; detener controladamente procesos permanentes; actualizar código/dependencias; migrar esquema; reiniciar procesos necesarios; validar salud; recuperar operaciones según GDD; reabrir el juego. Coordinar cambios de contratos, snapshots de operaciones y versiones de parámetros. No detener todo el universo para un cambio exclusivamente visual. Detalles, rollback y recuperación en T14. Las reglas de mantenimiento funcional prevalecen (sin nuevos ataques a desconectados, actividades pasivas según GDD).

## 6. Pendientes explícitos para bloques siguientes

| Bloque | Concreción |
|---|---|
| T02 (cerrado) | [Stack, política de actualización y dependencias](technologies.md); verificar compatibilidad efectiva al implementar |
| T03/T06 | Esquemas, índices, precisión UTC, transacciones, reclamaciones, idempotencia, reintentos, prioridades, resolución y retención |
| T04 | Directorios, contratos REST, DTO, errores, códigos y permisos |
| T05 | Generación reproducible y persistencia de universo, algoritmos y semillas |
| T07 | Catálogo y contrato de eventos, bootstrap/revisiones, canales, presencia conjunta REST/WS, heartbeat, revocación, Outbox y protocolo de recuperación |
| T08/T09 | Organización Angular, gestión de estado, PWA, representación y recursos gráficos |
| T10/T11 | Administración, sesiones, permisos, seguridad y privacidad |
| T12/T13/T14 | Métricas, caché, pruebas de carga, infraestructura, mantenimiento y despliegues |
| T15 | Fases e hitos de implementación; no iniciar código antes del acuerdo |

T01 no incluye benchmarks ejecutados ni garantías de capacidad. La versión funcional parcial v0.33.0 no recupera los valores exactos del bloque 16; estos deben contrastarse antes de implementar los ámbitos afectados. No se han cambiado reglas de juego ni realizado commits remotos.


## Integración de cierre T03

[Social y comunicaciones](data-model/11-social-communications.md), [administración](data-model/12-administration.md) e [integridad](schema-integrity.md). Presencia por instancia conjunta, agregado y transiciones; Outbox eventos/destinos, consumidor inicialmente integrado en daemon WS vía addEventSource(), PDO síncrono sujeto a medición; notificaciones persistentes separadas de mensajes/eventos. Versionado de reglas y generación, estado singleton, auditoría, correcciones y supervisión. No nuevos procesos permanentes ni dependencias.

## Precisión técnica T06.1–5 (v0.17.0)

[T06.1–5](action-engine.md) precisa un único Game Worker secuencial inicial, polling adaptativo 5000ms desarrollo/1000ms producción provisional, lotes 100 o presupuesto1000ms, reparto 6/3/1, heartbeat15s/60s y recuperación5min. MariaDB común y servicios compartidos; sin Redis, señales ni colas externas. T06.9 mantiene pendiente política exacta de mantenimiento. Parámetros no benchmarks.

## Precisión técnica T06.8–10 (v0.19.0)

[T06 cerrado](action-engine.md): barrera global, gameplay_epoch, resolution_suspended, recuperación temporal sin pausar reloj, tasks por ciclo y event_resolution_runs; supervisión y backoff de infraestructura. Siguiente T07: presencia REST+WS y eventos. No implementación ni pruebas de carga.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.1–5](realtime.md): WSS /ws sobre apivoid.osumi.es, loopback candidato8080, daemon CLI único y Outbox integrado; REST comandos, VoidAdmin REST. Perfiles de polling independientes, presencia y autorización según T07. No sustituir reglas de negocio por transporte.

## Precisión T08.1–5 (v0.22.0)

[T08](frontend.md): SPA estática sin SSR, GameLayout persistente, servicios por dominio, rutas y precarga selectiva. VoidAdmin REST independiente conforme T07, no requerir socket para operar. Código y documentación públicos durante el desarrollo; entorno jugable restringido al autor y colaboradores autorizados hasta v1. Landing pública como primer hito T15, contratos REST juego/admin y AsyncAPI públicos, enlaces cruzados de README y GitHub desde home. Secretos, datos privados y semillas de producción excluidos. No afirmar cambios de visibilidad ni publicación efectivos. [Política pública](public-development.md). Las referencias a desarrollo privado anteriores se refieren al acceso jugable, no a visibilidad de código.

## Ampliación T10.5 — Void Utils (v0.28.0)

El usuario aprueba [Void Utils](void-utils.md): quinto proyecto principal, librería TypeScript independiente de Angular, tree shakeable, para código de presentación/dominio puro compartido por Void y VoidAdmin (generador visual/orbital primero). No sustituye ApiVoid, no secretos ni semilla privada, no dependencia de Void UI, no duplicar motores. Repositorio y paquete propuestos osumionline/void-utils y @osumi/void-utils, aún no creados. Incorporar en T15; no cambia topología de despliegue del backend.

## Actualización v0.31.0

[Plugin 2.1.0](websocket-v2.1.0.md) es la referencia vigente (`^2.1` prevista), sustituye la inicial 2.0.0 sin cambiar arquitectura monolítica, procesos, seguridad de conexión ni responsabilidades. [T11.1](security/01-architecture-threat-model.md) define límites de confianza y defensa en profundidad. Cinco proyectos principales según T10, no incorporar reglas de negocio al plugin.

## Precisión T11.7–9 (v0.33.0)

Mismos cinco proyectos y monolito modular. Perímetros navegador/proxy/API, registro cerrado de autorización y 15 middlewares candidatos, PHP8.6/64bits obligatorio, Sodium, SortDirection nativo; OConfig con secretos fuera del repo/public. Cuatro familias separadas en ese checkpoint histórico (cinco vigentes tras T11.9), RNG privado servidor, visual independiente Void Utils. Entornos y backups T14, no infraestructura adicional decidida. [Seguridad](security.md).


## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](infrastructure.md). Rectificación expresa: desarrollo local; OVH/Plesk landing y una sola instancia private. Dominios void.osumi.es landing, void-dev.osumi.es juego privado, apivoid.osumi.es API/WS, voidadmin.osumi.es admin, voidui.osumi.dev showcase; usuario confirma creación, sin verificación efectiva. Cinco perfiles, sin nuevas instalaciones -private ni dev API/admin. Frontends estáticos; WS/Outbox integrado, Worker y tareas, FPM REST, MariaDB compartida con BD/credenciales aisladas. Sin nueva infraestructura; dominio público candidato voiduniversegame.com, no adquirido ni definitivo.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14](infrastructure.md). Angular local, PHP editado directamente en Plesk con repo Git en carpeta destino; backend único inicialmente development y luego private con estado/config/credenciales aislados. Sin segundo backend ni releases PHP obligatorios; separación sólo si necesaria para trabajo concurrente. WS con Outbox integrado y Game Worker como dos CLI permanentes, systemd target/slice y scheduler temporal mediante timer; no daemon extra. Frontends estáticos desplegados por GitHub Actions, landing A0 independiente. No cambio de monolito ni reglas.
