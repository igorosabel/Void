# T10 — Aplicación de administración (VoidAdmin)

**Checkpoint:** TDD v0.29.0 · 12 de diciembre de 2026. **Estado:** T10.1–9 aprobados (9/11); T10 abierto; T01–T09 cerrados como diseño (9/15, 60 %). Siguiente T10.10 — Sistema y auditoría.

[Maestro](../technical-design.md) · [Continuidad](../continuity.md) · [GDD administración](../administration-balance.md) · [T04.6: API administrativa](admin-api.md) · [Tecnologías](technologies.md) · [T08](frontend.md) · [T09](interface.md).

| Apartado | Finalidad | Estado |
|---|---|---|
| [T10.1 Arquitectura e interfaz](administration/01-architecture-interface.md) | Estructura, navegación, logotipo y tema oscuro exclusivo | Aprobado |
| [T10.2 Administración y colaboradores](administration/02-accounts-collaborators.md) | Acceso, invitaciones, perfil y sesiones | Aprobado |
| [T10.3 Dashboard](administration/03-dashboard.md) | Supervisión general del universo | Aprobado |
| [T10.4 Jugadores](administration/04-players.md) | Cuentas, personajes, naves y patrimonio | Aprobado |
| [T10.5 Universo](administration/05-universe.md) | Cartografía universal, generación procedural y Void Utils | Aprobado |
| [T10.6 Catálogos y configuración](administration/06-catalogs-rules.md) | Edición, traducciones, versiones y publicación | Aprobado |
| [T10.7 Estadísticas y equilibrio](administration/07-statistics-balance.md) | Análisis, simulaciones y balance | Aprobado |
| [T10.8 Moderación](administration/08-moderation.md) | Denuncias, investigaciones y sanciones | Aprobado |
| [T10.9 Operaciones e incidencias](administration/09-operations-incidents-corrections.md) | Recuperación y correcciones | Aprobado |
| T10.10 Sistema y auditoría | Mantenimiento, comunicaciones, supervisión y trazabilidad | Siguiente |
| T10.11 Validación y cierre | Revisión conjunta | Pendiente |

## Alcance

Diseño del frontend administrativo independiente, sin redefinir los 163 endpoints aprobados en T04.6/T06. Dos roles: administrador único y colaboradores con iguales permisos salvo gestión de colaboradores. REST suficiente sin WS, accesible en los tres modos según salud real y políticas específicas. No CRUD arbitrario, suplantación, shell, despliegues ni modificación de libros históricos. Tema exclusivamente oscuro por decisión expresa del usuario (prevalece sobre propuesta inicial de dos temas). [Logotipo SVG aprobado](administration/assets/void-admin-logo.svg): V blanca con triángulo invertido azul, geometría exacta del boceto de acceso; recurso de diseño, aún no desplegado.

Las cuatro familias de gráficos genéricos aprobadas se incorporarán incrementalmente a Void UI, no a su v0.1.0 obligatoria. No se ha modificado el repositorio de la librería. No confundir diseños ilustrativos, cifras ficticias y nombres candidatos con resultados reales o contratos de datos. Se preserva recuperación parcial del GDD v0.33.0 (especialmente tablas numéricas bloque16), recuperación parcial T09.1–5 y pendientes anteriores. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API ni pruebas reales de Angular.

## Reanudación

T10.10: consultar [mantenimiento y auditoría T04.6.8](admin-api/08-maintenance-system-audit.md), T06.9–10, T10.3 y T10.9. Diseñar modos, comunicaciones, procesos, tareas, Outbox y auditoría sin ejecución arbitraria ni nuevas operaciones. Después T10.11 y cierre documental. Mantener índice de 11 apartados y protocolo preventivo.

## Consolidación T10.4–6 (v0.28.0)

T10.4–6 aprobados: cuentas/personajes y ocho secciones de ficha, patrimonio y consultas protegidas sin efectos; cartografía global/reservas, inspección topológica, órbitas con previsualización temporal, recursos, versiones y Generation Lab aislado; catálogos por familias, editores tipados, traducciones, borradores persistentes, validación/simulación/rebase/publicación atómica y restauración como nueva versión. Void Utils aprobado por el usuario como librería TypeScript independiente de Angular, tree shakeable, generador visual/orbital y utilidades reutilizables; @osumi/void-utils, osumionline/void-utils, MIT y v0.1.0 como diseño, sin repo ni paquete creados. T10 abierto 6/11; siguiente T10.7. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), landing primer hito T15. Bocetos sintéticos, no valores de balance. [Void Utils](void-utils.md).

## Consolidación T10.7–9 (v0.29.0)

T10.7–9 aprobados: ocho paneles estadísticos, explorador de métricas, cobertura, matriz PvP y comparador de versiones, Balance Lab aislado; moderación con evidencia protegida, resolución atómica, medidas combinadas y acceso restringido; monitor de operaciones, incidencias, retry y retry-work, inspección económica, integridad y once correcciones tipadas con preview y trazabilidad. Sin ajustes automáticos, CRUD arbitrario ni efectos de consulta. T10 abierto 9/11; siguiente T10.10. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), instrumentación/retención T12/T14, seguridad T11, landing primer hito T15. Void Utils aprobada, todavía sin repo ni paquete. Bocetos sintéticos, no valores de balance.
