# Void Universe — Documentación de diseño

**Versión del conjunto:** 0.26.0 · 7 de diciembre de 2026.

[Game Design Document (GDD)](void-universe-gdd.md) — punto de entrada y fuente de reglas generales, decisiones, fases e historial.

[Continuidad del proyecto](continuity.md) — punto exacto de reanudación, decisiones y pendientes.

[Historia común](lore/history.md) · [Guía de lore](lore/README.md) · [50 vestigios](lore/fragments.md)

[Universo y generación procedural — bloque 02](universe.md) — diseño de estructura, conexiones, exploración y expansión (cerrado a nivel conceptual). 

[Estrellas, planetas y lunas — bloque 03](celestial-bodies.md) — composición, exploración, instalaciones, sistemas natales y generador gráfico (cerrado a nivel conceptual).

[Tiempo, acciones y navegación — bloque 04](time-actions-navigation.md) — tiempo persistente, acción individual, exploración temporal, pantalla Sistema, navegación orbital, combustible, cancelación, rutas y notificaciones (cerrado a nivel conceptual; incluye Veltrio, Astralio y rescate de emergencia).

[Naves y equipamiento — bloque 05](ships-equipment.md) — clases, modelos, tecnología universal, componentes, hangar natal ampliable en diez niveles, almacén de mercancías, compraventa, componentes y talleres con reposición nocturna (cerrado a nivel conceptual y gráfico).

[Catálogo de naves e identidad gráfica](ship-catalog.md) — 41/41 imágenes aprobadas y rutas presentes en GitHub (36 jugables y 5 Nul).

[Recursos y extracción — bloque 06](resources.md) — cerrado conceptualmente y gráficamente; 25/25 ilustraciones aprobadas y subidas según confirmación del usuario. Revisión editorial de vestigios pendiente.

[Inventarios y almacenamiento — bloque 07](inventory-storage.md) — cerrado conceptualmente: capacidades, niveles de hangar, transferencias, descarte, repostaje y recuperación de carga.

[Economía y comercio — bloque 08](economy-trade.md) — cerrado conceptualmente: mercados NPC, precios, reputación, comercio directo, cartografía, bazar universal, naves, componentes y recuperación económica.

**Bloque actual: 10 — NPC y misiones.** El bloque 09 queda fuera de v1; véase [continuidad](continuity.md).

## Civilizaciones

| Raza | Ficha | Vestigios | Recursos |
|---|---|---|---|
| Humanos | [Ficha](races/humans/race.md) | [Fragmentos](races/humans/fragments.md) | [Imágenes](races/humans/images/) · [Avatares](races/humans/avatars/) · [Naves](races/humans/ships/) |
| Nexari | [Ficha](races/nexari/race.md) | [Fragmentos](races/nexari/fragments.md) | [Imágenes](races/nexari/images/) · [Avatares](races/nexari/avatars/) · [Naves](races/nexari/ships/) |
| Varkhan | [Ficha](races/varkhan/race.md) | [Fragmentos](races/varkhan/fragments.md) | [Imágenes](races/varkhan/images/) · [Avatares](races/varkhan/avatars/) · [Naves](races/varkhan/ships/) |
| Aqualis | [Ficha](races/aqualis/race.md) | [Fragmentos](races/aqualis/fragments.md) | [Imágenes](races/aqualis/images/) · [Avatares](races/aqualis/avatars/) · [Naves](races/aqualis/ships/) |
| Elyth | [Ficha](races/elyth/race.md) | [Fragmentos](races/elyth/fragments.md) | [Imágenes](races/elyth/images/) · [Avatares](races/elyth/avatars/) · [Naves](races/elyth/ships/) |
| Kryon | [Ficha](races/kryon/race.md) | [Fragmentos](races/kryon/fragments.md) | [Imágenes](races/kryon/images/) · [Avatares](races/kryon/avatars/) · [Naves](races/kryon/ships/) |
| Nul | [Ficha](races/_nul/race.md) | [Fragmentos](races/_nul/fragments.md) | [Imágenes](races/_nul/images/) · [Naves](races/_nul/ships/) |

## Convenciones de mantenimiento

- Las reglas generales se modifican en el GDD. El diseño detallado de los bloques 02, 03, 04, 05, 06, 07 y 08 se conserva en `universe.md`, `celestial-bodies.md`, `time-actions-navigation.md`, `ships-equipment.md`, `resources.md` `inventory-storage.md` y `economy-trade.md`, respectivamente. La historia común se modifica en `lore/history.md` y los datos narrativos particulares en `races/<raza>/race.md`. Evitar duplicar reglas; actualizar los resúmenes afectados cuando corresponda.
- En `lore/fragments.md` se conservan los 50 textos coleccionables y su estado editorial; los archivos raciales enlazan al catálogo central. No confundir un rumor con un hecho aprobado.
- `images/` contiene `emblem.png` y `civilization.png`; `avatars/` contiene los seis retratos de cada raza jugable (`avatar-01.png` a `avatar-06.png`, 512 × 512 píxeles). Los 36 retratos individuales están recortados y subidos según confirmación del usuario. Véase [catálogo gráfico](void-universe-gdd.md#34-catálogo-gráfico-inicial-aprobado). Se ha comprobado que no quedan `.gitkeep` en el repositorio. La resolución efectiva de los PNG no se ha verificado en esta revisión.
- `ships/` almacena PNG cuadrados por código de modelo en minúsculas (resolución objetivo 1024 × 1024). Los 41 PNG de naves están presentes en GitHub. Véase [catálogo](ship-catalog.md).
- `resources/minerals/` y `resources/gases/` alojan las 25 ilustraciones aprobadas (15 minerales y 10 gases), según confirmación del usuario. Las rutas de catálogo se documentan en `resources.md`; no se han vuelto a verificar individualmente los PNG remotos ni sus dimensiones.
- El GDD registra los cambios de versión del conjunto. El historial detallado de cada archivo queda en Git.
- El usuario es quien incorpora y publica los archivos en los repositorios. Los 116 diseños gráficos realizados (50 de civilizaciones, 41 naves, 25 recursos) están aprobados y subidos según confirmación del usuario; todavía no hay código de juego en esta fase.
