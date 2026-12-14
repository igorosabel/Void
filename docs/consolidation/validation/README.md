# Referencia reproducible R01.1–3

Python 3.10+ y biblioteca estándar, sin MariaDB, sin PHP, sin código del juego. Ejecutar desde raíz del repositorio:

```sh
python3 docs/consolidation/validation/validate.py --check
```

Sin `--check` imprime JSON por stdout; no sobrescribe resultados. No ejecutar con modificaciones a los catálogos históricos para hacer pasar las pruebas. `navigation-inputs.json` transcribe las cotas y lunas de T05.8D del commit e31fac4dc71cbe5851dfb6374078e45f4553e631; si están presentes los JSON de T05, el validador compara los valores. Resultados exactos en `results.json`, en microunidades o cadenas según campo. Margen provisional de 1 nanounidad por tramo, no cota de error certificada del motor orbital. Los resultados se han generado y comparado localmente; las fuentes GitHub originales se consultaron mediante conector, no se clonaron en el contenedor. Al instalar en repositorio real se hace contraste adicional de los JSON existentes.

Cobertura: 36 modelos y sus perfiles, 5 Nul, 16 modificadores, 93 componentes, precio/carga inicial, categorías, neutralidad multipropósito, 7128 combinaciones motor/modelo/raza con velocidad y consumo representables a 9 decimales, cotas de autonomía, mínimos/umbral y distancia canónica, siete combates iniciales Specter T06.7B (incluye empate Elyth; no huida). No es auditoría exhaustiva de reglas ni pruebas de producción. No valida alcance de grafo, elección de rescate, economía/liveness, precisión trigonométrica real, base de datos, navegador o seguridad. No sustituir las referencias históricas T05/T06; se preservan sin cambios.


## Nueva referencia R01.4–6 (v0.39.0)

[Validadores independientes](r01-4-6/README.md) de economía, topología opcional, talleres reales y motor. No sustituir este validador ni sus resultados.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

El recuento vivo de arte pasa a 93 publicados; resultados de R01.1–3 intactos. Validar además `python3 docs/technical/testing/validation-v041/validate-reference.py` para comparar el catálogo con el original y comprobar el cierre de C.
