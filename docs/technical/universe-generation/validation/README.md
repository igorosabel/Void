# Void Universe — Validación de referencia T05

Checkpoint TDD v0.16.0. Diseño y herramientas independientes, no implementación de ApiVoid. [T05.8](../08-validation.md) · [Materialización](../07-materialization.md) · [Natales](../homeworlds/README.md).

| Carpeta | Contenido |
|---|---|
| `topology/` | Reconstrucción aprobada, JSON exacto y comprobador geométrico |
| `rng/` | Contrato HMAC, referencias Python/PHP, vectores y regenerador |
| `procedural/` | Simulador, datos de prueba fijados, resultados y ejemplos; talleres sintéticos |
| `balance/` | Análisis de los seis sistemas natales y resultados |

Se conservan los nombres originales de los archivos y README, cada cual en su carpeta. Las copias del RNG, common, matrices y topología dentro de `procedural/` son **fixtures históricas intencionadas**, no catálogos de producción alternativos. No actualizarlas automáticamente al cambiar los documentos o el algoritmo. `reference-manifest.json` registra SHA-256 de los archivos de referencia de este paquete.

## Ejecutar desde la raíz de Void

```sh
python3 docs/technical/universe-generation/validation/validate-all.py
```

Requiere Python 3 y PHP CLI de 64 bits, sin dependencias externas. Utiliza copias en un directorio temporal para todas las pruebas que generan archivos; no sobrescribe resultados fijados. Comprueba SHA-256 de las referencias, natales, topología, igualdad Python/PHP y digest fijo, análisis de balance, talleres y simulación completa (8000 sistemas, cuatro procesos por defecto). `--workers 1` para ejecución secuencial; `--quick` omite únicamente la simulación procedural completa y lo indica expresamente. No usar `python -O`. El script no escribe en MariaDB ni modifica archivos del repositorio. Los hashes de contenido y los resultados fijados sirven como prueba de regresión; ante diferencias, investigar, no regenerarlos para hacer pasar pruebas.

Los scripts individuales pueden regenerar archivos: seguir el README de cada carpeta y ejecutar sobre copias. Los nombres `proposal` y `provisional` en referencias originales son etiquetas históricas, no falta de aprobación de A–D. Las semillas incluidas son públicas de prueba: nunca utilizarlas en producción. La prueba completa local utilizó Python 3.13.5 y PHP 8.4.24; PHP 8.6 y MariaDB real pendientes. Las estadísticas no demuestran equilibrio definitivo ni concurrencia.
