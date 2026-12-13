# Void Universe — Documentación de diseño

**Versión funcional:** GDD 0.32.1 + cierre v0.33.0 parcial. **Versión técnica:** TDD 0.35.0 · 13 de diciembre de 2026.

[Game Design Document (GDD)](void-universe-gdd.md) — punto de entrada y fuente de reglas generales, decisiones, fases e historial.

[Continuidad del proyecto](continuity.md) — punto exacto de reanudación, decisiones y pendientes.

[Historia común](lore/history.md) · [Guía de lore](lore/README.md) · [50 vestigios](lore/fragments.md)

[Universo y generación procedural — bloque 02](universe.md) — diseño de estructura, conexiones, exploración y expansión (cerrado a nivel conceptual). 

[Estrellas, planetas y lunas — bloque 03](celestial-bodies.md) — composición, exploración, instalaciones, sistemas natales y generador gráfico (cerrado a nivel conceptual).

[Tiempo, acciones y navegación — bloque 04](time-actions-navigation.md) — tiempo persistente, acción individual, exploración temporal, pantalla Sistema, navegación orbital, combustible, cancelación, rutas y notificaciones (cerrado a nivel conceptual; incluye Veltrio, Astralio y rescate de emergencia).

[Naves y equipamiento — bloque 05](ships-equipment.md) — clases, modelos, tecnología universal, componentes, hangar natal ampliable en diez niveles, almacén de mercancías, compraventa, componentes y talleres con reposición nocturna (cerrado a nivel conceptual y gráfico).

[Catálogo de naves e identidad gráfica](ship-catalog.md) — 41/41 imágenes aprobadas y rutas presentes en GitHub (36 jugables y 5 Nul).

[Recursos y extracción — bloque 06](resources.md) — cerrado conceptualmente y gráficamente; 25/25 ilustraciones aprobadas y subidas según confirmación del usuario. Revisión editorial de vestigios pendiente.

[Inventarios y almacenamiento — bloque 07](inventory-storage.md) — cerrado conceptualmente: capacidades, niveles de hangar, transferencias, descarte, repostaje y recuperación de carga.

[Economía y comercio — bloque 08](economy-trade.md) — cerrado conceptualmente: mercados NPC, precios, reputación, comercio directo, cartografía, bazar universal, naves, componentes y recuperación económica.

[NPC y misiones — bloque 10](npcs-missions.md) — cerrado conceptualmente: NPC persistentes, encargos diarios personales, objetivos, recompensas, diplomacia, iniciación y misiones especiales.

[Catálogo de NPC](npc-catalog.md) — 36 personajes natales y 72 retratos procedurales; 18/18 láminas aprobadas; 108/108 retratos individuales WebP publicados.

[Combate — bloque 11](combat.md) — cerrado conceptualmente: rondas, equipamiento, Nul, PvP, huida, pérdidas, botín, rescate y reparación.

[Catálogo gráfico de componentes de combate](combat-components.md) — 35/35 diseños aprobados, siete láminas aprobadas; 35/35 individuales WebP publicados.

[Instalaciones, bases y construcción — bloque 12](installations.md) — cerrado conceptualmente; instalaciones públicas, hangares, bases logísticas, construcción, servicios y economía.

[Catálogo gráfico de instalaciones](installation-catalog.md) — 48/48 diseños individuales WebP publicados, ocho láminas aprobadas.

[Interacción social — bloque 13](social.md) — cerrado conceptualmente: perfiles, presencia local, amistades, mensajes privados, bloqueo, denuncias y moderación básica; sin organizaciones en v1.

[Progresión y objetivos — bloque 14](progression.md) — cerrado conceptualmente: estadísticas, historial, récords, colecciones, logros y seis clasificaciones con participación activada por defecto y exclusión voluntaria.

[Catálogo de logros](achievement-catalog.md) — 42 logros, siete categorías, condiciones aprobadas; sin ilustraciones nuevas.

[Interfaz y experiencia de usuario — bloque 15](interface-ux.md) — seis partes aprobadas: cabina modular con doble identidad racial, terminales, navegación orbital, gestión, combate, progresión, comunicaciones y acceso.

[Identidad gráfica y recursos de interfaz](interface-art.md) — logotipo, símbolo, monocromo, icono PWA, favicon y 18 cabeceras apaisadas publicados; equipo no bélico diferido hasta cerrar catálogo.

[Ideas para futuras versiones](future-versions.md) — ampliaciones no comprometidas, incluido refinado/fabricación y organizaciones; evolución incremental según necesidades reales.

[Administración y equilibrio — bloque 16](administration-balance.md) — aprobado; consolidación documental v0.33.0 parcial. Véase [cierre funcional](block-16-continuity.md).

**Diseño funcional aprobado: 15/15 bloques (100 %).** El GDD maestro conserva v0.32.1 hasta completar la consolidación funcional. 330 recursos publicados (325 WebP y 5 PNG) según última auditoría, sin recortes pendientes; bloque 09 fuera de v1. Sonido y música para v2.

## Diseño técnico

[Technical Design Document (TDD) v0.35.0](technical-design.md) · [T01 — Arquitectura general](technical/architecture.md) · [T02 — Tecnologías, versiones y dependencias](technical/technologies.md) · [T03 — Modelo de datos y persistencia](technical/data-model.md) · [Fórmulas y reglas de cálculo](technical/calculation-rules.md) · [Plugin WebSocket 2.1.0](technical/websocket-v2.1.0.md) ([histórico 2.0.0](technical/websocket-v2.0.0.md)) · [Integridad](technical/schema-integrity.md) · [Migraciones](technical/database-migrations.md) · [Sugerencias OFW 10](technical/ofw-suggestions.md). [T04.1 Arquitectura backend](technical/backend-architecture.md) · [T04.2 Servicios](technical/backend-services.md) · [T04.3 HTTP](technical/http-pipeline.md) · [T04.4 Contrato](technical/api-contract.md). T01–T11 aprobados como diseño (11/15, 73,3 %); T04 cerrado (7/7); [T04.5 Catálogo del juego](technical/game-api.md), partes 5.1–9 aprobadas (210 endpoints, 9/9; ampliaciones T11.4/11). [T04.6 Catálogo de VoidAdmin](technical/admin-api.md), partes 6.1–8 aprobadas (168 endpoints, 8/8; ampliación T11.5). Total 378 endpoints, 213 tablas, 2186 columnas y 119 IDs de cálculo previos. [T04.7 OpenAPI y clientes Angular](technical/openapi-angular-clients.md) aprobado; [T05 — Motor del universo y generación procedural](technical/universe-generation.md): T01–T05 cerrados como diseño (5/15, 33,3 %). T05.7 y T05.8A–E consolidadas; referencias reproducibles, no certificación del motor. [Materialización](technical/universe-generation/07-materialization.md) · [Validación](technical/universe-generation/08-validation.md) · [Referencias](technical/universe-generation/validation/README.md). [Abundancias](technical/universe-generation/06d-abundance-distribution.md) · [Natales y validación](technical/universe-generation/06e-homeworlds.md). [T06 — Motor de acciones, tiempo y concurrencia](technical/action-engine.md): T06.1–10 aprobados (10/10). [T07 — Comunicación en tiempo real](technical/realtime.md): T07.1–10 aprobados (10/10). [T08 — Arquitectura del frontend](technical/frontend.md): T08.1–10 aprobados (10/10); [T09 — Componentes gráficos y sistema de interfaz](technical/interface.md): T09 cerrado (10/10; T09.1–5 recuperación parcial). [T10 — Aplicación de administración](technical/administration.md): T10 cerrado (11/11); [cierre T10.11](technical/administration/11-validation-closure.md); [T11 — Autenticación y seguridad](technical/security.md): T11 cerrado (12/12); [T12 — Rendimiento, caché y escalabilidad](technical/performance.md): T12.1–3 aprobados (3/10); siguiente T12.4. [Registro SEC](technical/security/threat-register.md). [Void Utils](technical/void-utils.md). [Referencia T08](technical/frontend/validation/README.md). [Sugerencias plugin WebSocket (5)](technical/plugin-websocket-suggestions.md) · [Plan de librerías AsyncAPI/WS](technical/asyncapi-to-angular-development-plan.md) · [Referencia T07](technical/realtime/validation/README.md). [Referencias del motor temporal](technical/action-engine/validation/README.md). Desarrollo público, acceso jugable restringido hasta v1; landing primer hito. [Política de publicación y enlaces](technical/public-development.md). Sin código iniciado.

## Civilizaciones

| Raza | Ficha | Vestigios | Recursos |
|---|---|---|---|
| Humanos | [Ficha](races/humans/race.md) | [Fragmentos](races/humans/fragments.md) | [Imágenes](races/humans/images/) · [Avatares](races/humans/avatars/) · [Naves](races/humans/ships/) · [NPC](races/humans/npcs.md) |
| Nexari | [Ficha](races/nexari/race.md) | [Fragmentos](races/nexari/fragments.md) | [Imágenes](races/nexari/images/) · [Avatares](races/nexari/avatars/) · [Naves](races/nexari/ships/) · [NPC](races/nexari/npcs.md) |
| Varkhan | [Ficha](races/varkhan/race.md) | [Fragmentos](races/varkhan/fragments.md) | [Imágenes](races/varkhan/images/) · [Avatares](races/varkhan/avatars/) · [Naves](races/varkhan/ships/) · [NPC](races/varkhan/npcs.md) |
| Aqualis | [Ficha](races/aqualis/race.md) | [Fragmentos](races/aqualis/fragments.md) | [Imágenes](races/aqualis/images/) · [Avatares](races/aqualis/avatars/) · [Naves](races/aqualis/ships/) · [NPC](races/aqualis/npcs.md) |
| Elyth | [Ficha](races/elyth/race.md) | [Fragmentos](races/elyth/fragments.md) | [Imágenes](races/elyth/images/) · [Avatares](races/elyth/avatars/) · [Naves](races/elyth/ships/) · [NPC](races/elyth/npcs.md) |
| Kryon | [Ficha](races/kryon/race.md) | [Fragmentos](races/kryon/fragments.md) | [Imágenes](races/kryon/images/) · [Avatares](races/kryon/avatars/) · [Naves](races/kryon/ships/) · [NPC](races/kryon/npcs.md) |
| Nul | [Ficha](races/_nul/race.md) | [Fragmentos](races/_nul/fragments.md) | [Imágenes](races/_nul/images/) · [Naves](races/_nul/ships/) |

## Convenciones de mantenimiento

- Las reglas generales se modifican en el GDD. El diseño detallado de los bloques 02, 03, 04, 05, 06, 07, 08 y 10 se conserva en `universe.md`, `celestial-bodies.md`, `time-actions-navigation.md`, `ships-equipment.md`, `resources.md`, `inventory-storage.md`, `economy-trade.md` y `npcs-missions.md`, respectivamente. La historia común se modifica en `lore/history.md` y los datos narrativos particulares en `races/<raza>/race.md`. El bloque 13 se documenta en `social.md`; el bloque 14 en `progression.md` y `achievement-catalog.md`; el bloque 15 en `interface-ux.md` y `interface-art.md`; las ideas fuera del alcance de v1 se registran en `future-versions.md` sin convertirlas en requisitos. Evitar duplicar reglas; actualizar los resúmenes afectados cuando corresponda.
- En `lore/fragments.md` se conservan los 50 textos coleccionables y su estado editorial; los archivos raciales enlazan al catálogo central. No confundir un rumor con un hecho aprobado.
- `images/` contiene `emblem.webp` y `civilization.webp`; `avatars/` contiene los seis retratos de cada raza jugable (`avatar-01.webp` a `avatar-06.webp`, 512 × 512 píxeles). Los 36 retratos individuales están recortados y subidos según confirmación del usuario. Véase [catálogo gráfico](void-universe-gdd.md#34-catálogo-gráfico-inicial-aprobado). Los `.gitkeep` de carpetas NPC son marcadores de trabajo y no cuentan como recursos gráficos. La resolución efectiva de los WebP no se ha verificado en esta revisión.
- `ships/` almacena WebP cuadrados por código de modelo en minúsculas (resolución objetivo 1024 × 1024). Los 41 WebP de naves están presentes en GitHub. Véase [catálogo](ship-catalog.md).
- `resources/minerals/` y `resources/gases/` alojan las 25 ilustraciones aprobadas (15 minerales y 10 gases), según confirmación del usuario. Las rutas de catálogo se documentan en `resources.md`; rutas y tamaños verificados, dimensiones y contenido binario sin inspeccionar.
- `npc-catalog.md` y las fichas `races/<raza>/npcs.md` registran los 108 retratos generados, sus rutas y su publicación completa.
- El GDD registra los cambios de versión del conjunto. El historial detallado de cada archivo queda en Git.
- El usuario es quien incorpora y publica los archivos en los repositorios. Árbol de `main` verificado el 8 de diciembre de 2026: `80af178aa16dd71f36e1030cf48ea7a772afcde4`. 330 recursos publicados (325 WebP y 5 PNG), con las 18 cabeceras y los cinco PNG de identidad en las rutas acordadas y tamaños no nulos. Sin lienzos gráficos pendientes. Comprobación de rutas, extensiones y tamaños; no se han inspeccionado los binarios remotos, dimensiones ni transparencia. No hay código de juego todavía.

## Checkpoint técnico v0.31.0

T11.1–3 aprobados (3/12), T01–T10 cerrados como diseño (10/15, 66,7 %); siguiente T11.4 — Sesiones HTTP y gestión de credenciales. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC. Argon2id 64 MiB/3/1 verificado por usuario en PHP CLI 8.6.0 (72,53 ms/66,63 ms), intl/mbstring/pcre OK, ICU 76.1; FPM y concurrencia pendientes. Verificación jugador exige token y password, única ampliación de entrada, sin rutas ni columnas nuevas. Plugin 2.1.0 publicado, integración T13 pendiente; contrato admin público ya aprobado. No código/DDL/pruebas reales de aplicación. Cinco proyectos principales, landing primer hito T15. Mantener pendientes de GDD v0.33.0 parcial, T05/T06/T07/T08/T09, rescate ordinario, fase gráfica C y revisión de vestigios; T12–15 intactos. [Índice T11](technical/security.md) · [Plugin 2.1.0](technical/websocket-v2.1.0.md).

## Checkpoint técnico v0.32.0

T11.1–6 aprobados (6/12, 50 %); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11.7 — Autorización y control de acceso. 212 tablas, 2177 columnas, 377 endpoints REST (209 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC. +3 tablas MFA (27 columnas), +1 columna admin_sessions, +1 REST juego, +5 REST admin desde v0.31.0. No DDL, código de producción ni pruebas de integración. Sesiones normales de jugador deslizantes7d, cookie30d renovable transparentemente sin rotación inicial, sin límite absoluto ni avisos; admin8h/30min, TOTP obligatorio y reauth5min. Plugin2.1.0: integración de diseño WS-S01–04, ticket HMAC versionado y proof, no cambio de presencia. Prevalece este checkpoint sobre resúmenes históricos. Mantener todos los pendientes previos: GDD v0.33.0 parcial, recuperación T09.1–5 parcial, T05 topología/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración y Outbox T13, T08 validaciones, fase gráfica C y revisión de 50 vestigios. T11.7–12 autorización, HTTP/navegador, criptografía, abuso, privacidad y cierre; T12 rendimiento, T13 pruebas reales, T14 Plesk/operación/copias/retenciones, T15 planificación de cinco proyectos y landing primer hito. Desarrollo público, juego restringido hasta v1, contratos públicos; no iniciar implementación hasta planificación aprobada.

[Seguridad T11](technical/security.md) · [Sesiones](technical/security/04-http-sessions.md) · [MFA](technical/security/05-administrative-authentication.md) · [WS](technical/security/06-websocket-security.md).

## Checkpoint técnico v0.33.0 — T11.7–9

T11.1–9 aprobados (9/12, 75 %); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11.10 — Protección contra abusos y trampas. 212 tablas, 2178 columnas, 377 endpoints REST (209 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC y 15 middlewares candidatos de aplicación. +1 columna `event_resolution_runs.rng_seed` respecto a v0.32.0; ningún nuevo endpoint ni tabla. PHP 8.6 mínimo, `SortDirection` nativo, Sodium y arquitectura 64 bits comprobados en CLI del usuario; FPM e integración pendientes. T11.7: 28 rutas administrativas con autenticación reciente y política explícita por ruta; T11.8: CSP, CORS/CSRF, JSON estricto, caches y build mínimo; T11.9: cuatro familias independientes, cifrado MFA, rotación y RNG persistente. Sesión ordinaria jugador deslizante7d, cookie30d renovable sin caducidad absoluta ni avisos; admin8h/30min MFA obligatorio, reauth5min. Plugin 2.1.0, WS-S01–04 integradas en diseño. Cinco proyectos principales, desarrollo público y juego restringido hasta v1, landing primer hito. No DDL, código de producción ni pruebas de integración. Prevalece este checkpoint sobre resúmenes históricos, sin alterar sus referencias de validación.

Conservar pendientes: GDD v0.33.0 parcial (bloque16 y tablas numéricas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración real de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C arte equipo no combate y revisión editorial de vestigios. T11.10 cuotas y abuso; T11.11 privacidad/retención; T11.12 cierre; T12 rendimiento/índices/capacidad; T13 pruebas reales, recuperación, cobertura de rutas y vectores; T14 despliegue, Plesk, HTTPS, CSP, configuración privada, backups y rotación/recuperación; T15 plan incremental. No reemplazar contratos RNG ni resolver por inferencia los pendientes. Próxima pausa tras T11.12, TDD v0.34.0.


## Checkpoint técnico v0.34.0 — cierre T11

T01–T11 cerrados como diseño (11/15, 73,3 %); T11.1–12 aprobados (12/12). Siguiente T12 — Rendimiento, caché y escalabilidad. 213 tablas, 2186 columnas, 378 endpoints REST (210 juego, 168 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 22 amenazas SEC con controles diseñados (no verificados), 28 rutas de reauth, 5 familias criptográficas, 14 sugerencias OFW10 y 5 mejoras plugin (4 publicadas, 1 aplazada). T11 añade 4 tablas/37 columnas/7 REST desde v0.31.0; respecto a v0.33.0 +1 tabla `security_rate_limits` (8 columnas), +1 REST cierre cuenta, 6 columnas existentes pasan a nullable y estado admin `retired`. 15 middlewares distintos: en T11.10 se amplía RateLimitMiddleware ya incluido en los 14 de T04, no se duplica; la cifra 16 de la propuesta oral contabilizaba dos veces el mismo middleware. No DDL, código de producción ni pruebas de integración. [Cierre T11](technical/security/12-validation-closure.md).

Conservar todos los pendientes previos: GDD v0.33.0 parcial (bloque16 y tablas numéricas exactas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración real de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C equipo no bélico y revisión editorial de 50 vestigios. T12 índices, EXPLAIN, límites/capacidad, contención, memoria/Argon2id y aislamiento del servidor compartido; T13 cobertura/contratos/seguridad/concurrencia/retención; T14 Plesk, FPM, proxy, claves, backups, reconciliación de cierres/revocaciones, permisos, correo y privacidad; T15 plan vertical de cinco proyectos, dos librerías auxiliares pendientes, landing primer hito. Añadir páginas públicas `/terms` y `/privacy`, textos versionados/revisados, aceptación expresa de versión de términos (persistencia y contrato por diseñar en T15, no contabilizados), información de cookies y canal de derechos. Antes de abrir registro público validar puertas de seguridad, integridad, navegador, operación y privacidad. No implementar hasta planificación aprobada. Usuario realiza commits. Este checkpoint prevalece sobre cifras/pendientes históricos sin reescribir evidencias previas.

## Checkpoint técnico v0.35.0 — T12.1–3

T01–T11 cerrados como diseño (11/15, 73,3 %); T12.1–3 aprobados (3/10, 30 %). Siguiente T12.4 — Rendimiento de la API REST. 213 tablas, 2186 columnas, 378 REST (210 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 22 amenazas SEC, 15 middlewares distintos, 5 familias criptográficas, 28 rutas de reauth, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 330 recursos gráficos y 5 proyectos principales. Sin cambios de esquema, API, dependencias, configuración ni código de producción. [T12](technical/performance.md).

Decisión expresa: servidor actual para desarrollo, primera implantación y pruebas privadas con 5–10 usuarios autorizados (funcionalidad, textos, experiencia, equilibrio); no dimensionar para lanzamiento público. Si las pruebas son satisfactorias y se aprecia potencial, decidir después nuevo servidor y dominio propio; lanzamiento no comprometido. Código/documentación públicos, entorno jugable restringido; landing primer hito. Los escenarios 25/100/250/500 son referencias futuras, no requisitos de la prueba privada. Diagnóstico pasivo de 13/12/2026, LXC y dos CPU lógicas visibles, 4 GiB, MemAvailable 2608 MiB en una captura, 30 GiB disco asignado; métricas globales no atribuibles sin verificar, última muestra /init.scope no global. No prueba de estrés ni capacidad demostrada. Presupuesto incremental orientativo 512–768 MiB y 2 GiB disco; FPM ondemand 3 hijos candidato, no aplicado. MariaDB buffer pool 128 MiB, max_connections151 y durabilidad actual sin modificaciones. Registro de índices candidatos y pruebas DBPERF-01–15, pendientes DDL/EXPLAIN/ANALYZE. [Evidencia](technical/performance/validation/server-baseline.md).

Mantener todos los pendientes previos: GDD v0.33.0 parcial (bloque16 y tablas numéricas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C gráfica y revisión editorial de50 vestigios. T11 seguridad, privacidad, cierre de cuenta, aceptación/versionado de términos, páginas /terms y /privacy, revisión legal y recuperación siguen pendientes de implementación y validación. T12.4 REST, T12.5 caché, T12.6 worker, pausa v0.36.0; T12.7 WS/Outbox, T12.8 frontend, T12.9 crecimiento, T12.10 cierre y v0.37.0. T13 pruebas reales, T14 Plesk/cgroups/operación/secretos/restauración, T15 planificación de cinco proyectos y landing. No iniciar implementación hasta plan aprobado. Prevalece este checkpoint sobre resúmenes históricos sin alterar sus evidencias.

