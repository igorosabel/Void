# T05.8D — Equilibrio natal (referencia provisional)

Análisis matemático de los seis JSON natales de TDD v0.15.0 (commit f4762856057ac75d2f692aae5d41fd5fbea14cd6). No modifica los datos, no usa MariaDB ni implementa el juego.

## Reproducir

```sh
python3 analyze.py --homeworlds /ruta/Void/docs/technical/universe-generation/homeworlds --output balance-results.json
```

En la futura ubicación `docs/technical/universe-generation/validation/balance/` se puede omitir `--homeworlds`. Sin `--output` imprime JSON por stdout. Solo biblioteca estándar Python.

## Método

- Catálogo y cantidades de los JSON; precio unitario de venta ECO-04, reputación personal 0, afinidad propia +20, R humanos +0,05, Varkhan −0,05, resto 0. Compra de combustible natal ECO-04, coeficiente 1.
- Extracción RES-02, distribución uniforme entera como hipótesis, no regla definitiva de cantidad. Nave multipropósito, extractor I, bodega vacía de 100 unidades antes de penalizaciones raciales. Sin competencia, reservas suficientes, sin tiempo humano de interacción, venta instantánea en mercado natal. El último resultado se limita al espacio libre. Se calcula por recurrencia exacta E(0)=0, E(c)=1+promedio(E(max(0,c-q))). Ingreso por minuto de ciclo = carga completa por precio de venta / tiempo esperado de llenado. También se ofrece referencia vendiendo tras cada acción. No implica repetición automática de acciones.
- Sensibilidad ilustrativa: +10% cantidad mineral Nexari/gaseosa Aqualis con floor por acción; −10% capacidad Elyth. No aprobar ni fijar automáticamente estos modificadores. Otros modificadores pendientes se omiten.
- Las distancias de servicios son cotas geométricas de un trayecto directo; para luna de origen se usa radio lunar exacto. Cota de ida y vuelta al cuerpo exterior = 2(r_natal+R_max). No se simulan fases ni tiempos reales de salida, ni se afirma que la cota sea alcanzable simultáneamente. En la tabla de servicios, la rentabilidad de extracción remota excluye viaje, exploración y combustible; venta en el planeta natal. Ejemplo de sensibilidad de autonomía: tanque Veltrio 100, consumo 1,5 u/UA, humanos +10% consumo, resto 1. No parámetros aprobados. No confundir depósito con bodega.
- Recompensas: suma mínima/media/máxima global de todos los cuerpos excepto el planeta de origen. Media uniforme conforme a propuesta T05.7 aprobada. No dinero garantizado por personaje.

## Limitaciones

No modela misiones, combate, competencia real, inflación, recorrido de grafo, reparación, tiempo de reacción de jugadores ni catálogos definitivos. No certifica autonomía ni recuperación de emergencia universal. El rescate al natal no reposta ni entrega créditos. Los cálculos de extracción son escenarios con disponibilidad suficiente, no promesa de reservas para cada jugador. Las mejoras de emergencia, reconciliación y criterios de aceptación deberán verificarse al cerrar los parámetros de navegación y operaciones. No se modifican precios, razas, recursos ni reglas de reservas.
