# R01.3 — Navegación, combustible y recuperación

**Aprobado por el usuario · 13 de diciembre de 2026.** [R01](../design-consolidation.md) · [Navegación](../time-actions-navigation.md) · [Fórmulas](../technical/calculation-rules.md) · [Reloj](../technical/action-engine/01-clock.md) · [Datos y pruebas de referencia](validation/README.md).

## NAV-01–04: viaje y precisión

Conservar desplazamiento interno a planeta/luna, salto interestelar desde cualquier ubicación estacionaria (sin retorno obligatorio a entrada), llegada al punto de entrada, hasta tres conexiones según hipermotor, intermedios conocidos y visitados personalmente, último detectable según reglas, una única acción indivisible sin llegadas/premios intermedios, consumo íntegro al inicio, irrevocable, offline. Una acción principal, sin cola, sin pilotaje. No consumo al reposar, explorar o extraer. En interno tomar posiciones en mismo instante de partida bajo locks, fijar origen/destino/distancia/prestaciones y llegar al destino móvil sin interceptación. Prohibido mismo cuerpo de origen/destino. Previews no reservan: revalidar revisiones, reglas y máximos explícitos de consumo/duración aceptados; si excedidos solicitar nueva confirmación, sin tolerancia oculta.

- Coordenadas galácticas enteras: distancia cuadrada exacta; enlace válido 100 <= D² <= 900. Distancia canónica de cada enlace a 9 decimales, más próximo mitad arriba. Salto múltiple suma las distancias canónicas antes del cálculo de duración/consumo; no redondear por enlace si una única acción. Dos saltos independientes sí redondean cada uno.
- Interna: trigonometría de órbitas aprobadas, misma referencia UTC, distancia euclídea cuantizada a 9 decimales. Campos DOUBLE conservados para coordenadas/distancias; usar representación canónica escalada/decimal en cálculos de coste, no convertirlos en números monetarios float. La precisión trigonométrica y la estrategia de redondeo de futuras prestaciones con más de nueve decimales requieren vectores y verificación T13/R01.9. Catálogo inicial exacto con 9 decimales.
- Velocidad y consumo efectivos = componente × modelo × raza; 9 decimales; no redondeo intermedio. Duración `max(1000, ceil(d/v*1000))` ms según T06.1. Combustible `max(1, ceil(d*c*10^6))` microunidades por desplazamiento admitido, incluso cuerpos distintos coincidentes. Depósitos DECIMAL(18,6), créditos enteros. Consumo/fechas persistidos son autoridad histórica, no recalcular por reglas posteriores. Disponible = depósito menos reservas. No tolerancia que permita viajar con una microunidad menos.
- Referencia de fecha y secuencia: resolver antecedentes, locks, tiempo UTC, revalidar, contratar y consumir transaccionalmente con operación/subtipo/ocupación/Outbox. Vencimiento efectivo distinto de resolved_at; no llegada anticipada por cliente. Respetar T06 y T07.

Ejemplos exactos de multipropósito con equipo I:

| Raza | 10 UA ms | Veltrio | 30 al ms | Astralio |
|---|---:|---:|---:|---:|
| Humanos | 50000 | 16,5 | 120000 | 33 |
| Nexari | 50000 | 15 | 120000 | 30 |
| Varkhan | 50000 | 15 | 120000 | 30 |
| Aqualis | 50000 | 15 | 120000 | 30 |
| Elyth | 45455 | 15 | 109091 | 30 |
| Kryon | 55556 | 15 | 133334 | 30 |

## COM-01/04: referencia de pulso y huida

Referencia global versionada e independiente de cambios comerciales de Impulse I: velocidad 0,20 UA/s, consumo 1,50 u/UA, depósito básico de referencia 120. Velocidad relativa = efectiva/0,20; los Nul conservan sus estadísticas relativas (Specter 1,10). Iniciativa compara velocidad en unidad común, precisión T06.7A, empate RNG uniforme persistido. Duración huida `ceil(clamp(20/v_rel,10,40)*1000)` ms. Coste `ceil(6*(c_efectivo/1,50)*10^6)` microunidades, no depende de depósito instalado. Reservar al iniciar, consumir solo éxito, liberar cancelación/interrupción/timeout; impactos y precedencias T06.7B. Snapshot al combate; no alterarlo por nueva publicación. No convertir huida en desplazamiento. No nueva mecánica.

## NAV-05: exploración

Tasa inicial 100 km/s, mínimo 5 s, máximo 180 s. `clamp(radio_km/100,5,180)` s cuantizado a ms según T06.1. Sin coste, combustible ni modificador de raza/modelo/equipo. Gratuita, cancelable sin avance, offline; recompensa global única al finalizar si corresponde, natal propio ya explorado sin premio. Parámetros configurables por publicación de reglas, no cambios retroactivos. Radio 1737→17370 ms; 6371→63710 ms; 69911→180000 ms.

## Autonomía inicial y límite combinado

Cotas T05.8D publicadas, más margen provisional de 1 nanounidad por tramo y ceil por desplazamiento. Depósitos iniciales Veltrio 120/Astralio 80. La cota es geométrica conservadora, no afirmación de fases simultáneas ni prueba del motor orbital. El JSON de resultados es autoridad para los ejemplos exactos.

| Sistema | Ida/vuelta natal UA | Veltrio ida/vuelta | Veltrio entrada→natal | Luna de referencia | Radio UA | Veltrio ida/vuelta luna |
|---|---:|---:|---:|---|---:|---:|
| Sol | 62,118 | 102,494702 | 52,072351 | Luna | 0,006 | 0,019802 |
| Axiom | 33,348 | 50,022002 | 25,761001 | Cyron | 0,006 | 0,018002 |
| Kharos | 33,844 | 50,766002 | 26,133001 | Khar | 0,006 | 0,018002 |
| Thalassa | 38,048 | 57,072002 | 29,286001 | Nerea | 0,015 | 0,045002 |
| Aetheris | 47,224 | 70,836002 | 36,168001 | Lythe | 0,008 | 0,024002 |
| Litharis | 37,124 | 55,686002 | 28,593001 | Quartzis | 0,006 | 0,018002 |

Seis garantías ida/vuelta natal, seis ida/vuelta 60 al (Humanos 66 Astralio, demás 60) y retorno individual desde entrada. No extender a todo itinerario combinado: Sol tras peor expedición local quedan 17,505298 u, retorno posterior desde entrada requiere hasta 52,072351, déficit conservador 34,567053. No aumentar depósitos por ello; aviso informativo de retorno natal en planificador cuando corresponda, no reserva/bloqueo automático. Solo datos conocidos. Máximos de 7128 combinaciones propulsión: Veltrio/UA 2,390850, Astralio/al 1,452000, retorno Sol 75,452836 u, salto 30 al 43,56, ida/vuelta 60 al 87,12 (no siempre cabe en depósito 80). No garantizar autonomía arbitraria. Las cotas de trigonometría deben comprobarse en implementación.

## NAV-06: recarga solar

Conservar Veltrio únicamente, nivel físico inicial estrictamente <10 % de capacidad, 600 s, gratis, cancelable sin resultado parcial, offline; ocupa principal. Entrega planeada 10 % de capacidad (I–V 12/20/32/48/70 u), final `min(planeada, hueco real)`. Se permite comercio/repostaje comercial compatible durante recarga, no repostaje desde mercancía durante acción. No Astralio, no excedente convertido a carga. Exactamente 10 % no elegible, por ejemplo 12/120. Puede persistir inmovilización aun con nivel >=10 %, motivo de rescate. Transiciones de capacidad siguen T06.9.

## NAV-07: rescate ordinario y por derrota

Ordinario: fuera del propio planeta natal, nave activa estacionaria/disponible, sin alternativa razonable de recuperación ordinaria. Gratis, 3600000 ms, no cancelable, continúa offline, traslado inmune a nuevos ataques una vez contratado legítimamente. Destino fijo planeta natal propio, no entrada ni base elegida. No reparar ni repostar, conservar créditos/carga ordinaria y especial (sujeta a vencimiento/abandono); escudo regenera pasivamente según reglas. No contar como viaje motor, descubrimiento ni cumplimiento de objetivos de transporte. Derrota automático gratuito, 60 min, no cancelable, inmune, pérdidas aprobadas, casco 10 % al llegar, no repostar. Sin cambios en precedencia de derrota/huida.

Evaluación acotada, no búsqueda del universo privado:

1. Regreso directo local a natal si alcanzable.
2. Repostaje accesible en ubicación actual que habilite ruta viable; considerar combustible, saldo disponible, stock y diplomacia comprobables allí.
3. Centro local conocido alcanzable y diplomáticamente accesible; un salto válido simple/múltiple a sistema visitado no Nul y como máximo un interno a centro conocido. No consultar stock privado remoto para revelar su contenido a través de elegibilidad; oportunidad, no garantía. Si falla, volver a evaluar en nueva ubicación.
4. Repostaje desde reservas de carga utilizables y/o una recarga solar permitida si habilitan alguna alternativa anterior. No consumir automáticamente, no exigir donaciones, ventas futuras en bazar, descarte de bienes valiosos, ni viaje a desconocido/Nul.
5. Sin alternativa y requisitos satisfechos, ofrecer rescate. Sin cuota diaria inicial. Nul: reconciliar ataque efectivo y elegible antes de admitir, no evitar combate retroactivamente; luego tránsito protegido. No inmunidad voluntaria fuera de traslado. Revalidación bajo locks y ocupación atómica; sin API de completar. Registrar usos para estudiar abuso como transporte.

El criterio local es una política aprobada, no una prueba de alcanzabilidad global; concretar desempates, presupuestos de evaluación, distancias conservadoras a destinos móviles, retorno y oportunidades remotas sin ciclo de bloqueo en R01.6/T13. Si se detecta un contraejemplo que requiere cambiar la política, pedir decisión, no ampliar rescate por suposición. No prometer que el precio/tiempo evita todos los abusos.

## MIS-07 y reparación: recuperación económica

Planeta natal propio: saldo total <500 (incluye reservas) permite asistencia 600 s, +500 créditos, gratis y sin reputación, repetible cuando vuelve a cumplir condición, fuera de plazas ordinarias, aceptación/inicio atómicos, premio automático contratado aun si llega otro ingreso legítimo, cancelable sin avance. No cambiar regla para saldo disponible. Retirar pujas/liberar compromisos legítimamente; no confiscar. Casco positivo permite todas prestaciones, no exigir reparación previa para moverse/extraer. Reparación privada inicial estructura 28000: del 10 al 20 % 280 cr/60 s; al 50 % 1120/240 s; al 100 % 2520/540 s; Nexari ×1,10 de coste, ceil. Mantener reserva y consumo al completar, sin reparación de casco pasiva.

Reconciliación personal +10 propia civilización por ciclo diario 03 UTC mientras hostil, 600 s, sin dinero ni cambios cruzados, fuera plazas, reserva ciclo de inicio, cancelar libera. P=-100 y afinidad +20 → E=-80; tres éxitos en distintos ciclos → -50, deja hostilidad. Emergencia, hangar privado y solar no bloqueados por hostilidad. No modificar frecuencia ni umbral; preservar T04.5.7 y T06.

## ECO-15: abastecimiento especial natal

Servicio directo al depósito, fracciones a seis decimales, no stock ordinario ni diplomacia, sin cantidad libre, solo planeta natal propio con nave activa disponible. Déficit para ruta de referencia después de considerar combustible disponible y reservas utilizables; respetar capacidad física, reserva e indivisibilidad de mercancía, repostar desde carga antes de confirmar si se requiere, no consumirla automáticamente. `Q_i=max(0,R_i-F_i-B_i)`, `P=min(500,ceil(5Q_V+20Q_A))`. Valores base 5 y 20 iniciales, no margen/coefs. Q=0 no operación; coste conjunto una sola vez. No llenar depósitos sin necesidad ni retirar combustible como mercancía. No suplanta rescate ni solar.

Ruta local prioritaria si no existe autonomía local: ida a cuerpo cercano de referencia y vuelta para extraer/vender o equivalente. Seis lunas de tabla de arriba contienen recursos y abastecimiento en JSON natales; no revelar instalaciones ni recursos desconocidos mediante preview. Cota con depósito vacío cuesta 1 cr, solar I aporta 12 u y cubre las seis. Extracción en propio natal y venta local si viable tienen prioridad. Ruta interestelar cuando local cubierta y ordinaria insuficiente: conexión conocida no identificada Nul, preferir visitada conocida no Nul, luego menor distancia y código original como desempate estable. Sin conexión conocida usar scan gratuito. Ruta objetivo ida/vuelta por ese enlace y retorno desde entrada natal al planeta (cota de Veltrio); no ejecutar ni encadenar viajes. Si equipo avanzado no admite vuelta con sus depósitos, ofrecer referencia de salto único con advertencia expresa de no retorno; puede rechazar o cambiar equipo. No extender esa excepción a la multipropósito inicial. No revelar afiliación desconocida. Las cantidades de ruta son referencias conservadoras, no reservas automáticas de trayectos.

Elegibilidad: déficit real y ausencia de compra ordinaria accesible y asequible que lo cubra. Si falta dinero pero existe alternativa local suficiente (venta disponible o extracción/venta en natal) no usar tarifa especial. Si stock insuficiente, hostilidad o alternativa local de ingresos insuficiente, permitir recuperación especial sin esperar reconciliación. No cuota diaria; reevaluar cada uso y registrar ruta, motivo, importes/movimientos; repetir inmediato no permitido si ya no hay necesidad. Precio máximo 500 no garantiza solvencia en todo instante (ej. saldo reservado); asistencia y liberación de compromisos según sus propias reglas. Riesgo de arbitraje de combustible subvencionado e inmovilización deliberada: evaluar en R01.4/T13.8, no imponer límite no aprobado.

## Alcance del cierre y puntos a comprobar

No se crean préstamos, seguros, deudas, recursos infinitos, reparación automática o cambio de equipo. Ruta de recuperación conceptual: reservas/solar/centro accesible → si no viable rescate → asistencia económica si elegible → recursos/venta local o luna cercana → compra normal/especial → reconciliación si precisa. No promesa de plazo máximo ante agotamiento global, competencia continua, sanciones/incidencias técnicas. La garantía de no bloqueo no se considera demostrada: falta precisar criterio de ingresos suficientes bajo stock/espacio/hostilidad, saldo total vs saldo disponible comprometido, alternativa remota circular y transacción de déficit/revalidación. R01.4 (economía y abuso) y R01.6 (locks y estado) deben cerrar estos casos, y T13.7–9 probarlos. Si hacen falta cambios de reglas solicitar aprobación, no resolverlos automáticamente en el instalador.

Pruebas: distancia diminuta, exacta y una micro menos, cambio orbital supera máximos, solar justo 10 %, solar + repostaje, rescate con/sin alternativa, llegada/ataque Nul vencido, desconexión, stock insuficiente, reservas utilizables, repetición especial, saldo reservado, cambio de reglas y rollback. Vincular a registro de T13 y R01.9 sin IDs duplicados. No nuevos endpoints/tablas: `POST /game/navigation/rescues/preview`, `/game/navigation/rescues`, `POST /game/markets/:installationId/emergency-fuel/preview`, `/game/markets/:installationId/emergency-fuel`; errores existentes. DTO/auditoría/locks y compatibilidad exacta de almacenamiento de ruta de referencia pendientes de contraste R01.6, no afirmar verificados. Los scripts actuales prueban matemática, no liveness, API, MariaDB o concurrencia.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[Precisiones aprobadas R01.4](04-economy-extraction.md) y [R01.6](06-engine-consistency.md) prevalecen donde modifican elegibilidad: oportunidad remota de abastecimiento o ingreso futuro por extracción no constituyen veto absoluto. Regreso directo viable, compra local demostrable y combustible/solar realmente utilizables sí; no obligar a desplazamientos circulares ni revelar stock remoto. Mantener saldo total<500 para asistencia, compromisos legítimos, no asumir toda puja cancelable. Abastecimiento especial recalcular bajo locks ruta, déficit, reservas y coste, no consumir bodega automáticamente, revalidar stock local/posibilidad ordinaria/saldo; si ya suficiente no entregar. Efectos atómicos, identidad HTTP y correlaciones permanentes. Conservar demás parámetros aprobados. Liveness, abuso, DTO/auditoría exacta y pruebas reales pendientes. No se modifican catálogos ni validador histórico R01.1–3.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01.9: preview puede descontar combustible propio utilizable B, pero confirmar tras repostaje manual con déficit real max(0,R−F). No consumo automático ni sustituir bienes propios utilizables por especial. Revalidación R01.4/6 intacta; [auditoría](12-final-audit.md).

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.8 aprobado](../technical/testing/08-simulations-balance.md). T13.8: 32 SIM aprobados/previstos; seis corredores integrados desde natales reales, políticas de exploración, tamaños candidatos1000/10000/100000 resueltos condicionados a coste, cinco perfiles×seis civilizaciones, horizontes1/5/10/25/50h y poblaciones1/6/30/100/500 agentes. Tiempo natural/conectado/activo, sólo conocimiento legítimo, no bots reales. Invariantes estrictos vs distribución estadística vs experiencia humana; economía/escasez, autonomía y recuperación, arbitraje, misiones/vestigios, combate, comparación versionada. No cambio automático ni garantía universal de recuperación/equilibrio; simulación integrada pendiente. Referencias aisladas v0.42.0 no pruebas de aplicación ni carga.
