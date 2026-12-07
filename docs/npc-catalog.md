# Catálogo de NPC e identidad gráfica — bloque 10

**Versión:** 0.27.0 · 7 de diciembre de 2026. **Estado:** 36 NPC natales definidos, 108 retratos individuales pendientes; 0/18 láminas generadas.

[Índice](README.md) · [Reglas NPC y misiones](npcs-missions.md) · [Continuidad](continuity.md)

## 1. Catálogo por civilización

| Civilización | Planeta | Ficha | Natales | Procedurales | Láminas |
|---|---|---|---:|---:|---:|
| Humanos | Tierra | [NPC](races/humans/npcs.md) | 0/6 | 0/12 | 0/3 |
| Nexari | Nexum | [NPC](races/nexari/npcs.md) | 0/6 | 0/12 | 0/3 |
| Varkhan | Varkara | [NPC](races/varkhan/npcs.md) | 0/6 | 0/12 | 0/3 |
| Aqualis | Neridia | [NPC](races/aqualis/npcs.md) | 0/6 | 0/12 | 0/3 |
| Elyth | Elyria | [NPC](races/elyth/npcs.md) | 0/6 | 0/12 | 0/3 |
| Kryon | Krysal | [NPC](races/kryon/npcs.md) | 0/6 | 0/12 | 0/3 |
| **Total** | | | **0/36** | **0/72** | **0/18** |

Nul no tienen NPC de estos perfiles ni retratos de NPC comerciales/diplomáticos. El bazar no tiene NPC específico. Los 116 recursos gráficos anteriores se mantienen; objetivo tras completar este bloque: 224 ilustraciones individuales aprobadas (sin contar láminas de trabajo).

## 2. Orden de generación y recorte

Primero publicar v0.27.0 en el repositorio. Generar después tres láminas por raza, comenzando por Humanos y siguiendo orden del índice. Una lámina natal con seis individuos identificados por su profesión, otra procedural 01–06 y otra 07–12. Cada una tendrá seis celdas cuadradas en rejilla de 3 columnas × 2 filas, sin separadores ni márgenes añadidos; orden de lectura izquierda a derecha, fila superior antes de inferior. Esta orientación es una convención operativa para facilitar recorte, no mecánica del juego. En caso de cambiarla, actualizar orden de recorte. No confundir las dos láminas procedurales ni repetir retratos. Una lámina se aprueba antes de pasar a la siguiente; regenerar si faltan sujetos, se repiten o no se conserva identidad racial.

| Posición | Natal | Procedural A | Procedural B |
|---|---|---|---|
| Superior izquierda | merchant.png | npc-01.png | npc-07.png |
| Superior centro | ship-dealer.png | npc-02.png | npc-08.png |
| Superior derecha | engineer.png | npc-03.png | npc-09.png |
| Inferior izquierda | supplier.png | npc-04.png | npc-10.png |
| Inferior centro | mission-agent.png | npc-05.png | npc-11.png |
| Inferior derecha | informant.png | npc-06.png | npc-12.png |

El usuario recorta con GIMP y sube los PNG individuales. Rutas: `docs/races/<slug>/npcs/homeworld/` y `docs/races/<slug>/npcs/procedural/`. Láminas de trabajo no forman parte del catálogo de imágenes individuales; su conservación es opcional, sin ruta definitiva aprobada. Resolución cuadrada por retrato; tamaño exacto a fijar según resolución efectiva de las láminas, evitando deformaciones y ampliaciones artificiales innecesarias. Propuesta operativa: 512 × 512 si la fuente lo permite, como los avatares anteriores. No se ha generado ni verificado ninguna lámina en esta versión.

## 3. Guía gráfica común

Retratos de cabeza y torso superior, ciencia ficción semirrealista coherente con avatares oficiales; fondo neutro discreto, iluminación y encuadre consistentes, sin nombres, textos, marcos, símbolos de interfaz ni solapamientos entre celdas. Seis retratos completos, cada sujeto centrado en su celda cuadrada; dejar margen para recorte, anatomía y cabeza enteras dentro de la celda. Referencias de aspecto racial: fichas raciales, ilustraciones de civilización y avatares aprobados; no copiarlos literalmente. Diferenciar claramente silueta, edad aparente cuando corresponda, rasgos y detalles individuales, no solo el color de la ropa. Para razas no humanas respetar su anatomía y naturaleza. Natales con vestimenta ligada a su función y biografía; procedurales genéricos, no asignados a un cargo. No inferir efectos jugables de vestimenta, color o rasgos.

## 4. Seguimiento durante el trabajo gráfico

Actualizar cada ficha racial al aprobar lámina y después al subir sus seis archivos individuales, anotando por separado generado/aprobado, recortado y subido; no considerar completado un PNG sin confirmación. Si cambia la conversación, leer esta guía y [continuidad](continuity.md), comprobar archivos del repositorio y retomar la primera lámina pendiente. Las imágenes se generarán tras publicar el diseño conceptual; al acabar, actualización de estado gráfico y cierre del bloque antes de comenzar el 11. No iniciar código.
