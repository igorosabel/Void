# Referencia R01.7–9

Python 3.10+ estándar. `python3 docs/consolidation/validation/r01-7-9/validate.py --check` verifica los resultados congelados y cruza los 58 códigos/rutas planificadas con el catálogo de 93 modelos y los 119 IDs vigentes. `--standalone` omite dependencias históricas y permite reproducir las comprobaciones aisladas. Sin `--check` escribe resultados; no regenerar para ocultar regresiones. No Python -O. El instalador comprueba huellas de fuentes previas antes de modificar nada.

Pruebas: contraste opaco común/racial y texto sólido, nombres, saludos, candidatos UI, plantillas, iniciación, 12 lienzos, 58 celdas, 1728 combinaciones teóricas de UI, binomial truncada, HMAC con raíz sintética bytes0–31 (no secreto), representación canónica con controles/Unicode/orden. Los resultados son modelos matemáticos, no prueba de navegador, parser PHP, misiones generadas, arte, MariaDB ni ApiVoid. Referencias R01.1–6 y T05–T12 intactas. La raíz de ejemplo no debe utilizarse en juego.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

`art_pending:58` en results.json es el estado histórico de planificación, no el inventario actual. Se conserva byte a byte. La validación del repositorio exige ahora publicación de los 58 y 12 lienzos; la referencia v0.41.0 comprueba rutas locales no vacías y equivalencia no gráfica del catálogo. No regenerar results.json.
