# T09.5 — Layout responsive y navegación

**Estado:** aprobado; recuperación parcial. [T09](../interface.md) · [Cabina](03-cockpit.md) · [Tokens](01-design-tokens.md) · [T08](../frontend.md).

## Distribución única

Un único árbol Angular adaptable al viewport, no aplicaciones o componentes completos duplicados para móvil y escritorio. CSS Grid/Flexbox para estructura y Container Queries para adaptación local. La cabina y su `RouterOutlet` conservan la ruta y el estado de selección/formularios al variar anchura u orientación. La distribución visual no debe reinicializar conexiones, estado del juego o temporizadores. Navegación inferior en móvil; actividad encima de ella; navegación lateral expandible/compacta en escritorio. Persistir preferencia de menú compacto según política de preferencias T08. No confundir preferencia local con estado de juego ni guardar formularios privados en almacenamiento persistente por esta regla.

| Ancho CSS | Modo |
|---|---|
| Menor de 768 px | Móvil |
| 768–1023 px | Intermedio |
| 1024–1439 px | Escritorio |
| Desde 1440 px | Escritorio amplio |

Límites expresados como umbrales CSS (768/1024/1440), sin huecos en tamaños fraccionarios. Dimensiones recuperadas:

| Elemento | Dimensión |
|---|---|
| Cabecera | mínimo 64 px |
| Navegación lateral expandida | 240 px |
| Navegación lateral compacta | 64 px |
| Separación | 12 px |
| Marco | 8–12 px |
| Barra de actividad | mínimo 56 px |

Controles táctiles según T09.1; contemplar safe areas iOS y altura dinámica `100dvh`. Evitar que navegación, actividad o alertas queden ocultas por barras del sistema. Teclado, foco y scroll accesibles, no basar acciones sólo en hover. Respetar movimiento reducido.

## Organización

`layouts/game-layout/` para el layout de juego; `styles/foundations/_breakpoints.scss`, `styles/utilities/_responsive.scss`, `styles/utilities/_safe-areas.scss` (organización recuperada; ajustar a T08 sin duplicar la arquitectura).

## Matriz de comprobaciones visuales

Resoluciones de referencia en píxeles CSS: 320×568, 390×844, 844×390, 768×1024, 1024×768, 1280×720, 1920×1080 y 2560×1440. Comprobar límites y cambios de modo, rotación, paneles, textos largos traducidos, zoom, safe areas, teclado, foco y continuidad de ruta/selección/formulario. Estas son comprobaciones previstas, no resultados. No se han ejecutado pruebas de navegador.

## Pendientes

No se recuperó el detalle completo de posiciones y comportamiento del modo intermedio, tamaños de navegación inferior, tratamiento específico de cada terminal ni tabla íntegra de casos de prueba. No establecer valores nuevos como aprobados. Confirmar los detalles cuando se necesiten; reanudar T09.6 mapa interestelar.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[R01.7](../../consolidation/08-interface-design.md) y [dimensiones JSON](../../catalogs/visual-design.json) fijan <768,768–1023,1024–1439,>=1440; altura<480, safe areas, objetivo táctil44, Container Queries, barra actividad, sidebar preferencia y ocho terminales. Sin reinstanciar estado por resize.
