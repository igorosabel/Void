# T10.11 — Validación conjunta y cierre de VoidAdmin

**Estado:** aprobado por el usuario; TDD v0.30.0. T10 cerrado como diseño (11/11); T01–T10 cerrados (10/15, 66,7 % por bloques). Siguiente T11 — Autenticación y seguridad. [Índice T10](../administration.md) · [API administrativa](../admin-api.md) · [T09](../interface.md) · [Void Utils](../void-utils.md). No implementación ni pruebas de aplicación ejecutadas.

## 1. Cobertura documental de API

Revisión de los ocho documentos T04.6 en commit `9504bce2214b972eb879be9c8c9661e32f27f182`: recuento de filas de métodos HTTP y rutas, 163 combinaciones método/ruta únicas (sin duplicados exactos). No prueba de enrutamiento, schema OpenAPI generado, cliente ni API desplegada.

| Contrato | Endpoints | Ámbito T10 |
|---|---:|---|
| T04.6.1 | 22 | T10.1–3 autenticación, colaboradores, perfil, bootstrap y dashboard |
| T04.6.2 | 30 | T10.4 jugadores, cuentas y patrimonio |
| T04.6.3 | 24 | T10.5 cartografía/universo y generación |
| T04.6.4 | 17 | T10.6 catálogos/reglas/borradores, T10.7 simulaciones |
| T04.6.5 | 10 | T10.8 moderación y revocación de sesiones |
| T04.6.6 | 25 | T10.9 operaciones, incidencias, economía, integridad, correcciones (incl. retry-work T06) |
| T04.6.7 | 14 | T10.7 métricas, estadísticas y comparación |
| T04.6.8 | 21 | T10.10 sistema, comunicaciones, tareas, Outbox, auditoría |
| Total | 163 | Cobertura por ámbito, no 163 pantallas |

Precisiones de cobertura: historial de nombres en identidad, fuel-movements en nave, exploradores en cuerpo, listado/ficha de conexiones en cartografía, descarte explícito de borrador, catálogo/lista/detalle de snapshots en explorador, avisos admin en ficha de personaje, DELETE sesión individual en seguridad de perfil. Reutilizar contratos existentes, no nuevas rutas. Progression consume statistics/missions y otras proyecciones existentes; no inventar endpoint. T13 verificará una matriz por operación (UI/servicio, permisos/estado, contrato y pruebas) sobre OpenAPI real; no afirmar cobertura de código.

## 2. Arquitectura y navegación consolidada

VoidAdmin independiente, igorosabel/VoidAdmin, voidadmin.osumi.es, tema exclusivamente oscuro, [logo aprobado](assets/void-admin-logo.svg), Angular/TS/SCSS/Signals/RxJS/ngx-translate, REST suficiente sin WS, sin PWA/SW/SSR iniciales. Cliente admin generado swagger-to-angular 1.4.0, OpenAPI único en ApiVoid, exposición contrato admin por confirmar en T11. Versiones a verificar al implementar. Dos roles con iguales facultades salvo colaboradores sólo OWNER; backend autoritativo en todos los casos, sin bypass de integridad, sin roles dinámicos ni suplantación. Entornos separados, etiqueta persistente, sin selector de API. Desktop prioritario, menú lateral plegable, móvil desplegable, mismo árbol y permisos. Navegación final candidata:

| Grupo | Opciones |
|---|---|
| General | Panel general |
| Universo | Jugadores, cartografía universal, generación procedural |
| Contenidos | Catálogos, reglas y versiones, estadísticas, equilibrio y simulaciones |
| Operaciones | Moderación, operaciones, incidencias, inspección económica, integridad, correcciones |
| Administración | Sistema y mantenimiento (incl. procesos/Outbox), comunicaciones, tareas periódicas, auditoría, colaboradores (OWNER), configuración |

Dominios adicionales economy, integrity, tasks; lazy loading, nombres candidatos. `AdminSessionState`, `AdminRuntimeState`, `AdminPreferencesState`, `AdminDashboardState`, `AdminDraftState`; estados de dominio locales, un propietario por representación; datos de servidor autoritativos, no store monolítico, ni precargar todo. Estados loading/ready/refreshing/stale/error y resultados vacío/desconocido/restringido diferenciados; cero confirmado distinto de ausente, sesión revocada elimina privados. Consultas sin efectos, no corregir automáticamente, confirmación/revisión/idempotencia/auditoría según contrato, no reintento ciego. No SQL, shell, despliegue, edición de libros o estados arbitrarios.

## 3. Librerías y límites

Cinco proyectos: Void experiencia jugador, VoidAdmin gestión, Void UI componentes Angular genéricos, Void Utils funciones puras TS, ApiVoid autoridad PHP/OFW y persistencia MariaDB. No compartir sesión, datos privados admin, secretos ni DTO de transporte con juego; Void Utils sin Angular/DOM/API ni motor autoritativo. UI v0.1.0: vui-button, vui-icon-button, vui-panel, vui-card (alcance recuperado); ampliaciones progresivas vui-table, vui-line-chart, vui-bar-chart, vui-donut-chart, vui-sparkline, vui-diff-viewer. Diez componentes expresamente identificados, no catálogo exhaustivo ni obligación de desarrollar todos antes de landing. API pública inglesa, prefijos Vui/vui-/--vui-, SCSS, tipado explícito, accesibilidad, temas genéricos. Actualizar plan independiente de librería durante implementación, sin cambios en su repo en esta pausa.

Void Utils @osumi/void-utils, osumionline/void-utils, MIT/v0.1.0 previstos; siete módulos candidatos celestial/orbital/geometry/cartography/random/numbers/time. Priorizar reutilización real; ESM/subpaths, efectos secundarios ausentes, validar tree shaking mediante builds parciales inspeccionados; preservar visual_version y vectores PHP/TS donde corresponda. Sin publicar ni crear repo aún. No pasar semillas privadas al navegador. No definir costes/contratos/resultados en TS. T15 secuencia incremental de los cinco proyectos; landing pública primer hito, acceso jugable restringido hasta v1.

## 4. Validación prevista

Vitest para funciones puras, determinismo, precisión, formatos, geometría; TestBed integración de componentes/servicios/formularios/estados y contratos; Playwright E2E autenticación, rutas, accesibilidad, recorridos; ApiVoid/MariaDB real con reloj controlado/concurrencia, rollback, fencing, idempotencia y recuperación. Mocks no sustituyen integración. Ocho viewports T09: 320×568, 390×844, 844×390, 768×1024, 1024×768, 1280×720, 1920×1080, 2560×1440; tema admin sólo oscuro, movimiento normal/reducido, teclado/táctil/foco/contraste, textos traducidos, móvil acciones esenciales. Laboratorio admin candidato /dev/components, /dev/dashboard, /dev/forms, /dev/diagnostics con fixtures sintéticos sin cuentas/API producción ni intervenciones reales; excluir del build producción. Catálogo Void UI independiente. Presupuestos T12, plan de pruebas T13.

| Recorrido integral | Aceptación propuesta |
|---|---|
| Colaborador | Invitar, activar, autenticar, revocar, OWNER protegido; revocación limpia datos privados |
| Patrimonio | Inspeccionar sin resolver/reponer, reservas visibles sólo autorizadas, auditoría sensible |
| Universo | Consultar reservado sin materializar, visual determinista compartido, simulación aislada |
| Publicación | Borrador, validación, rebase, publicar idempotente/atómico, contratos previos conservados |
| Estadísticas | Cero/ausente, cobertura, ponderación, denominador y atribución por versión, límites |
| Moderación | Evidencia auditada, resolver+sanción atómica, restricciones combinadas, historial propio |
| Recuperación | Contratar extracción, fallo controlado, incidencia/dashboard, revisar contrato/reservas, retry autorizado, cantidad original entregada una sola vez, reconciliar reservas y trazabilidad |
| Corrección económica | Preview, revisión y confirmación, compensación única sin alterar libro previo ni compromisos |
| Mantenimiento | Barrera, continuidad contratos/ciclos, reapertura segura, reconexión nueva |
| Tarea parcial | Recuperación de misma ejecución/ciclo, efectos confirmados no repetidos |

Añadir controles de acceso directos, entorno incorrecto, pérdida de WS con REST, REST/DB indisponibles, respuestas tardías, limpieza de consultas al salir y pérdida de sesión, ausencia de datos vs cero. No pruebas físicas ejecutadas ni SLA certificado.

## 5. Precisiones y pendientes

Nombre candidato correcto collectGameMetrics (T06.8), no generateGameStatistics. Descarte de borrador ya aprobado: confirmación, revisión/motivo/idempotencia según contrato, conservar histórico. Outbox dispatched conclusión técnica, no recepción; mecanismo específico de recuperación de destinos pendiente T13, no reutilizar retry-work. Consolidar economy/integrity/tasks en arquitectura y vui-diff-viewer en catálogo progresivo. No cambia reglas ni esquema.

T11: autenticación separada jugador/admin, transporte/almacenamiento/renovación/revocación de credenciales, alcance sanctions_only, WS/CORS, claves RNG/rotación, exposición contrato admin, protección tokens/PII/evidencias/auditoría, política de acceso y retención; definir subíndice antes de empezar. T12: rendimiento/índices/EXPLAIN, límites y caché, escalabilidad mapas/series/bundles, instrumentación. T13: tests reales MariaDB/OFW/Angular/WS, simulaciones, concurrencia, recuperación Outbox y criterios integrales. T14: infraestructura Plesk/systemd, horarios, monitorización externa, recuperación y retenciones, copias, criterios reapertura/operación. T15: orden de cinco proyectos, dependencias, versiones/hitos, landing primero; no iniciar código antes de aprobar planificación.

Preservar pendientes anteriores: recuperación parcial GDD v0.33.0 (bloque16 partes y tablas exactas), T09.1–5 parcial, T05 topología y catálogos/recuperación/autonomía/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización y transiciones, T07 plugin y autorización/Outbox, T08 validaciones, fase gráfica C y revisión editorial vestigios. Consultar fuentes y usuario si discrepancia, no inventar reglas. Diseño funcional 15/15 incluido (09 fuera de v1), no documentación funcional íntegra. Recuento vigente documental 209 tablas, 2149 columnas, 371 REST (208 juego,163 admin),119 IDs cálculo,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,14 sugerencias OFW10,5 mejoras plugin; sólo 163 admin y unicidad exacta se recalcularon en esta revisión. No cambios de cifras, DDL, API, catálogo o fórmulas.

## 6. Reanudación

Tras aplicar y verificar commit v0.30.0, renovar conversación en proyecto Juegos (Void Universe 5) conforme acuerdo del usuario. Leer continuidad, TDD maestro, T10 y este cierre, contratos de autenticación de juego/admin, HTTP, T06/T07 pertinentes y seguridad ya acordada antes de proponer subíndice T11. No repetir T01–T10 ni dar por implementados sus diseños. Mantener índice de subapartados con estado y pausa cada 3–5 (antes si complejos); el usuario aplica/commitea y se verifica commit antes de continuar. No hay contador exacto de contexto; preservar punto de recuperación y renovar preventivamente.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.10](../testing/10-frontend-ui-pwa.md). T13.10: 36 UIVAL previstos; Vitest/TestBed/Playwright y dispositivos físicos, 108 cabinas×8 viewports×2 movimientos=1728 combinaciones teóricas, cobertura estructural completa en cambios visuales relevantes y capturas selectivas, WCAG AA objetivo, pseudolocalización dev-only, pruebas paquetes consumidores, mapa BigInt/LOD, órbita determinista/reloj, dos builds PWA, labs excluidos. Admin sin SW, preview sin juego, dispositivos modernos. PRNG visual/perfiles/escala, tolerancias, watchdog repetido/umbral de corrección y versiones mínimas pendientes; no pruebas Angular ni dispositivos ejecutadas.
