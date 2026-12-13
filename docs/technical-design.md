# Void Universe — Technical Design Document (TDD)

**Versión técnica:** 0.32.0 · 13 de diciembre de 2026  
**Estado:** T01–T10 cerrados como diseño (10/15, 66,7 %); T10.1–11 aprobados (11/11); T11.1–6 aprobados (6/12); siguiente T11.7 — Autorización y control de acceso. T03 cerrado (12/12); T04 cerrado (7/7).  
**Alcance:** diseño técnico de v1, no implementación.

[Índice documental](README.md) · [Continuidad](continuity.md) · [GDD](void-universe-gdd.md) · [Cierre funcional del bloque 16](block-16-continuity.md)

## 1. Propósito y fuentes de verdad

El GDD define las reglas y experiencia del juego. El TDD define cómo se implementan. La documentación técnica no modifica reglas de juego ni valores de equilibrio aprobados. Ante discrepancias, detener la decisión afectada, contrastar las fuentes y solicitar confirmación del usuario. Mantener el historial funcional independiente del técnico.

El diseño funcional de v1 está aprobado (15/15 bloques incluidos; el bloque 09 queda fuera). La consolidación funcional v0.33.0 sigue siendo parcial: los textos completos de las partes 1–3 y las tablas exactas de las partes 4–5 del bloque 16 no se han recuperado. Consultar [administración y equilibrio](administration-balance.md) y [continuidad del bloque 16](block-16-continuity.md). No inventar esos parámetros ni dar por completada la consolidación. La revisión editorial de vestigios y la fase gráfica C del equipo no bélico son tareas independientes.

## 2. Premisa de desarrollo y publicación

- Código y documentación públicos durante el desarrollo; entorno jugable restringido al autor y colaboradores autorizados hasta v1. Landing pública como primer hito T15, contratos REST juego/admin y AsyncAPI públicos, enlaces cruzados de README y GitHub desde home. Secretos, datos privados y semillas de producción excluidos. No afirmar cambios de visibilidad ni publicación efectivos. No se presupone una base de jugadores pública ni se dimensiona infraestructura para ella. [Política pública](technical/public-development.md).
- Priorizar sencillez, integridad de datos, reproducibilidad y consumo mínimo en reposo. Ajustar los recursos a las necesidades reales del desarrollo, sin invertir anticipadamente en capacidad masiva.
- Una vez completa v1, el usuario la publicará y monitorizará la carga real para decidir si ajustar intervalos, consultas, procesos o infraestructura.
- Antes de publicar, comprobar seguridad, concurrencia, recuperación, funcionamiento de las mecánicas y una capacidad inicial razonable en un entorno controlado. Las pruebas masivas y la ampliación de infraestructura no son requisitos automáticos; se harán cuando estén justificadas. En particular, los intervalos largos de desarrollo se ajustarán para respetar la cadencia de combate de tres segundos al validar el comportamiento definitivo.
- El diseño técnico se acuerda por bloques; después se documentan fases e hitos y se inicia la implementación. El usuario realiza los commits, pruebas en su infraestructura y publicaciones; el asistente prepara cambios y revisa resultados. No se ha iniciado código en T01 ni T02.

## 3. Mapa de aplicaciones

| Aplicación | Repositorio | Dominio | Responsabilidad |
|---|---|---|---|
| Void | [igorosabel/Void](https://github.com/igorosabel/Void) | `https://void.osumi.es` | Juego Angular, PWA, documentación general |
| ApiVoid | [igorosabel/ApiVoid](https://github.com/igorosabel/ApiVoid) | `https://apivoid.osumi.es` | Monolito modular PHP/OFW; API, lógica de juego, workers, WebSocket, tasks |
| VoidAdmin | [igorosabel/VoidAdmin](https://github.com/igorosabel/VoidAdmin) | `https://voidadmin.osumi.es` | Administración Angular independiente |
| Void UI | [osumionline/void-ui](https://github.com/osumionline/void-ui) | `https://voidui.osumi.dev` | Biblioteca Angular `@osumi/void-ui` y showcase independiente |
| Void Utils | `osumionline/void-utils` (previsto, no creado) | Sin dominio propio previsto en este diseño | [Utilidades TypeScript `@osumi/void-utils`](technical/void-utils.md), compartidas, independientes de Angular |

VoidAdmin está creado, vacío y con certificado SSL configurado según el usuario. Void UI tiene repositorio público, plan de desarrollo incorporado y subdominio creado según el usuario. Cada aplicación tendrá despliegue independiente; inicialmente compartirán el servidor Debian/Plesk existente. Una base MariaDB por entorno, sin separación del universo por regiones. Frontends estáticos, sin SSR ni Node permanente para servirlos.

## 4. Decisiones transversales de T01

- Backend único y autoritativo, organizado en dominios, servicios y motores de cálculo. Componentes HTTP ligeros. Reutilizar mecanismos nativos de OFW, ORM y SQL especializado cuando esté justificado.
- Comenzar con OFW 9.12.1 como base acordada y migrar a OFW 10 tras su publicación y validación. Objetivo de compatibilidad sin cambios en la lógica de negocio; no dar por garantizada la compatibilidad hasta probarla.
- REST para consultas y operaciones; WSS para eventos y presencia. Ambos son necesarios para considerar conectado al jugador. No hay modo de juego degradado solo REST.
- Plugin WebSocket independiente `osumionline/plugin-websocket`, 2.1.0 publicado (`^2.1` previsto), 322 tests/2015 aserciones en PHP 8.5/8.6 y OFW 9.12.1 según informe publicado. WS-S01–04 disponibles; WS-S05 posterior. Adaptador propio de ApiVoid para futura sustitución por el soporte nativo de OFW. Compatibilidad declarada con OFW 10 pendiente; no forzar Composer. Véase [informe vigente](technical/websocket-v2.1.0.md) y [histórico](technical/websocket-v2.0.0.md).
- Transactional Outbox en MariaDB, no Redis inicialmente. Presencia efectiva compartida y caducable; canales autorizados por el servidor; resincronización REST y eventos versionados.
- Un Game Worker permanente independiente del servidor WebSocket, más tasks periódicas. Estado persistente, planificación por fechas, procesamiento bajo demanda donde sea válido, atomicidad, idempotencia y recuperación.
- Intervalos iniciales de desarrollo: Game Worker 5 s; consumidor Outbox 5 s. Configuración separada por proceso y entorno, ambos modificables según necesidades. Un worker y un consumidor iniciales. Lotes iniciales de hasta 100 como punto de partida configurable, no benchmark.
- Reloj común UTC, aleatoriedad controlable y motores reproducibles para tests. Parámetros de equilibrio versionados en base de datos, configuración técnica por entorno. Operaciones iniciadas conservan los parámetros relevantes de inicio según GDD.
- Código inglés, documentación general castellano, PHPDoc completo, tipado estricto, tests desde el primer hito. Evitar abstracciones y dependencias sin necesidad.
- Medir antes de escalar; conservar posibilidades de varios workers, procesos especializados, distribución entre WebSockets o servidor dedicado sin implementarlos de inicio.

Detalle normativo de T01: [technical/architecture.md](technical/architecture.md).

## 5. Decisiones transversales de T02

- PHP 8.6, OFW 9.12.1 → 10, plugin WebSocket ^2.0, PHPUnit ^13.4, Composer 2; MariaDB 12.3.3 (PDO/pdo_mysql, InnoDB, utf8mb4, UTC). Versiones iniciales, actualizar deliberadamente y validar.
- Angular 22, TypeScript 6, Node 26 (26.15.0 instalado), npm, SCSS y CSS custom properties, standalone, zoneless, signals y RxJS. Tipado explícito incluso inferible y ESLint desde inicio; código inglés. Sin librerías de diseño externas; CDK auxiliar si aporta valor.
- `@osumi/void-ui`, prefijos `vui-`, `Vui`, `--vui-`, MIT, publicación npm incremental desde 0.1.0; biblioteca genérica y showcase independiente, no requisito de llegar a 1.0.0. Ambos frontends consumidores. PWA solo juego inicialmente.
- ngx-translate en ambos frontends con cambio de idioma en ejecución; JSON de UI, contenidos traducibles en DB, castellano inicial. OpenAPI 3.0.3 desde primer endpoint, JSON separados en ApiVoid/public/openapi, swagger-to-angular 1.4.0 fijado; futuro generador OFW cuando esté validado. WS contrato y posible librería independiente en T07.
- Esquema relacional con FK y restricciones, IDs numéricos (BIGINT serializado string), aritmética exacta económica, DATETIME(3) UTC candidato sujeto a prueba ORM. Migraciones SQL, seeds JSON, fixtures independientes; archivos gráficos persistentes fuera de rutas reemplazables, referencias en DB y URLs versionadas.
- PHPUnit, Vitest, Playwright, integración MariaDB real, reloj/RNG controlados, simulaciones reproducibles y carga según necesidad. Lockfiles, CI por repo, versionado independiente, ramas simples y checklist de cierre de hito.

Detalle normativo de T02: [technical/technologies.md](technical/technologies.md).

## 5 bis. Cierre de T03 — Modelo de datos y persistencia

[Índice y convenciones T03](technical/data-model.md) · [Identidad y razas](technical/data-model/02-identity.md) · [Universo](technical/data-model/03-universe.md) · [Naves](technical/data-model/04-ships.md) · [Recursos e inventarios](technical/data-model/05-inventory.md) · [Economía](technical/data-model/06-economy.md) · [Operaciones y navegación](technical/data-model/07-operations.md) · [Combate](technical/data-model/08-combat.md) · [Instalaciones](technical/data-model/09-installations.md) · [NPC, misiones y progresión](technical/data-model/10-missions-progression.md) · [Fórmulas y reglas de cálculo](technical/calculation-rules.md).

Partes 1–12 aprobadas: 207 tablas al cierre T04 (208 vigentes tras T05.2, véase §5 quater) (14+14+24+20+17+18+15+15+37+13+20), incluida game_rule_drafts aprobada en T04.6.4. Todas con PK, created_at, updated_at y comentarios SQL de tabla y columna, conforme a revisión estática ORM 9.12.1; migraciones SQL como fuente física. Precisión UTC DATETIME(3) y tipos a validar. Catálogos por código, relaciones y restricciones, reservas, snapshots, una acción principal por jugador, idempotencia y reclamaciones temporales. Nodos reservados/materializados, conocimiento individual, inventarios comunes y libro monetario, stocks NPC y bazar separados, salto múltiple indivisible. Motor de combate común, turnos, huida, resultados y ciclos Nul, instalaciones públicas y bases privadas sin producción, NPC persistentes, misiones personales con generación diaria diferida, contribuciones idempotentes, estadísticas, logros y rankings diarios. Por petición del usuario, catálogo central de fórmulas con ejemplos y pendientes, distinguir parámetros aprobados de ilustrativos. Social, comunicaciones, Outbox y administración completos como diseño. [Social](technical/data-model/11-social-communications.md) · [Administración](technical/data-model/12-administration.md) · [Integridad](technical/schema-integrity.md) · [Migraciones](technical/database-migrations.md) · [Sugerencias OFW](technical/ofw-suggestions.md). No migraciones ejecutadas ni código iniciado.

## 5 ter. Cierre T04 — API y estructura del backend (7/7)

| Parte | Documento | Estado |
|---|---|---|
| 1 | [Estructura, namespaces y dominios](technical/backend-architecture.md) | Aprobada |
| 2 | [Servicios, motores y persistencia](technical/backend-services.md) | Aprobada |
| 3 | [Componentes, rutas y middleware](technical/http-pipeline.md) | Aprobada |
| 4 | [DTO, validación, serialización y errores](technical/api-contract.md) | Aprobada |
| 5 | [Catálogo de endpoints del juego](technical/game-api.md) | Aprobado: 9/9, 209 endpoints tras T11.4 |
| 6 | [Catálogo de endpoints administrativos](technical/admin-api.md) | Aprobado: 8/8, 168 endpoints tras T11.5 |
| 7 | [OpenAPI, clientes e integración final](technical/openapi-angular-clients.md) | Aprobada |

24 dominios, estructura nativa OFW, Service/Model en subcarpetas, Routes plano mientras no exista soporte recursivo validado, clases singulares/tablas plurales (mapeo pendiente de prueba), PSR-4. Inyección acordada por usuario: atributo privado nullable null y inject en constructor de cada componente/servicio para sus propias dependencias. Servicios sin estado mutable de jugador, motores puros y contextos tipados, coordinador transaccional ORM/SQL y resolutores compartidos REST/worker. Catorce middleware candidatos, cinco prefijos /api/v1, identidad separada y conexión conjunta por instancia, validación transaccional. JSON camelCase, BIGINT/DECIMAL exactos como string, UTC ms; booleano físico TINYINT(1) 0/1 CHECK, ORM bool y JSON boolean. Respuestas data/meta o error/meta, códigos estables, traducción Angular, ODTO y validación estricta complementaria, OStreamResponse inicialmente sujeto a prueba de errores globales. Paginación 30/100 por defecto/máximo, cursor o página, revisiones y previsualizaciones, Idempotency-Key UUID v4, SHA-256 canónico y retención 7 días configurable. OpenAPI manual inicial 3.0.3 JSON, clientes separados con swagger-to-angular 1.4.0 y --name/--preserve-http-errors; especificaciones únicas en ApiVoid/public/openapi, sin copias en frontends. Reproducir desde commit exacto y SHA-256, código generado versionado sin edición manual. WS separado. 207 tablas; 2114 columnas y 119 reglas (v0.11.0 añade account_sessions.scope, player_sanctions.revision y ADM-09–12; ECO-08 conserva ID y tasa fijada por lote); 14 sugerencias OFW en backlog separado, sin implementar framework aquí.

## 5 quater. Checkpoint T05.1–T05.3

[Motor del universo y generación procedural](technical/universe-generation.md). T05.1–T05.3 aprobadas; consolidación v0.13.0 parcial por recuperación del chat; siguiente T05.4 — Estrellas, planetas, lunas y órbitas. Geometría entera, nueva nomenclatura, seis natales, circuito reservado, seis corredores protegidos y generación determinista versionada. 208 tablas, 2122 columnas y 370 endpoints REST; se conservan los 119 IDs anteriores de cálculo. No se han recuperado todos los detalles del circuito, algoritmo de reserva ni vectores RNG; no afirmar garantía demostrada ni ejecutar seeds. GDD base conservado; nomenclatura actualizada transversalmente.

## 5 quinquies. Checkpoint T05.4–T05.6C

[Motor del universo](technical/universe-generation.md). T05.1–T05.5 y T05.6 (arquitectura, A–C) aprobadas; siguiente T05.6D — Abundancia y distribución. T05.1–T05.3 conservan las lagunas de recuperación v0.13.0. 208 tablas, 2122 columnas, 370 endpoints REST y 119 identificadores previos de cálculo (precisiones nuevas en el catálogo, sin nuevos IDs en este checkpoint). Nuevos parámetros físicos/orbitales, afiliación, generación económica, 300 compatibilidades de extracción y 120 atmosféricas. Validación matemática separada de pruebas de motor. T05.6D/E, T05.7/8 pendientes; no iniciar implementación.

## 5 sexies. Checkpoint T05.6D–E

T05.1–T05.5 y T05.6 (arquitectura, A–E) aprobadas y consolidadas; siguiente T05.7 — Materialización, persistencia e integración. T05.1–T05.3 conservan las lagunas de recuperación v0.13.0. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 6 sistemas natales, 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC. [Abundancias](technical/universe-generation/06d-abundance-distribution.md) · [Natales](technical/universe-generation/06e-homeworlds.md). Datos declarativos validados; no pruebas del motor, DDL ni certificación de equilibrio.

## 5 septies. Checkpoint T05.7–8

T01–T05 cerrados como diseño (5/15, 33,3 %); siguiente T06 — Motor de acciones, tiempo y concurrencia. T05.7 y T05.8A–E consolidadas; referencias reproducibles, no certificación del motor. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 153 nodos y conexiones comprometidas; seis sistemas natales materializados, 147 posiciones reservadas; 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC. Pendientes trasladados: catálogo final, serialización canónica y ámbitos RNG restantes, búsqueda topológica opcional de producción, orden causal/locks/fencing/reset, cuantificación de recuperación y equipamiento, validación de equilibrio, PHP objetivo y MariaDB, visual T09, seguridad y pruebas. Bloque16 funcional parcial conservado. No implementación hasta T15.

## 5 octies. Checkpoint T06.1–5

T01–T05 cerrados como diseño (5/15, 33,3 %); T06.1–5 aprobados (5/10); siguiente T06.6 — Reservas de recursos, inventario y créditos. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. Sin cambios de esquema, API ni fórmulas identificadas; sin implementación. Reloj UTC y precisión ms, seis estados de operación, worker adaptativo y reparto 6/3/1, READ COMMITTED, jerarquía de bloqueos y barreras causales, lease 30s y cinco reintentos por paso, idempotencia HTTP de siete días y unicidad de negocio. Valores configurables, no pruebas de concurrencia ejecutadas. [T06](technical/action-engine.md). Pendientes: T06.6 reservas y recuperación; T06.7 combate, Nul y fechas efectivas multipaso; T06.8 reset/vencimientos; T06.9 mantenimiento/recuperación; T06.10 validación, registro exhaustivo de locks/dependencias/correlaciones, contrato RNG de acontecimientos; T07/T11/T12/T13/T14 integración, seguridad, rendimiento y pruebas. Se mantienen pendientes T05 y consolidación funcional v0.33.0 parcial. No implementación hasta T15.

## 5 nonies. Checkpoint T06.6–7C

T01–T05 cerrados como diseño (5/15, 33,3 %); T06.1–7 aprobados (7/10); siguiente T06.8 — Reposiciones, vencimientos y tareas periódicas. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. Sin cambios de esquema ni implementación. Reservas especializadas y compromisos atómicos; combate PvP/PvE común, admisión, snapshots, turnos, precisión, huidas, ciclos Nul, pérdidas, botín y rescate. Dos referencias Python reproducidas byte a byte; no validación de producción. [T06](technical/action-engine.md). Pendientes: T06.8 reset/vencimientos y recuperación de ciclos; T06.9 mantenimiento/recuperación y cambios de depósitos; T06.10 RNG privado, registro de locks/dependencias/correlaciones, recuperación de fechas y validación conjunta; T07 presencia/proyecciones/sincronización, T11 seguridad/colusión, T12 rendimiento, T13 integración MariaDB y T14 operación. Rescate ordinario, catálogo final, autonomía y equilibrio pendientes. T05 y consolidación funcional v0.33.0 parcial conservados. No implementación hasta T15.

## 5 decies. Cierre T06 (v0.19.0)

T01–T06 cerrados como diseño (6/15, 40 %); T06.1–10 aprobados (10/10); siguiente T07 — Comunicación en tiempo real. 209 tablas, 2146 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo. Reposiciones y vencimientos, barrera de modo, publicación versionada, recuperación de eventos, RNG privado v1 y referencias reproducibles. +1 tabla event_resolution_runs (17 columnas), +7 columnas existentes y +1 endpoint administrativo. Sin implementación ni DDL. [T06](technical/action-engine.md). Pendientes antes de implementación: registro exhaustivo de locks, dependencias, fechas y correlaciones por dominio; serialización HTTP canónica y JSON duplicado; T07 presencia y Outbox; T08–09 privacidad/UI; T11 secretos y rotación; T12 rendimiento; T13 MariaDB/OFW y pruebas de fallos; T14 despliegue y transiciones. T05, rescate ordinario, catálogos, autonomía, equilibrio y GDD v0.33.0 parcial conservados. No implementación hasta T15.

## 5 undecies. Checkpoint T07.1–5 (v0.20.0)

T01–T06 cerrados como diseño (6/15); T07.1–5 aprobados (5/10); siguiente T07.6 — Catálogo de acontecimientos. 209 tablas, 2148 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo; 14 sugerencias OFW 10 y 3 sugerencias plugin WebSocket. Arquitectura WS CLI con Outbox integrado, protocolo v1 correlacionado, autenticación por ticket y prueba REST, presencia conjunta por instancia, vigencias y canales protegidos. +2 columnas de hashes en player_connections, sin nuevos endpoints REST ni tablas. Sin implementación ni DDL. [T07](technical/realtime.md). Pendientes: T07.6 catálogo y audiencias, T07.7 Outbox y reconciliación de canales, T07.8 resync, T07.9 AsyncAPI/generador y mejoras genéricas plugin, T07.10 validación; T11 secretos y sesión/JSON estricto, T12 rendimiento, T13 integración concurrente, T14 despliegue. Mantener pendientes de T05/T06 (locks/correlaciones, recuperación, equilibrio), rescate ordinario y GDD v0.33.0 parcial. No implementación hasta T15.

[Sugerencias plugin WebSocket](technical/plugin-websocket-suggestions.md).

## 5 duodecies. Cierre T07 (v0.21.0)

T01–T07 cerrados como diseño (7/15, 46,7 %); T07.1–10 aprobados (10/10); siguiente T08 — Arquitectura del frontend. 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Sin implementación ni DDL. Pendientes: T08 estado frontend, T09 UI, T10 administración/recuperación Outbox, T11 sesión/criptografía/JSON estricto, T12 rendimiento, T13 integración concurrente, T14 despliegue, T15 dependencias y plan. Preservar pendientes T05/T06, rescate ordinario y GDD v0.33.0 parcial. Referencia T07 reducida, no certificación de producción.

## 5 terdecies. Checkpoint T08.1–5 (v0.22.0)

T01–T07 cerrados como diseño (7/15); T08.1–5 aprobados (5/10); siguiente T08.6 — Temporizadores, reloj y estado reactivo. 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Sin implementación ni DDL. Pendientes: T08.6–10; T09 interfaz y landing; T10 administración; T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan y dependencias, landing primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Pruebas reales de frontend y librerías pendientes. [T08](technical/frontend.md). Código y documentación públicos durante el desarrollo; entorno jugable restringido al autor y colaboradores autorizados hasta v1. Landing pública como primer hito T15, contratos REST juego/admin y AsyncAPI públicos, enlaces cruzados de README y GitHub desde home. Secretos, datos privados y semillas de producción excluidos. No afirmar cambios de visibilidad ni publicación efectivos. WalletSummary/WalletDetail: misma cartera, diferentes representaciones. Sin cambios en cifras.

## 5 quaterdecies. Cierre T08.6–10 (v0.23.0)

T01–T08 cerrados como diseño (8/15, 53,3 %); T08.1–10 aprobados (10/10); siguiente T09 — Componentes gráficos y sistema de interfaz. 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Reloj estimado RTT/monotónico, ticker compartido, vigilancia temporal, escudo consolidado, ngx-translate y Accept-Language, preferencias concurrentes, PWA sin estado privado persistido, actualización controlada y ciclo de vida; showLog(), showLog('warn') y clearLog() DevTools desarrollo, buffer circular 200 y allowlist. Referencia Python reducida 42 comprobaciones, 384 combinaciones de comandos, 120 permutaciones cartera, 192 combinaciones PWA; no pruebas Angular ni producción. Sin implementación ni DDL. Pendientes: T09 interfaz, tokens y landing; T10 administración; T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan vertical y dependencias, landing primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Pruebas reales de frontend y librerías pendientes. [T08](technical/frontend.md).

## 6. Bloques técnicos

| Bloque | Contenido | Estado |
|---|---|---|
| T01 | [Arquitectura general y separación de aplicaciones](technical/architecture.md) | Aprobado, cinco partes |
| T02 | [Tecnologías, versiones y dependencias](technical/technologies.md) | Aprobado, cinco partes |
| T03 | [Modelo de datos y persistencia](technical/data-model.md) | Aprobado: 12/12 partes, 209 tablas vigentes tras T06 |
| T04 | Arquitectura del backend y API | Aprobado: 7/7 (100 %); T04.5 9/9, T04.6 8/8, T04.7 cerrado |
| T05 | [Motor del universo y generación procedural](technical/universe-generation.md) | Cerrado como diseño: T05.1–8; referencias y pendientes en v0.16.0 |
| T06 | [Motor de acciones, tiempo y concurrencia](technical/action-engine.md) | Aprobado: 10/10, cerrado |
| T07 | [Comunicación en tiempo real](technical/realtime.md) | Aprobado (10/10) |
| T08 | [Arquitectura del frontend](technical/frontend.md) | Cerrado (10/10) |
| T09 | [Componentes gráficos y sistema de interfaz](technical/interface.md) | Cerrado (10/10) |
| T10 | [Aplicación de administración (VoidAdmin)](technical/administration.md) | Cerrado como diseño (11/11) |
| T11 | [Autenticación y seguridad](technical/security.md) | En curso (6/12); siguiente T11.7 |
| T12 | Rendimiento, caché y escalabilidad | Pendiente |
| T13 | Tests y simulaciones | Pendiente |
| T14 | Infraestructura, despliegue y monitorización | Pendiente |
| T15 | Plan de implementación, fases e hitos | Pendiente |

El progreso por bloques (9/15, 60 %) no representa esfuerzo de programación ni avance de v1. La división de los bloques restantes se podrá ajustar de común acuerdo.

## 7. Próximo punto de reanudación

T11 — Autenticación y seguridad. Consultar contratos de autenticación de juego/admin, HTTP, T06/T07, T08 y [cierre T10](technical/administration/11-validation-closure.md) antes de proponer subíndice. T01–T10 aprobados, no repetir. [Void Utils](technical/void-utils.md) forma parte de planificación T15. Sin implementación ni DDL. Pendientes: T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan vertical, landing primer hito. Preservar pendientes anteriores y GDD v0.33.0 parcial. Seguir [protocolo preventivo](continuity.md#protocolo-preventivo-de-continuidad-v0250).

## Checkpoint T09.1–5 (v0.24.0)

T09.1–5 aprobados; reconstrucción documental parcial del acuerdo del 12/12/2026. Sistema de tokens y tema oscuro, Void UI 0.1.0 y Lucide Angular, cabina con doble identidad racial y tres estados, landing pública con generación procedural y layout responsive. Siguiente T09.6 — Mapa interestelar. No se recuperó el ZIP original ni todas las propuestas íntegras; los detalles no recuperados quedan pendientes, sin introducir acuerdos nuevos. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios funcionales, esquema, endpoints, implementación, compilación ni pruebas de navegador. Preservar pendientes anteriores y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. [T09](technical/interface.md).

## Checkpoint T09.6–8 (v0.25.0)

T09.6–8 aprobados y consolidados a partir de la conversación vigente: mapa interestelar SVG con proyección exacta, LOD, carga regional y rutas; monitor orbital de tres niveles, generador SVG determinista y versionado, escala comprimida y reloj común; indicador sencillo compartido con paleta del modelo de nave activa; componentes de dominio, cantidades exactas, reserva oculta, comparadores, transferencias, confirmaciones proporcionales, barra global y estados de presentación. T09.1–8 aprobados (8/10); T09.1–5 conservan sus advertencias de recuperación parcial. T01–T08 cerrados (8/15, 53,3 %); siguiente T09.9 — Animaciones y feedback; T09.10 validación y cierre. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios funcionales, esquema, API, catálogo, implementación, compilación ni pruebas de navegador. Preservar pendientes anteriores y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. [T09](technical/interface.md).

## Checkpoint T09 cerrado (v0.26.0)

T09.9–10 aprobados y consolidados desde la conversación vigente: feedback y animaciones CSS/WAAPI/rAF, iluminación combate > alerta > normal, efectos no autoritativos, avisos 4/4/6/8 s con máximo 3/2, alertas críticas persistentes, movimiento reducido, sonido y música v2; validación conjunta, 108 combinaciones de cabina, matriz teórica 1728, cinco laboratorios dev-only, contraste calculado (borde funcional/foco pendientes), objetivos iniciales 60/30 FPS no medidos. T09 cerrado 10/10; T09.1–5 conservan recuperación parcial, T09.6–10 consolidados. T01–T09 cerrados (9/15, 60 %); siguiente T10 — Aplicación de administración (VoidAdmin). 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios de reglas, esquema, API, catálogo, implementación, compilación ni pruebas de navegador. Conservar pendientes T05–T08, rescate ordinario y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. [T09](technical/interface.md).

## Checkpoint T10.1–3 (v0.27.0)

T10.1–3 aprobados: VoidAdmin independiente REST, tema oscuro exclusivo (sin selector ni tema automático), logo SVG V blanca con triángulo invertido azul, layout administrativo responsive, tablas remotas, formularios auditados, cliente OpenAPI separado, dos roles (Administrador único y colaboradores con iguales permisos salvo gestión de colaboradores), invitaciones, sesiones y perfil; dashboard observacional, modo y salud independientes, indicadores y estadísticas con vigencia, refresco 30s visible/pausable/manual, cuatro gráficos genéricos aprobados para Void UI incremental. T10 abierto 3/11, T01–T09 cerrados 9/15 (60 %); siguiente T10.4 — Gestión de jugadores. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales; SVG de identidad de diseño únicamente. No se modifica repo Void UI ni su v0.1.0 inicial. Conservar pendientes anteriores, rescate ordinario, T09.1–5 y GDD v0.33.0 parcial (tablas de equilibrio bloque16), landing primer hito T15. [T10](technical/administration.md).

## Checkpoint T10.4–6 (v0.28.0)

T10.4–6 aprobados: cuentas/personajes y ocho secciones de ficha, patrimonio y consultas protegidas sin efectos; cartografía global/reservas, inspección topológica, órbitas con previsualización temporal, recursos, versiones y Generation Lab aislado; catálogos por familias, editores tipados, traducciones, borradores persistentes, validación/simulación/rebase/publicación atómica y restauración como nueva versión. Void Utils aprobado por el usuario como librería TypeScript independiente de Angular, tree shakeable, generador visual/orbital y utilidades reutilizables; @osumi/void-utils, osumionline/void-utils, MIT y v0.1.0 como diseño, sin repo ni paquete creados. T10 abierto 6/11; siguiente T10.7. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), landing primer hito T15. Bocetos sintéticos, no valores de balance. [T10](technical/administration.md) · [Void Utils](technical/void-utils.md).

## Checkpoint T10.7–9 (v0.29.0)

T10.7–9 aprobados: ocho paneles estadísticos, explorador de métricas, cobertura, matriz PvP y comparador de versiones, Balance Lab aislado; moderación con evidencia protegida, resolución atómica, medidas combinadas y acceso restringido; monitor de operaciones, incidencias, retry y retry-work, inspección económica, integridad y once correcciones tipadas con preview y trazabilidad. Sin ajustes automáticos, CRUD arbitrario ni efectos de consulta. T10 abierto 9/11; siguiente T10.10. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), instrumentación/retención T12/T14, seguridad T11, landing primer hito T15. Void Utils aprobada, todavía sin repo ni paquete. Bocetos sintéticos, no valores de balance. [T10](technical/administration.md).

## Checkpoint cierre T10 (v0.30.0)

T10.10–11 aprobados: mantenimiento y barrera de modo, comunicaciones globales/individuales, salud e instancias, tareas periódicas y recuperación, Outbox y auditoría; revisión de cobertura documental de 163 combinaciones método/ruta únicas en T04.6, navegación y dominios consolidados, diez componentes Void UI identificados (incl. vui-diff-viewer progresivo), Void Utils y laboratorios admin sintéticos excluidos de producción, recorridos integrales y criterios de aceptación. T10 cerrado 11/11, T01–T10 cerrados 10/15 (66,7 %). 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales; sólo recuento documental admin recalculado. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (bloque16), instrumentación/retención T12/T14, recuperación Outbox T13, seguridad T11, landing primer hito T15. Void Utils aprobada, todavía sin repo ni paquete. Bocetos sintéticos, no valores de balance. Nombre candidato de tarea collectGameMetrics según T06.8. Siguiente T11 — Autenticación y seguridad. [T10](technical/administration.md) · [Cierre](technical/administration/11-validation-closure.md).

## 8. Historial técnico

| Versión | Fecha | Cambios |
|---|---|---|
| 0.1.0 | 2026-12-09 | T01 aprobado en cinco partes. Tres repositorios, monolito modular, REST+WSS con conectividad conjunta, migración OFW 9→10, plugin WebSocket, Outbox MariaDB, Game Worker, intervalos iniciales de 5 s, arquitectura mínima hasta v1 y crecimiento por mediciones. Inicio del TDD; sin cambios en reglas de juego. |
| 0.2.0 | 2026-12-09 | T02 aprobado en cinco partes. PHP 8.6, plugin WebSocket 2.0.0, MariaDB 12.3.3, Angular 22, Node 26, SCSS, tipado explícito y ESLint, Void UI como cuarto repositorio, ngx-translate, OpenAPI y generación de clientes, convenciones de persistencia, testing y política de actualizaciones. T03 siguiente. |
| 0.3.0 | 2026-12-10 | Checkpoint parcial T03: partes 1–7 aprobadas, 107 tablas, diccionario por dominio, PK/timestamps/comentarios obligatorios tras revisión ORM, correcciones cruzadas y continuidad. T03 abierto; siguiente parte 8 — Combate. Sin cambios del GDD ni implementación. |
| 0.4.0 | 2026-12-10 | Segundo checkpoint T03: partes 1–10 aprobadas, 174 tablas y 1728 columnas, 67 tablas nuevas de combate, instalaciones, NPC/misiones/progresión; reconocimiento destacado, integración de relaciones y catálogo central de fórmulas. Siguiente parte 11 — Social y comunicaciones. Sin cambio GDD ni implementación. |
| 0.5.0 | 2026-12-10 | Cierre T03: 206 tablas, 2092 columnas de diseño, 111 reglas de cálculo; social/administración, integridad, migraciones, ubicación compartida y sugerencias OFW. Siguiente T04. Sin código ni DDL ejecutado. |
| 0.6.0 | 2026-12-10 | Checkpoint T04.1–4 aprobadas, estructura, DI, servicios, transacciones, HTTP, DTO, serialización y errores; 14 sugerencias OFW; TINYINT(1) para booleanos. T04.5 siguiente. Sin código ni DDL ejecutado. |
| 0.7.0 | 2026-12-10 | T04.5.1–3 aprobadas: 84 endpoints, dos columnas de identidad, 113 reglas de cálculo, INV-04 repostaje entero, máximos de viaje interno y escáner estacionario. T04.5.4 siguiente. Sin código ni DDL ejecutado. |
| 0.8.0 | 2026-12-10 | T04.5.4–6 aprobadas: 69 endpoints nuevos, 153 acumulados; 206 tablas/2095 columnas, 115 reglas. Revisiones comercio, repostaje, instalaciones y doble huida/supresión automática. Siguiente T04.5.7 NPC y misiones. Sin código ni DDL ejecutado. |
| 0.9.0 | 2026-12-10 | T04.5.7–9 aprobadas: 54 endpoints nuevos, 207 acumulados, catálogo juego completo; 206 tablas/2097 columnas, 115 reglas. featured_mission_id, interstellar_travels; nombre público mínimo6 tras trim, sin emojis y espacios interiores. Siguiente T04.6 VoidAdmin. Sin código ni DDL ejecutado. |
| 0.10.0 | 2026-12-10 | T04.6.1–4 aprobadas (22+30+24+17=93 admin, 300 totales). 207 tablas/2112 columnas, 115 reglas. admin_tokens.target_email, game_rule_drafts, bazaar_listings.commission_rate; publicación atómica, consultas observacionales auditadas, laboratorio aislado. Siguiente T04.6.5. Sin código ni DDL ejecutado. |
| 0.11.0 | 2026-12-11 | T04.6.5–8 aprobadas (10+24+14+21=69 admin nuevos); 162 admin y 208 juego (370 totales). 207 tablas/2114 columnas/119 reglas. account_sessions.scope, player_sanctions.revision; moderación, correcciones, estadísticas, mantenimiento y auditoría. T04.6 cerrado, siguiente T04.7. Sin código ni DDL ejecutado. |
| 0.12.0 | 2026-12-11 | T04.7 aprobado, cierre T04 (7/7), T01–T04 4/15. OpenAPI 3.0.3 JSON en public de ApiVoid; clientes separados con swagger-to-angular 1.4.0, mejoras STA-01/02 implementadas y auditorías V01–03 revisadas; sin copias JSON en frontends; WS separado. 370 endpoints, 207 tablas, 2114 columnas, 119 reglas, 14 sugerencias OFW. Siguiente T05. Sin código ni DDL ejecutado. |
| 0.13.0 | 2026-12-11 | Reconstrucción parcial del checkpoint T05.1–T05.3. Nomenclatura S#X#Y, seis natales, circuito y corredores, semilla/RNG versionados; nueva tabla universe_expansion_corridors (8 campos). 208 tablas, 2122 columnas, 370 endpoints. Siguiente T05.4. No código ni DDL ejecutado. |
| 0.14.0 | 2026-12-11 | T05.4–T05.6C aprobadas; contenido físico/orbital, afiliación, recursos, instalaciones, NPC y atmósferas. 208 tablas, 2122 columnas, 370 endpoints; 119 IDs previos conservados. T05.6D siguiente. Lagunas v0.13.0 pendientes. Sin implementación ni DDL. |
| 0.15.0 | 2026-12-11 | T05.6D–E aprobadas, seis sistemas natales consolidados y validación estática. 208 tablas, 2122 columnas, 370 endpoints; 119 IDs conservados. T05.7 siguiente. Pendientes topología/RNG y balance; no implementación. |
| 0.16.0 | 2026-12-11 | T05 cerrado como diseño; T05.7 y T05.8A–E consolidadas. Referencias de topología, RNG, simulación y balance reproducidas. T06 siguiente. Sin cambios de esquema ni implementación. |
| 0.17.0 | 2026-12-11 | T06.1–5 aprobados y consolidados; reloj, ciclo de vida, worker, transacciones/causalidad y reclamaciones/idempotencia. Siguiente T06.6. Sin cambios de esquema ni implementación. |
| 0.18.0 | 2026-12-11 | T06.6 y T06.7A–C aprobados y consolidados; reservas, combate y dos referencias reproducibles. Siguiente T06.8. Sin cambios de esquema ni implementación. |
| 0.19.0 | 2026-12-11 | T06.8–10 aprobados; T06 cerrado 10/10, siguiente T07. 209 tablas, 2146 columnas, 371 endpoints, 119 cálculos. Referencia temporal Python/PHP, sin implementación ni DDL. |
| 0.20.0 | 2026-12-12 | T07.1–5 aprobados; siguiente T07.6. 209 tablas, 2148 columnas, 371 endpoints, 119 cálculos; 3 sugerencias plugin. Sin implementación. |
| 0.21.0 | 2026-12-12 | T07 cerrado 10/10; siguiente T08. 209 tablas, 2149 columnas, 371 REST, 58 eventos, 32 notificaciones, 5 mejoras plugin, plan librerías y referencia T07. Sin implementación. |
| 0.22.0 | 2026-12-12 | T08.1–5 aprobados; siguiente T08.6. Desarrollo público, landing primer hito, contratos públicos, README cruzados; WalletSummary/WalletDetail. 209 tablas, 2149 columnas, 371 REST, 58 eventos; sin implementación. |
| 0.23.0 | 2026-12-12 | T08 cerrado 10/10; siguiente T09. Reloj, i18n, PWA, ciclo de vida, showLog y referencia reproducible. 209 tablas, 2149 columnas, 371 REST, 58 eventos; sin implementación. |
| 0.24.0 | 2026-12-12 | T09.1–5 aprobados; recuperación documental parcial. Tokens, Void UI, cabina, landing procedural y responsive. Siguiente T09.6. Sin cambios de cifras ni implementación. |
| 0.25.0 | 2026-12-12 | T09.6–8 aprobados (8/10); mapa SVG, monitor orbital y generador versionado, indicador de nave, componentes de dominio y protocolo preventivo. Siguiente T09.9. Sin cambios de cifras ni implementación. |
| 0.26.0 | 2026-12-12 | T09.9–10 aprobados; T09 cerrado 10/10. Animaciones, feedback, laboratorios y validación prevista, contraste calculado. T01–T09 cerrados 9/15 (60 %); siguiente T10. Sin cambios de cifras ni implementación. |
| 0.27.0 | 2026-12-12 | T10.1–3 aprobados (3/11); arquitectura VoidAdmin, tema oscuro, logo SVG, colaboradores y dashboard; gráficos Void UI aprobados. Siguiente T10.4. Sin cambios de cifras ni implementación. |
| 0.28.0 | 2026-12-12 | T10.4–6 aprobados (6/11); jugadores, universo, catálogos y borradores; Void Utils independiente y tree shaking. Siguiente T10.7. Sin cambios de cifras ni implementación. |
| 0.29.0 | 2026-12-12 | T10.7–9 aprobados (9/11); estadísticas y Balance Lab, moderación, operaciones/incidencias e integridad/correcciones. Siguiente T10.10. Sin cambios de cifras ni implementación. |
| 0.30.0 | 2026-12-12 | T10.10–11 aprobados; cierre T10 (11/11), 10/15 bloques técnicos; sistema, auditoría, validación y vui-diff-viewer. Siguiente T11. Sin cambios de cifras ni implementación. |

## Consolidación T11.1–3 — v0.31.0

T11.1–3 aprobados (3/12), T01–T10 cerrados como diseño (10/15, 66,7 %); siguiente T11.4 — Sesiones HTTP y gestión de credenciales. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC. Argon2id 64 MiB/3/1 verificado por usuario en PHP CLI 8.6.0 (72,53 ms/66,63 ms), intl/mbstring/pcre OK, ICU 76.1; FPM y concurrencia pendientes. Verificación jugador exige token y password, única ampliación de entrada, sin rutas ni columnas nuevas. Plugin 2.1.0 publicado, integración T13 pendiente; contrato admin público ya aprobado. No código/DDL/pruebas reales de aplicación. Cinco proyectos principales, landing primer hito T15. Mantener pendientes de GDD v0.33.0 parcial, T05/T06/T07/T08/T09, rescate ordinario, fase gráfica C y revisión de vestigios; T12–15 intactos. [Detalle T11](technical/security.md).

## Consolidación T11.4–6 (v0.32.0)

T11.1–6 aprobados (6/12, 50 %); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11.7 — Autorización y control de acceso. 212 tablas, 2177 columnas, 377 endpoints REST (209 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC. +3 tablas MFA (27 columnas), +1 columna admin_sessions, +1 REST juego, +5 REST admin desde v0.31.0. No DDL, código de producción ni pruebas de integración. Sesiones normales de jugador deslizantes7d, cookie30d renovable transparentemente sin rotación inicial, sin límite absoluto ni avisos; admin8h/30min, TOTP obligatorio y reauth5min. Plugin2.1.0: integración de diseño WS-S01–04, ticket HMAC versionado y proof, no cambio de presencia. Prevalece este checkpoint sobre resúmenes históricos. Mantener todos los pendientes previos: GDD v0.33.0 parcial, recuperación T09.1–5 parcial, T05 topología/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración y Outbox T13, T08 validaciones, fase gráfica C y revisión de 50 vestigios. T11.7–12 autorización, HTTP/navegador, criptografía, abuso, privacidad y cierre; T12 rendimiento, T13 pruebas reales, T14 Plesk/operación/copias/retenciones, T15 planificación de cinco proyectos y landing primer hito. Desarrollo público, juego restringido hasta v1, contratos públicos; no iniciar implementación hasta planificación aprobada.

[Índice T11](technical/security.md).
