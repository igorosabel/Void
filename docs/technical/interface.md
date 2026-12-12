# T09 — Componentes gráficos y sistema de interfaz

**Checkpoint:** TDD v0.24.0 · 12 de diciembre de 2026. **Estado:** T09.1–5 aprobados; T09 abierto. T01–T08 cerrados (8/15, 53,3 %). Siguiente T09.6 — Mapa interestelar.

[Documento maestro](../technical-design.md) · [T08](frontend.md) · [GDD interfaz](../interface-ux.md) · [Arte](../interface-art.md) · [Tecnologías](technologies.md) · [Desarrollo público](public-development.md).

| Apartado | Estado |
|---|---|
| [T09.1 Sistema de diseño y tokens visuales](interface/01-design-tokens.md) | Aprobado; recuperación documental parcial |
| [T09.2 Librería de componentes UI](interface/02-ui-library.md) | Aprobado; recuperación documental parcial |
| [T09.3 Cabina y doble identidad racial](interface/03-cockpit.md) | Aprobado; recuperación documental parcial |
| [T09.4 Landing pública](interface/04-landing.md) | Aprobado; recuperación documental parcial |
| [T09.5 Layout responsive y navegación](interface/05-responsive-layout.md) | Aprobado; recuperación documental parcial |
| T09.6 Mapa interestelar | Siguiente; sin definir |

## Alcance y recuperación

La pausa v0.24.0 consolida los cinco acuerdos confirmados por el usuario tras v0.23.0. El ZIP original no se recuperó; se reconstruye a partir del checkpoint de GitHub `d80d927022d99cfe67c85d22b3d794655c83a26e`, de los acuerdos recuperados del chat y de los documentos vigentes. No se dispone de las propuestas íntegras. Los detalles no recuperados se indican expresamente; no son decisiones rechazadas ni nuevos requisitos. Los nombres de estos archivos son una organización documental de la reconstrucción, no una API aprobada.

No se modifica el GDD, los catálogos, las reglas de juego ni el esquema. Se mantienen 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras del plugin WebSocket. Sin implementación, DDL, compilación Angular ni validación real de navegador. Se preservan los pendientes de T05–T08, rescate ordinario y consolidación funcional v0.33.0 parcial. Landing pública primer hito T15; acceso jugable restringido hasta v1.

## Reanudación

T09.6: mapa interestelar, coordenadas `S#X#Y`, zoom/desplazamiento, sistemas detectados/cartografiados/visitados, rutas, evaluación SVG frente a Canvas y eficiencia. No elegir tecnología ni fijar nuevos parámetros hasta acordar ese apartado. Consultar este índice y los cinco documentos, no repetir T09.1–5. Recuperar o confirmar detalles perdidos cuando sean necesarios para implementación; las precisiones posteriores deberán quedar documentadas.
