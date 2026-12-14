# T15.12 — Hoja de ruta definitiva, auditoría y cierre del diseño

**Aprobado · TDD v0.52.0 · 14/12/2026.** [T15](../implementation-plan.md) · [Continuidad](../../continuity.md) · [Registro de implementación](../../implementation/README.md) · [Pendientes](../../implementation/pending.md).

Cierre de diseño, no release de aplicaciones ni certificación. Funcional 15/15 (bloque 09 refinado/fabricación fuera de v1), R01 9/9 mediante recuperación/reconstrucción aprobada, no recuperación literal del chat, arte 388/388 (383 WebP + 5 PNG) y 50 vestigios revisados, técnico T01–15 15/15, T15 12/12. GDD v0.33.4 sin cambio funcional, TDD v0.52.0. No reabrir R01/fase C ni borrar pendientes por cierre documental. No código, DDL, pruebas integradas o despliegue en esta pausa. A0.1 es la siguiente tarea real.

## Hoja de ruta y dependencias

A0 landing independiente → A1 navegación intrasistema persistente, seis razas/natales, dotación completa, cuentas sintéticas autenticación real, dos iniciaciones realizables, cinco proyectos y dos paquetes WS integrados, VoidAdmin MFA → V01–03 exploración de cuerpos, extracción, economía/recuperación → V04–06 equipamiento, expansión, bases → V07–09 NPC/misiones, PvP, Nul → V10–12 comercio, progresión, comunidad/ciclo de cuenta → A2 privado 5–10 usuarios autorizados → A3 eventual apertura v1.0.0, sólo por decisión expresa. [Roadmap vivo](../../implementation/roadmap.md). Orden flexible según dependencias, sin fechas ni porcentajes de esfuerzo. Recuperación antes de expansión, expansión libre condicionada a Nul, bloqueos antes de comercio, progresión/notificaciones/auditoría desde actividad de origen, administración y FT-01–10 incrementales. Privacidad, seguridad y restore independiente antes de cuentas reales. Preferencia A3: universo público nuevo y Osumi como laboratorio privado continuo, decisión definitiva futura, sin transferir patrimonio entre entornos.

| Bloque técnico | Incorporación principal |
|---|---|
| T01 arquitectura | A1 y transversal |
| T02 tecnologías | A0 en adelante |
| T03 modelo | A1 y cada vertical |
| T04 backend/contratos | A1 y cada vertical |
| T05 procedural | A1, V01, V05 |
| T06 tiempo/acciones | A1 en adelante |
| T07 realtime | A1 en adelante |
| T08 frontend | A0 en adelante |
| T09 UI | A0 en adelante |
| T10 admin | A1 en adelante |
| T11 seguridad | A1 y previo A2/A3 |
| T12 rendimiento | Todas |
| T13 validación | Todas |
| T14 infraestructura | A0/A1/A2/A3 |
| T15 plan | Toda la hoja de ruta |

## Inventario y evidencia

214 tablas, 2195 columnas, 379 REST (211 juego/168 admin), 119 identificadores de cálculo, 5 acciones WS/58 acontecimientos públicos/3 controles internos, 32 notificaciones, 41 naves (36 jugables + 5 Nul), 93 componentes, 25 recursos, 16 modificadores, 388 recursos gráficos. T15.4 fue la única ampliación de inventario en T15 (+1 tabla/+9 columnas/+1 REST juego). Son inventarios de diseño, no esquema/contratos implementados. 288 T13 (12 TESTENV,16 UNIT,20 DBINT,24 RESTINT,30 WSINT,24 CONC,14 REC,32 SIM,36 SECVAL,36 UIVAL,16 QAVAL,28 E2E), 0 ejecutados en aplicaciones; 105 PERF,22 SEC,130 INF independientes, cinco puertas T11 0/5. Mantener referencias matemáticas, vectores, benchmarks plugin y diagnósticos pasivos como evidencia de su ámbito, no integración ni capacidad demostrada. No se ha auditado exhaustivamente DDL/FK/índices físicos ni ejecutado aplicaciones, seguridad, restauración o carga. Mantener todos los pendientes R01/T05–T14/T15 y criterios del origen.

## Dependencias independientes

Void UI VUI-00–06 (primer paquete VUI-00 y Button/IconButton/Panel/Card conforme R01), Void Utils previsto antes de monitor orbital, websocket-client y asyncapi-to-angular L01–10 antes de primera conexión jugable integrada, SMTP-S01–05 antes del flujo real. swagger-to-angular 1.4.0 y plugin-websocket 2.1.0 publicados según informe del mantenedor, WS-S01–04 disponibles S05 aplazada no bloqueante. 18 OFW-S01–18 en registro independiente y prueba concurrencia/rotación OLog antes de uso simultáneo, no fallo demostrado ni nueva sugerencia. OFW 10 independiente, objetivo retrocompatibilidad, migraciones del framework separadas de SQL juego; no exigir toda la lista antes de avanzar, evaluar capacidades de versión instalada antes de consumidor. A0 sin dependencias de estas bibliotecas pendientes ni backend.

## Registro vivo y continuidad

Crear `docs/implementation/README.md`, `roadmap.md`, `pending.md`, `milestones/a0.md`; `verticals/` y `validation/` se crearán cuando tengan contenido real (Git no registra carpetas vacías). No fichas vacías para futuras verticales. Diseño en GDD/TDD; registro vivo separado para hechos de implementación; continuidad maestro indica siguiente tarea exacta. Estados Pendiente, Preparada, En desarrollo, En validación, Bloqueada, Completada, independientes de T13 previsto/preparado/bloqueado/superado/fallido/no concluyente y de aprobación diseño. A0 0/9, resto pendiente, no avance ficticio. Cada tarea: alcance, dependencias, repos/rutas, criterios, versión/commit, cambios, evidencias, incidencias, decisión/siguiente tarea. Revalidar evidencia afectada por cambios, preservar histórico. DoD ocho condiciones T13.12 aplicables (comportamiento, persistencia/migraciones, contratos/clientes, unitarias/integración, autorización/invariantes, UI/errores, lint/tipos/build, docs/evidencia), más E2E/perf/a11y/seguridad/recuperación por riesgo. P0/P1 aplicables bloquean; skip/flaky no superado. No compensar integridad por rendimiento. Excepción no crítica documentada. Manifiesto por hito con commits exactos, lockfiles, versiones, hashes de contratos, migraciones, reglas, catálogos y configuración no sensible cuando aplicables. No sincronizar artificialmente SemVer de proyectos.

Registro pendiente central agrupado, responsables por proyecto/operador, condición límite y evidencia esperada; enlaza fuente, no sustituye registros ni declara exhaustividad física. Añadir precisiones al descubrirlas. Si un pendiente es necesario para una tarea, resolver antes de habilitarla. No ocultar bloqueantes. Autoridad: GDD/reglas y catálogos oficiales; TDD arquitectura/garantías; registro vigente 119 cálculos; OpenAPI/AsyncAPI canónicos al implementar; SQL migraciones autoridad física; código/pruebas evidencia de comportamiento, no cambio automático de diseño; registro vivo progreso, continuidad próximo paso. Acuerdos posteriores expresos prevalecen sólo en puntos modificados. Resolver discrepancias con usuario, no deducir reglas nuevas.

Método: revisar código/documentación publicados, delimitar tarea, instrucciones exactas y pruebas, usuario aplica/ejecuta/revisa/commit/push/release, asistente contrasta resultados y repos publicados, actualiza checkpoint. No modificar repos ni servidor directamente. Archivos pequeños/medianos inline, grandes conjuntos ZIP/script con preflight `--check`, idempotencia y protección cambios locales. Angular local VSCode/ng serve; backend PHP en Plesk Atom/SFTP y terminal. Conversaciones nuevas por tareas/hitos o librería, consultar continuidad y no depender de chat anterior. No acumular tareas sobre fallo sin resolver o bloqueo registrado.

## Inicio de desarrollo

A0.1 inicializar Angular22 standalone, Node26.15.0, TS6 tipado estricto, SCSS, ESLint, ngx-translate y pruebas Vitest/Playwright según plan y versiones verificadas al ejecutar. Revisar repo Void real, preservar docs/scripts; no generar sobre archivos existentes sin comprobar. [A0](03-a0-landing.md), [ficha A0](../../implementation/milestones/a0.md), [copy R01.7](../../consolidation/09-landing-copy.md). No backend, DB, WS, SW jugable ni librerías pendientes. Gmail/contacto real y revisión legal aplicable antes de publicar, no bloqueo para iniciar. El usuario aplica publicación documental v0.52.0 y confirma; desde entonces iniciar A0.1, no más fase de diseño general. 
