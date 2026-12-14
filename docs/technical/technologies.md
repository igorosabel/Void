# T02 — Tecnologías, versiones y dependencias

**TDD:** 0.2.0 · 9 de diciembre de 2026  
**Estado:** cinco partes aprobadas.  
[Documento maestro](../technical-design.md) · [Arquitectura T01](architecture.md) · [Continuidad](../continuity.md)

Las versiones son referencias iniciales, no versiones congeladas hasta v1. Los nombres de scripts, directorios, tipos de campos y APIs de componentes son candidatos que se concretarán al implementar. Las pruebas de compatibilidad y las mediciones de ApiVoid aún no se han realizado. No se inicia código en este bloque. Desarrollo público; entorno jugable restringido al autor y colaboradores autorizados hasta v1. Dimensionar para necesidades reales, no para una población hipotética. [Política pública](public-development.md).

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. Las versiones de dependencias son propuestas para implementación, no instalaciones de ApiVoid. T14 prevalece en topología, correo, entornos y procesos.

## 1. Parte 1/5 — Backend

### 1.1. Stack

| Elemento | Decisión |
|---|---|
| PHP | 8.6.x, mínimo 8.6.0; misma rama en FPM, CLI y desarrollo |
| OFW | 9.12.1 inicialmente (`^9.12.1`); migrar a 10 estable tras validar |
| Plugin WebSocket | 2.1.0 publicado; `^2.1` inicialmente |
| Composer | 2.x |
| PHPUnit | `^13.4`, dependencia de desarrollo |
| MariaDB | 12.3.3, versión instalada por el usuario |

No mantener un fork de OFW para Void. Mejoras genéricas se estudian en el framework o sus plugins independientes. Objetivo de migración a OFW 10 sin cambios de lógica de negocio, no garantía sin pruebas. OFW 10.1/10.2 y futuro soporte WS 10.3 se incorporarán cuando existan versiones adecuadas y validadas. No bloquear el juego por ellos.

### 1.2. Plugin WebSocket publicado

La referencia vigente es [plugin WebSocket 2.1.0](websocket-v2.1.0.md) publicado, `^2.1` previsto; 322 tests/2015 aserciones según informe del mantenedor, WS-S01–04 publicadas y S05 aplazada. [Informe 2.0.0](websocket-v2.0.0.md) histórico (sustituyó 1.1.0). Compatibilidad declarada con OFW 10 estable pendiente: no forzar Composer ni presuponer una reescritura. Utilizar las migraciones OFW si procede, separadas de SQL del juego.

Usar `authenticate()`, revocación por conexión/sesión/usuario, `setChannelAuthorizer`, `joinAuthorizedChannel`, `sendToUser`, `sendToChannel`, `sendToChannels` y `addEventSource()` cuando corresponda. Hooks, timers, heartbeat, cuotas, allowlist de orígenes, logging saneado y parada ordenada. Bind local, WSS mediante Nginx. No `broadcast()` para información sensible. Primera validación dentro del plazo configurado. No exponer detalles del plugin a motores de negocio: adaptador de realtime, Outbox transaccional MariaDB, autenticación, permisos y presencia compartida bajo responsabilidad de ApiVoid. FPM no puede usar su memoria local para enviar a sockets del proceso CLI. Consumidor Outbox integrado en el proceso WS mediante addEventSource() a 5 s inicialmente, configurable de forma independiente del Game Worker (también 5 s). No Redis. Reautenticar, reconstruir suscripciones y resincronizar por REST tras reconexión. REST y WS conjuntamente necesarios para jugar.

Evidencia histórica del plugin 2.0.0 (no de ApiVoid): 240 tests (186 unitarios, 54 integración), CI PHP 8.5/8.6 y OFW 9.12.1; benchmark Debian PHP 8.6, dos CPU lógicas, 0 % CPU observado sin conexiones, RSS 32,5 MiB en reposo y 48,27 MiB con 500 conexiones, 10.481 acciones protegidas/s, mediana fanout 16,03 ms a 500 clientes; actividad moderada ~1,47 % de un núcleo. Pruebas de reconexión recuperan descriptores y memoria mediante GC, sin GC periódico. Sin SQL, TLS ni lógica de Void; no capacidad garantizada de ApiVoid. Antes de v1 evaluar carga representativa, consumidores lentos y colas salientes, cuotas por IP/usuario/membresías, fragmentos incompletos, logs y recuperación; seguimiento de obsolescencia RFC6455 0.3.1. No escalado anticipado.

### 1.3. Dependencias, extensiones y procesos

Dependencias directas mínimas: OFW, plugin y PHPUnit dev; Ratchet/ReactPHP transitivas salvo uso directo justificado. ORM, rutas, DTO, middleware y tasks nativos de OFW. Motores propios para reglas de juego. Correo: plugin-email-smtp, Gmail durante desarrollo/private, integración pendiente de validación; una cuenta dedicada también para contacto/privacidad, dirección por confirmar. Producción a decidir. [T14.8](infrastructure/08-logging-mail-alerts.md). Sin colas, cache distribuida ni frameworks adicionales.

`composer.json` y `composer.lock` versionados, `vendor/` y secretos fuera de Git. `composer update` deliberado; despliegue `composer install` desde lock. Verificar requisitos efectivos de plataforma. PDO y `pdo_mysql` (ODB usa PDO, comprobado en v9.12.1; sustituye propuesta mysqli), JSON, mbstring, openssl, curl, fileinfo, GD con WebP; BCMath cuando se necesite aritmética exacta. OPcache en servidor; pcntl/posix para procesos CLI Linux según necesidad, sin impedir desarrollo/tests Windows. Distinguir extensiones obligatorias de opcionales en Composer; validar capacidades concretas. Rutas PHP explícitas en systemd (scheduler oneshot/timer), candidata `/opt/plesk/php/8.6/bin/php`, a confirmar. Límites iniciales orientativos 128 MB por FPM, worker, WS y task ordinaria, configurables independientemente; no memoria reservada ni RSS real. Simulaciones con límites según necesidad. Vigilar memoria real de procesos permanentes.

### 1.4. Configuración y código PHP

Cinco perfiles y cinco barreras destructivas según T13.2/T14; una instalación backend inicialmente, transición development→private con estado, configuración y claves separados, producción sólo tras decisión expresa. Configuración OFW para conexión, credenciales, CORS, WS, intervalos, correo, logs, almacenamiento y límites; secretos fuera de Git. Equilibrio en MariaDB, no mezclado con configuración de infraestructura. Errores de negocio (saldo, capacidad, destino, estado) no son fallos técnicos ni pérdida de conectividad. Códigos, DTO y contrato definitivo en T04.

`declare(strict_types=1)`; PHPDoc completo de todos los métodos; código inglés, variables/parámetros snake_case, métodos camelCase, clases PascalCase y constantes UPPER_SNAKE_CASE; tipos de parámetros, atributos y retornos; namespaces OFW, enums para conjuntos cerrados, objetos inmutables donde aporten valor. Servicios coordinan y persisten; motores puros cuando sea posible; reloj y RNG controlables. Tests desde el inicio.

## 2. Parte 2/5 — Frontend del juego

### 2.1. Toolchain y convenciones

Angular/CLI 22.x, TypeScript 6.0.x, RxJS 7.x compatible, Node 26 LTS (26.15.0 instalado por el usuario), npm y Dart Sass. Verificar parches y peer dependencies al iniciar. Node solo desarrollo, compilación y CI: frontends estáticos sin SSR. Standalone, zoneless, signals, `inject()`, `input()`, `output()`, `computed()`, `effect()` para efectos reales; `@if`, `@for`, `@switch`, lazy loading y `@defer`. Evitar APIs experimentales para funciones esenciales. SCSS con `@use`/`@forward`; variables CSS dinámicas para temas.

Tipado explícito incluso inferible (`let connected: boolean = true;`), propiedades, variables, parámetros, retornos (también privados), callbacks, funciones async y genéricos, conservando tipos literales cuando sea necesario. `unknown` y narrowing frente a `any`. `strict`, `strictTemplates`, `noImplicitAny`, `strictNullChecks`, `strictPropertyInitialization`, `noImplicitReturns`, `noUncheckedIndexedAccess`, `noImplicitOverride`; `exactOptionalPropertyTypes` sujeto a compatibilidad. ESLint desde el inicio, configuración plana angular-eslint/typescript-eslint, templates y reglas con información de tipos donde corresponda. Desactivar `no-inferrable-types`, exigir retornos explícitos, evitar `any`, promesas sin manejar, variables sin uso y operaciones inseguras. No dar por hecho que las reglas existentes exigen toda anotación; valorar regla propia solo si necesario. Código inglés.

### 2.2. UI, estado y transporte

No PrimeNG, Material, Bootstrap, Tailwind ni librerías de diseño de terceros. Usar `@osumi/void-ui` para componentes genéricos (parte 3); Angular CDK auxiliar no visual cuando aporte valor. Cabina, mapas, monitor de combate y terminales específicos permanecen en Void. Identidad de software por raza y geometría/estructura por fabricante de nave, dos conjuntos de variables CSS y clases; no seis implementaciones de cada control. Paletas y geometrías definitivas en GDD/T09, no las ilustraciones de conversación.

Servicios de estado por dominio (sesión, jugador, universo, nave, inventario, economía, combate, misiones, social, notificaciones) mediante signals de solo lectura y computed. RxJS para HTTP, cancelación y flujos cuando aporte valor; no NgRx/Redux ni store monolítico. Un servicio HTTP, un realtime por instancia; WebSocket estándar nativo, no Socket.IO. No confiar en estados locales para autorizar ni completar operaciones. Dedupe/revisiones y reconciliación REST. Fallo REST o WS implica desconexión del juego, no modo degradado; rechazos de negocio no son pérdida de conexión.

OpenAPI 3.0.3 JSON versionado desde el primer endpoint de ApiVoid, dos especificaciones en public/openapi/. `@osumi/swagger-to-angular@1.4.0` fijado genera clientes de juego/admin y tipos con --name y --preserve-http-errors; no duplicar JSON en frontends ni editar generados. Inicialmente contrato manual; futuro `generateOpenAPI` de OFW 10.2 cuando esté disponible y validado. Flujo y comprobaciones de divergencia: [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md). Contrato WS propio tipado en T07 y posible librería independiente.

### 2.3. Gráficos, tiempo y dispositivos

HTML/SCSS para cabina, SVG para sistemas, órbitas e indicadores, WebP para arte, SVG para mapa interestelar según T09, Canvas sólo si mediciones justifican reevaluación. Sin Phaser, PixiJS, Three.js inicialmente. CSS, Web Animations API y requestAnimationFrame según necesidad; no bucles de animación en pantallas ocultas. Servicio común de tiempo sincronizado con servidor, cuentas atrás desde fechas absolutas, no un intervalo por indicador. Recalcular tras segundo plano. No conceder recompensas por contador local.

Responsive único, Grid/Flexbox, media/container queries, ratón, táctil, zoom/desplazamiento, safe areas iOS, orientación y densidades, movimiento reducido. Navegadores modernos, sin compatibilidad iOS 9. PWA mediante service worker Angular: instalación, icono, standalone, caché de código y recursos estáticos, actualización. No juego offline, no caché de respuestas dinámicas REST como estado vigente ni operaciones offline. Push con app cerrada diferido. Persistir preferencias (idioma, visual, mapa), no saldos, inventarios, combate u operaciones; credenciales según T11, no IndexedDB general sin necesidad.

### 2.4. Internacionalización

`ngx-translate` aprobado en Void y VoidAdmin; cambio reactivo de idioma en ejecución, sin recompilar, recargar página ni cerrar sesión. Una compilación. JSON por idioma y dominio, carga diferida y cache, idioma fallback, interpolación y pluralización según necesidades, formatos regionales, detección de claves faltantes y tests de integridad. Castellano único comprometido inicialmente; ejemplos en otros idiomas no comprometen su entrega. No traducir IDs/códigos de API; devolver código y parámetros estables. Contenidos de catálogo y lore traducidos en MariaDB, editar desde VoidAdmin, recargar traducciones sin perder estado. Nombres de usuario y otros nombres propios según reglas no se traducen automáticamente. Definir formato/estructura detallada en T03/T04/T08.

## 3. Parte 3/5 — Void UI y VoidAdmin

### 3.1. Void UI independiente

Cuarto repositorio [osumionline/void-ui](https://github.com/osumionline/void-ui), creado público; usuario confirma incorporación del plan de desarrollo. [Showcase](https://voidui.osumi.dev), subdominio creado en Plesk, configuración de aplicación pendiente. Paquete `@osumi/void-ui`, MIT, versión inicial 0.1.0, selectores `vui-`, clases `Vui`, directivas `vui`, CSS `--vui-`. Código, API y documentación pública en inglés; documentos de trabajo castellano. Disponibilidad npm pendiente de comprobar antes de publicar. No crear un backend para la biblioteca.

Workspace Angular con library y showcase; Angular peer dependency, empaquetado oficial Angular con compilación parcial. `public-api.ts` explícita, no dependencias de reglas/modelos/estado del juego. Misma toolchain y calidad que los otros frontends. Componentes genéricos, sin librerías de diseño. Angular CDK permitido para overlay, foco, accesibilidad, virtualización. Tema neutro base, temas de Void/VoidAdmin definidos en consumidores. Tokens base, semánticos y de componente; temas dinámicos y anidados, preservar tema en overlays. SCSS y custom properties. Integración formularios reactivos/ControlValueAccessor cuando corresponda; valorar signal forms al implementar. Teclado, foco, ARIA, táctil, contraste, estados, movimiento reducido. Sin dependencia obligatoria de ngx-translate: labels y servicio de configuración reactivo para textos internos, adaptador en consumidor.

Desarrollar incrementalmente, no sustituto completo de PrimeNG antes del juego. Catálogo orientativo: botones, paneles, cards; inputs/checkbox/switch/select; dialogs/tooltips/popovers/alerts/toasts; tabs/menús/sidebar/breadcrumb; tablas/paginación/badges/empty state; progress/gauge/spinner/skeleton; autocomplete/multiselect/fechas/números; upload/tree/drawer/preview. Priorizar por necesidad, cada componente con tests y docs. Showcase construido progresivamente con la librería: ejemplos interactivos, API, eventos, variantes, tokens y accesibilidad. CI, changelog, releases, publicación npm deliberada, despliegue showcase independiente. No exigir Void UI 1.0.0 antes de Void Universe v1. Plan de desarrollo independiente en su repositorio, no duplicarlo aquí.

### 3.2. VoidAdmin

Mismo Angular/Node/TS/SCSS/ESLint/ngx-translate/Signals/RxJS, REST generado y WebSocket nativo que Void. UI compartida, tema administrativo, no PrimeNG ni NgRx. Sin SSR ni PWA inicialmente. Responsive, escritorio prioritario con funciones esenciales en móvil. Dominios lazy-loaded: dashboard, jugadores, universo, catálogos, equilibrio, economía, combates, operaciones, comunicaciones, estadísticas, auditoría, sistema y configuración como guía; pantallas y alcance final en T10 según GDD.

Tablas locales para colecciones pequeñas y remotas para grandes: paginación, búsqueda, filtros y ordenación en backend. `vui-table` emite cambios, no conoce API; componentes consumidores obtienen datos. Gráficos sencillos propios SVG/HTML inicialmente; librería especializada solo si necesaria. Cuentas y sesiones administrativas independientes, sin registro público; Administrador y Colaborador con permisos acordados, guards solo experiencia de usuario, comprobación efectiva backend. Correcciones sensibles con motivo y confirmación; saldo mediante movimiento compensatorio y auditoría, nunca borrar histórico. GitHub Actions y despliegue estático independiente en `voidadmin.osumi.es`.

## 4. Parte 4/5 — MariaDB, almacenamiento y dependencias auxiliares

### 4.1. Entornos y convenciones

MariaDB 12.3.3 instalada; InnoDB, utf8mb4, UTC en conexión, PDO/pdo_mysql, transacciones, FK, restricciones, índices. No réplicas ni particiones inicialmente. Bases independientes dev/test/prod, credenciales separadas, test reconstruible, prod creado al publicar v1 con catálogos oficiales; no copiar automáticamente progreso de dev. Nombres orientativos `void_dev`, `void_test`, `void_prod`.

Tablas plural snake_case inglés, columnas snake_case, PK `id` para entidades independientes (PK/FK compartida en relaciones 1:1 según T03), FK `<entidad>_id`, booleanos descriptivos (`is_active`), índices `idx_`, únicos `uq_`, FK `fk_`, CHECK `chk_`. Tipos de diseño en T03: IDs independientes autoincrementales, INT UNSIGNED candidatos para catálogos/jugadores, BIGINT para universo, operaciones, eventos, movimientos y auditoría donde justificado; UUID para idempotencia u otros casos pertinentes, no universal. BIGINT en API como string (OpenAPI también) para no perder precisión JavaScript; validar comportamiento PHP/ORM con límites y conversión, no truncar. INT dentro de rango seguro puede ser number. IDs no son credenciales.

### 4.2. Valores, tiempo e integridad

Créditos en enteros (BIGINT si procede según GDD), unidades indivisibles INT/BIGINT, cantidades fraccionarias, combustible, precios fraccionarios, multiplicadores y probabilidades en DECIMAL según magnitud/escala aprobadas. No convertir valores exactos PDO a float; aritmética entera o BCMath cuando necesaria y política de redondeo explícita. Representación API exacta según rango y escala (strings para valores que no pueden conservarse como number). DOUBLE para geometría/órbitas y cálculos aproximados cuando proceda; coordenadas según modelo procedural. Reputación INT según reglas. No inventar escalas ni valores del bloque 16 pendiente. Duraciones enteras con unidad explícita, nombres `duration_ms`, `distance_km`, `distance_au`, `distance_ly`, `orbital_period_s`; conversiones centralizadas.

UTC en PHP/DB; DATETIME(3) adoptado como tipo de diseño para timestamps comunes y fechas de eventos, operaciones y auditoría, sujeto a validación efectiva ORM; DATE para fecha sin hora; ISO 8601 UTC explícito en API (ej. `2026-12-09T21:00:00.000Z`), representación local por Angular. Validar milisegundos en ORM y SQL, no asumir soporte. FK reales, UNIQUE/CHECK, transacciones y bloqueos para invariantes entre filas. Elegir RESTRICT/CASCADE/SET NULL por relación, no cascadas indiscriminadas de auditoría o economía. Retirada lógica de catálogos conservando naves existentes, desactivación de personajes según reglas; universo persistente, operaciones finalizadas históricas, movimientos/auditoría protegidos. Sesiones/eventos/temporales con caducidad y eliminación física según retención. Privacidad y anonimización en T11.

**Precisión posterior T03.** Todas las tablas tendrán PK, `created_at`, `updated_at` y comentarios SQL de tabla y cada columna en castellano (también atributos ORM). Revisión estática de OFW 9.12.1: requiere OPK, OCreatedAt y OUpdatedAt, admite PK/FK compartida; ODeletedAt opcional. `save()` usa segundos, no milisegundos; comprobar tipos no representados directamente en OField y precisión en MariaDB. No confiar en generación ORM como definición física; migraciones SQL. Ver [T03 — convenciones](data-model.md#3-convenciones-obligatorias-añadidas-durante-t03).

### 4.3. Migraciones y datos iniciales

Esquema reproducible desde repositorio; `database/migrations/` SQL versionado y registro de aplicación única, task propia candidata (no confundir con ofw-migrate de actualización del framework); DDL puede hacer commit implícito, no suponer rollback total. Sin cambios manuales no registrados en phpMyAdmin. `database/seeds/` JSON oficial validado e importado mediante task, `database/fixtures/` datos solo tests. Seeds por razas/diplomacia/sistemas natales/naves/componentes/recursos/instalaciones/NPC/logros/vestigios/equilibrio. Catálogos oficiales iniciales reproducibles; DB fuente de verdad tras creación, actualización de seed no sobrescribe cambios de administración. Valores exactos pendientes se recuperan antes de poblar. Traducciones por entidad e idioma, no columnas por idioma ni alteraciones al añadir lenguas; español inicial, edición y detección de ausencias desde VoidAdmin. Unicidad de entidad+idioma y política fallback a definir en T03.

### 4.4. Archivos y recursos gráficos

No BLOB de imágenes. DB referencias/metadatos; interfaz en frontend; recursos oficiales de juego en ApiVoid, originales de diseño en Void/docs; archivos nuevos de VoidAdmin en almacenamiento persistente fuera de directorios reemplazables al desplegar. Nginx sirve públicos, acceso protegido donde proceda sin filtrar exploración. URL versionada por contenido (hash), caché larga para contenido inmutable, no recompilar frontend al cambiar catálogo. Conservar versiones referenciadas; retención/limpieza a concretar. Validar formato real con Fileinfo/decodificación, peso, dimensiones y límites; nombres generados por servidor, no rutas arbitrarias; GD WebP preferente, no S3/ImageMagick ni servicio externo inicialmente. SVG de interfaz controlado por código; no aceptar SVG arbitrario sin política de seguridad. Correo según OFW/SMTP, RNG PHP abstraído, caché local, sin Redis. No ejecutar trabajos de infraestructura ajenos a la necesidad del juego.

## 5. Parte 5/5 — Herramientas, testing y actualizaciones

### 5.1. Pruebas

Cuatro niveles: unitarias rápidas, integración por hito/CI, E2E cuando existan flujos, carga cuando justificada. PHPUnit 13.4.x; `tests/Unit`, `Integration`, `Fixtures`, `Support`, `bootstrap.php` orientativos. Motores de generación, navegación, combate, extracción, economía, reputación, inventario, órbitas y operaciones sin DB cuando puro. Integraciones con MariaDB real (no SQLite): última unidad, doble resolución, respuesta perdida/idempotencia, rollback transferencia, reinicio worker, autorización de canales, Outbox atómico, permisos admin. Reproducir condiciones de carrera con conexiones/procesos separados, no confiar solo en pruebas secuenciales. Reloj falso para adelantar tiempo y RNG controlado; semilla registrada en simulaciones y generación; criptografía independiente. Verificar tipos/precisión y transacciones reales.

Vitest en Void/VoidAdmin/Void UI, specs junto a componentes/servicios. Pruebas de estado, REST/WS, temporizadores, reconexión, traducciones; admin formularios, filtros, paginación, permisos; UI componentes, eventos, temas, foco, accesibilidad, formularios. Navegador real para overlays, tamaños, teclado/táctil. Playwright cuando haya flujos, Chromium primero, después Firefox/WebKit y comprobaciones en móviles reales antes de v1 según necesidad. E2E registro→personaje→nave→viaje→extracción→venta, dos clientes para comercio/amistad/PvP, sin esperar minutos reales innecesariamente. No desplegar infraestructura de pruebas masiva.

Benchmarks técnicos y simulaciones de equilibrio separados, JSON/CSV + informe Markdown, registrar versión, parámetros, semillas, entorno y condiciones. Probar carga representativa según necesidad y antes de publicar, proteger otras aplicaciones. No inferir capacidad del servidor de datos ficticios ni de benchmark del plugin. Medir cobertura sin mínimo global arbitrario; prioridad alta en economía, inventario, concurrencia, seguridad, motores, generación, sincronización y UI. Mantener pruebas útiles y regresiones.

### 5.2. Calidad y comandos

PHP indentación 4 espacios, TS 2 espacios; `.editorconfig`; PHPDoc todos métodos, JSDoc API pública y lógica relevante; código inglés, diseño castellano. Archivos `.component.ts`, `.service.ts`, `.interface.ts`, `.guard.ts`, `.spec.ts` explícitos. PHP lint/PHPUnit, ESLint y TypeScript/plantillas; no Prettier, PHPStan, Stylelint obligatorios inicialmente. Generados OpenAPI no se editan por lint; ajustar generador o política separada sin ocultar errores de contrato.

Comandos orientativos npm ci, npm run lint/typecheck/test/test:coverage/test:e2e/build/check; Composer install, composer test/check. Usar herramientas locales y parches compatibles. GitHub Actions independientes: ApiVoid install/lint/PHPUnit/MariaDB/OpenAPI/despliegue; Void y Admin npm ci/lint/typecheck/Vitest/build/despliegue; UI npm ci/lint/types/Vitest/build biblioteca/validar paquete/build y despliegue showcase. Fallos impiden despliegue, publicación npm explícita independiente de commits. E2E según disponibilidad de entorno. No CI de universo público antes de necesitarlo.

### 5.3. Git, versiones y cierre

`main` integrada/validada, feature/... y fix/... cuando convenga, tags por versiones/hitos; cambios documentales/pequeños directos en main, sin GitFlow obligatorio. Antes de cambiar de ordenador `git pull --ff-only` para detectar divergencias, no forzar historial remoto. El usuario aplica cambios, ejecuta tests y hace commits/releases; asistente revisa. GDD/TDD independientes, software 0.x y SemVer; v1 global documenta versiones de apps, no exigir numeración sincronizada. Void UI 0.1.0 inicial, no bloqueo por 1.0.0.

Lockfiles en Git, actualizaciones de seguridad prioritarias, parches habituales tras validar, menores evaluadas y mayores planificadas; no beta/RC o experimental como base habitual. Actualizar Angular coordinadamente: revisar compatibilidad, validar primero UI, después Void/Admin e integración; PHP/OFW/plugin con pruebas equivalentes. Auditar npm/Composer sin aplicar automáticamente mayores incompatibles. Versiones definitivas de herramientas al inicializar; no imponer nuevas dependencias sin necesidad.

Cierre de cada hito: funcionalidad acordada, tipado/convenciones, tests unitarios/integración pertinentes, lint/tipos/build, OpenAPI y migraciones/seeds cuando procedan, docs y continuidad actualizadas, usuario sube cambios y revisión de resultados antes de avanzar. GDD reglas, TDD tecnología, documentos de dominio, OpenAPI contrato, plan de implementación, continuidad e historial. No depender solo del chat.

## 6. Siguiente bloque y comprobaciones pendientes

T03 — Modelo de datos y persistencia cerrado (12/12 partes, 206 tablas). Siguiente T04 — API y estructura del backend. [Índice y diccionarios](data-model.md) · [Fórmulas y reglas de cálculo](calculation-rules.md). Diseñar esquemas por dominio desde GDD/documentos especializados, no inferir tablas de equilibrio ausentes. Definir IDs, campos exactos, índices, claves, invariantes, relaciones, retención y datos iniciales; no iniciar migraciones reales hasta planificación. Comprobar ORM OFW en MariaDB 12.3.3: DECIMAL, BIGINT, milisegundos, transacciones y restricciones. Confirmar toolchain/peer deps y requisitos PHP/CLI en inicialización; comprobar disponibilidad npm de Void UI; compatibilidad declarada OFW 10/plugin antes de migrar. No repetir benchmark WS como si fuese de ApiVoid. No se han ejecutado tests de integración de Void ni modificado repositorios en T02.


Cierre T03: [integridad](schema-integrity.md), [migraciones](database-migrations.md), [sugerencias OFW 10](ofw-suggestions.md). Las mejoras de framework son propuestas, validar rama real y publicar antes de depender de ellas.

## Actualización transversal T04.1–4 (TDD 0.6.0)

Contrato JSON camelCase (propiedades DTO públicas igual, resto PHP snake_case), TINYINT(1) 0/1 con CHECK para booleanos SQL y OField::BOOL/PHP bool/JSON boolean, prefijos /api/v1, 24 dominios, inyección en constructor según usuario, transacción común ORM/SQL pendiente de prueba, DTO estricto, errores y paginación, idempotencia 7 días configurable. Consultar [arquitectura backend](backend-architecture.md), [servicios](backend-services.md), [HTTP](http-pipeline.md), [contrato](api-contract.md). Siguiente T04.5. Las 14 sugerencias OFW son backlog independiente. No se han ejecutado pruebas de integración ni iniciado código.

## Actualización T04.7 (v0.12.0)

T04 cerrado; T05 siguiente. swagger-to-angular 1.4.0 publicado por usuario, código y tests de compatibilidad revisados estáticamente, Angular 22 por defecto, Node >=24 compatible con Node 26 previsto. No se ha compilado ApiVoid ni sus clientes. Mantener limitación del menor 2xx y fixtures reales; detalles en [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md).

## Precisión T08.1–5 (v0.22.0)

[T08](frontend.md) desarrolla arquitectura, estructura, Signals, transportes y rutas; Angular22/CLI22/TS6/Node26, zoneless, ngx-translate y librerías propias. Dependencias WS futuras según plan T07; no cambiar toolchain por suposición. Código y documentación públicos durante el desarrollo; entorno jugable restringido al autor y colaboradores autorizados hasta v1. Landing pública como primer hito T15, contratos REST juego/admin y AsyncAPI públicos, enlaces cruzados de README y GitHub desde home. Secretos, datos privados y semillas de producción excluidos. No afirmar cambios de visibilidad ni publicación efectivos.

## Precisión T08.6–10 (v0.23.0)

[T08 cerrado](frontend.md): reloj común, ngx-translate por dominio, locale dinámico, Service Worker sólo estáticos (dataGroups vacío), preview sin SW, diagnóstico circular en memoria y showLog/clearLog sólo desarrollo. No nueva dependencia externa; pruebas de navegador y versiones reales pendientes.

## Precisión T09.1–5 (v0.24.0)

[T09](interface.md) concreta tokens, tema oscuro, Orbitron/Inter, Void UI 0.1.0 (cuatro componentes iniciales), Lucide Angular para iconos generales y recursos propios para marca y juego, cabina CSS/SVG y layout responsive. No se fija versión de Lucide sin verificar compatibilidad; no se ha instalado ninguna dependencia. Decisión SVG/Canvas para mapa pendiente de T09.6.

## Precisión T09.6–8 (v0.25.0)

SVG elegido inicialmente para mapa y monitor orbital; HTML/SCSS para controles, Canvas/híbrido sólo si mediciones justifican. Generadores TypeScript puros versionados y plantillas SVG seguras; sin motor gráfico ni dependencias nuevas. Componentes genéricos en Void UI, dominio en Void. Paletas, parámetros concretos y rendimiento pendientes de implementación. No se han instalado paquetes. [T09](interface.md).

## Precisión T09.9–10 (v0.26.0)

CSS Transitions/Animations, WAAPI y rAF bajo demanda; sin motor o dependencia adicional. Vitest/TestBed, Playwright, DevTools y dispositivos reales para validación; laboratorios aislados sólo desarrollo y sin API. Movimiento reducido, sonido/música v2. 60/30 FPS objetivos iniciales no medidos, T12/T13 validación real pendiente. [T09 cerrado](interface.md).

## Precisión T10.1–3 (v0.27.0)

VoidAdmin usa únicamente tema oscuro, sin selector ni adaptación al sistema; Void UI multitema. Angular/TS/Node/SCSS/ESLint/Signals/ngx-translate y REST generado acordados, sin PWA/SSR ni WS obligatorio. Tablas remotas y gráficos SVG/HTML genéricos (line/bar/donut/sparkline) aprobados incrementalmente; no dependencias gráficas nuevas ni ampliar v0.1.0. Refresco dashboard 30s visible, pausa/manual, instantáneas horarias. [T10](administration.md). Acceso contrato admin y credenciales pendientes T11; sin código ni paquetes instalados.

## Precisión T10.4–6 — Void Utils (v0.28.0)

[Void Utils](void-utils.md) aprobada: TypeScript estricto, ESM y exportaciones acotadas, tree shaking comprobable con builds de consumidores, sideEffects false sólo si veraz, Vitest, sin Angular ni dependencia de UI, MIT y v0.1.0 propuestos. No instalar paquetes ni crear repo todavía. Cartografía y monitor comparten geometría/visual, motor real en ApiVoid. T10.6 editores tipados y simulaciones aisladas, sin librería gráfica adicional ni cambios de API. T12/T13/T15 mediciones y planificación.

## Actualización v0.31.0

[Plugin 2.1.0](websocket-v2.1.0.md) sustituye 2.0.0 como versión inicial; requisitos Composer sin cambios, 322 tests/2015 aserciones según publicación, OFW10-dev experimental. [T11.2](security/02-identity-passwords.md): Argon2id, intl, mbstring y pcre requeridos; prueba PHP CLI 8.6.0 del usuario OK con ICU 76.1. FPM y carga concurrente pendientes. No otras versiones redefinidas.

## Requisitos explícitos T11.8–9 (v0.33.0)

PHP 8.6.0 mínimo obligatorio para ApiVoid (rama 8.6.x inicialmente en CLI/FPM/dev), Composer `php: ^8.6` y `ext-sodium`, arquitectura PHP 64 bits, Argon2id y extensiones intl/mbstring/pcre ya previstas. `SortDirection` nativo para ordenaciones internas, sin enum equivalente ni polyfill; casos Ascending/Descending y adaptación explícita a SQL; columnas de lista cerrada, valores parametrizados. [Manual oficial](https://www.php.net/manual/es/enum.sortdirection.php). No elevar requisito del plugin (2.1.0 mantiene PHP>=8.5). [Evidencia CLI](security/validation/php-cli-sodium.md) PHP8.6.0, libsodium1.0.18, XChaCha20-Poly1305 y SortDirection disponibles, 64 bits; no es prueba de cifrado, FPM ni carga. Cuatro familias de claves y OConfig con carga externa privada, sin secretos en repo/public; procedimientos T14. [T11.9](security/09-cryptography-secrets.md).


## Precisión T12.1–3 — v0.35.0

[T12](performance.md): no escalar anticipadamente. Servidor de desarrollo y pruebas privadas 5–10 usuarios, posible infraestructura/dominio propio sólo tras evaluación. LXC, dos CPU lógicas visibles (cuota efectiva global pendiente), 4 GiB RAM, 30 GiB asignados. Baseline pasiva, sin estrés. Mantener MariaDB/InnoDB, un worker/WS, sin Redis. Presupuesto orientativo 512–768 MiB incrementales, 2 GiB disco; FPM ApiVoid candidato ondemand/max_children3/idle30s/max_requests500, memory_limit128M; no aplicar ahora. PHP CLI OPcache disponible pero desactivado en CLI; FPM efectivo pendiente. No aumentar buffer pool128MiB ni max_connections151 sin mediciones. Durabilidad innodb_flush_log_at_trx_commit=1; log_bin OFF observado, recuperación T14. [Evidencia](performance/validation/server-baseline.md). No extrapolar benchmark plugin ni medias históricas a capacidad del juego.


## Precisión T12.4–6 — v0.36.0

Mantener OFW compatible disponible, PHP8.6, PDO/ODB y ORM; propuestas OFW-S15–17 elevan backlog a17. No editar vendor. Resultados ORM desactivados en ApiVoid cuando opción validada; hasta entonces SQL fresco para lecturas mutables autoritativas; conservar metadatos. Instrumentación SQL opcional sin secretos y cobertura explícita. OCache nativa candidata para datos regenerables no privados, con pruebas; mejora S17 no bloqueante. Sin Redis. Worker permanente CLI único, intervalos5s/1s/250ms según perfil, espera adaptativa, lotes100/1000ms y refresh250ms candidato; no ajustes efectivos ahora. [T12](performance.md).

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

Aclaración expresa del usuario (T13.4): OFW 10 busca mantener retrocompatibilidad sin breaking changes que obliguen a reescribir aplicaciones existentes; si hay ajustes necesarios, utilizar su sistema de migraciones. Las pruebas verifican regresiones y capacidades de la versión realmente instalada, no presuponen una reescritura. No confundir migración del framework con migraciones SQL de ApiVoid; mantener sus contratos y 18 sugerencias existentes.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.11](testing/11-quality-coverage-ci.md). T13.11: 16 QAVAL previstos; comandos composer lint/test/test:integration/test:contract/test:concurrency/test:coverage/test:all/check y npm lint/typecheck/test/watch/integration/coverage/e2e/build/check según proyecto. Cobertura orientativa líneas/ramas: motores puros/Utils95/90, economía/reservas/seguridad90/85, UI/estado/servicios85/80, ordinario80/75; umbrales tras medición, P0 no compensable. CI independiente reproducible lockfiles, PHP8.6/MariaDB12.3.3, Node26.15.0, permisos mínimos/SHA acciones, sin secretos/runner OVH, artefactos14/30d, flaky P0/P1 no superado, manifiesto conjunto, release y CD deliberados; PHPStan/mutation testing candidatos. T14 despliegue/rollback, T15 plan.

## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](infrastructure.md). Desarrollo local; OVH una instalación private y landing. Nginx estático/PHP off en frontends, ApiVoid FPM served by nginx, document root public; FPM8.6 ondemand 3/30s/500/128M candidatos, efectiva pendiente. WS loopback proxy WSS y Outbox integrado, Worker independiente. Compilar local o GitHub Actions, Composer install desde lock. Sin servicios adicionales. PHP CLI/FPM capacidades por verificar. No cambiar stack ni nuevas dependencias.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.4–6](infrastructure.md). Usuario confirma PHP remoto en Plesk, edición Atom/SFTP y Git directo, Angular local ng serve y publicación frontend GitHub Actions. Remote SSH VSCode opcional, no dependencia. CLI PHP8.6.0 NTS y pcntl/pdo_mysql/posix disponibles, FPM pendiente. OConfig estricto, perfiles independientes, secretos fuera de Git/public; no nuevo OFW-S18 ni otras sugerencias. Dos CLI permanentes con systemd, scheduler temporal cada minuto, reinicio selectivo tras cambio código/config/deps. No Redis ni nuevos paquetes obligatorios; OFW9→10 mantener compatibilidad y sistema de migraciones propio. No compilar habitualmente Angular en OVH ni CI runner allí.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

Correo elegido: Gmail development/private y plugin osumionline/plugin-email-smtp por OConfig, producción por decidir, no instalación todavía; cinco sugerencias independientes aprobadas. OLog existente, sin nueva librería ni servicios de monitorización redundantes. [T14.8](infrastructure/08-logging-mail-alerts.md) · [SMTP](infrastructure/smtp-plugin-suggestions.md).

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

[Cierre T14](infrastructure/12-operational-validation-closure.md): arquitectura simplificada aprobada, Plesk servidor, VoidAdmin juego, backups proveedor, dos CLI y scheduler, una cuenta Gmail SMTP/contacto pendiente de creación, OEmailSMTP/OLog, no nueva infraestructura. T15 siguiente; OFW9→10 sin reescritura anticipada, no dependencias instaladas.

## T15.2 — Dependencias y orden aprobado (v0.49.0)

[Plan de proyectos y dependencias](implementation/02-projects-dependencies.md). A0 primero sin bibliotecas propias pendientes ni backend; ApiVoid conserva historial y código anterior no cuenta como avance nuevo, limpieza controlada al iniciar. OFW9 inicial, migración OFW10 cuando validada, sin reescritura anticipada. Void UI/Utils incrementales, paquetes WS L01–10 antes de completar vertical con REST+WS, SMTP cuando requerido. 18 OFW/5 WS/5 SMTP intactas, OLog por comprobar. Versiones de manifiestos revisadas, no nuevas pruebas de compatibilidad ni instalaciones.
