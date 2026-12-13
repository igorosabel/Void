# Void Universe — Catálogo gráfico de componentes de combate

**v0.29.1:** 7/7 láminas aprobadas, 35/35 diseños generados y publicados individualmente en WebP. [Reglas y estadísticas](combat.md#2-componentes-de-combate). No son componentes diferenciados por raza. Las denominaciones funcionales están aprobadas; nombres comerciales definitivos pendientes.

## Plan gráfico

Siete láminas, cada una con cinco imágenes cuadradas independientes ordenadas de I a V. Formato de producción aprobado (no regla del juego): cuadrícula 3×2 horizontal, celdas iguales, sexta celda vacía con fondo neutro; facilita mantener resolución y recorte frente a una tira 5×1. Sin márgenes, marcos, texto, números, marcas de agua ni interfaz. Pieza completa centrada en tres cuartos, fondo oscuro neutro, render semirrealista de ciencia ficción, luz de estudio y escala visual homogénea. Mantener identidad de familia, progresión de sofisticación y materiales sin simples recolores. Tecnología universal, no paletas raciales obligatorias. No armas reales ni naves completas. Imágenes estáticas de inventario, taller y ficha de equipo. 

Convención definitiva (inglés, minúsculas): `docs/equipment/combat/<family>/<family>-01.webp` a `-05.webp`, correspondientes a las categorías I a V. Los lienzos de trabajo fueron retirados tras el recorte y no se publican como recursos del juego.

| Orden | Familia | Carpeta / prefijo | Diseños | Estado |
|---|---|---|---:|---|
| 1 | Armamento equilibrado | `weapon-balanced` | 5 | 5/5 individuales WebP publicados |
| 2 | Armamento rápido | `weapon-rapid` | 5 | 5/5 individuales WebP publicados |
| 3 | Armamento pesado | `weapon-heavy` | 5 | 5/5 individuales WebP publicados |
| 4 | Escudo equilibrado | `shield-balanced` | 5 | 5/5 individuales WebP publicados |
| 5 | Escudo reforzado | `shield-reinforced` | 5 | 5/5 individuales WebP publicados |
| 6 | Escudo regeneración rápida | `shield-rapid` | 5 | 5/5 individuales WebP publicados |
| 7 | Blindaje | `armor` | 5 | 5/5 individuales WebP publicados |
| Total | | | 35 | 35/35 individuales WebP publicados |

Dirección artística aprobada: arma equilibrada conjunto de emisión energética estándar; rápida múltiples emisores compactos (representación visual, un ataque agregado por turno); pesada acelerador robusto de gran potencia; escudo equilibrado núcleo energético y carcasa modular; reforzado núcleo grande y protección estructural; regeneración rápida diseño compacto con anillos y emisores de recarga; blindaje placas superpuestas cada vez más sofisticadas y compuestas. No atribuir efectos distintos de los aprobados en combate a los detalles del arte.

Proceso realizado: prompts por familia, generación y aprobación por el usuario, recorte y conversión a WebP mediante su herramienta, publicación por el usuario. Sin recortes pendientes. Total global: 307 diseños publicados. No incluye futuros componentes todavía no definidos.

## Verificación y referencias gráficas

Árbol de `main` verificado el 7 de diciembre de 2026: `42a1c0f8dd0e908bd96793c3805f2d7f764889ba`. 35 rutas WebP de tamaño no nulo; sin inspección binaria, visual ni de dimensiones. Identidad: acero/grafito, fondo oscuro, perspectiva de tres cuartos. Arma equilibrada: emisor estándar y azul; rápida: múltiples emisores y verde; pesada: emisor grande y ámbar; escudo equilibrado: núcleo azul simétrico; reforzado: carcasa ancha y violeta; regeneración rápida: estructura vertical y anillos turquesa; blindaje: placas multicapa y metal dorado sin emisión.

| Familia | I | II | III | IV | V |
|---|---|---|---|---|---|
| weapon-balanced | [01](equipment/combat/weapon-balanced/weapon-balanced-01.webp) | [02](equipment/combat/weapon-balanced/weapon-balanced-02.webp) | [03](equipment/combat/weapon-balanced/weapon-balanced-03.webp) | [04](equipment/combat/weapon-balanced/weapon-balanced-04.webp) | [05](equipment/combat/weapon-balanced/weapon-balanced-05.webp) |
| weapon-rapid | [01](equipment/combat/weapon-rapid/weapon-rapid-01.webp) | [02](equipment/combat/weapon-rapid/weapon-rapid-02.webp) | [03](equipment/combat/weapon-rapid/weapon-rapid-03.webp) | [04](equipment/combat/weapon-rapid/weapon-rapid-04.webp) | [05](equipment/combat/weapon-rapid/weapon-rapid-05.webp) |
| weapon-heavy | [01](equipment/combat/weapon-heavy/weapon-heavy-01.webp) | [02](equipment/combat/weapon-heavy/weapon-heavy-02.webp) | [03](equipment/combat/weapon-heavy/weapon-heavy-03.webp) | [04](equipment/combat/weapon-heavy/weapon-heavy-04.webp) | [05](equipment/combat/weapon-heavy/weapon-heavy-05.webp) |
| shield-balanced | [01](equipment/combat/shield-balanced/shield-balanced-01.webp) | [02](equipment/combat/shield-balanced/shield-balanced-02.webp) | [03](equipment/combat/shield-balanced/shield-balanced-03.webp) | [04](equipment/combat/shield-balanced/shield-balanced-04.webp) | [05](equipment/combat/shield-balanced/shield-balanced-05.webp) |
| shield-reinforced | [01](equipment/combat/shield-reinforced/shield-reinforced-01.webp) | [02](equipment/combat/shield-reinforced/shield-reinforced-02.webp) | [03](equipment/combat/shield-reinforced/shield-reinforced-03.webp) | [04](equipment/combat/shield-reinforced/shield-reinforced-04.webp) | [05](equipment/combat/shield-reinforced/shield-reinforced-05.webp) |
| shield-rapid | [01](equipment/combat/shield-rapid/shield-rapid-01.webp) | [02](equipment/combat/shield-rapid/shield-rapid-02.webp) | [03](equipment/combat/shield-rapid/shield-rapid-03.webp) | [04](equipment/combat/shield-rapid/shield-rapid-04.webp) | [05](equipment/combat/shield-rapid/shield-rapid-05.webp) |
| armor | [01](equipment/combat/armor/armor-01.webp) | [02](equipment/combat/armor/armor-02.webp) | [03](equipment/combat/armor/armor-03.webp) | [04](equipment/combat/armor/armor-04.webp) | [05](equipment/combat/armor/armor-05.webp) |


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.2](consolidation/02-components.md) fija nombres comerciales Equinox/Flare/Titan/Aegis/Bulwark/Renew/Carapace I–V con códigos de prefijos gráficos existentes; conserva 35 estadísticas e imágenes. 58 no bélicos fase C separados. [JSON](catalogs/components.json).
