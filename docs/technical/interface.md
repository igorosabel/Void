# T09 — Componentes gráficos y sistema de interfaz

**Checkpoint:** TDD v0.25.0 · 12 de diciembre de 2026. **Estado:** T09.1–8 aprobados (8/10); T09 abierto. T01–T08 cerrados (8/15, 53,3 %). Siguiente T09.9 — Animaciones y feedback.

[Documento maestro](../technical-design.md) · [T08](frontend.md) · [GDD interfaz](../interface-ux.md) · [Arte](../interface-art.md) · [Tecnologías](technologies.md) · [Desarrollo público](public-development.md).

| Apartado | Estado |
|---|---|
| [T09.1 Sistema de diseño y tokens visuales](interface/01-design-tokens.md) | Aprobado; recuperación documental parcial |
| [T09.2 Librería de componentes UI](interface/02-ui-library.md) | Aprobado; recuperación documental parcial |
| [T09.3 Cabina y doble identidad racial](interface/03-cockpit.md) | Aprobado; recuperación documental parcial |
| [T09.4 Landing pública](interface/04-landing.md) | Aprobado; recuperación documental parcial |
| [T09.5 Layout responsive y navegación](interface/05-responsive-layout.md) | Aprobado; recuperación documental parcial |
| [T09.6 Mapa interestelar](interface/06-interstellar-map.md) | Aprobado; SVG, cartografía y rutas |
| [T09.7 Monitor orbital](interface/07-orbital-monitor.md) | Aprobado; cuerpos procedurales e indicador de nave |
| [T09.8 Componentes del juego](interface/08-game-components.md) | Aprobado; inventario, indicadores, equipamiento y operaciones |
| T09.9 Animaciones y feedback | Siguiente; transiciones, efectos y avisos |
| T09.10 Validación y cierre | Pendiente; accesibilidad, rendimiento y coherencia |

## Alcance y recuperación

La pausa v0.24.0 consolida los cinco acuerdos confirmados por el usuario tras v0.23.0. El ZIP original no se recuperó; se reconstruye a partir del checkpoint de GitHub `d80d927022d99cfe67c85d22b3d794655c83a26e`, de los acuerdos recuperados del chat y de los documentos vigentes. No se dispone de las propuestas íntegras. Los detalles no recuperados se indican expresamente; no son decisiones rechazadas ni nuevos requisitos. Los nombres de estos archivos son una organización documental de la reconstrucción, no una API aprobada.

No se modifica el GDD, los catálogos, las reglas de juego ni el esquema. Se mantienen 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras del plugin WebSocket. Sin implementación, DDL, compilación Angular ni validación real de navegador. Se preservan los pendientes de T05–T08, rescate ordinario y consolidación funcional v0.33.0 parcial. Landing pública primer hito T15; acceso jugable restringido hasta v1.

## Reanudación

T09.9 — Animaciones y feedback: definir transiciones, avisos y efectos visuales, respetar preferencias de movimiento reducido y sonido/música fuera de v1; después T09.10 — Validación y cierre. No repetir T09.1–8. Los detalles no recuperados de T09.1–5 siguen pendientes cuando sean necesarios. Próxima pausa documental prevista tras T09.10. Consultar [continuidad](../continuity.md).

## Consolidación T09.6–8 (v0.25.0)

T09.6–8 aprobados y consolidados a partir de la conversación vigente: mapa interestelar SVG con proyección exacta, LOD, carga regional y rutas; monitor orbital de tres niveles, generador SVG determinista y versionado, escala comprimida y reloj común; indicador sencillo compartido con paleta del modelo de nave activa; componentes de dominio, cantidades exactas, reserva oculta, comparadores, transferencias, confirmaciones proporcionales, barra global y estados de presentación. T09.1–8 aprobados (8/10); T09.1–5 conservan sus advertencias de recuperación parcial. T01–T08 cerrados (8/15, 53,3 %); siguiente T09.9 — Animaciones y feedback; T09.10 validación y cierre. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios funcionales, esquema, API, catálogo, implementación, compilación ni pruebas de navegador. Preservar pendientes anteriores y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. Los apartados 6–8 se documentan desde la conversación vigente, no son reconstrucción parcial. Las decisiones de implementación aún abiertas se distinguen de los acuerdos; bocetos no constituyen recursos finales ni pruebas.
