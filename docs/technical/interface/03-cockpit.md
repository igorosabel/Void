# T09.3 — Cabina y doble identidad racial

**Estado:** aprobado; recuperación parcial. [T09](../interface.md) · [GDD interfaz](../../interface-ux.md) · [Tokens](01-design-tokens.md) · [Layout](05-responsive-layout.md).

## Identidades independientes

La civilización del jugador determina la identidad del software de la cabina. El fabricante de la nave determina la estructura física/visual del marco. Cambiar de nave no cambia la raza del jugador ni la identidad de su software. La iluminación responde al estado de la cabina, no a una tercera raza ni a una regla nueva de juego.

Seis civilizaciones jugables: Humanos, Nexari, Varkhan, Aqualis, Elyth y Kryon. Seis temas de fabricante y seis identidades de software: 36 combinaciones posibles; tres estados (`normal`, `alert`, `combat`), 108 combinaciones visuales. Nul no es una civilización jugable. No convertir estas combinaciones en 108 plantillas independientes: estructura común, composición de temas y estados. No imponer que todas las combinaciones estén disponibles como naves iniciales; el catálogo funcional gobierna su adquisición.

## Estructura común

Jerarquía recuperada (nombres de diseño):

```text
GameLayoutComponent
  CockpitHeaderComponent
  CockpitNavigationComponent
  ShipStatusComponent
  CockpitFrameComponent
    RouterOutlet
  ActivityBarComponent
  CriticalAlertsComponent
```

`CockpitFrameComponent` alberga el contenido de ruta; marco común CSS y SVG, temas mediante tokens y estilos de fabricante. Identidad de software y marco físico se mantienen independientes. Iluminación `normal`, `alert`, `combat` con información accesible; no usar efectos que oculten controles o dificulten lectura. Estado y datos de juego siguen T08 y autoridad de servidor, no se derivan de una animación. Mantener soporte responsive con la misma estructura y accesibilidad. Recursos del GDD y arte aprobado como fuentes de identidad; no generar imágenes nuevas en esta pausa.

## Pendientes

No se recuperó el detalle completo de las seis geometrías/temas, nombres exactos de archivos y propiedades ni precedencia exhaustiva entre alertas simultáneas. Consultar el GDD y recuperar/confirmar antes de fijarlos. No se han creado componentes, SVG ni pruebas visuales.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[R01.7](../../consolidation/08-interface-design.md) concreta software/fabricante/iluminación independientes, geometrías, paletas, marco fijo por modo y Cockpit Lab; [perfiles JSON](../../catalogs/visual-design.json). 108 combinaciones de identidad.
