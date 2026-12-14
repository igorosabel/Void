# Catálogo de NPC e identidad gráfica — bloque 10

**Versión:** 0.29.1 · 7 de diciembre de 2026. **Estado:** 36 NPC natales definidos; 18/18 láminas aprobadas, 108/108 retratos individuales publicados en WebP. Sin recortes pendientes.

[Índice](README.md) · [Reglas NPC y misiones](npcs-missions.md) · [Continuidad](continuity.md)

## 1. Catálogo por civilización

| Civilización | Planeta | Ficha | Natales individuales | Procedurales individuales | Láminas aprobadas |
|---|---|---|---:|---:|---:|
| Humanos | Tierra | [NPC](races/humans/npcs.md) | 6/6 | 12/12 | 3/3 |
| Nexari | Nexum | [NPC](races/nexari/npcs.md) | 6/6 | 12/12 | 3/3 |
| Varkhan | Varkara | [NPC](races/varkhan/npcs.md) | 6/6 | 12/12 | 3/3 |
| Aqualis | Neridia | [NPC](races/aqualis/npcs.md) | 6/6 | 12/12 | 3/3 |
| Elyth | Elyria | [NPC](races/elyth/npcs.md) | 6/6 | 12/12 | 3/3 |
| Kryon | Krysal | [NPC](races/kryon/npcs.md) | 6/6 | 12/12 | 3/3 |
| **Total** | | | **36/36** | **72/72** | **18/18** |

Nul no tienen NPC de estos perfiles ni retratos de NPC comerciales/diplomáticos. El bazar no tiene NPC específico. El catálogo global alcanza 307 diseños individuales publicados, incluidos los 108 de este bloque.

## 2. Orden de generación y recorte

Se publicó v0.27.0 antes de generar las tres láminas por raza, en el orden del índice. Una lámina natal con seis individuos identificados por su profesión, otra procedural 01–06 y otra 07–12. Cada una tendrá seis celdas cuadradas en rejilla de 3 columnas × 2 filas, sin separadores ni márgenes añadidos; orden de lectura izquierda a derecha, fila superior antes de inferior. Esta orientación es una convención operativa para facilitar recorte, no mecánica del juego. En caso de cambiarla, actualizar orden de recorte. No confundir las dos láminas procedurales ni repetir retratos. Una lámina se aprueba antes de pasar a la siguiente; regenerar si faltan sujetos, se repiten o no se conserva identidad racial.

| Posición | Natal | Procedural A | Procedural B |
|---|---|---|---|
| Superior izquierda | merchant.webp | npc-01.webp | npc-07.webp |
| Superior centro | ship-dealer.webp | npc-02.webp | npc-08.webp |
| Superior derecha | engineer.webp | npc-03.webp | npc-09.webp |
| Inferior izquierda | supplier.webp | npc-04.webp | npc-10.webp |
| Inferior centro | mission-agent.webp | npc-05.webp | npc-11.webp |
| Inferior derecha | informant.webp | npc-06.webp | npc-12.webp |

Rutas individuales: `docs/races/<slug>/npcs/homeworld/` y `docs/races/<slug>/npcs/procedural/`. Láminas de trabajo aprobadas y retiradas del árbol tras el recorte; conservación local opcional. Se registran las rutas reales en las fichas raciales. Resolución cuadrada por retrato, objetivo 512 × 512 si la fuente lo permite, sin deformaciones ni ampliaciones artificiales innecesarias. Árbol de `main` verificado el 7 de diciembre de 2026: `42a1c0f8dd0e908bd96793c3805f2d7f764889ba`. 108 archivos WebP de tamaño no nulo; no se han inspeccionado dimensiones ni binarios.

## 3. Guía gráfica común

Retratos de cabeza y torso superior, ciencia ficción semirrealista coherente con avatares oficiales; fondo neutro discreto, iluminación y encuadre consistentes, sin nombres, textos, marcos, símbolos de interfaz ni solapamientos entre celdas. Seis retratos completos, cada sujeto centrado en su celda cuadrada; dejar margen para recorte, anatomía y cabeza enteras dentro de la celda. Referencias de aspecto racial: fichas raciales, ilustraciones de civilización y avatares aprobados; no copiarlos literalmente. Diferenciar claramente silueta, edad aparente cuando corresponda, rasgos y detalles individuales, no solo el color de la ropa. Para razas no humanas respetar su anatomía y naturaleza. Natales con vestimenta ligada a su función y biografía; procedurales genéricos, no asignados a un cargo. No inferir efectos jugables de vestimenta, color o rasgos.

## 4. Seguimiento durante el trabajo gráfico

Las fichas raciales registran los 18 retratos individuales de cada raza jugable. Para futuras ampliaciones: actualizar al aprobar y publicar, distinguir generación, recorte y presencia en GitHub. El usuario realiza las subidas; verificar rutas y actualizar estado. No iniciar código.

## Integración del bloque 12 (v0.29.0)

Los seis NPC natales por civilización mantienen identidad y retrato. El informador comparte centro de misiones con agente, garantizado natal y 50 % procedural; en santuario arquitectura y raza del NPC son independientes, afiliación neutral. No altera catálogo ni estado de imágenes. Véase [instalaciones](installations.md).


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[Catálogo editorial ES](catalogs/npc-editorial-es.json) añade 168 entradas,36 saludos,6 perfiles y6 biografías; preservar 36 identidades y 108 retratos. [R01.8](consolidation/10-content-missions.md). Diálogos adicionales producción editorial; sin resorteo ni impacto mecánico.
