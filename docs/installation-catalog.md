# Catálogo gráfico — Instalaciones y bases

**Estado:** plan aprobado · GDD v0.29.0 · 7 de diciembre de 2026. 0/48 ilustraciones generadas, 0/8 lienzos publicados, 0/48 recortes individuales publicados.

[Índice](README.md) · [Instalaciones](installations.md) · [GDD](void-universe-gdd.md)

## 1. Alcance y orden de generación

Ocho familias, seis civilizaciones jugables por familia, 48 diseños. Sin variaciones gráficas por categoría de taller, nivel de hangar o nivel de base. Nul no tienen instalaciones públicas ni bases construibles. Los santuarios reutilizan diseños raciales sin perder neutralidad: arquitectura elegida al generar cada instalación con igual probabilidad entre seis estilos, persistente e independiente de raza del NPC. Bases propias de arquitectura de la civilización del personaje, no del sistema anfitrión.

| Orden | Familia | Carpeta y lienzo | Identidad funcional |
|---:|---|---|---|
| 1 | Centro comercial | `docs/installations/market/market-lienzo.png` | Mostradores, expositores de recursos, contenedores, espacios comerciales |
| 2 | Astillero | `docs/installations/shipyard/shipyard-lienzo.png` | Construcción naval, plataformas de ensamblaje, maquinaria industrial |
| 3 | Taller | `docs/installations/workshop/workshop-lienzo.png` | Bancos, herramientas, brazos mecánicos, componentes de nave |
| 4 | Centro de abastecimiento | `docs/installations/supply/supply-lienzo.png` | Depósitos de combustible, conductos, válvulas, distribución |
| 5 | Centro de misiones | `docs/installations/missions/missions-lienzo.png` | Terminales informativas, mesas de planificación, cartografía |
| 6 | Bazar universal | `docs/installations/bazaar/bazaar-lienzo.png` | Intercambio de mercancías, terminales comerciales, sistemas logísticos |
| 7 | Hangar personal | `docs/installations/hangar/hangar-lienzo.png` | Interior privado, estacionamiento y almacenamiento; distinto de astillero |
| 8 | Base avanzada | `docs/installations/outpost/outpost-lienzo.png` | Instalación compacta aislada, módulos logísticos y almacenes protegidos |

## 2. Composición común

Lienzo horizontal 3:2, cuadrícula 3×2 de seis celdas cuadradas iguales; sin márgenes, marcos, bordes, separadores ni texto, todas ocupadas. Cada celda independiente, composición preparada para recorte, sin elementos invadiendo otras celdas. Misma escala visual y perspectiva coherente por familia; estilo semirrealista de ciencia ficción de Void Universe, materiales creíbles y acabado profesional. No confundir referencias conceptuales con arte aprobado. La dirección artística detallada, perspectiva exacta y entorno de cada familia se concretan en los prompts antes de generar.

| Fila | Izquierda | Centro | Derecha |
|---|---|---|---|
| Superior | Humanos | Nexari | Varkhan |
| Inferior | Aqualis | Elyth | Kryon |

Identidad doble: distinguir función de instalación y arquitectura racial, coherentes con emblemas, naves y arte de civilización. Humanos industrial/modular/funcional; Nexari geométrico/automatizado/preciso; Varkhan robusto/monumental/reforzado; Aqualis curvo/fluido/elegante; Elyth ligero/refinado/sofisticado; Kryon facetado/mineral/sólido. La estética no cambia estadísticas, categoría, capacidad ni servicios.

## 3. Rutas individuales

Cada familia usa `docs/installations/<family>/<family>-<race>.png`, con claves de raza `humans`, `nexari`, `varkhan`, `aqualis`, `elyth`, `kryon`. Ejemplo: `docs/installations/market/market-humans.png`. Relación completa:

| Familia | Nombres individuales (en orden del lienzo) |
|---|---|
| market | `market-humans.png`, `market-nexari.png`, `market-varkhan.png`, `market-aqualis.png`, `market-elyth.png`, `market-kryon.png` |
| shipyard | `shipyard-humans.png`, `shipyard-nexari.png`, `shipyard-varkhan.png`, `shipyard-aqualis.png`, `shipyard-elyth.png`, `shipyard-kryon.png` |
| workshop | `workshop-humans.png`, `workshop-nexari.png`, `workshop-varkhan.png`, `workshop-aqualis.png`, `workshop-elyth.png`, `workshop-kryon.png` |
| supply | `supply-humans.png`, `supply-nexari.png`, `supply-varkhan.png`, `supply-aqualis.png`, `supply-elyth.png`, `supply-kryon.png` |
| missions | `missions-humans.png`, `missions-nexari.png`, `missions-varkhan.png`, `missions-aqualis.png`, `missions-elyth.png`, `missions-kryon.png` |
| bazaar | `bazaar-humans.png`, `bazaar-nexari.png`, `bazaar-varkhan.png`, `bazaar-aqualis.png`, `bazaar-elyth.png`, `bazaar-kryon.png` |
| hangar | `hangar-humans.png`, `hangar-nexari.png`, `hangar-varkhan.png`, `hangar-aqualis.png`, `hangar-elyth.png`, `hangar-kryon.png` |
| outpost | `outpost-humans.png`, `outpost-nexari.png`, `outpost-varkhan.png`, `outpost-aqualis.png`, `outpost-elyth.png`, `outpost-kryon.png` |

## 4. Seguimiento

| Familia | Diseños aprobados | Lienzo publicado | Individuales publicados |
|---|---:|---:|---:|
| market | 0/6 | 0/1 | 0/6 |
| shipyard | 0/6 | 0/1 | 0/6 |
| workshop | 0/6 | 0/1 | 0/6 |
| supply | 0/6 | 0/1 | 0/6 |
| missions | 0/6 | 0/1 | 0/6 |
| bazaar | 0/6 | 0/1 | 0/6 |
| hangar | 0/6 | 0/1 | 0/6 |
| outpost | 0/6 | 0/1 | 0/6 |
| Total | 0/48 | 0/8 | 0/48 |

Generar por familia en orden, entregar prompt y rutas, usuario valida y guarda/sube; verificar GitHub en lectura y actualizar estado en v0.29.1. No confundir lienzo con recortes individuales. No generar ni publicar archivos aún. Total global previo 259 aprobados, 122 individuales publicados según verificaciones/confirmaciones previas, 137 recortes pendientes (102 NPC + 35 combate); objetivo 307 aprobados al finalizar esta fase.
