# T05.6D — Abundancia y distribución

Aprobado 11/12/2026 · TDD v0.15.0. [T05](../universe-generation.md). Complementa [T05.6](06-playable-content.md), sin alterar las fórmulas económicas aprobadas.

## Abundancias y esterilidad

| Abundancia | Peso inicial | Multiplicador |
|---|---:|---:|
| Muy escasa | 10 | 0,25 |
| Escasa | 20 | 0,50 |
| Normal | 40 | 1 |
| Abundante | 20 | 1,50 |
| Muy abundante | 10 | 2 |

Pesos normalizables positivos en conjunto, `resource_abundances.generation_weight`. Esperanza antes de floor 1,025; independencia por recurso, rareza, categoría, concentración, civilización y dificultad Nul. Ámbito lógico incluye código de recurso. Capacidad `floor(base × abundancia × tamaño)` una única vez, con aritmética exacta; tamaño pequeño <2500 km, mediano 2500–10000 inclusive, grande >10000. 75 combinaciones, no catálogo duplicado.

| Cuerpo | Esterilidad % |
|---|---:|
| Terrestre | 1 |
| Desértico | 4 |
| Helado | 5 |
| Oceánico | 2 |
| Volcánico | 1 |
| Rocoso | 5 |
| Selvático | 1 |
| Pantanoso | 2 |
| Tóxico | 3 |
| Radiactivo | 3 |
| Gigante gaseoso | 1 |
| Gigante helado | 2 |

Sorteo independiente de atmósfera, misma probabilidad para planetas y lunas de categoría. No materializar yacimientos si estéril; sí atmósfera, exploración/recompensa e instalaciones si elegible. No `is_sterile` redundante: ausencia permanente de registros `body_resources`, no agotamiento temporal. Los natales son manuales y los seis planetas de origen nunca estériles. Bases privadas solo en convencionales y santuarios según GDD §12, nunca natales o Nul, incluso si estériles. No revelar esterilidad antes de explorar.

## Distribución comercial procedural

Número de productos de mercado uniforme entero 1–8 (media 4,5). Cantidad base = floor(referencia × multiplicador uniforme inclusivo 0,5000–2,0000); referencia común 2000, poco común 1000, raro 400, muy raro 100, excepcional 20. Coeficiente independiente por recurso, uniforme a cuatro decimales: propio cuerpo 0,5000–1,2000; otro cuerpo 0,7000–1,6000; ausente 1,0000–2,0000. Disponibilidad permanente, no stock actual ni mera presencia atmosférica. Todos los 25 recursos tienen coeficiente aunque stock base cero. Exclusivos Nul sin base; pueden comprarse a jugadores.

Abastecimiento: mismo multiplicador uniforme de stock por combustible independiente, referencia 10000 Veltrio/5000 Astralio. Coeficientes uniformes independientes 0,5000–2,0000. Precios base 5/20 cr. Talleres: cantidades de productos y unidades por producto uniformes enteras en intervalos de T05.6; coeficientes de componentes comerciables (también no habituales), reparación y valoración de los 36 modelos jugables independientes, 0,8000–1,2000. Taller compra naves usadas, no stock de naves nuevas (cantidades NULL en su valoración). Astillero: 1–6 modelos, 1–3 ejemplares uniformes enteros; selección fabricante/clase según T05.6; coeficientes 0,8000–1,2000, para modelos jugables, no Nul. Precisión de generación cuatro decimales, conservar columnas DECIMAL(12,6). Precio de compra ceil y venta floor conforme a ECO, sin introducir fórmulas nuevas.

Reset 03:00 UTC: máximo natural respetando compromisos, inventario comercial actual = base, incluso si excede base antes del reset o contiene mercancía no habitual; sin reroll. T06 define orden causal. Precios efectivos conservan reglas diplomáticas/raciales.

Ámbitos candidatos: resources.sterile, resources.abundance, market.product_count, market.product_selection, market.base_quantity, market.price_coefficient, workshop.repair_coefficient, shipyard.model_count, shipyard.model_selection, shipyard.base_quantity. Contexto lógico, no orden SQL; contrato exacto pendiente T05.3. Configuración histórica dentro del snapshot. Sin cambios de esquema o endpoints.

Validación futura T05.8: frecuencias, abundancias, esterilidad, capacidad, rarezas efectivas, proximidad a instalaciones, stocks, rutas comerciales y recuperación inicial por raza. No ajuste automático ni retroactivo.
