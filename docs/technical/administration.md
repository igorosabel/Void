# T10 — Aplicación de administración (VoidAdmin)

**Checkpoint:** TDD v0.27.0 · 12 de diciembre de 2026. **Estado:** T10.1–3 aprobados (3/11); T10 abierto; T01–T09 cerrados como diseño (9/15, 60 %). Siguiente T10.4 — Gestión de jugadores.

[Maestro](../technical-design.md) · [Continuidad](../continuity.md) · [GDD administración](../administration-balance.md) · [T04.6: API administrativa](admin-api.md) · [Tecnologías](technologies.md) · [T08](frontend.md) · [T09](interface.md).

| Apartado | Finalidad | Estado |
|---|---|---|
| [T10.1 Arquitectura e interfaz](administration/01-architecture-interface.md) | Estructura, navegación, logotipo y tema oscuro exclusivo | Aprobado |
| [T10.2 Administración y colaboradores](administration/02-accounts-collaborators.md) | Acceso, invitaciones, perfil y sesiones | Aprobado |
| [T10.3 Dashboard](administration/03-dashboard.md) | Supervisión general del universo | Aprobado |
| T10.4 Jugadores | Cuentas, personajes, naves y patrimonio | Siguiente |
| T10.5 Universo | Cartografía universal y generación procedural | Pendiente |
| T10.6 Catálogos y configuración | Edición, traducciones, versiones y publicación | Pendiente |
| T10.7 Estadísticas y equilibrio | Análisis, simulaciones y balance | Pendiente |
| T10.8 Moderación | Denuncias, investigaciones y sanciones | Pendiente |
| T10.9 Operaciones e incidencias | Recuperación y correcciones | Pendiente |
| T10.10 Sistema y auditoría | Mantenimiento, comunicaciones, supervisión y trazabilidad | Pendiente |
| T10.11 Validación y cierre | Revisión conjunta | Pendiente |

## Alcance

Diseño del frontend administrativo independiente, sin redefinir los 163 endpoints aprobados en T04.6/T06. Dos roles: administrador único y colaboradores con iguales permisos salvo gestión de colaboradores. REST suficiente sin WS, accesible en los tres modos según salud real y políticas específicas. No CRUD arbitrario, suplantación, shell, despliegues ni modificación de libros históricos. Tema exclusivamente oscuro por decisión expresa del usuario (prevalece sobre propuesta inicial de dos temas). [Logotipo SVG aprobado](administration/assets/void-admin-logo.svg): V blanca con triángulo invertido azul, geometría exacta del boceto de acceso; recurso de diseño, aún no desplegado.

Las cuatro familias de gráficos genéricos aprobadas se incorporarán incrementalmente a Void UI, no a su v0.1.0 obligatoria. No se ha modificado el repositorio de la librería. No confundir diseños ilustrativos, cifras ficticias y nombres candidatos con resultados reales o contratos de datos. Se preserva recuperación parcial del GDD v0.33.0 (especialmente tablas numéricas bloque16), recuperación parcial T09.1–5 y pendientes anteriores. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API ni pruebas reales de Angular.

## Reanudación

T10.4: consultar [cuentas, personajes y patrimonio](admin-api/02-accounts-players-assets.md), [GDD administración](../administration-balance.md) y T10.1–3. Diseñar listados y fichas, consultas autorizadas, acciones tipadas y enlaces a correcciones/moderación; no inventar campos o accesos. Mantener índice de 11 apartados con estado al terminar cada propuesta. Pausa siguiente candidata tras T10.6, antes si el volumen lo aconseja; continuar en el mismo chat mientras resulte viable, por decisión del usuario, y mantener protocolo preventivo.
