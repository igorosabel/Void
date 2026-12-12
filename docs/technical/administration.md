# T10 — Aplicación de administración (VoidAdmin)

**Checkpoint:** TDD v0.28.0 · 12 de diciembre de 2026. **Estado:** T10.1–6 aprobados (6/11); T10 abierto; T01–T09 cerrados como diseño (9/15, 60 %). Siguiente T10.7 — Estadísticas y equilibrio.

[Maestro](../technical-design.md) · [Continuidad](../continuity.md) · [GDD administración](../administration-balance.md) · [T04.6: API administrativa](admin-api.md) · [Tecnologías](technologies.md) · [T08](frontend.md) · [T09](interface.md).

| Apartado | Finalidad | Estado |
|---|---|---|
| [T10.1 Arquitectura e interfaz](administration/01-architecture-interface.md) | Estructura, navegación, logotipo y tema oscuro exclusivo | Aprobado |
| [T10.2 Administración y colaboradores](administration/02-accounts-collaborators.md) | Acceso, invitaciones, perfil y sesiones | Aprobado |
| [T10.3 Dashboard](administration/03-dashboard.md) | Supervisión general del universo | Aprobado |
| [T10.4 Jugadores](administration/04-players.md) | Cuentas, personajes, naves y patrimonio | Aprobado |
| [T10.5 Universo](administration/05-universe.md) | Cartografía universal, generación procedural y Void Utils | Aprobado |
| [T10.6 Catálogos y configuración](administration/06-catalogs-rules.md) | Edición, traducciones, versiones y publicación | Aprobado |
| T10.7 Estadísticas y equilibrio | Análisis, simulaciones y balance | Siguiente |
| T10.8 Moderación | Denuncias, investigaciones y sanciones | Pendiente |
| T10.9 Operaciones e incidencias | Recuperación y correcciones | Pendiente |
| T10.10 Sistema y auditoría | Mantenimiento, comunicaciones, supervisión y trazabilidad | Pendiente |
| T10.11 Validación y cierre | Revisión conjunta | Pendiente |

## Alcance

Diseño del frontend administrativo independiente, sin redefinir los 163 endpoints aprobados en T04.6/T06. Dos roles: administrador único y colaboradores con iguales permisos salvo gestión de colaboradores. REST suficiente sin WS, accesible en los tres modos según salud real y políticas específicas. No CRUD arbitrario, suplantación, shell, despliegues ni modificación de libros históricos. Tema exclusivamente oscuro por decisión expresa del usuario (prevalece sobre propuesta inicial de dos temas). [Logotipo SVG aprobado](administration/assets/void-admin-logo.svg): V blanca con triángulo invertido azul, geometría exacta del boceto de acceso; recurso de diseño, aún no desplegado.

Las cuatro familias de gráficos genéricos aprobadas se incorporarán incrementalmente a Void UI, no a su v0.1.0 obligatoria. No se ha modificado el repositorio de la librería. No confundir diseños ilustrativos, cifras ficticias y nombres candidatos con resultados reales o contratos de datos. Se preserva recuperación parcial del GDD v0.33.0 (especialmente tablas numéricas bloque16), recuperación parcial T09.1–5 y pendientes anteriores. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API ni pruebas reales de Angular.

## Reanudación

T10.7: consultar [estadísticas y equilibrio T04.6.7](admin-api/07-statistics-balance-analysis.md), [catálogos T04.6.4](admin-api/04-catalogs-rules-balance.md), T10.3 y T10.6. Diseñar análisis con datos observados, muestras, cobertura y simulaciones aisladas, no introducir nuevos valores de balance. Mantener índice de 11 apartados. Pausa siguiente candidata tras T10.9 o antes si volumen elevado; mantener protocolo preventivo.

## Consolidación T10.4–6 (v0.28.0)

T10.4–6 aprobados: cuentas/personajes y ocho secciones de ficha, patrimonio y consultas protegidas sin efectos; cartografía global/reservas, inspección topológica, órbitas con previsualización temporal, recursos, versiones y Generation Lab aislado; catálogos por familias, editores tipados, traducciones, borradores persistentes, validación/simulación/rebase/publicación atómica y restauración como nueva versión. Void Utils aprobado por el usuario como librería TypeScript independiente de Angular, tree shakeable, generador visual/orbital y utilidades reutilizables; @osumi/void-utils, osumionline/void-utils, MIT y v0.1.0 como diseño, sin repo ni paquete creados. T10 abierto 6/11; siguiente T10.7. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), landing primer hito T15. Bocetos sintéticos, no valores de balance. [Void Utils](void-utils.md).
