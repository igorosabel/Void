# T08.10 — Validación conjunta y cierre

**Aprobado · TDD v0.23.0 · 12 de diciembre de 2026.** [Índice](../frontend.md) · [Modelo reproducible](validation/README.md).

T08.1–10 aprobados como diseño. Estado dominio Signals sólo lectura, transportes Observables, generación y revisiones exactas, consulta single-flight, dirty counters, rutas propias lazy, reloj estimado, idioma reactivo, PWA sin estado privado persistido, ciclo de vida y recuperación. Sin nuevos esquemas físicos, endpoints o eventos. Preferencia usuario: showLog() desde DevTools en desarrollo; clearLog y filtro severidad. Mantener convención atributos privados nullable e inject en constructor y tipos explícitos; ejemplos anteriores de inicializadores son ilustrativos, no cambio de estilo acordado.

Precisiones finales: escudo consolidado a referenceAt suma desde max(referenceAt,regenerationStartsAt), no cambia SHIP-04; RTT/2 estimación con incertidumbre no autoridad; generación idioma sólo para representaciones localizadas además de sesión/conexión/contexto; revalidación antes de aplicar actualización (si ya llega combate aplazar), no garantía de carrera cero. Core no depende de game: coordinadores/adaptadores de negocio en game/session/synchronization o composición, core tiempo/lifecycle/updates genéricos.

## Referencia ejecutable

Python3 estándar, datos sintéticos deterministas, `python3 docs/technical/frontend/validation/validate-frontend.py`. 42 comprobaciones, 384 combinaciones de disponibilidad local de comandos, 120 permutaciones cartera, 192 combinaciones actualización PWA. Revisiones >2^53, Summary/Detail y revisiones iguales, dirty/single-flight, generaciones/visibilidad, reloj y plazos, escudo consolidado, fusión preferencias 3 vías, actualización, buffer circular y allowlist mínima. Resultados reproducibles byte a byte; no prueba de implementación ni certificación de seguridad. No simula Angular/RxJS, navegadores, red, Service Worker, ApiVoid/MariaDB ni rendimiento. No sustituye tests de integración.

## Aceptación futura

Vitest unitarias + TestBed; contratos REST/WS generados y cobertura de manejadores; T13 MariaDB/OFW+socket real, pérdidas/duplicados/gaps/uncertain, carreras de sesión/idioma/rev, bloqueo por modo; Playwright E2E rutas, navegación y formularios, instalación/caché/builds/actualización y suspensión/bfcache; WebKit/iOS/Android reales antes de lanzamiento; T12 memoria/CPU/tráfico/bundles y uso prolongado, T14 compatibilidad y despliegue. Pruebas de no filtración de cabeceras, recursos/cachés privados, logs, no bootstrap que concede iniciación, preview sin código juego, no recarga automática de combate, pérdida de respuesta no doble compra. Watchdog repetido acotado y proyecciones temporales/localizadas exactas pendientes de probar.

Dependencias Angular/CLI22, TS6, Node26.15.0, RxJS compatible, SCSS, ngx-translate, Angular Service Worker, CDK auxiliar si necesario, @osumi/void-ui, swagger-to-angular 1.4.0, futuras asyncapi-to-angular y websocket-client + mejoras plugin según T07. Versiones exactas verificar al implementar; no afirmar paquetes futuros publicados. Sin NgRx, Socket.IO, PrimeNG, Bootstrap, Tailwind ni motor gráfico externo inicial. Landing pública primer hito T15, preview sin juego y SW inicialmente desactivado; README cruzados y contratos públicos. Usuario commits/releases; no código de producción/DDL antes del plan T15.

## Próximo bloque T09

Plan candidato: 1 tokens visuales; 2 catálogo void-ui; 3 cabina/doble identidad; 4 landing; 5 responsive/navegación; 6 mapa interestelar; 7 representación procedural de sistemas/cuerpos; 8 monitor táctico/animaciones; 9 recursos/accesibilidad/rendimiento; 10 validación/cierre. Preservar diseño funcional aprobado y arte, no inventar paletas/catálogos. T10 admin, T11 seguridad, T12 rendimiento, T13 tests, T14 infraestructura, T15 plan vertical y landing. Preservar pendientes anteriores T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. T01–T08 cerrados 8/15 (53,3 % de bloques de diseño, no implementación).
