# T06.7C — Referencia de pérdidas y botín

Propuesta para aprobación; basada en COM-08 a COM-12 e INV-03 de TDD v0.17.0, commit `3e9197ffe77f966b1238b127ad0a13d5d2560d61`.

## Reproducción

Python 3.10+ sin dependencias:

```sh
python3 outcomes_reference.py > reproduced.json
cmp results.json reproduced.json
```

La semilla pública 20261211 y `random.Random` se utilizan exclusivamente para pruebas. No son el RNG privado de producción; su contrato y vectores quedan pendientes de T06.10. Los nombres de recurso son etiquetas de prueba, no IDs definitivos de catálogo. Los candidatos se recorrerán en orden canónico del catálogo real en PHP.

## Reglas y propuestas

- Pérdida monetaria: `min(saldo-reservado, valor_base_nueva_equipada * p // 100)`, p uniforme entero 10..50. PvP transferencia, derrota Nul destrucción, victoria Nul emisión (también floor). No créditos por huida o límite.
- Pérdida de mercancías: mitad de todas las unidades comerciales de la bodega derrotada; si impar, elegir floor/ceil con igual probabilidad. Carga de misión excluida y destruida íntegramente por derrota. Reservas de mercancías incompatibles deben resolverse legítimamente antes; si queda una reserva inexplicable, revisión, no pérdida selectiva nueva.
- Orden de entradas original (entry_order, ID como desempate defensivo). Cada extracción de muestra selecciona un rango entero uniforme 0..N_restante-1; localizar grupo por sumas acumuladas, decrementar su peso. Árbol Fenwick: memoria O(m), tiempo O(m log m + k log m), m tipos, k unidades perdidas. Todos los subconjuntos de k unidades etiquetadas equiprobables. Distribución agrupada multivariante hipergeométrica. No expande las mercancías en una lista por unidad. No se afirma que el coste sea apto para cantidades BIGINT extremas: medir, limitar catálogos razonablemente o validar otro muestreador exacto antes de producción. No sustituir por redondeo por entrada o binomial independiente.
- Recuperar en orden de entrada de origen, o por lote principal y adicional en Nul. `q=min(ofrecida, libre//espacio_unitario)`; saltar una pieza si no cabe y continuar con otras. Exceso destruido. Capacidad libre excluye compromisos ajenos. El simulador recibe esa capacidad como parámetro.
- Nul: cinco niveles con catálogo aprobado, dos lotes máximo; cada lote un tipo uniforme de los cinco de rareza, cantidad uniforme entera, adicional según su probabilidad. Créditos y lotes sin dependencia de capacidad. Exclusivos solo en lotes excepcionales (2 de 5). Producción deberá separar ámbitos RNG de porcentaje, paridad, selección de pérdidas, aparición, recurso y cantidad de cada lote; fijar versiones y entradas bajo bloqueo. No resorteos por errores.

## Ejecución

26 comprobaciones nombradas, 20 secuencias exhaustivas de rangos de selección para N=5,k=2, 60.000 muestras de inventario [80,15,5], 60.000 de redondeo impar y 250.000 victorias Nul (50.000/nivel). Tolerancias de prueba estadística predefinidas: diferencia de media <0,05 unidades, diferencia de frecuencia <1 punto porcentual. Las pruebas exhaustivas comparan con la distribución hipergeométrica exacta, las estadísticas no son una demostración general. Para capacidad libre 30, el simulador registra botín generado y recibido; no es una simulación de jugadores ni de la economía. El caso de reparto de INV-03 incluye piezas indivisibles.

No se prueban aquí admisión/presencia Nul, rescate, MariaDB, atomicidad, idempotencia de almacenamiento, rendimiento del PHP de producción ni el motor ofensivo T06.7B. Tampoco se validan los precios finales de las naves ni las reglas contra colusión. El paquete no modifica el repositorio.
