# R01.4 — Economía, extracción y equilibrio

**Aprobado por el usuario · 14 de diciembre de 2026 · TDD 0.39.0.** [R01](../design-consolidation.md) · [Recursos](../resources.md) · [Economía](../economy-trade.md) · [Inventarios](../inventory-storage.md) · [Misiones](../npcs-missions.md) · [Fórmulas](../technical/calculation-rules.md) · [Referencias nuevas](validation/r01-4-6/README.md).

Preservar precios base de 25 recursos, combustible, coeficientes/márgenes NPC, reputación, bazar, naves, componentes, hangares, bases, tablas de misiones y natal T05. Los nuevos acuerdos de este apartado son consolidación aprobada, no recuperación literal del bloque 16. Las cifras de rendimiento son hipótesis comprobadas, no objetivos de balance obligatorios.

## RES-03 — cantidad y reserva

| Rareza | Cantidad entera inclusiva | Fácil (s) | Normal (s) | Difícil (s) |
|---|---:|---:|---:|---:|
| Común | 20–40 | 45 | 54 | 60 |
| Poco común | 15–30 | 90 | 108 | 120 |
| Raro | 8–16 | 135 | 162 | 180 |
| Muy raro | 4–8 | 180 | 216 | 240 |
| Excepcional | 1–5 | 225 | 270 | 300 |

Sorteo uniforme entero inclusivo mediante RNG privado T06, ámbito `extraction.quantity`, fijado al contratar, rechazo sin sesgo. Multiplicar exactamente el resultado por extractor, modelo y raza; `potential=max(1,floor(q*E*N*R))`; `final=min(potential, natural_available, floor(free_cargo/unit_occupancy))`. Recursos ocupan una unidad. Redondear una sola vez. Un resultado final cero impide contratar. Duración completa aun si sólo cabe una unidad, sin modificadores de duración ni repetición automática. El mínimo 1 se aplica al potencial, no a disponibilidad natural/carga. Ejemplo Ferrum Nexari extractor V, q30 → floor(30×2.5×1.62×1.10)=133; con espacio100 entrega100. Reservar cantidad y capacidad atómicamente bajo locks de yacimiento/inventario; consumir al completar; cancelar libera ambas, sin recursos, progreso, estadística de extracción completada ni tirada de vestigio. Reintento conserva cantidad/semilla. No revelar resultado pendiente por payload, reservas o disponibilidad cuantificada; analizar inferencias y acciones compatibles en T13.9.

## Natal y progresión inicial (simulación, no nuevos valores de catálogo)

Usar precios de venta/duración publicados T05.8D, raza personal inicial, multipropósito y extractor I, stock suficiente, mercado propio, carga completa; sin competencia, viajes ni interacción en columna ideal. Para cantidad restante n, E(0)=0, E(n)=1+promedio(E(max(0,n-q))) sobre los resultados equiprobables de extracción modificados y cuantizados. Ingreso de una bodega = capacidad×precio; ingreso/min = ingreso/(E(n)×duración/60). Interacción alternativa: 15s por extracción más 15s por venta, no espera impuesta. Se compara mejor recurso en cada caso. Extractor II ×1,25; módulo II 200 (Elyth180), sin suponer disponible en el taller secundario.

| Raza | Mejor inicial | Carga | Minutos/carga | CR/carga | CR/min ideal | Con interacción | Extractor II | Almacén II |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Humanos | Aluminio u oxígeno | 100 | 7,424 | 2600 | 350,20 | 291,75 | 421,43 | 371,86 |
| Nexari | Níquel | 100 | 6,930 | 2900 | 418,46 | 347,92 | 509,37 | 441,97 |
| Varkhan | Metano | 100 | 8,909 | 2700 | 303,06 | 259,70 | 364,70 | 319,57 |
| Aqualis | Metano | 100 | 6,930 | 2900 | 418,46 | 347,92 | 509,37 | 441,97 |
| Elyth | Metano | 90 | 6,735 | 2610 | 387,53 | 321,93 | 463,44 | 409,48 |
| Kryon | Titanio | 100 | 7,424 | 3300 | 444,49 | 370,30 | 534,90 | 468,70 |

Diferencia extremos aproximadamente46,7%; no comparación de todas las profesiones, no modificar los seis JSON natales ni introducir compensaciones artificiales. T13.8 y pruebas privadas estudiarán conjunto de actividades. Precio referencia extractor II 6000, taller secundario II coef1,05, afinidad inicial y M humano+7%, varkhan−3%, resto+2%; precios humanos7031, varkhan7787, resto7409. Talleres secundarios ofrecen extractores mineral/gas II (3 de cada), sujeto a stock, conocimiento y acceso. Distancias conservadoras de ida Marte2,52 / Vultrix2,35 / Tharok2,55 / Pelagia2,70 / Sylvaris4,30 / Granith2,95 UA. Estimar reposición de combustible en unidades comerciales enteras; los precios concretos de repostaje dependen del centro y saldo, no usar cifras ilustrativas como nuevos precios base. Con saldo inicial5000, cinco razas pueden financiar extractor con una bodega ideal y Varkhan necesita más; exploración, viaje, existencias, interacción, materiales y recompensas afectan tiempo real. Vender pieza anterior sólo tras sustitución válida y según comercio.

Precios iniciales de naves equipadas en astillero natal coef1: multiplicar base por 1,20×(1−M), ceil. Tabla derivada:

| Clase | Humanos | Varkhan | Resto |
|---|---:|---:|---:|
| Multipropósito | 55800 | 61800 | 58800 |
| Exploración | 133920 | 148320 | 141120 |
| Minería / gases | 200880 | 222480 | 211680 |
| Transporte | 334800 | 370800 | 352800 |
| Combate | 446400 | 494400 | 470400 |

Segunda nave exploración + ampliación hangar2, menos5000 inicial, sin materiales, mejoras ni interacción: equivalentes ideales h Humanos6,61/Nexari5,82/Varkhan8,43/Aqualis5,82/Elyth6,28/Kryon5,48. No predicción de tiempo real.

## Hangar

Conservar tabla original y requisitos de [inventarios](../inventory-storage.md), materiales desde almacén propio, no directamente de bodegas, sin añadir duración de construcción. Capacidad niveles1–10: 200,500,1000,2000,3500,5000,7500,10000,15000,20000; naves máximas igual nivel. Coste incremental0,10000,25000,50000,100000,200000,350000,600000,1000000,2000000; acumulado4335000. Totales de materiales por ampliación: 175,350,750,1050,1600,2200,3300,4470,6300. Todos caben en el nivel anterior. **Corrección aritmética documental:** en el chat se indicó 3450 para 7→8, pero 1500+1000+500+150+150=3300; no cambia ninguna cantidad individual ni decisión aprobada. Ejemplo de 2125 CR de materiales del nivel2 en Tierra sujeto a precios/stock; no modificar precio de recursos. Bases privadas: conservar tres niveles y requisitos originales.

## ECO-11 — valor estructural y versiones

`equipped_base = structure_base + sum(starter_component_base_prices)` de la misma versión. Mantener estructura como valor conceptual independiente de cambios de precios de componentes iniciales; al publicar éstos, recalcular el precio equipado de los modelos afectados preservando estructura salvo modificación expresa. Ejemplo estructura28000, conjunto22000 →50000; equipo30000 →58000, no estructura20000. VoidAdmin muestra consecuencias en precios, reventa, reparaciones, transporte y combate. `ship_model_stats.base_price` conserva significado equipado; derivar estructura mediante catálogo inicial coherente de la versión; validar no negativo y exactitud, conservar snapshot completo, no inventar columna si modelo existente suficiente. Compra/venta versión vigente al confirmar, reparación snapshot contratado, combate valor económico snapshot, recompensa aceptada, comisión bazar fijada al publicar. No usar precio histórico de compra como tasación actual ni modificar libros anteriores.

## Márgenes y arbitraje

Conservar fórmulas ordinarias `buy=ceil(V*C*1.20*(1−M))`, `sell=floor(V*C*0.80*(1+M))` y límite M ±15%. Aun M=+15%, antes de redondeos buy=1,02 VC, sell=0,92 VC; no beneficio de compra/reventa al mismo coeficiente y modificador. No generalizar a instalaciones diferentes; comercio legítimo por diferencias de precios, stock y logística. Verificar ciclos sin trabajo/desplazamiento, despiece/reventa de naves equipadas, reparaciones, subsidios y colusión; no se ha probado ausencia exhaustiva de arbitraje. No ajuste automático de inflación.

## Misiones y vestigios

Conservar tablas de misiones/reputación y plazos. Ordinarias I–V: 500–1500 /1500–3500 /3500–7500 /7500–15000 /15000–30000 CR; 24/48/72/120/168h. Uniforme entera inclusiva, recompensa fijada en oferta diaria, visible antes de aceptar, sin resorteo por consulta/aceptación/entrega/abandono. Asistencia ordinaria sustituye recompensa general: 5/10/20/30/45 min, 250–500 /500–1000 /1000–2000 /2000–3000 /3000–4500 CR, medias75/75/75/83,33/83,33 CR/min. No confundir asistencia económica especial de R01.3 (500 CR/10min). Suministro añade compensación120% valor base materiales a recompensa ordinaria según snapshot al aceptar; conservar regla de redondeo del catálogo de fórmulas, confirmar condiciones si cambian; materiales consumidos al entregar. Extracción reconoce trabajo acumulado propio y conserva mercancía. Objetivos realizables con alguna configuración legítima, no necesariamente la actual. R01.8 completa generador diario y ámbitos. Descubrimientos: 2000–4000 sistema, 500–1000 planeta, 200–500 luna, uniforme inclusiva y autoría única T05.7. Vestigios1% por extracción completada, sin multiplicador por equipo; no nueva ventaja económica.

## Recuperación — precisiones que prevalecen sobre R01.3

No cambiar elegibilidad asistencia por saldo disponible: saldo total <500. Reservas legítimas no reducen saldo; informar de compromisos que puedan liberarse según contratos (no presumir cancelables todas las pujas). Si compromiso no liberable, esperar resolución legítima; si incidencia, recuperación administrativa, no emisión indebida. No se afirma que toda reserva sea revocable.

En abastecimiento especial, una alternativa ordinaria **comprobable** (saldo disponible, compra accesible de ambos déficits con stock y capacidad, fondos liberables legítimamente, mercancía disponible y vendible local suficiente) prevalece. Extracción futura, descubrimiento, venta futura en bazar y ayuda ajena son recomendaciones, no requisito bloqueante. Compra ordinaria admite sólo unidades enteras que quepan; especial fracciones a seis decimales. No utilizar datos ocultos como criterio observable. Preservar tarifa y déficit R01.3. Sin promesa de liveness bajo escasez, reservas, sanciones o incidencias. Revalidación transaccional R01.6.

**Rescate:** retorno directo viable al natal, compra realmente viable en ubicación actual y combustible propio/solar que permitan recuperar movilidad son alternativas comprobables. Oportunidades de abastecimiento en otros cuerpos/sistemas son recomendaciones, no veto por sí mismas. No forzar ciclos entre estaciones de stock desconocido ni consultar stock remoto para revelar información a través del veredicto. Si no hay alternativa demostrable, rescate ordinario conforme R01.3; conservar gratis60min, protección, no cancelable, no reparación/repostaje, mercancías y carga de misión según caducidad; sin nuevo límite diario. Mayor riesgo de ahorro deliberado de combustible/traslado de carga: monitorizar, no introducir penalización no aprobada.

## Métricas y simulaciones futuras

Libro monetario distingue emisión (dotación, ventas NPC, misiones, descubrimientos, victoria Nul), retirada (compras NPC, reparaciones, mejoras, comisión, derrota PvE) y transferencias (PvP y comercio entre jugadores conservan suma excepto comisión). Medir emisión/retirada por actividad y neta diaria, CR/h actividad (diferenciar tiempo conectado), primera mejora y segunda nave, agotamiento, precios efectivos bazar, rescates, asistencia y suministro especial. Sin cambio automático de precios. T13.8 simular extractor local, explorador, comerciante, combatiente y multipropósito a 1/5/10/25/50h sintéticas, con reglas, semillas y supuestos; no bots en universo real. Comparar competencia, stock, progresión, reparaciones/derrotas, recursos y oportunidades. Referencia nueva independiente exacta en `validation/r01-4-6/economy.py`; no economía poblada ni validación integral. No nueva tabla, endpoint, cálculo numerado ni propuesta OFW/WS.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01.9 precisa déficit real post-repostaje manual y no garantía liveness; [auditoría](12-final-audit.md). Conservar simulaciones y cifras derivadas de v0.39.0.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.8 aprobado](../technical/testing/08-simulations-balance.md). T13.8: 32 SIM aprobados/previstos; seis corredores integrados desde natales reales, políticas de exploración, tamaños candidatos1000/10000/100000 resueltos condicionados a coste, cinco perfiles×seis civilizaciones, horizontes1/5/10/25/50h y poblaciones1/6/30/100/500 agentes. Tiempo natural/conectado/activo, sólo conocimiento legítimo, no bots reales. Invariantes estrictos vs distribución estadística vs experiencia humana; economía/escasez, autonomía y recuperación, arbitraje, misiones/vestigios, combate, comparación versionada. No cambio automático ni garantía universal de recuperación/equilibrio; simulación integrada pendiente. Referencias aisladas v0.42.0 no pruebas de aplicación ni carga.
