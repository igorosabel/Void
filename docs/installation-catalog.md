# Catálogo gráfico — Instalaciones y bases

**Estado:** cerrado gráfica y conceptualmente · GDD v0.32.1 · 8 de diciembre de 2026. 48 ilustraciones cuadradas y 18 cabeceras apaisadas aprobadas y publicadas (66 WebP); 11 lienzos de trabajo aprobados y recortados.

[Índice](README.md) · [Instalaciones](installations.md) · [GDD](void-universe-gdd.md)

## 1. Alcance y orden de generación

Ocho familias, seis civilizaciones jugables por familia, 48 diseños. Sin variaciones gráficas por categoría de taller, nivel de hangar o nivel de base. Nul no tienen instalaciones públicas ni bases construibles. Los santuarios reutilizan diseños raciales sin perder neutralidad: arquitectura elegida al generar cada instalación con igual probabilidad entre seis estilos, persistente e independiente de raza del NPC. Bases propias de arquitectura de la civilización del personaje, no del sistema anfitrión.

| Orden | Familia | Carpeta de imágenes individuales | Identidad funcional |
|---:|---|---|---|
| 1 | Centro comercial | `docs/installations/market/` | Mostradores, expositores de recursos, contenedores, espacios comerciales |
| 2 | Astillero | `docs/installations/shipyard/` | Construcción naval, plataformas de ensamblaje, maquinaria industrial |
| 3 | Taller | `docs/installations/workshop/` | Bancos, herramientas, brazos mecánicos, componentes de nave |
| 4 | Centro de abastecimiento | `docs/installations/supply/` | Depósitos de combustible, conductos, válvulas, distribución |
| 5 | Centro de misiones | `docs/installations/missions/` | Terminales informativas, mesas de planificación, cartografía |
| 6 | Bazar universal | `docs/installations/bazaar/` | Intercambio de mercancías, terminales comerciales, sistemas logísticos |
| 7 | Hangar personal | `docs/installations/hangar/` | Interior privado, estacionamiento y almacenamiento; distinto de astillero |
| 8 | Base avanzada | `docs/installations/outpost/` | Instalación compacta aislada, módulos logísticos y almacenes protegidos |

## 2. Composición común

Lienzo horizontal 3:2, cuadrícula 3×2 de seis celdas cuadradas iguales; sin márgenes, marcos, bordes, separadores ni texto, todas ocupadas. Cada celda independiente, composición preparada para recorte, sin elementos invadiendo otras celdas. Misma escala visual y perspectiva coherente por familia; estilo semirrealista de ciencia ficción de Void Universe, materiales creíbles y acabado profesional. No confundir referencias conceptuales con arte aprobado. Dirección final: siete familias interiores; bases avanzadas exteriores sobre terreno rocoso neutro, sin nave estacionada. Centros comerciales con mostrador y muestras; astilleros con nave y ensamblaje; talleres con banco y componentes; abastecimiento con depósitos identificados en azul (Veltrio) y violeta (Astralio); misiones con mesa cartográfica; bazar con autoservicio y custodia; hangar con nave estacionada y almacén. Son decisiones artísticas, no servicios adicionales.

| Fila | Izquierda | Centro | Derecha |
|---|---|---|---|
| Superior | Humanos | Nexari | Varkhan |
| Inferior | Aqualis | Elyth | Kryon |

Identidad doble: distinguir función de instalación y arquitectura racial, coherentes con emblemas, naves y arte de civilización. Humanos industrial/modular/funcional; Nexari geométrico/automatizado/preciso; Varkhan robusto/monumental/reforzado; Aqualis curvo/fluido/elegante; Elyth ligero/refinado/sofisticado; Kryon facetado/mineral/sólido. La estética no cambia estadísticas, categoría, capacidad ni servicios.

## 3. Rutas individuales

Cada familia usa `docs/installations/<family>/<family>-<race>.webp`, con claves de raza `humans`, `nexari`, `varkhan`, `aqualis`, `elyth`, `kryon`. Ejemplo: `docs/installations/market/market-humans.webp`. Relación completa:

| Familia | Nombres individuales (en orden del lienzo) |
|---|---|
| market | `market-humans.webp`, `market-nexari.webp`, `market-varkhan.webp`, `market-aqualis.webp`, `market-elyth.webp`, `market-kryon.webp` |
| shipyard | `shipyard-humans.webp`, `shipyard-nexari.webp`, `shipyard-varkhan.webp`, `shipyard-aqualis.webp`, `shipyard-elyth.webp`, `shipyard-kryon.webp` |
| workshop | `workshop-humans.webp`, `workshop-nexari.webp`, `workshop-varkhan.webp`, `workshop-aqualis.webp`, `workshop-elyth.webp`, `workshop-kryon.webp` |
| supply | `supply-humans.webp`, `supply-nexari.webp`, `supply-varkhan.webp`, `supply-aqualis.webp`, `supply-elyth.webp`, `supply-kryon.webp` |
| missions | `missions-humans.webp`, `missions-nexari.webp`, `missions-varkhan.webp`, `missions-aqualis.webp`, `missions-elyth.webp`, `missions-kryon.webp` |
| bazaar | `bazaar-humans.webp`, `bazaar-nexari.webp`, `bazaar-varkhan.webp`, `bazaar-aqualis.webp`, `bazaar-elyth.webp`, `bazaar-kryon.webp` |
| hangar | `hangar-humans.webp`, `hangar-nexari.webp`, `hangar-varkhan.webp`, `hangar-aqualis.webp`, `hangar-elyth.webp`, `hangar-kryon.webp` |
| outpost | `outpost-humans.webp`, `outpost-nexari.webp`, `outpost-varkhan.webp`, `outpost-aqualis.webp`, `outpost-elyth.webp`, `outpost-kryon.webp` |

## 4. Seguimiento

| Familia | Diseños aprobados | Lienzo aprobado | Individuales publicados |
|---|---:|---:|---:|
| market | 6/6 | 1/1 | 6/6 |
| shipyard | 6/6 | 1/1 | 6/6 |
| workshop | 6/6 | 1/1 | 6/6 |
| supply | 6/6 | 1/1 | 6/6 |
| missions | 6/6 | 1/1 | 6/6 |
| bazaar | 6/6 | 1/1 | 6/6 |
| hangar | 6/6 | 1/1 | 6/6 |
| outpost | 6/6 | 1/1 | 6/6 |
| Total | 48/48 | 8/8 | 48/48 |

Proceso realizado: ocho lienzos aprobados, recortados y convertidos por el usuario, 48 individuales publicados. Los lienzos originales han sido retirados del árbol. Árbol de `main` verificado el 7 de diciembre de 2026: `42a1c0f8dd0e908bd96793c3805f2d7f764889ba`. Todas las rutas WebP esperadas presentes y tamaños no nulos, sin verificar contenido visual, dimensiones ni codificación. Total global en aquella auditoría: 307 WebP. Véase cierre actual más abajo.

## 5. Cabeceras de interfaz (bloque 15)

Se conservan las 48 imágenes cuadradas. Las 18 cabeceras adicionales están aprobadas y publicadas, seis por familia. Tres lienzos horizontales 3:2, cuadrícula de dos columnas y tres filas, proporción objetivo de celda 9:4, orden por filas Humanos/Nexari, Varkhan/Aqualis, Elyth/Kryon. No se sustituyen las imágenes cuadradas.

| Familia | Patrón de ruta | Publicadas |
|---|---|---:|
| Taller | `docs/installations/workshop/workshop-banner-<race>.webp` | 6/6 |
| Hangar | `docs/installations/hangar/hangar-banner-<race>.webp` | 6/6 |
| Base | `docs/installations/outpost/outpost-banner-<race>.webp` | 6/6 |

Slugs: `humans`, `nexari`, `varkhan`, `aqualis`, `elyth`, `kryon`. Véase [identidad gráfica](interface-art.md). Una cabecera por tipo y arquitectura, sin variantes por nivel. Taller y hangar interiores; base exterior rocosa con plataforma vacía. La nave del hangar es ambiental. Total instalaciones: 66 WebP. No se añaden servicios ni se modifican mecánicas.

Árbol de `main` verificado el 8 de diciembre de 2026: `80af178aa16dd71f36e1030cf48ea7a772afcde4`. 330 recursos publicados (325 WebP y 5 PNG), con las 18 cabeceras y los cinco PNG de identidad en las rutas acordadas y tamaños no nulos. Sin lienzos gráficos pendientes. Comprobación de rutas, extensiones y tamaños; no se han inspeccionado los binarios remotos, dimensiones ni transparencia.
