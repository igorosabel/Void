# T09.2 — Librería de componentes UI

**Estado:** aprobado; recuperación parcial. [T09](../interface.md) · [T02](../technologies.md) · [Tokens](01-design-tokens.md).

## Primer paquete y desarrollo incremental

`@osumi/void-ui`, versión inicial `0.1.0`, repositorio [osumionline/void-ui](https://github.com/osumionline/void-ui), catálogo público [voidui.osumi.dev](https://voidui.osumi.dev). MIT, Angular, selectores `vui-`, clases `Vui`, SCSS, tipado explícito y API/documentación pública en inglés conforme a T02. El plan independiente de la librería es la fuente de su implementación. No se requiere una librería completa ni v1 antes de construir Void; crecer según necesidades reales.

| Clase | Selector | Función |
|---|---|---|
| `VuiButton` | `vui-button` | Acción con texto |
| `VuiIconButton` | `vui-icon-button` | Acción con icono y nombre accesible |
| `VuiPanel` | `vui-panel` | Contenedor genérico de contenido |
| `VuiCard` | `vui-card` | Agrupación visual genérica |

Estos cuatro son el alcance recuperado de la primera versión, no una especificación de todos sus inputs/outputs. Catálogo posterior progresivo, ejemplos, variantes, tokens, pruebas y documentación del uso. Separar componentes reutilizables de los que conocen estado, reglas y modelos del juego. Los componentes específicos de cabina, universo, combate y recursos permanecen en Void. VoidAdmin puede consumir los genéricos con su propio tema. No añadir una librería de diseño externa; conservar las decisiones de T02 sobre Angular CDK, accesibilidad y temas.

## Iconos

Lucide Angular para iconos generales SVG (`@lucide/angular`, nombre recuperado; verificar paquete y versión compatibles cuando se inicialice). Importar los iconos que se usen, no un catálogo completo innecesario. Iconos 16/20/24 px según contexto; área de interacción independiente del tamaño del dibujo (44 px mínimo táctil, controles 32/40/44/48). Icono decorativo no sustituye etiqueta accesible; acciones sólo icono deben tener un nombre accesible.

Lucide no proporciona iconos de marca en la versión 1 mencionada en el acuerdo; no inventar un icono de GitHub del catálogo. Recursos de marca propios, incluido GitHub según la propuesta recuperada, y recursos gráficos propios para logotipo, emblemas raciales, materiales/recursos, insignias, cartografía y orbitales. Conservar licencias y condiciones de uso de marcas al incorporar activos. No confundir iconografía general con arte del universo. No se han descargado ni incorporado recursos en esta pausa.

## Pendientes

No se recuperó la tabla íntegra de variantes, eventos, contratos, nombres de componentes futuros y orden detallado de entregas. No inventar APIs ni modificar el plan del repositorio UI. Verificar dependencias, licencia de iconos, empaquetado y accesibilidad durante implementación. No se han ejecutado tests de librería ni publicado npm.

## Ampliación aprobada en T10.3 (v0.27.0)

El usuario aprueba incorporar progresivamente `vui-line-chart`, `vui-bar-chart`, `vui-donut-chart` y `vui-sparkline`: SVG/HTML genérico, sin dependencias gráficas externas inicialmente, datos/opciones tipados, unidades y formatos del consumidor, huecos distintos de cero, accesibilidad y temas. No hacen peticiones ni conocen reglas de juego. API concreta y pruebas pendientes. No modificar alcance de v0.1.0 (cuatro componentes iniciales); registrar en plan independiente de la librería al abordar su desarrollo. `vui-table` genérico según T02/T10.1, consumidor controla paginación/orden/filtros remotos. VoidAdmin sólo tema oscuro por elección del usuario, Void UI conserva capacidad multitema. [Dashboard T10.3](../administration/03-dashboard.md). Sin cambios ni publicación del repo de librería.

## Ampliación aprobada en T10.10–11 (v0.30.0)

Incorporar progresivamente `vui-diff-viewer`: comparador genérico de valores añadidos/modificados/retirados/sin cambios, etiquetas/unidades aportadas por consumidor, distinguir ausente/null/cero, presentación accesible anterior/posterior, responsive, sin valoración por color, sin peticiones, datos privados automáticos ni reglas de juego. Usos: auditoría, versiones, rebase y preview correcciones. API tipada y pruebas pendientes. No ampliar alcance obligatorio v0.1.0; diez componentes identificados (cuatro iniciales y seis ampliaciones, no catálogo exhaustivo). Mantener plan independiente UI, sin modificar repo ni publicar en esta pausa. [T10.10](../administration/10-system-audit.md) · [Cierre T10](../administration/11-validation-closure.md).


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[R01.7](../../consolidation/08-interface-design.md) y [catálogo visual](../../catalogs/visual-design.json): 4 componentes iniciales,49 candidatos, variantes/colores/tamaños y contrato. Ratificar API VUI-00 en repo independiente, sin bloquear landing.
