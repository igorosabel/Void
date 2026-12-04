# Void Universe — Documentación de diseño

**Versión del conjunto:** 0.11.0 · 4 de diciembre de 2026.

[Game Design Document (GDD)](void-universe-gdd.md) — punto de entrada y fuente de reglas generales, decisiones, fases e historial.

[Historia común](lore/history.md) · [Guía y catálogo de vestigios](lore/README.md)

## Civilizaciones

| Raza | Ficha | Vestigios | Recursos |
|---|---|---|---|
| Humanos | [Ficha](races/humans/race.md) | [Fragmentos](races/humans/fragments.md) | [Imágenes](races/humans/images/) · [Avatares](races/humans/avatars/) |
| Nexari | [Ficha](races/nexari/race.md) | [Fragmentos](races/nexari/fragments.md) | [Imágenes](races/nexari/images/) · [Avatares](races/nexari/avatars/) |
| Varkhan | [Ficha](races/varkhan/race.md) | [Fragmentos](races/varkhan/fragments.md) | [Imágenes](races/varkhan/images/) · [Avatares](races/varkhan/avatars/) |
| Aqualis | [Ficha](races/aqualis/race.md) | [Fragmentos](races/aqualis/fragments.md) | [Imágenes](races/aqualis/images/) · [Avatares](races/aqualis/avatars/) |
| Elyth | [Ficha](races/elyth/race.md) | [Fragmentos](races/elyth/fragments.md) | [Imágenes](races/elyth/images/) · [Avatares](races/elyth/avatars/) |
| Kryon | [Ficha](races/kryon/race.md) | [Fragmentos](races/kryon/fragments.md) | [Imágenes](races/kryon/images/) · [Avatares](races/kryon/avatars/) |
| Nul | [Ficha](races/nul/race.md) | [Fragmentos](races/nul/fragments.md) | [Imágenes](races/nul/images/) |

## Convenciones de mantenimiento

- Las reglas generales se modifican en el GDD. La historia común se modifica en `lore/history.md` y los datos narrativos particulares en `races/<raza>/race.md`. Evitar duplicar reglas; actualizar los resúmenes afectados cuando corresponda.
- En `fragments.md` se conservan los textos coleccionables y su estado editorial. No confundir un rumor con un hecho aprobado.
- `images/` alojará emblemas e ilustraciones; `avatars/` alojará los seis retratos de cada raza jugable. La convención de nombres y formatos gráficos se acordará antes de producirlos. Los `.gitkeep` solo mantienen las carpetas vacías en Git y pueden retirarse al incorporar los recursos.
- El GDD registra los cambios de versión del conjunto. El historial detallado de cada archivo queda en Git.
- El usuario es quien incorpora y publica los archivos en los repositorios. No hay código de juego ni recursos gráficos definitivos en esta entrega.
