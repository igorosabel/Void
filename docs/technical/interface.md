# T09 — Componentes gráficos y sistema de interfaz

**Checkpoint histórico de cierre:** TDD v0.26.0 · 12 de diciembre de 2026. **Estado:** T09 cerrado (10/10); T01–T09 cerrados como diseño (9/15, 60 %). Siguiente T10 — Aplicación de administración (VoidAdmin).

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. T09.1–5 consolidados en R01.7, fase C cerrada. Las validaciones visuales reales siguen pendientes.

[Documento maestro](../technical-design.md) · [T08](frontend.md) · [GDD interfaz](../interface-ux.md) · [Arte](../interface-art.md) · [Tecnologías](technologies.md) · [Desarrollo público](public-development.md).

| Apartado | Estado |
|---|---|
| [T09.1 Sistema de diseño y tokens visuales](interface/01-design-tokens.md) | Aprobado; consolidado en R01.7 |
| [T09.2 Librería de componentes UI](interface/02-ui-library.md) | Aprobado; consolidado en R01.7 |
| [T09.3 Cabina y doble identidad racial](interface/03-cockpit.md) | Aprobado; consolidado en R01.7 |
| [T09.4 Landing pública](interface/04-landing.md) | Aprobado; consolidado en R01.7 |
| [T09.5 Layout responsive y navegación](interface/05-responsive-layout.md) | Aprobado; consolidado en R01.7 |
| [T09.6 Mapa interestelar](interface/06-interstellar-map.md) | Aprobado; SVG, cartografía y rutas |
| [T09.7 Monitor orbital](interface/07-orbital-monitor.md) | Aprobado; cuerpos procedurales e indicador de nave |
| [T09.8 Componentes del juego](interface/08-game-components.md) | Aprobado; inventario, indicadores, equipamiento y operaciones |
| [T09.9 Animaciones y feedback](interface/09-motion-feedback.md) | Aprobado; iluminación, transiciones, efectos y avisos |
| [T09.10 Validación y cierre](interface/10-validation-closure.md) | Aprobado; laboratorios, accesibilidad y rendimiento previsto |

## Alcance y recuperación

La pausa v0.24.0 consolida los cinco acuerdos confirmados por el usuario tras v0.23.0. El ZIP original no se recuperó; se reconstruye a partir del checkpoint de GitHub `d80d927022d99cfe67c85d22b3d794655c83a26e`, de los acuerdos recuperados del chat y de los documentos vigentes. No se dispone de las propuestas íntegras. Los detalles no recuperados se indican expresamente; no son decisiones rechazadas ni nuevos requisitos. Los nombres de estos archivos son una organización documental de la reconstrucción, no una API aprobada.

No se modifica el GDD, los catálogos, las reglas de juego ni el esquema. Se mantienen 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras del plugin WebSocket. Sin implementación, DDL, compilación Angular ni validación real de navegador. Se preservan los pendientes de T05–T08, rescate ordinario y consolidación funcional v0.33.0 parcial. Landing pública primer hito T15; acceso jugable restringido hasta v1.

## Reanudación

T09 cerrado 10/10. Siguiente T10 — Aplicación de administración (VoidAdmin); consultar [continuidad](../continuity.md), [T04.6](admin-api.md) y T08. No repetir T09. Renovar conversación tras verificar commit v0.26.0. Pendientes de recuperación/implementación preservados.

## Consolidación T09.6–8 (v0.25.0)

T09.6–8 aprobados y consolidados a partir de la conversación vigente: mapa interestelar SVG con proyección exacta, LOD, carga regional y rutas; monitor orbital de tres niveles, generador SVG determinista y versionado, escala comprimida y reloj común; indicador sencillo compartido con paleta del modelo de nave activa; componentes de dominio, cantidades exactas, reserva oculta, comparadores, transferencias, confirmaciones proporcionales, barra global y estados de presentación. T09.1–8 aprobados (8/10); T09.1–5 conservan sus advertencias de recuperación parcial. T01–T08 cerrados (8/15, 53,3 %); siguiente T09.9 — Animaciones y feedback; T09.10 validación y cierre. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios funcionales, esquema, API, catálogo, implementación, compilación ni pruebas de navegador. Preservar pendientes anteriores y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. Los apartados 6–8 se documentan desde la conversación vigente, no son reconstrucción parcial. Las decisiones de implementación aún abiertas se distinguen de los acuerdos; bocetos no constituyen recursos finales ni pruebas.

## Consolidación T09.9–10 (v0.26.0)

T09.9–10 aprobados y consolidados desde la conversación vigente: feedback y animaciones CSS/WAAPI/rAF, iluminación combate > alerta > normal, efectos no autoritativos, avisos 4/4/6/8 s con máximo 3/2, alertas críticas persistentes, movimiento reducido, sonido y música v2; validación conjunta, 108 combinaciones de cabina, matriz teórica 1728, cinco laboratorios dev-only, contraste calculado (borde funcional/foco pendientes), objetivos iniciales 60/30 FPS no medidos. T09 cerrado 10/10; T09.1–5 conservan recuperación parcial, T09.6–10 consolidados. T01–T09 cerrados (9/15, 60 %); siguiente T10 — Aplicación de administración (VoidAdmin). 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios de reglas, esquema, API, catálogo, implementación, compilación ni pruebas de navegador. Conservar pendientes T05–T08, rescate ordinario y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. [Validación y pendientes](interface/10-validation-closure.md). Checkpoints anteriores históricos.

## Continuación T10.1–3 (v0.27.0)

T09 permanece cerrado 10/10. [T10](administration.md) define VoidAdmin independiente con tema exclusivamente oscuro, [logotipo SVG](administration/assets/void-admin-logo.svg), estructura administrativa y gráficos genéricos incrementales de Void UI. No cambiar identidad de juego ni decisiones de T09. Checkpoints anteriores históricos.

## Precisión T12.8 — v0.37.0

[Rendimiento Angular y gráficos](performance/08-frontend-performance.md): mantener SVG, LOD y proyección exacta; optimizar culling y carga regional antes de evaluar Canvas. Geometría procedural reutilizable, movimiento por transformación, 10Hz orbital visible candidato, 60/30 FPS objetivos no medidos. Recursos WebP/PNG bajo demanda y variantes según uso, no nueva colección obligatoria. Movimiento reducido, liberación de recursos, medición laboratorios y dispositivos modernos. Recuperación T09.1–5 consolidada en R01.7 y arte fase C cerrado; mantener pendientes de validación visual.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[R01.7](../consolidation/08-interface-design.md) cierra los detalles T09.1–5; [tokens](../catalogs/visual-design.json), [landing](../consolidation/09-landing-copy.md). No repetir recuperación. T09.6–10 intactos; PRNG visual/perfiles, LOD y pruebas reales pendientes.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.10](testing/10-frontend-ui-pwa.md). T13.10: 36 UIVAL previstos; Vitest/TestBed/Playwright y dispositivos físicos, 108 cabinas×8 viewports×2 movimientos=1728 combinaciones teóricas, cobertura estructural completa en cambios visuales relevantes y capturas selectivas, WCAG AA objetivo, pseudolocalización dev-only, pruebas paquetes consumidores, mapa BigInt/LOD, órbita determinista/reloj, dos builds PWA, labs excluidos. Admin sin SW, preview sin juego, dispositivos modernos. PRNG visual/perfiles/escala, tolerancias, watchdog repetido/umbral de corrección y versiones mínimas pendientes; no pruebas Angular ni dispositivos ejecutadas.
