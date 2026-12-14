# T09.1 — Sistema de diseño y tokens visuales

**Estado:** aprobado; reconstrucción parcial del acuerdo del 12/12/2026. [T09](../interface.md) · [T02](../technologies.md) · [T08](../frontend.md).

## Capas y responsabilidades

Tres niveles: tokens base (valores primitivos), semánticos (finalidad visual) y de componente (consumo específico). Los componentes genéricos no conocen razas ni reglas de juego. Void UI ofrece base neutra; el consumidor define el tema de Void. Separar tema de aplicación, cabina y recursos. No duplicar valores en cada componente ni acoplar los colores de recursos a estados semánticos de la UI.

| Prefijo | Ámbito |
|---|---|
| `--vui-` | Librería genérica y sus tokens |
| `--void-` | Aplicación Void |
| `--void-cockpit-` | Cabina |
| `--void-resource-` | Identidad visual de recursos |

## Tema oscuro de Void

| Grupo | Valores recuperados |
|---|---|
| Superficies (de más oscura a más clara) | `#090e16`, `#101823`, `#151e2b`, `#1e2a3a` |
| Texto principal / secundario | `#e2e7ed`, `#a1adbd` |
| Borde | `#2c3b4d` |
| Éxito | `#53c69a` |
| Advertencia | `#e7b65b` |
| Error | `#ef7272` |
| Información | `#7eb5eb` |

La tabla registra los valores acordados, no un listado exhaustivo de combinaciones de contraste ni nombres exactos de cada custom property. Validar contraste en cada uso, especialmente bordes funcionales y estados interactivos. No asumir que toda pareja de colores cumple WCAG AA.

## Tipografía, dimensiones y movimiento

Orbitron para identidad y títulos; Inter para lectura y controles. Escala en rem (equivalentes a 12, 14, 16, 18, 20, 24 y 32 px con raíz de 16 px). Espaciado en múltiplos de 4 px. Controles de 32, 40, 44 y 48 px; objetivo táctil mínimo 44 px. Iconos de 16, 20 y 24 px. Duraciones de transición/animación 100, 180 y 300 ms. Respetar preferencias de movimiento reducido y legibilidad; no comunicar información exclusivamente por color. WCAG AA como objetivo, con foco, teclado, contraste y estados accesibles. Sin certificar conformidad hasta validar interfaz real.

## Organización SCSS

`src/styles/` contiene `foundations/`, `themes/`, `accessibility/`, `animations/` y `utilities/`. SCSS para organización y CSS custom properties para tokens en ejecución. Mantener separación entre fundamentos, temas y reglas de componentes; Void UI conserva su propia estructura y contrato público.

## Pendientes de recuperación/implementación

No se han recuperado los nombres completos de tokens, asignación individual de superficies, escala íntegra de radios/sombras, pesos e interlineados, curvas de movimiento ni árbol exacto de parciales. No fijarlos aquí. Contrastar fuentes, licencias y carga de fuentes al implementar; comprobar contraste, foco, ampliación, movimiento reducido y tamaños efectivos.

## Precisión T09.9–10 (v0.26.0)

Ver [feedback](09-motion-feedback.md) para duraciones 100/180/300 ms, curvas y política de movimiento reducido. [Contraste calculado](10-validation-closure.md#2-contraste-calculado): los seis colores de texto/estado superan 4.5:1 sobre las cuatro superficies opacas; #2c3b4d sólo 1.27–1.69:1, mantener para separación decorativa, definir tokens separados de borde funcional y foco visible con contraste adecuado (3:1 cuando corresponda). Hex definitivos y combinación de paletas pendientes de validar; no certificación WCAG.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[Datos visuales aprobados](../../catalogs/visual-design.json) y [R01.7](../../consolidation/08-interface-design.md): borde funcional #65788F, foco #7EB5EB 2px/offset2px, escala rem/pesos, radios, sombras y SCSS. Contraste mínimo borde3,20318 y foco6,698715; no certificación.
