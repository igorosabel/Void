# Void Universe — Catálogo gráfico de componentes de combate

**v0.28.1:** 7/7 láminas aprobadas y publicadas, 35/35 diseños generados y aprobados, 0/35 individuales publicados. [Reglas y estadísticas](combat.md#2-componentes-de-combate). No son componentes diferenciados por raza. Las denominaciones funcionales están aprobadas; nombres comerciales definitivos pendientes.

## Plan gráfico

Siete láminas, cada una con cinco imágenes cuadradas independientes ordenadas de I a V. Formato de producción aprobado (no regla del juego): cuadrícula 3×2 horizontal, celdas iguales, sexta celda vacía con fondo neutro; facilita mantener resolución y recorte frente a una tira 5×1. Sin márgenes, marcos, texto, números, marcas de agua ni interfaz. Pieza completa centrada en tres cuartos, fondo oscuro neutro, render semirrealista de ciencia ficción, luz de estudio y escala visual homogénea. Mantener identidad de familia, progresión de sofisticación y materiales sin simples recolores. Tecnología universal, no paletas raciales obligatorias. No armas reales ni naves completas. Imágenes estáticas de inventario, taller y ficha de equipo. 

Convención de rutas confirmada (inglés, minúsculas; no se crean archivos PNG vacíos): `docs/equipment/combat/<family>/<family>-lienzo.png` y `docs/equipment/combat/<family>/<family>-i.png` hasta `-v.png`.

| Orden | Familia | Carpeta / prefijo | Diseños | Estado |
|---|---|---|---:|---|
| 1 | Armamento equilibrado | `weapon-balanced` | 5 | Lienzo publicado; 5 recortes pendientes |
| 2 | Armamento rápido | `weapon-rapid` | 5 | Lienzo publicado; 5 recortes pendientes |
| 3 | Armamento pesado | `weapon-heavy` | 5 | Lienzo publicado; 5 recortes pendientes |
| 4 | Escudo equilibrado | `shield-balanced` | 5 | Lienzo publicado; 5 recortes pendientes |
| 5 | Escudo reforzado | `shield-reinforced` | 5 | Lienzo publicado; 5 recortes pendientes |
| 6 | Escudo regeneración rápida | `shield-rapid` | 5 | Lienzo publicado; 5 recortes pendientes |
| 7 | Blindaje | `armor` | 5 | Lienzo publicado; 5 recortes pendientes |
| Total | | | 35 | 35/35 diseños; 0/35 individuales publicados |

Dirección artística aprobada: arma equilibrada conjunto de emisión energética estándar; rápida múltiples emisores compactos (representación visual, un ataque agregado por turno); pesada acelerador robusto de gran potencia; escudo equilibrado núcleo energético y carcasa modular; reforzado núcleo grande y protección estructural; regeneración rápida diseño compacto con anillos y emisores de recarga; blindaje placas superpuestas cada vez más sofisticadas y compuestas. No atribuir efectos distintos de los aprobados en combate a los detalles del arte.

Proceso: entregar prompt de la familia, usuario solicita explícitamente generación, valida y guarda, usuario recorta y sube. Registrar por separado generación aprobada, individual recortado y presencia en GitHub. Total anterior 224 diseños aprobados (102 recortes NPC pendientes según última comprobación); total acumulado 259 diseños aprobados, 35 recortes de combate pendientes. No contar las imágenes futuras de hangares ni otros componentes aún no definidos. Hangares en bloque 12 (seis, una por raza, común a diez niveles).

## Verificación y referencias gráficas

Árbol main verificado el 7 de diciembre de 2026: siete PNG con tamaños no nulos; no se ha comprobado el contenido binario remoto ni las dimensiones. Las siete imágenes generadas en la conversación fueron aceptadas por el usuario. Distribución: I, II, III arriba; IV, V y celda vacía abajo. Identidad visual: acero/grafito, fondo oscuro, perspectiva de tres cuartos. Arma equilibrada: emisor estándar y azul; rápida: múltiples emisores y verde; pesada: emisor grande y ámbar; escudo equilibrado: núcleo azul simétrico; reforzado: carcasa ancha y violeta; regeneración rápida: estructura vertical y anillos turquesa; blindaje: placas multicapa y metal dorado sin emisión. Cada recorte se guardará en su carpeta según el prefijo y sufijo romano minúsculo.

| Lienzo (ruta relativa a `docs/equipment/combat/`) | Bytes en GitHub |
|---|---:|
| `weapon-balanced/weapon-balanced-lienzo.png` | 2171359 |
| `weapon-rapid/weapon-rapid-lienzo.png` | 2016579 |
| `weapon-heavy/weapon-heavy-lienzo.png` | 2000855 |
| `shield-balanced/shield-balanced-lienzo.png` | 2050312 |
| `shield-reinforced/shield-reinforced-lienzo.png` | 2634786 |
| `shield-rapid/shield-rapid-lienzo.png` | 2452914 |
| `armor/armor-lienzo.png` | 2113113 |
