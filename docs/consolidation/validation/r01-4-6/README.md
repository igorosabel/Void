# R01.4–6 — Nuevas referencias reproducibles

**TDD 0.39.0 · 14/12/2026.** Biblioteca estándar Python3.10+, no servicios externos, PHP, MariaDB ni cambios de datos. No ejecutar con `python -O` (los asserts son comprobaciones). Las referencias históricas T05/T06/T07 y R01.1–3 no se reemplazan. Los resultados nuevos están fijados y se comparan byte a byte; no regenerar esperados automáticamente para hacer pasar un fallo. Ejecutar desde raíz Void:

```sh
python3 docs/consolidation/validation/r01-4-6/validate.py --check
```

| Referencia | Resultado observado |
|---|---|
| economy.py | seis natales; ingresos/tiempo esperado exactos mediante recurrencia racional, primeras mejoras, 9 hangares viables; 46.500 casos de compra/reventa NPC al mismo coeficiente |
| topology.py | 2.516 desplazamientos, 300 nodos resueltos, 329 totales, 364 aristas, 29 pendientes, 327 nuevos/36 enlaces a existentes, grados 33/139/128 |
| workshops.py | 5.000 talleres (1000/categoría), 59.601 productos, 119.449 unidades, 465.000 coeficientes |
| engine.py | 128.000 combinaciones de reservas serializadas, 120 permutaciones de objeto, 24 de locks, 6 entradas canónicas inválidas; muestras de claves de evento ≤56 ASCII y hash efecto67 |

`economy-inputs.json`: 36 recursos natales (seis por sistema), precios de venta y segundos de T05.8D balance-results.json, más parámetros R01 aprobados; medias 30/22,5 identifican intervalos originales. No entradas de juego nuevas. `economy.py` calcula carga completa y clipping de última extracción, interacción15s por acción y venta, modificadores raciales y extractor II, módulo II, precio nave/extractor y unidades de compra de combustible de viaje. No verifica precio real de reposición en cada centro ni coste de materiales; esas cifras del chat eran ilustrativas. Corrección: 7→8 hangar 3300, no3450, mismos materiales; 4335000 créditos acumulados. Los resultados se muestran con seis decimales (redondeo de presentación); aritmética de extracción y precios exacta. La muestra NPC prueba sólo 500 precios ×31 modificadores ×3 coeficientes, no todos los ciclos comerciales.

`topology.py`: prototipo recuperado, inicio dos nodos ordinarios, semilla pública bytes0..31, selección de nodo pendiente mediante Random(508) **sólo orden de exploración del fixture**, HMAC procedural para decisiones. Búsqueda conjunta/retroceso/orden estable, no corredores, DB, múltiples procesos ni medida de rendimiento. Verifica separación y conectividad de la muestra final, no infinitud de ramas. `workshops.py`: semillas públicas SHA256 de etiqueta `r015-workshop-T-I`, categorías fijadas y pools de `docs/catalogs/components.json` (93 modelos), mismas selecciones que prototipo previo; stock y coeficientes para catálogo completo, no creación de sistema ni NPC. `engine.py`: simulación de reservas secuenciales bajo exclusión, no concurrencia; canonicalización de objetos tipados (no parser HTTP de OFW, no números físicos flotantes permitidos por otros DTO), orden de objetivos abstractos, no matriz SQL física. La longitud máxima de las plantillas concretas de evento en esta muestra es56; no reproducimos la muestra de104 del chat, ni afirmamos exhaustividad del formato de presencia. Todos los secretos de prueba son públicos/sintéticos, no reutilizar en producción.

`validate.py --check` compara salidas fijadas, cruza inputs con balance-results.json cuando está presente (el instalador exige el original y su huella), comprueba huella del catálogo real antes de ejecutar. No altera archivos. Para comparar manualmente ejecutar cada script y redirigir salida a /tmp; no sobrescribir los `*-results.json` históricos. Si se desea recalcular ante una nueva decisión, crear versión nueva de referencia y revisar diferencias. No se ha ejecutado ApiVoid, PHP8.6, MariaDB, parser OFW, fallos concurrentes, simulación conjunta completa ni carga. Incorporar evidencias separadas a T13.8/7/5/6 según corresponda; conservar 105 PERF y 28 T13 previstos sin sumar estos conteos.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

Se conserva copia byte a byte `components-v0.38.0.json` con la huella original 3def9a35d08afc9db92003b7053e17043109de68. El validador comprueba esa entrada histórica y los resultados congelados; el catálogo vivo tiene únicamente cambios de metadatos de arte, comprobados por la referencia v0.41.0. No recalcular esperados.
