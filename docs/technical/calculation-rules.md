# Void Universe — Catálogo de fórmulas y reglas de cálculo

**Registro histórico TDD v0.11.0 y ampliaciones hasta v0.40.0.** Para implementación y pruebas consultar el [registro vigente de las 119 reglas](calculation-rules-current.md).

[Índice técnico](../technical-design.md) · [Modelo de datos](data-model.md) · [GDD](../void-universe-gdd.md) · [Pendientes de equilibrio](../block-16-continuity.md)

## 1. Propósito y convenciones

Registro central de cálculos recuperados de los acuerdos de diseño y de los documentos funcionales/técnicos. Cada identificador es una referencia documental para implementar y probar posteriormente; no determina nombres de clases o métodos. Los parámetros configurables se obtienen del catálogo/versionado, no de constantes duplicadas en PHP y Angular. El servidor es autoritativo, Angular representa previsiones y resultados; el cálculo de cliente no confirma efectos. Las entradas contratadas se fijan en snapshots cuando corresponde. Separar parámetros iniciales aprobados (A), fórmulas derivadas matemáticamente de reglas aprobadas (D), estimaciones/ejemplos de balance (E) y decisiones pendientes (P). Un ejemplo correcto no es un seed ni prueba de equilibrio. Las tablas de las partes 8–10 se conservan en [combate](data-model/08-combat.md), [instalaciones](data-model/09-installations.md) y [misiones/progresión](data-model/10-missions-progression.md). Los datos completos de las partes 4/5 del bloque 16 todavía no están consolidados; no inferirlos.

- Tiempo UTC, instantes DATETIME(3), duraciones explícitamente ms o s; 1 s=1000 ms, 1 min=60 s, 1 h=3600 s. Valores de fecha y conversiones ORM a validar. Fechas efectivas vs de procesamiento; nunca redondear prematuramente.
- Distancias al (interestelar), UA (interno), radio km, coordenadas en unidades de su espacio, ángulos radianes en fórmulas trigonométricas; no usar píxeles. DOUBLE para geometría donde adecuado; cuantización definitiva para consumo y contadores pendiente.
- Créditos enteros, BIGINT; cantidades de mercancía enteras y no negativas; combustible fraccional DECIMAL. Factores son adimensionales; porcentaje p% se convierte a p/100 antes de multiplicar. M es modificador fraccional (0,10 significa 10%). No utilizar float para aritmética exacta de dinero o recursos fraccionales; BCMath/decimal o enteros escalados, validar límites/overflow y serialización BIGINT como string. `ceil` hacia arriba, `floor` hacia abajo, `clamp(x,a,b)=max(a,min(b,x))`. Cuando no se ha acordado redondeo, no fijarlo por analogía.
- Sorteos en servidor; RNG controlable en pruebas/simulaciones, semillas/versiones persistentes para generación, no permitir al cliente elegir semilla para ganancias. Pesos no son cuotas garantizadas. Evitar doble resolución, conservar sorteos ya confirmados, idempotencia y bloqueos según T03. Ejemplos esperados son vectores de prueba de cálculo, no tests ejecutados del motor.

## 2. Universo y movimiento orbital

Fuente: [universo](../universe.md), [cuerpos celestes](../celestial-bodies.md), [navegación](../time-actions-navigation.md), [T03.3](data-model/03-universe.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| UNI-01 | A/D | Distancia entre nodos d=sqrt((x2−x1)²+(y2−y1)²) al | (0,0)→(6,8):10 al. Nodos 2D enteros; separación mínima 10 al, conexiones 10–30 al inclusive; a<b en FK normalizada. Sin crear conexiones por distancia automáticamente. |
| UNI-02 | A | P(k=1,2,3 conexiones totales)=(0,15;0,45;0,40). Por conexión adicional nuevo/existente 0,85/0,15 | Natales 3; incluye llegada/reservas, límites y expansión prevalecen; si no hay existente válido buscar nuevo. No es proporción final garantizada. |
| UNI-03 | D | Peso ajustado w_i'=w_i×producto de factores válidos; P_i=w_i'/sum(w_j') | Pesos 30,25,20,15,10: 30/100=30%; si se excluye comercio, abastecimiento 25/70≈35,714%. Sin candidatos positivos, no dividir por cero: fallback específico pendiente. |
| UNI-04 | A | Número estelar 1/2/3:75/20/5%; tipos O/B/A/F/G/K/M/gigante roja/enana blanca/neutrones/agujero negro:1/3/5/8/16/22/38/3/2/1/1% | Condicionantes sobre planetas pendientes; no efectos de supervivencia. |
| UNI-05 | A | Planetas 0..10:3/5/8/12/16/18/15/10/7/4/2%; lunas 0..5:40/25/15/10/7/3% | Distribuciones nominales antes de condicionantes. |
| UNI-06 | A | Tipos planetarios terrestre/desértico/helado/oceánico/volcánico/rocoso/selvático/pantanoso/tóxico/radiactivo/gigante gaseoso/gigante helado:4/15/12/5/7/20/3/3/6/5/12/8% | Lunas sólidos; pesos ajustados por estrella/planeta y entorno pendientes. |
| UNI-07 | A | θ(t)=fase+sentido×2π×(t−época)/período; x=r cos θ; y=r sen θ | r=2 UA, fase=0, sentido=+1, t−época=P/4: (≈0,2). Luna suma posición padre y posición relativa. Período positivo, no simular permanentemente; al editar período conservar fase vigente y nueva época. Radios visuales no uniformes no sustituyen físicos. |
| UNI-08 | P | Distribución espacial de natales, influencia racial, santuarios, Nul, coordenadas de entrada, selección de nuevas posiciones y garantías de expansión | Sol (0,0); seis natales; objetivo orientativo 20–30 conexiones entre vecinos. No recuperar porcentajes de maquetas. |

## 3. Navegación, tiempo y operaciones

Fuente: [navegación](../time-actions-navigation.md), [T03.7](data-model/07-operations.md), [arquitectura](architecture.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| NAV-01 | A | d_salto=Σ distancias de conexiones (al), t=d/v (s), combustible=d×consumo_unitario | 10 al/0,5 al/s=20 s; 3 tramos 15+22+18=55 al, a 0,2 al/s 275 s, 0,5 u/al →27,5 u (valores de ejemplo). Hasta 3 enlaces, intermedios visitados personalmente, única acción indivisible, sin llegadas intermedias. |
| NAV-02 | A | d_interno=sqrt((x_dest−x_orig)²+(y_dest−y_orig)²) UA a fecha inicial; t=d/v, combustible=d×c | Δx=3 UA, Δy=4 UA →5 UA, v=0,1 UA/s →50 s, c=2 u/UA→10 u (ejemplo). Destino se mueve pero fecha y coste quedan fijados. No interceptación física. T04.5.2: iniciar solo si consumo y duración recalculados no superan máximos aceptados y demás precondiciones; 9,8u/49s ≤10u/50s válido, 10,2u/51s requiere nueva confirmación. |
| NAV-03 | A/D | Duración en ms = t_s×1000 antes de cuantizar; vencimiento = inicio+duración; progreso=clamp((ahora−inicio)/duración,0,1) | Inicio 10:00 y duración 180000ms, vence 10:03; resolución 10:03:02.150 no suma tiempo ni autoriza resultado anticipado. UI espera confirmación; duración mínima y redondeos pendientes, no viajes de coste cero por redondeo. Cancelación solo antes de vencimiento, empate gana finalización. |
| NAV-04 | A | Veltrio disponible = cantidad depósito−reservas activas; Astralio análogo | Viajes consumen al inicio (irrevocables); huida reserva, consume éxito. 12−3=9 u disponibles. No convertir depósitos en mercancía. |
| NAV-05 | A | Exploración t=clamp(radio_km/tasa_km_s,t_min,t_max) | Referencia orientativa tasa100, min5 s max180 s: Tierra6371→63,71 s, Luna1737→17,37 s, Júpiter69911→180 s. Parámetros no definitivos. Gratuita, solo entrega final. |
| NAV-06 | A | Recarga solar si Veltrio inicial <0,10×capacidad; cantidad planeada=0,10×capacidad; entrega=min(planeada,max(0,capacidad−cantidad_actual_al_finalizar)) | 6/100 →16/100 tras 600 s; si se reposta a 97 durante trabajo, entrega 3, no sobrante. Exactamente 10% no elegible. No Astralio, gratis; cancelación sin avance. |
| NAV-07 | A/P | Rescate derrota 3600 s y casco al llegar=0,10×máximo; rescate ordinario 3600 s sin reparación/combustible | Máximo 500 →50 casco; ningún crédito/combustible. Condiciones/coste/cancelación/protección ordinario pendientes. No contar como viaje motor. |
| NAV-08 | D/E | Consultas ideales al día=86400/intervalo_s por proveedor y una consulta/ciclo | 5 s→17280; 0,25 s→345600; reducción95%. Dos procesos con una consulta cada uno→34560/día frente691200. No medir así carga real de múltiples proveedores. Lote 100, 5 reintentos, recuperación cada 5 min; lease 30 s solo ejemplo. |
| NAV-09 | A/P | Próxima ejecución combate=min(siguiente turno, siguientes huidas, límite y eventos relevantes); en reposo polling 5 s, ajustar espera a eventos conocidos | 3 s turno y 5 s reposo no garantizan detección inmediata de combate nuevo. T06 define aviso/intervalo, orden causal, deadlines y recuperación. |
| NAV-10 | A | Ciclo diario de 03:00 UTC: DATE(t_UTC−3h) | 10 dic 02:59→9 dic, 03:00→10 dic; no usar hora local. Cambio de hora configurable requiere transición. Se aplica a mercado, misión y ranking según sus procesos independientes; reset de reservas naturales según horario aprobado/configurable, confirmar exacto antes de migrar. |

Rutas: minimizar número de conexiones (coste arco 1) o distancia (coste arco d), evitar Nul conocidos como filtro opcional; sin rutas por zonas desconocidas que revelen datos. Una ruta guardada, no cola ni reserva. Desvío conserva ruta y avisa. T05/T06 fijan algoritmos y límites de búsqueda. Prueba: una ruta de 3 enlaces cortos puede ser menor distancia que una de 2 largos; elegir según criterio, no combinar sin decisión.

## 4. Naves y capacidad

Fuente: [naves](../ships-equipment.md), [inventarios](../inventory-storage.md), [T03.4](data-model/04-ships.md), [combate](../combat.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| SHIP-01 | A/P | Prestación efectiva=base componente×multiplicador definitivo modelo×modificador raza del personaje donde proceda | No aplicar clase+modelo dos veces; fabricante no raza. Casco inherente al modelo. Valores de 36 naves/93 componentes pendientes consolidación bloque16. No inferir del arte. |
| SHIP-02 | A | Capacidad carga nominal=floor(base módulo×multiplicador modelo); aplicar modificador racial donde aprobado antes de redondeo | Minería 350×1,25=437,5→437 u nominales; transporte 800×2,5=2000. Modelos iniciales equivalentes. No doble modificador clase/modelo. |
| SHIP-03 | A | Potencia ataque Varkhan×1,10, Aqualis×0,90; Kryon escudo y blindaje×1,10; blindaje efectivo clamp(B,0,75) si B se expresa en puntos porcentuales | 30% blindaje Kryon→33%, no40%; 80% calculado→75%; ataque120 Varkhan132, Aqualis108 antes de otros factores. |
| SHIP-04 | A/D | Escudo fuera combate S=min(Smax,Sref+Smax×r_min×max(0,(t−inicio_regen)/60)) con t en s y r_min fracción/minuto | 150/500, equilibrado 10%/min, espera60s: a 60s=150; a 120s=200; a 480s=500. No regen durante combate; consolidar antes de impacto/inicio, cambio equipo/reglas. Sustitución conserva puntos absolutos hasta nuevo máximo y espera. No casco pasivo. |
| SHIP-05 | A | Plazas nave libres=max(0,capacidad de propiedad−naves poseídas−compromisos aplicables) | Activa cuenta; nivel 2 dos naves totales, si posee 2 libre0; no vender última. Si compra instantánea, validar la plaza dentro de su transacción; no se ha acordado tabla de reserva de plaza de nave. |

Módulos I–V: 100/200/350/550/800 unidades. Multiplicadores nominales multipropósito 1; exploración 0,80; minería y gases 1,25; transporte 2,50; combate 0,75. Capacidades concretas por modelo y raza pendientes. Hangar niveles 1..10 = 1..10 naves; almacén 200/500/1000/2000/3500/5000/7500/10000/15000/20000. Coste ampliación por nivel 0/10000/25000/50000/100000/200000/350000/600000/1000000/2000000; acumulado último 4335000. Materiales aprobados en [inventarios §3](../inventory-storage.md#3-hangar-natal-niveles-y-ampliaciones) y T03.4, no exclusivos Nul. Solo nivel siguiente, presencial instantáneo, material almacén natal. Ejemplo nivel10 almacén 20000 + diez transportes V nominal 2000 cada uno =40000 si presentes; no almacén global compartido.

## 5. Recursos y extracción

Fuente: [recursos](../resources.md), [T03.5](data-model/05-inventory.md).

| Rareza | Peso | Reserva base | Tiempo base s | Intervalo nominal | Media uniforme ilustrativa |
|---|---:|---:|---:|---:|---:|
| Común | 45% | 10000 | 60 | 20–40 | 30 |
| Poco común | 30% | 5000 | 120 | 15–30 | 22,5 |
| Raro | 15% | 2000 | 180 | 8–16 | 12 |
| Muy raro | 8% | 500 | 240 | 4–8 | 6 |
| Excepcional | 2% | 100 | 300 | 1–5 | 3 |

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| RES-01 | A | Reserva máxima = base rareza×abundancia×tamaño | Raro 2000×2×1,50=6000; abundancias 0,25/0,50/1/1,50/2; tamaños0,75/1/1,50. Probabilidades, radios/rounding pendientes. Fijada al generar. |
| RES-02 | A | t_extr=min(300s,tiempo_base_rareza×factor_entorno) | Fácil0,75 normal0,90 difícil1. Raro 135/162/180s. Excepcional 225/270/300s. Equipo/modelo/raza afectan cantidad, no tiempo; tamaño afecta reserva, no duración. |
| RES-03 | A/P | Cantidad planeada=min(sorteo modificado, reserva natural disponible, floor(capacidad libre/ocupación por unidad)) | Sorteo 22, recurso restante3, espacio10→3. Si alguno <1 no iniciar; sorteo oculto, reservar recurso y capacidad al inicio, entrega final. Distribución exacta, orden combinación multiplicadores y redondeo pendientes; no inventar números. |
| RES-04 | D | Disponible natural=max(0,reserva_actual−reservas vigentes) | 100−25=75; reserva no equivale a consumo. Reset repone máximo, conserva compromisos en curso y limita nuevas reservas; orden causal reset/entrega T06. No regeneración gradual, no excepción natal. |
| RES-05 | E | Si distribución entera uniforme [a,b], esperanza=(a+b)/2; rendimiento efectivo q/t | Común media30 y 45s fácil →0,667 u/s (referencia matemática, no extracción gradual ni distribución definitiva). |

Compatibilidad: sólidos según tabla de resources.md §4 y body_resource_profiles; gigantes gaseosos/helados sin minerales, gases solo presentes en atmósfera. No sumar porcentaje atmosférico como rendimiento. Nul exclusivos Umbracita/Nihilium solo extracción natural Nul (también botín Nul), no stock base NPC. Selección sin duplicar, pesos rareza normalizados entre compatibles, no inventar recursos si falta candidato; estériles/umbrales/catálogos natales pendientes. T04.5.4 cerró discrepancia: no mostrar intervalo de rendimiento ni reserva exacta.

## 6. Inventarios y reservas

Fuente: [inventarios](../inventory-storage.md), [T03.5](data-model/05-inventory.md), [T03.6](data-model/06-economy.md), [T03.7](data-model/07-operations.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| INV-01 | A | Ocupación O=Σ(q_i×espacio_i)+Σ carga misión activa; libre=max(0,C−O−R_capacidad) | 50 minerales+2 motores pulso×18+10 misión=96; C=100, R=3→1 libre. Mercancía reservada sigue ocupando, no restarla de O. No equipo instalado/depósitos en carga. |
| INV-02 | A | Mercancía disponible=q−Σ reservas de ítem vigentes | 50−20=30 vendible. Reservas de comercio directo, construcción y demás se consumen/liberan en transacción. |
| INV-03 | A/D | Recuperación ordenada: q_rec=min(q_ofrecida,floor(libre/u)); libre'=libre−q_rec×u; q_perdida=q_ofrecida−q_rec | Espacio35; hierro25 ocupa25; oro6 ocupa6; blindaje30 no cabe, omitir; oxígeno15 recupera4, pierde11. No elegir manualmente ni perder piezas que quepan después. Venta nave y botín según sus reglas. |
| INV-04 | A | Repostaje desde mercancía entera Q=min(Q_disponible,max(0,floor(C−F_actual))); F_final=F_actual+Q; reserva_final=Q_total−Q | C100, F87,650000, reserva20 disponible→12 unidades, F99,650000 y reserva8. Sin desperdiciar fracciones; si hueco<1 no hay transferencia. No vaciar depósitos; disponible y presencia según contexto. Abastecimiento ordinario entero ECO-17; emergencia fraccional ECO-15. |
| INV-05 | A | Cambio voluntario capacidad: permitir solo si O+R≤C_nueva; reducción administrativa conserva contenido/compromisos, libre=max(0,C_nueva−O−R) | O=110, R=10, C_nueva=100: módulo voluntario rechazado; admin puede aplicar preservando excedente, bloqueando nuevas entradas, permite retirar. |
| INV-06 | A | Carga especial transporte = cantidad de misión×1 unidad de capacidad | 40 u ocupa40; no mercancía intercambiable; desaparición por entrega/abandono/caducidad/derrota libera capacidad, sin venta. |
| INV-07 | A/D | Sustitución: O_final=O_inicial+ΣΔO por inventario; O_final+R≤C_final para capacidad reducida voluntariamente o entradas nuevas | O180 incluye módulo nuevo25; instalar −25, conservar viejo en misma bodega +25→180; si otro destino→155. Con C200 y R0, ambos caben; verificar todos los inventarios y depósitos. INV-05 conserva exceso administrativo; política de sustitución en excedente pendiente. |
| INV-08 | A/D | Máximo transferible=min(q_disponible,floor(espacio_libre/u)), u>0 | 12 blindajes, 2 reservados, libre75, u30→2 piezas, quedan15 de espacio. Para lote verificar suma; all íntegro, sin transferir carga especial ni comprometida. |

Ocupación: recursos/combustible de reserva 1; escudo5, extractor gas8, mineral10, depósito Veltrio12, Astralio14, arma16, pulso18, hiper20, almacenamiento25, blindaje30 por pieza sin instalar. Transferencias respetan capacidad y disponibilidad, no acceso remoto ni propiedad ajena. No permitir balance negativo por doble gasto.

## 7. Economía, comercio y diplomacia

Fuente: [economía](../economy-trade.md), [instalaciones](../installations.md), [T03.2](data-model/02-identity.md), [T03.6](data-model/06-economy.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| ECO-01 | A | E=clamp(P+A,−100,100) con P reputación personal, A afinidad: propia/aliada+20, neutral0, enemiga−20 | P=−40, enemiga−20→−60 Hostil; P=95, +20→100. Hostil≤−60, desfavorable−59..−21, neutral−20..20, favorable21..59, aliado≥60. No exponer puntos. |
| ECO-02 | A | P_nuevo=clamp(P+Δ,−100,100); Δ_aplicada=P_nuevo−P | P=98,+6→100, aplicada+2. Nul sin reputación. |
| ECO-03 | A | M=E/100×0,10+R, R humano+0,05, Varkhan−0,05, otros0 | E=60 humano→0,11; M entre−0,15,+0,15. Neutralidad santuario: sin parte E, mantener R. Hostilidad bloquea servicios ordinarios, no excepciones. |
| ECO-04 | A | Compra/u=ceil(V×C×1,20×(1−M)), venta/u=floor(V×C×0,80×(1+M)); total=q×precio_unitario | V=45, C=1, M=0,11: compra ceil48,06=49; venta floor39,96=39; 100 compra4900. Al máximo M=0,15, factores1,02/0,92; no arbitraje mismo coeficiente. Precios no dependen de stock, confirmar cambios. |
| ECO-05 | A | Disponible créditos=saldo−Σ reservas monetarias activas | 18000−8000=10000. Reserva/liberación no ingreso/gasto. Pérdidas no consumen créditos ajenos comprometidos. |
| ECO-06 | A | Stock base=referencia×factor sorteado 0,50..2,00, fijado; reset stock actual=base | Común 2000×1,5=3000. No reroll ni acumulación; no habituales base0. Compra NPC sin límite presupuesto/capacidad, venta jugador aumenta stock. |
| ECO-07 | A | Selección recurso catálogo base: peso rareza×4 si cuerpo propio, ×2 otro cuerpo sistema, ×1 fuera; factores excluyentes | Pesos normalizados elegibles, 1–8 productos distintos; exclusivos Nul excluidos base. Coeficientes C: propio0,50..1,20, otro0,70..1,60, fuera1..2. Generación exacta y redondeo stocks pendientes. |
| ECO-08 | A | Comisión bazar=floor(precio_final×tasa_publicación/100); tasa inicial 2 % fijada al crear el lote; abono vendedor=precio_final−comisión | 1234→24 comisión, 1210 neto; 49→0 comisión sin mínimo. Custodia/recogida sin tarifa; pujas reservan, no venta al expirar. 10 plazas conjuntas: publicaciones activas + pujas activas + recogidas pendientes, 72h uniforme inicial configurable; compra directa mayor que salida. |
| ECO-09 | A/P | Transporte compra nave=0 en planeta natal propio, si no max(1000,ceil(0,03×valor_base_nave_nueva)) | 50000→1500; 120000→3600; no depende distancia/M. Redondeo hacia arriba aprobado en T04.5.4. No incluir valor de carga ni precio real compra. |
| ECO-10 | A | Reventa V=0,50×(estructura×fracción_casco+Σ valor_base_componentes_instalados); precio=floor(V×C×(1+M)) | Estructura28000, casco50%, equipo22000→V18000; C=1, M=0,05→18900. Sin margen 0,80 adicional; C por modelo0,80..1,20; combustible no añade valor. No vender última, carga especial bloquea, nave usada desaparece. |
| ECO-11 | A/P | Estructura de referencia=precio_base_nueva−valor_equipo_inicial_referencia si inequívoco | 50000−22000=28000; versionado definitivo de estructura/equipo pendiente, no recalcular histórica arbitrariamente. |
| ECO-12 | A | Componente de categoría I–V: valor I×factor 1/3/8/20/50 | Arma I2000→III16000; variantes mismo tipo/categoría igual valor inicial; coeficiente taller0,80..1,20 y ECO-04. |
| ECO-13 | A | Primer descubrimiento global: sistema 2000–4000, planeta500–1000, luna200–500 | Exclusivo una vez y autoría; natal inicial no premio, otros cuerpos natales sí. Distribución exacta dentro intervalo pendiente. |
| ECO-14 | A | Abastecimiento ordinario: precio ECO-04, V Veltrio5/Astralio20; C independiente0,50..2 | Stock natal 10000/5000, procedural50–200%→5000–20000/2500–10000, ambos garantizados catálogo, finitos. Reserva en bodega y repostaje mismo precio/stock. |
| ECO-15 | A/P | Abastecimiento emergencia precio conjunto=min(500,ceil(Σ unidades_necesarias×valor_base_combustible)) | 40 Veltrio×5+20 Astralio×20=600→500 (ejemplo no prueba de ruta viable). Solo propio natal, directamente depósitos, sin M/márgenes/stock, mínima ruta viable. Se admiten fracciones, coste conjunto ceil con límite500; cantidad viable y repetibilidad pendientes. |
| ECO-16 | D | Libro monetario: saldo final=saldo previo+Σ líneas confirmadas; transferencia pura Σ variaciones=0; emisión/destrucción explícita | PvP pérdida 10000: −10000 derrotado,+10000 ganador; comisión 24: comprador−1234,vendedor+1210, sum−24. Saldo inicial 5000, sin duplicados. |
| ECO-17 | A/D | Repostaje comercial Qmax=min(max(0,floor(C−F)),stock,floor(saldo_disponible/precio_unitario)) | C100,F87,65,stock50,saldo100,precio6→12u,72cr,F99,65. Mismo stock/precio que reserva, unidades enteras, sin desperdicio. |
| ECO-18 | A/D | Trueque: O'_A=O_A−S_A+E_A; O'_B=O_B−S_B+E_B; ambas ocupaciones finales más otras reservas <= capacidad | Ambas llenas100, entregan/reciben30u→100 cada una, permitido; entradas desiguales que excedan capacidad rechazan todo. Evaluar ocupación no solo cantidad. |

Valores base de recursos (cr/u), referencias aprobadas: hierro10,cobre12,silicio14,aluminio35,titanio45,níquel40,cobalto120,litio140,plata160,oro450,platino550,iridio650,krysalita2000,asterita2500,umbracita4000; hidrógeno10,nitrógeno12,oxígeno35,metano40,helio130,argón150,neón500,xenón600,eterión2500,nihilium4000. Stock referencia por rareza común2000,poco común1000,raro400,muy raro100,excepcional20. Naves nuevas equipadas por clase: 50000/120000/180000/180000/300000/400000; estructuras referencia 28000/98000/158000/158000/278000/378000. No catálogo definitivo por modelo. Valores equipo I: escudo1500, depósito Veltrio1000,Astralio2000,extractor gas2000,mineral2000,pulso2000,hiper4000,almacenamiento3000,blindaje2500,arma2000; total22000. Comercio directo sin impuesto, confirmar revisiones iguales de ambas ofertas, reservas, capacidad final tras retirar propias aportaciones, mapas solo conocimiento permitido, no inventar precio fijo.

## 8. Combate

Fuente: [combate](../combat.md) y [T03.8](data-model/08-combat.md), donde se conservan cinco modelos Nul, niveles, lotes y recompensas. No usar antiguas fórmulas de ataques con intervalos independientes.

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| COM-01 | A | Iniciativa = mayor velocidad efectiva relativa al pulso referencia, igualdad exacta sorteo50/50 | vA1,0 vs vB1,2 gana B; agresor sin prioridad. Precisión de igualdad pendiente. |
| COM-02 | A/D | turno k a inicio+3k s; ronda=ceil(k/2); atacante alterna, máximo 40 turnos/20 rondas/120 s | k=1→3s, k=2→6s ronda1; k=40→120s ronda20. Derrota inmediata sin contraataque. Omitir turnos propios durante huida, no retrasar calendario. |
| COM-03 | A | absorción=min(S,A×fS); potencia_restante=max(0,A−absorción/fS); daño_bruto=restante×fC; daño_casco=min(H,max(1,daño_bruto×(1−B))) si restante>0, si no 0; S'=S−absorción, H'=H−daño_casco | Ataque A120, rápida fS1,2 fC0,9, S72, H500, B0,25→absorbe72, restante60, bruto54, casco40,5, H459,5 antes de redondeo. S144→absorbe144, restante0, daño casco0. Sin críticos/fallos, B máx0,75. Redondeo definitivo pendiente. |
| COM-04 | A | t_huida=clamp(20/v,10,40) s, v pulso relativo positivo; Veltrio coste=0,05×capacidad depósito básico I ajustado eficiencia efectiva | v=0,25→40s, v=1→20s, v=3→10s; coste exacto con catálogo pendiente, no depósito instalado. Reservar, consumir solo éxito; no desplazamiento automático. Cancelación manual suprime reactivación automática durante combate. Coincidencia exacta de dos huidas tras impacto si ambos vivos: mutual_flee, ambos consumen y reciben protección. |
| COM-05 | A | Protección tras PvP: fin+120s para ambos; bloqueo pareja fin+1800s; propia huida protección Nul y PvP120s | 10:00 fin→10:02 protección,10:30 pareja; agresión voluntaria revoca protección general, no el cooldown de pareja. |
| COM-06 | A | Nul alerta entrada/reconexión elegible+300s, victoria+1800s reparación, huida/empate+300s alerta, derrota rescate+3600s | Cada personaje independiente. Reentrada/reconexión reinicia alerta incluso reparación, no combate iniciado; llegada offline alerta al reconectar. Vencido en tránsito espera llegada, no plazo extra. Protección huida concurrente. |
| COM-07 | A | PvP al iniciar: Δ atacada−10, aliada−5, enemiga+5, neutral0, clamp ECO-02; defensor0 | Humano ataca Aqualis: −10 Aqualis,−5 Varkhan,+5 Humanos. Solo 1 ganancia positiva por pareja dirigida/24h y max10 por raza/24h, ventana móvil y uso autorizado/aplicado pendientes. Pérdidas siempre. |
| COM-08 | A | Perdida_cr=min(saldo_disponible,floor(V_base_nave_nueva_equipada×p/100)), p entero uniforme 10..50 | V=50000,p35→17500 teórico, disponible10000→10000 real, saldo18000→8000 reservados. PvP transferencia, derrota PvE destrucción. V fijado al inicio, saldo real al resolver. |
| COM-09 | A | Recompensa PvE victoria=valor_Nul×p/100, p entero uniforme10..50; redondeo definitivo si fracción | I10000→1000–5000, II25000→2500–12500, III50000→5000–25000, IV100000→10000–50000, V200000→20000–100000. No saldo enemigo; huida/empate 0. |
| COM-10 | A | Número mercancías perdidas=50% unidades comerciales; si N impar sortear floor/ceil 50/50 | N94→47, N95→47 o48. No volumen ni valor; carga misión excluida y destruida íntegra en derrota. Muestreo uniforme sin reemplazo, algoritmo agrupado equivalente (hipergeométrico) a verificar estadísticamente. |
| COM-11 | A/D | perdido+generado=recuperado+destruido; recuperación INV-03 | 25 unidades perdidas, espacio10→10 recuperadas,15 destruidas. PvE derrota destruye todas, PvP no genera, PvE victoria genera lotes. No almacén posterior. |
| COM-12 | A/D | Probabilidad de exclusivo Nul por lote excepcional=P(lote adicional)×2/5 | III15%×0,4=6%; IV35%×0,4=14%; V100%×0,4=40%. Antes de bodega. Cada lote un recurso uniforme entre 5, cantidad uniforme entera, principal antes de adicional. |
| COM-13 | A | Reparación f=puntos contratados/casco_max; B=0,10×valor_estructura×f; privada ceil(B×N), pública ceil(B×R×(1−M)×N); N=1,10 Nexari resto1; R taller0,80..1,20 | Estructura28000, casco10→100% f0,9→2520 base, Nexari2772; pública ejemplo R1,1 M0,05 Nexari: ceil(2520×1,1×0,95×1,1)=2897. No margen 1,20. |
| COM-14 | A | t_repar=max(60s,600s×f), no iniciar f=0 | 90%→540s (9min); 5%→60s. Reserva créditos, consumo al final, no reparación parcial por cancelación. |

Armas: equilibrada fS/fC=1/1; rápida1,20/0,90; pesada0,90/1,20. Ataque base por I–V 120/180/260/380/540. Escudo equilibrado500/750/1100/1600/2300; reforzado650/975/1430/2080/2990 (130%); rápido400/600/880/1280/1840 (80%). Regeneración por minuto respectivamente10/7/15% de máximo efectivo, espera60s; blindaje base15/25/35/45/55%, cap75%. No aplicar multiplicador variante dos veces. Reglas de impacto primero, derrota, huida, límite en simultaneidad; doble huida y protocolo tras cancelación pendientes. Todos efectos de resultado transaccionales, no distribuir botín ni aplicar pérdidas por huida/timeout. Récords/porcentajes en progresión. Rescate derrota NAV-07. Valores iniciales no validados por simulaciones completas; falta catálogo final de naves, motores y equipo.

## 9. Instalaciones, bases y generación

Fuente: [instalaciones](../installations.md), [T03.9](data-model/09-installations.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| INS-01 | A | Sorteo positivo por cuerpo sólido elegible p=0,10 convencional/natal adicional o 0,15 santuario; cantidad 1..5 con 60/25/10/4/1%; tipos 30/25/20/15/10 | Barajar candidatos, normalizar elegibles, máximo5 y no repetir tipo en sistema procedural. Natal 6 garantizadas +máximo3 adicionales, sin segundo mercado/bazar y no duplicar por cuerpo. Nul y gigantes p0. |
| INS-02 | D/E | P(sin instalación)=(1−p)^n; P(K=k)=C(n,k)p^k(1−p)^(n−k) | n6,p0,10→P0=0,531441 (53,1%), al menos una46,8559%. Teórico sorteos independientes antes de límites; K cuerpos positivos, no número de instalaciones. |
| INS-03 | A | Categoría taller I–V 50/25/15/8/2%; pesos componentes40/25/18/12/5 normalizados hasta máximo | TallerIII elegibles suma83: I48,19%, II30,12%, III21,69%; garantizar al menos un III, selección sin repetir productos. No representa marginal exacta tras garantía. |
| INS-04 | A | Astillero procedural selección fabricante afiliado70% y otros30%, clases iguales, santuario seis fabricantes iguales | 1–6 modelos,1–3 por modelo, sin reemplazo, redistribuir al agotar; natales seis propios. No convertir pesos en cuota exacta. |
| INS-05 | A | Plaza base libre=max(0,L−B−R) | L1, activas0,reserva1→0; desmantelada no cuenta. Preservar plazas legítimas ante cambio límite. |
| INS-06 | A/D | Inversión acumulada créditos=Σ precio_nivel; recursos por tipo=Σ requisitos; tiempo obras=Σ duración_nivel | I50000,175u,10min; II100000,400u,20min; III250000,975u,30min; acumulado400000cr,1550u,60min. Capacidad500/1500/3000; no incremento parcial. |
| INS-07 | E | Valor económico equivalente=Σ créditos+Σ(q×valor_base) | Materiales I3100, II15250, III92750, total111100; total511100. No cotización real, no devolución al desmantelar. |
| INS-08 | A/D | Tras ampliación capacidad=nivel_objetivo, ocupación=ocupación_previa−materiales_consumidos (si nada más cambia) | 475/500, reserva400, completar→75/1500, cancelar→475/500 y sin reserva. No doble consumo. |
| INS-09 | A | Informador adicional p=0,50 en centros procedurales, natal garantizado | NPC identidad fija, no sorteo por visita. Arquitectura santuario uniforme entre seis, NPC raza independiente, afiliación neutral. |

Requisitos completos en T03.9 y GDD. Desmantelamiento: solo presente/disponible, almacén vacío, sin reservas, confirmación, sin reembolso; no cálculo de producción ni mantenimiento. Repuestos/reparación COM-13/14, combustible emergencia ECO-15. 

## 10. Misiones, vestigios y progreso

Fuente: [NPC y misiones](../npcs-missions.md), [vestigios](../lore/fragments.md), [progresión](../progression.md), [logros](../achievement-catalog.md), [T03.10](data-model/10-missions-progression.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| MIS-01 | A/D | w'=w_categoría×m_afiliación×m_entorno; normalizar candidatos válidos | Humanos ×2 suministro y transporte, suma135: suministro50/135≈37,04%, transporte20/135≈14,81%, extracción20/135≈14,81%; entorno1 en ejemplo. Otras preferencias por subtipo y parámetros en T03.10. |
| MIS-02 | A | Pesos dificultad35/30/20/10/5; plazo=aceptación+duración 24/48/72/120/168h | Aceptada10 dic 12:00 nivelII→12 dic12:00. Objetivos cumplidos no congelan plazo; entrega antes, al vencer no. Cinco ofertas por centro/ciclo NAV-10, cinco ordinarias activas/ready. |
| MIS-03 | A | Plazas ordinarias libres=max(0,5−activas−ready) | 3 activas+1 ready→1 libre; iniciación y especiales recuperación fuera del límite. |
| MIS-04 | A/D | Progreso acumulativo mostrado=min(objetivo,Σ contribuciones elegibles únicas) | Extracción 38 después de aceptar, objetivo100 y previo50→88; reintento mismo event_key→88. Una acción puede contar en otras misiones. Suministro muestra disponibilidad actual, no acumula; requerir todas cantidades al entregar. |
| MIS-05 | A | Compensación suministro=floor(1,20×Σ(q_i×V_i)); premio total=base+compensación | 100 Titanio×45×1,20=5400, base2500→7900 cr. Fijar V/recompensa al aceptar, no precio real pagado, redondeo hacia abajo conjunto, una sola vez. |
| MIS-06 | A | Rep ordinaria inicial R=2d, d I–V; Δ contratante+R, aliada+R/2, enemiga−R/2, otras0; clamp ECO-02 | NivelIII +6/+3/−3, nivelV +10/+5/−5; neutral ninguna. Elegibilidad por E ECO-01: Hostil ninguna ordinaria, desfavorable I–II, neutral I–III, favorable I–IV, aliado I–V. Comprobar al aceptar, no bloquear entrega por hostilidad posterior. |
| MIS-07 | A | Asistencia especial económica 600s,500cr si saldo total<500; reconciliación600s,+10 personal directa,0cr, una por civilización hostil/ciclo | Resolver automáticamente éxito, cancelar0. Repetible económica sin límite diario; elegibilidad al iniciar y conservar premio contratado; reconciliación imputar ciclo de inicio, cancelar libera reserva; salvaguardas/recuperación real T13. Ordinaria tiene 5/10/20/30/45min y recompensas propias en T03.10. |
| MIS-08 | A | Ocho iniciación, premios 250+500+500+750+500+250+1500+750=5000 | Auto al cumplir sin caducidad/rep, fuera 5, hechos fuera de orden de presentación reconocibles, secuencia interna de compuestos. Un único premio por personaje/plantilla. Primera iniciación consulta real nave/instalaciones natales, no bootstrap. |
| LOR-01 | A | Sorteo p=0,01 por extracción válida completada; selección uniforme entre U vestigios activos no descubiertos (si U>0, probabilidad individual p/U) | U50→0,0002=0,02% de un vestigio específico en primera extracción; si U0, no hallazgo. Sin duplicados, no repetir sorteo por reintento. |
| LOR-02 | D/E | P(al menos uno tras n)=1−(1−p)^n; E(n para k éxitos)=k/p | p0,01 n100→63,397%, n300→95,096%; k50→5000 extracciones promedio. Hipótesis independientes, p constante, colección sin ampliación, no garantía. |
| PRO-01 | A/D | contador'=contador+cantidad efectiva; récord'=max(récord previo,valor actual) | Extracción38 suma38 recursos,+1 acción; max anterior40 no cambia. Sin doble incremento por reintento. Saldo max inicial5000 incl reservas, naves max1, sistemas visitados inicial1 natal, sin descubrimiento ni exploración realizada. |
| PRO-02 | A | VictoriasPct=0 si C=0, si no 100×V/C; C todos combates finalizados modalidad | 70 victorias,15 derrotas,10 huidas,5 sin vencedor →70%, no82,35%. Huida rival no victoria; mutual_flee suma solo huida propia a cada uno. Nul victorias por modelo, PvP agresor/defensor aparte. |
| PRO-03 | A/D | Progreso colección/logro simple=elementos válidos/objetivo, acotado visualmente [0,1]; condiciones AND v1 | 7840/10000=78,4%; 12/42=28,57%. Conjunto original fijo de 25 recursos,50 vestigios,5 Nul, no total dinámico. No representar puntos de reputación con barra. Logros permanentes y sin premio. |
| PRO-04 | A | Ranking competitivo posición_i=1+count(j con valor_j>valor_i), orden estable ID interno entre empates | Valores 100,90,90,80→1,2,2,4. Solo valores positivos, máximo100 filas incluso corte empate, exclusión inmediata sin recalcular/restaurar hueco hasta ciclo siguiente, reactivación próximo diario. Seis criterios simples, no combinación ni ranking riqueza/PvP. |

Los 42 umbrales de logros y condiciones aprobadas se conservan en [achievement-catalog.md](../achievement-catalog.md), fuente normativa de semillas. No introducir otros por deducción. En particular: EXP 1 salida natal/10 sistemas fuera natal/25 planetas/25 lunas/1 y10 descubrimientos de sistema; EXT 100/10000/100000 mineral,100/10000 gas,todos 25 recursos originales; ECO 1/100/500 ventas NPC,50000/250000/1000000 saldo máximo; COM 1/10/50/100 Nul,Extinction,5 modelos originales; PAT componente II+,V,otra nave individual comprada aunque mismo modelo inicial,5 naves simultáneas,primera base,hangar10; MIS 8 iniciación,1/10/50/100 ordinarias,una V; HIS 1/10/25/50 originales vestigios,otra raza Favorable/Aliado. Retroactividad con evidencia, no quitar por perder requisito, corrección auditada. Clasificaciones: sistemas descubiertos, planetas explorados, minerales, gases, Nul derrotados, ordinarias completadas. Privadas todas demás stats, historial últimos30/90 días visibles, no efecto de depuración sobre acumulados.

## 11. Social, comunicaciones y tiempo real

Fuente: [T03.11](data-model/11-social-communications.md), [social](../social.md), [arquitectura](architecture.md). A/D son reglas aprobadas o derivadas; E son estimaciones, no mediciones. UTC y fechas efectivas, validar expiración antes de actuar.

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| SOC-01 | A/D | V_c=min(V_REST,V_WS,V_sesión); válida si ahora<V_c y autenticada, no cerrada/revocada/suspendida y misma instancia | REST vence12:00:10, WS12:00:15, sesión13:00→vence12:00:10. NULL o instancia inválida no válida. Heartbeat y tolerancias T07. |
| SOC-02 | A | Conectado=OR de conexiones conjuntamente válidas | Tres conexiones, dos válidas; cerrar una mantiene presencia; perder última desconecta. No combinar transportes entre dispositivos. |
| SOC-03 | D | connected_until=max(V_c de conexiones válidas); NULL sin válidas | Vencen12:00:10 y12:00:30→12:00:30. Reconciliar transiciones intermedias y epoch, no confiar solo en agregado. |
| SOC-04 | D | Par canónico=(min(A,B),max(A,B)); A≠B | (9,3)→(3,9); no duplicar amistad/conversación. |
| SOC-05 | A/D | plazas=max(0,L−amistades activas), L=100 inicial; pendientes no cuentan | 99→1; ambos requieren plaza; límites salientes20/entrantes100 pendientes vigentes; expiradas no cuentan. |
| SOC-06 | A | vence=solicitud+7d; reenvío permitido desde rechazo+24h | 10dic12:00→17dic12:00; rechazo10dic13:00→11dic13:00. Configurable. Reconciliar en igualdad. |
| SOC-07 | A | bloqueados(A,B)=B(A→B) OR B(B→A) | Si solo A bloquea, ambos restringidos en mensajes/amistad/trade directo, no PvP/bazar. |
| SOC-08 | A/D | código original=concatenar 'S#', X entero, '#', Y entero; texto con nombre visible y código si distinto | (37,84)→S#37#84; (132,−87)→S#132#-87; (−3,0)→S#-3#0; Sol (S#0#0). «Estoy en el sistema Nueva Esperanza (S#37#84), planeta Aurora.» Luna/punto entrada según contexto; no duplicar código, sin cartografía, no automático en tránsito/rescate. |
| MSG-01 | A/D | no_leídos(p)=count(m conservados con seq>last_read_p y remitente≠p) | secuencia 1..8, cursor5, mensajes6..8 entrantes→3; propios no cuentan; caducados no cuentan. |
| MSG-02 | A/D | cursor'=max(cursor previo,cursor confirmado válido) | 25 y petición retrasada20→25; no confirmar más allá de mensajes realmente recibidos/última secuencia, T04. |
| MSG-03 | A/D | disponibles=max(0,L−count envíos exitosos en ventana (t−60s,t]), L=10 inicial | 10 recientes→0; al cumplir 60s el más antiguo sale de ventana→1. Serializar por remitente; reintentos no cuentan doble. Si no elegible 429, Retry-After. |
| MSG-04 | A/D | ciclo=NAV-10; disponibles=max(0,500−envíos exitosos ciclo); denuncias análogo L=5 | 499→1; 03:00 nuevo ciclo. Usar hora servidor, cambios reset controlados. |
| NOT-01 | D | no_leídas=count avisos destinatario con read_at NULL, vigentes/conservados | 4 avisos,1 leído→3; contador mensajes separado; marcar todas con corte opaco confirmado, serializar inserciones/asignación de ID y corte por destinatario; validar orden de commit T06. |
| RT-01 | A/D | snapshot aplica si r_recibida>r_local; delta exige siguiente revisión, si hueco resync | r16 saldo15000 después r15 saldo12000→mantener15000; duplicado16 ignorar; REST antiguo también. No comparar BIGINT por orden lexicográfico ni JS number. |
| RT-02 | D/E | consultas teóricas/día=86400/intervalo_s por consumidor con una consulta por ciclo | 5s→17280; 0,25s→345600; ambos worker y outbox a5s→34560 bajo mismo supuesto; reducción95%. No carga real ni incluye procesamiento. |
| RT-03 | E | espera media de detección≈intervalo/2 con llegada uniforme sin colas | 5s→2,5s, 250ms→125ms. No SLA; añadir ejecución/red/colas; ajustar para turnos 3s. |

## 12. Administración e integridad

Fuente: [T03.12](data-model/12-administration.md), [integridad](schema-integrity.md).

| ID | Estado | Cálculo / variables | Ejemplo y restricciones |
|---|---|---|---|
| ADM-01 | A/D | temporal vigente si starts_at≤t<expires_at y no levantada; permanente sin fin y no levantada; medidas correctivas dejan de aplicar al cumplir | 72h ejemplo: 71h59m vigente, 72h no; levantamiento temprano termina vigencia; warning no restringe. Duración real decisión admin. |
| ADM-02 | A/D | restricciones resultantes=unión de restricciones de sanciones vigentes | Social + suspensión→no acceso; levantar social no levanta suspensión. No revivir tokens. |
| ADM-03 | A/D | saldo'=saldo+delta_compensación, validar invariantes y registrar nuevo movimiento | 12000−1500−1500+1500=10500; no borrar cobro ni confundir devolución con ingreso legítimo de progreso. |
| ADM-04 | A/D | moneda final=moneda inicial+emitida−retirada; transferencias neto0, reservas no retiran propiedad | 8,4M+0,8M−0,5M=8,7M. Incluir dotaciones y compensaciones según tipo de emisión/retirada, no contar transferencia doble; observación y periodo coherentes. |
| ADM-05 | D | instancia activa si t<heartbeat_expires_at y stopped_at NULL | Vence12:00:10: a12:00:09 válida, a12:00:10 no. No garantiza salud de todos subsistemas. |
| ADM-06 | D | retraso_ms=max(0,t_procesado−t_previsto) en ms | 18:30:02.350−18:30:00.000=2350 ms; conservar fecha efectiva por separado; no promediar p95 de horas para p95 global. |
| ADM-07 | D | category_key=COALESCE(category_id,0), difficulty_key=COALESCE(difficulty_id,0) | NULL, NULL→0,0 técnico; UNIQUE por jugador/tipo/dimensiones; no fila catálogo0. Unicidad condicional administrador=CASE role=administrator THEN1 ELSE NULL; estados activos similares. |
| ADM-08 | A/D | versión publicada siguiente=anterior+1 bajo bloqueo y revalidación; revisión entidad creciente en transacción | v7→v8; otro publicador basado en v7 debe revisar. No confundir revisión, id versión ni versión de software. |
| ADM-09 | A/D | Precio medio ponderado = Σ importes / Σ cantidades | Compras 10×50 + 100×40 + 20×45: 5400/130=41,53846… cr/u; separar compra/venta NPC, bruto/neto bazar, no trueque mixto. |
| ADM-10 | A/D | Tasa porcentual = 100×N resultado/N elegibles | 48 victorias/100 participaciones resueltas =48%; decisivos otra métrica, no doble contar combate PvP global. |
| ADM-11 | A/D | Rendimiento por hora efectiva = 3600×Σ cantidades/Σ duraciones en segundos | 40u/120s =1200u/h de extracción, no hora real de juego. |
| ADM-12 | A/D | Concentración monetaria =100×moneda grupo/moneda total | Top10%: ceil(0,10×población), ordenar saldo descendente y desempate estable por id; población explícita. |

## 13. Matriz de implementación y validación posterior

- T05: UNI-01..08, RES-01/03/04, INS-01..04/09, generación MIS-01/02; pruebas de distribución, restricciones, reproducibilidad y casos sin candidatos; verificar catálogos y pesos completos.
- T06: NAV, SHIP, RES/INV, ECO, COM, INS-05..08, MIS/PRO; reloj falso, RNG controlado, exactitud/overflow/redondeos, colisiones de eventos, operaciones y reservas atómicas, reconciliación antes de actuar, no duplicar efectos por reintentos. Probar límites 0, máximos, equality, timestamps exactos, cambios admin y casos de error.
- T04/T07/T08/T09: DTO tipados y sin datos privados/ocultos, indicaciones de unidades, visualización no autoritativa, sincronizar hora y revisión, no enviar sorteo, puntos diplomáticos ni equipo adversario. Ejemplos interactivos previos se conservan como vectores/reglas, no código UI obligatorio.
- T13: contrastar fórmulas mediante casos nominales, límites, propiedad y distribución; simulaciones reproducibles y métricas de equilibrio. Las cifras de widgets administrativos/maquetas no son resultados de pruebas. Registrar versión reglas, seed, inputs, outputs, redondeos y entorno. Recuperar parámetros pendientes del bloque16 antes de sembrar catálogos definitivos.

Pendientes transversales: orden de multiplicadores exacto, precisión de dinero/combustible/daños/geometría, redondeos de tiempos/consumos/recompensas, aleatoriedad y fallback de generación, autonomía de recuperación, cambios administrativos sobre compromisos, consistencia de estadísticas tras correcciones auditadas, orden causal de reset, ataques y expiraciones, retención y seguridad. No implementar por analogía ni convertir una estimación en una decisión de balance. Este catálogo consolida los cálculos identificados hasta T04.5.9; se ampliará y contrastará en bloques posteriores. No se afirma que se hayan recuperado íntegramente los datos numéricos de las partes funcionales no consolidadas.

## Precisiones v0.9.0 sin nuevas fórmulas

MSG-01/02/03/04 ya cubrían contador entrante, cursor monotónico y frecuencia diaria/móvil; no duplicar identificadores. NOT-01 corte seguro pendiente de prueba. PRO-01: viaje completado +1, conexiones +N, distancia suma de pasos y récord máximo paso; natal conocido no instalación localizada, mutual_flee según PRO-02; NPC operación efectiva una vez, ingreso bazar neto. Catálogos de logros y ocho iniciación cotejados con originales en diseño; no inferir requisitos de maquetas. MIS-05/07/08 precisadas, no nuevas semillas. Nombre público 6–32 después de trim exterior, sin emoji, espacios interiores permitidos, unicidad normalizada case insensitive; T11 exactitud Unicode. Longitud de mensajes y detalles denuncia 1000 puntos de código (no bytes ni UTF16). 115 IDs anteriores conservados.

## Precisión v0.10.0

ECO-08 conserva ID y redondeo, tasa porcentual exacta del lote (`bazaar_listings.commission_rate`, inicial2%), no tasa vigente al vender. Ejemplo: lote anterior al 2% vendido por 10000 → 200 comisión y 9800 neto aunque nueva regla hipotética 3%; nuevo lote al 3% → 300 y 9700. Ningún nuevo valor aprobado. Simulaciones comparan motores con escenarios sintéticos, estimaciones de T04.6.3 no fórmulas normativas nuevas. Consolidación escudo al cambiar parámetros y transiciones casco/combustible T06, no cerrar algoritmo aquí.

## Precisiones v0.11.0

ADM-01/02: warning no restringe; medidas temporales vencen en instante exacto aunque mantenimiento tarde; rename_required termina al cumplir/levantar, revisión persistente solo por cambio real, combinar restricciones. ADM-03: validar saldo y reservas, no deuda/retirada parcial tácita ni compensación duplicada; PRO-01: no progreso artificial por compensaciones, restitución de hito con evidencia, recuperación original cuenta una vez. ADM-09–12 denominador cero→no disponible; exactitud decimal, conservar numeradores/denominadores, no media de medias/percentiles. Dato ausente no cero. ADM-05/06/08 vigentes para supervisión; vigencia comunicado por intervalo y retirada, sin ID nuevo. Pendientes instrumentación/cortes y garantías T06/T07/T12/T14.

## Precisiones T05.1–T05.3 (v0.13.0, recuperación)

[Capítulo T05](universe-generation.md) concreta UNI-01/02/08: distancia cuadrada, separación y rango inclusivo, regiones floor(x/32), floor(y/32), 2516 desplazamientos del anillo entero; circuito y corredores protegidos, restricciones de grado. SOC-08 usa S#X#Y, incluido signo negativo. Sorteos HMAC-SHA256 versionados, uint32 big-endian, descarte sin sesgo y pesos enteros ordenados. Se conservan 119 IDs anteriores; no asignar IDs de fórmulas nuevos sin recuperar el catálogo. Las fórmulas detalladas de corredores, prueba de expansión y vectores RNG están pendientes.

## Precisiones de cálculo T05.4–T05.6C (v0.14.0)

Se conservan los 119 IDs existentes; las siguientes extensiones se registran bajo sus familias de reglas, sin nuevos identificadores hasta consolidación del catálogo T05. Fuentes: [T05.4/A](universe-generation/04-stellar-content.md), [T05.5](universe-generation/05-affiliation.md), [T05.6](universe-generation/06-playable-content.md), [T05.6B](universe-generation/06b-resource-compatibilities.md), [T05.6C](universe-generation/06c-atmospheres.md).

| Familia | Precisión aprobada | Ejemplo |
|---|---|---|
| UNI-03/06 | Peso tipo planeta=base×zona×perfil; luna=base sólida×zona padre×factor padre; normalizar candidatos viables | Terrestre zona templada base 4×3=12 antes de otros factores |
| UNI-04/05 | Perfiles estelares, radios y categorías; gigante lunar pesos 15/20/20/20/15/10, media 2,30 | 0–5 lunas, sólidos media 1,28 |
| UNI-06 | g=(radio km/6371)×densidad relativa, cuatro decimales; temperatura=min+(max−min)×(u1+u2)/2 | Tierra 6371, densidad 1 → 1 g |
| UNI-07 | r1=min permitido+U(0;0,40); r siguiente=1,20r+U(0,25;0,80). Lunar intervalo min/max y segmentos con margen 20%; ver A | r=1, U=0,5 →1,70 UA |
| UNI-07 | Pp=clamp(240+120r,300,1800); Pl=clamp(150+6000r,180,600); fase y sentido A; módulo período | r=3 UA→600 s; luna 0,015 UA→240 s |
| UNI-08 | Entrada x=−max(1,3R_estelar,Rmax+0,50), y=0; Rmax incluye lunas | Rmax 4,2 UA → −4,7 UA si radio estelar no domina |
| UNI-08 | Influencia 1/(d+60)^2, normalizar; tipo por tramos dmin, protección vecino natal traslada peso Nul a ordinario | ≤60 al 90/8/2; vecino 92/8/0 |
| RES-01 | Tamaño <2500/2500–10000/>10000 km y floor(base×abundancia×tamaño) una vez | 2000×2×1,5=6000 |
| RES-01/UNI-03 | Rareza primero y candidato ponderado sin reemplazo, renormalizar | Cobalto volcánico primer sorteo 0,15×4/7≈8,57% |
| UNI-06/RES-01 | Composición: 1000000 unidades; mínimo 100 secundario; reparto proporcional con mayores restos y desempate canónico; garantizar suficientes candidatos extraíbles | Suma exacta 100,0000%; presión 0 sin atmósfera |
| INS-01/03/04 | Fisher-Yates determinista, garantía taller categoría máxima primero, astillero grupo/fabricante/clase/modelo | Sin repetir tipos/modelos; límites existentes |

Pruebas matemáticas del paquete en [validación](universe-generation/checkpoint-validation.md); no producción ni balance definitivo. Discretización exacta, RNG histórico, parámetros D/E y pendientes anteriores se mantienen.

## Precisión técnica T05.6D–E (v0.15.0)

Conservar 119 IDs previos. RES-01: abundancias 10/20/40/20/10, esperanza previa a floor 1,025; esterilidad por categoría 1–5%. ECO/INS: stock floor(referencia×multiplicador uniforme 0,5000–2,0000), coeficientes cuatro decimales; catálogos manuales natales. UNI-07/08: períodos y entrada de los seis sistemas recalculados. [D](universe-generation/06d-abundance-distribution.md) · [E](universe-generation/06e-homeworlds.md). No nuevos IDs.

## Precisión técnica T05.7–8 (v0.16.0)

UNI/NAV: [topología](universe-generation/validation/topology/README.md) y [RNG/precisión](universe-generation/validation/rng/README.md) fijan reconstrucción, cuantización y pesos. ECO-13: sorteo entero uniforme inclusivo por ámbito, fecha efectiva/ID, correlación única; NAV-10 ciclo efectivo UTC; ECO-15 déficit mínimo y cap500, garantía pendiente. [T05.7](universe-generation/07-materialization.md) · [T05.8](universe-generation/08-validation.md). Conservar 119 IDs; no convertir hipótesis de cantidad/consumo en parámetros definitivos.

## Precisión técnica T06.1–5 (v0.17.0)

[T06.1](action-engine/01-clock.md): duración ms=ceil(segundos×1000), mínimo técnico1000ms en acciones temporales, límites específicos más restrictivos; fecha UTC truncada a ms, vencimiento inclusivo; ciclo UTC fecha(t−3h). [T06.4](action-engine/04-transactions-causality.md): reset precede extracción en empate, finalizar precede cancelación/ataque ordinario en empate. [T06.5](action-engine/05-claims-idempotency.md): backoff técnico 1/2/4/8/16s, cap60, cinco adicionales por paso; RNG privado de acontecimientos pendiente de contrato. No añadir nuevos identificadores ni modificar prestaciones.

## Precisión técnica T06.6–7C (v0.18.0)

COM-01–06: [T06.7B](action-engine/07b-combat-turns.md) y [T06.7A](action-engine/07a-combat-start.md) fijan cuantización iniciativa 9 decimales y daños 6 (mitad arriba, sin redondeo intermedio), huida ceil ms y combustible ceil microunidades, turno a t0+3000*k, precedencia impacto/derrota/huida/límite/auto/manual. COM-07 ventana móvil24h, límite por ganancia autorizada. COM-08–12 e INV-03: [T06.7C](action-engine/07c-combat-outcomes.md) fija floor recompensa monetaria y selección agrupada exacta sin reemplazo, reparto por orden, principal Nul antes de adicional. [T06.6](action-engine/06-reservations.md) precisa capacidad neta/reservas y cantidad de extracción. No nuevos IDs de fórmula. Catálogo final pendiente.

## Precisión técnica T06.8–10 (v0.19.0)

[T06.8–10](action-engine.md): ciclo 03 UTC y precedencias, trade expiry, regen escudo por tramos, reintentos y RNG privado v1 con rechazo no sesgado. Sin nuevos identificadores numerados; conservar los 119 anteriores y RNG procedural T05.


## Consolidación R01.1–3 y T13 — v0.38.0

Conservar 119 IDs históricos y etiquetas; esta precisión prevalece para los puntos expresamente cerrados. No asignar ID nuevo ni eliminar históricos. Auditoría unificada fila por fila R01.9, no considerar todos los P originales aún pendientes.

| ID | Precisión vigente R01 |
|---|---|
| SHIP-01/02 | [Perfiles y modificadores](../consolidation/01-ships-races.md), [catálogo](../consolidation/02-components.md); componente × modelo × raza, no doble clase/fabricante; diez huecos. |
| INV-07 y capacidad | Módulos 100/200/350/550/800, floor después de modelo y raza; depósitos independientes. |
| NAV-01/02/03/04 | [R01.3](../consolidation/03-navigation-recovery.md): distancias 9 decimales, conexión mitad arriba, sumar enlaces de una acción, duración ceil ms mín1000, combustible ceil micro mín1. Prestaciones 9 decimales; no redondeo prematuro; trigonometry/tolerancia T13. |
| NAV-05 | Exploración 100 km/s, clamp 5–180 s, gratis, no modificadores. |
| NAV-06 | Solar <10 %, 600 s, 10 % capacidad, limitado hueco, 12/20/32/48/70 u. |
| NAV-07 | Rescate ordinario gratis 3600s, no cancelable, tránsito protegido, conserva bienes sin reparar/repostar, elegibilidad acotada; derrota sin cambios. |
| COM-01/04 | Referencia velocidad0,20/consumo1,50/depósito120; relativa v/0,20; huida ceil(clamp(20/vrel,10,40)×1000) ms y ceil(6×consumoEfectivo/1,50×1e6) micro. |
| ECO-09/10 y estructura | Precios equipados y estructura inicial fijados, versionado económico R01.4. |
| ECO-15 | Déficit mínimo de ruta local/interestelar, precio min500 ceil(5QV+20QA), sin stock/diplomacia, directo depósitos; detalle y riesgos R01.3, R01.4/6. |
| RES-03 | Multiplicadores de extractor/modelo/raza definidos; sorteo, mínimo y redondeo exactos pendientes R01.4. |

[T13.3 propuesta](testing/03-unit-calculation-tests.md) preserva 16 UNIT candidatos; [validación matemática](../consolidation/validation/README.md) no equivale a prueba del motor.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

Vigencia complementaria a los 119 IDs originales; no crear IDs nuevos ni editar el histórico antes de R01.9. Ver [R01.4](../consolidation/04-economy-extraction.md), [R01.5](../consolidation/05-procedural-generation.md), [R01.6](../consolidation/06-engine-consistency.md).

| Familia/regla | Precisión aprobada |
|---|---|
| RES-03 | Uniforme entera inclusiva; max(1,floor(q×E×N×R)), min natural disponible y capacidad libre al final, resultado0 rechaza; fijar reserva al contratar, duración completa, no resorteo/filtración. |
| ECO-11 | Valor equipado=estructura+conjunto inicial de misma versión; cambio de precios de componentes no altera estructura salvo decisión expresa. |
| ECO compra/venta | Conservar ceil compra y floor venta; M ±15%, no arbitraje mismo coeficiente; distinto centro legítimo. |
| ECO-15/NAV-07 | Sólo alternativas demostrables bloquean especial/rescate; oportunidades remotas e ingresos futuros no veto absoluto. Déficit y precio R01.3, revalidación R01.6. |
| MIS | Uniforme recompensa entera en oferta; compensación suministro120% snapshot aceptar; asistencia ordinaria sustituye recompensa general, especial saldo total<500. |
| UNI | Plan conjunto de conexiones: 2516 desplazamientos, grados viables y preferencias, retroceso, orden numérico; RNG T05 intacto. |
| ADM/RT/transversal | Seis políticas de publicación, no reescribir contratos; jerarquía14 niveles, causalidad, idempotencia y claves lógicas; ver registro, no duplicar fórmulas. |

Referencias nuevas separadas [validación](../consolidation/validation/r01-4-6/README.md). R01.9 auditará cada fila/estado A/D/P frente a precisiones posteriores; no declarar todos los pendientes históricos resueltos.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

El [registro vigente único](calculation-rules-current.md) contiene las 119 entradas reconstruidas desde las filas históricas y sus precisiones aprobadas. Este documento conserva íntegramente el historial (119 IDs originales y ampliaciones; las etiquetas P anteriores no son estado vigente). Consultar [auditoría](../consolidation/12-final-audit.md) y [T13](testing.md). Ningún identificador nuevo. No confundir definición y prueba.
