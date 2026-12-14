# T10 — Aplicación de administración (VoidAdmin)

**Checkpoint histórico de cierre:** TDD v0.30.0 · 12 de diciembre de 2026. **Estado:** T10 cerrado (11/11); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11 — Autenticación y seguridad.

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. VoidAdmin administra y monitoriza el juego; Plesk administra y monitoriza el servidor, según T14.7.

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
| [T10.10 Sistema y auditoría](administration/10-system-audit.md) | Mantenimiento, comunicaciones, supervisión y trazabilidad | Aprobado |
| [T10.11 Validación y cierre](administration/11-validation-closure.md) | Revisión conjunta | Aprobado |

## Alcance

Diseño del frontend administrativo independiente, sin redefinir los 163 endpoints aprobados en T04.6/T06. Dos roles: administrador único y colaboradores con iguales permisos salvo gestión de colaboradores. REST suficiente sin WS, accesible en los tres modos según salud real y políticas específicas. No CRUD arbitrario, suplantación, shell, despliegues ni modificación de libros históricos. Tema exclusivamente oscuro por decisión expresa del usuario (prevalece sobre propuesta inicial de dos temas). [Logotipo SVG aprobado](administration/assets/void-admin-logo.svg): V blanca con triángulo invertido azul, geometría exacta del boceto de acceso; recurso de diseño, aún no desplegado.

Las cuatro familias de gráficos genéricos aprobadas se incorporarán incrementalmente a Void UI, no a su v0.1.0 obligatoria. No se ha modificado el repositorio de la librería. No confundir diseños ilustrativos, cifras ficticias y nombres candidatos con resultados reales o contratos de datos. Se preserva recuperación parcial del GDD v0.33.0 (especialmente tablas numéricas bloque16), recuperación parcial T09.1–5 y pendientes anteriores. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API ni pruebas reales de Angular.

## Reanudación

T11: autenticación y seguridad. Consultar [cierre T10](administration/11-validation-closure.md), [continuidad](../continuity.md), [TDD](../technical-design.md) y contratos pertinentes. T10.1–11 aprobados, no repetir. Renovar conversación tras verificar v0.30.0.

## Consolidación T10.4–6 (v0.28.0)

T10.4–6 aprobados: cuentas/personajes y ocho secciones de ficha, patrimonio y consultas protegidas sin efectos; cartografía global/reservas, inspección topológica, órbitas con previsualización temporal, recursos, versiones y Generation Lab aislado; catálogos por familias, editores tipados, traducciones, borradores persistentes, validación/simulación/rebase/publicación atómica y restauración como nueva versión. Void Utils aprobado por el usuario como librería TypeScript independiente de Angular, tree shakeable, generador visual/orbital y utilidades reutilizables; @osumi/void-utils, osumionline/void-utils, MIT y v0.1.0 como diseño, sin repo ni paquete creados. T10 abierto 6/11; siguiente T10.7. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), landing primer hito T15. Bocetos sintéticos, no valores de balance. [Void Utils](void-utils.md).

## Consolidación T10.7–9 (v0.29.0)

T10.7–9 aprobados: ocho paneles estadísticos, explorador de métricas, cobertura, matriz PvP y comparador de versiones, Balance Lab aislado; moderación con evidencia protegida, resolución atómica, medidas combinadas y acceso restringido; monitor de operaciones, incidencias, retry y retry-work, inspección económica, integridad y once correcciones tipadas con preview y trazabilidad. Sin ajustes automáticos, CRUD arbitrario ni efectos de consulta. T10 abierto 9/11; siguiente T10.10. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), instrumentación/retención T12/T14, seguridad T11, landing primer hito T15. Void Utils aprobada, todavía sin repo ni paquete. Bocetos sintéticos, no valores de balance.

## Consolidación y cierre T10 (v0.30.0)

T10.10–11 aprobados: mantenimiento y barrera de modo, comunicaciones globales/individuales, salud e instancias, tareas periódicas y recuperación, Outbox y auditoría; revisión de cobertura documental de 163 combinaciones método/ruta únicas en T04.6, navegación y dominios consolidados, diez componentes Void UI identificados (incl. vui-diff-viewer progresivo), Void Utils y laboratorios admin sintéticos excluidos de producción, recorridos integrales y criterios de aceptación. T10 cerrado 11/11, T01–T10 cerrados 10/15 (66,7 %). 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales; sólo recuento documental admin recalculado. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (bloque16), instrumentación/retención T12/T14, recuperación Outbox T13, seguridad T11, landing primer hito T15. Void Utils aprobada, todavía sin repo ni paquete. Bocetos sintéticos, no valores de balance. Nombre candidato de tarea collectGameMetrics según T06.8. Siguiente T11 — Autenticación y seguridad. [Sistema](administration/10-system-audit.md) · [Cierre](administration/11-validation-closure.md).

## Seguridad T11.4–5 (v0.32.0)

T10 cerrado; [T11.5](security/05-administrative-authentication.md) amplía acceso a TOTP obligatorio, recovery, step-up y acciones colaborador. 168 REST admin tras +5; datos 212 tablas/2177 columnas globales. Recuentos históricos T10 no cambian. Sin implementación, clasificación final de rutas T11.7.

## Checkpoint v0.51.0 — T15.7–9 (14/12/2026)

[T15.9 aprobado](implementation/09-administration-operations.md): VoidAdmin desde A1, MFA real y capacidades incrementales de inspección, recuperación y configuración/corrección (no roles). Catálogos/borradores desde V03, Generation Lab V05, Balance Lab incremental, moderación y efectos desde origen, REST suficiente. 168 endpoints admin sin cambios; 214 tablas/2195 columnas/379 REST globales vigentes. No CRUD/shell ni monitor de servidor. [A1](implementation/07-a1-first-playable.md) · [V01–12](implementation/08-development-verticals.md).
