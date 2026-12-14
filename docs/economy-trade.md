# Bloque 08 — Economía y comercio

**Estado:** cerrado conceptualmente · GDD v0.27.0 · 7 de diciembre de 2026.

[Índice](README.md) · [GDD](void-universe-gdd.md) · [Recursos](resources.md) · [Inventarios](inventory-storage.md) · [Naves](ships-equipment.md) · [Universo](universe.md)

Reglas y valores iniciales aprobados en las seis partes del bloque 08. Los parámetros económicos son configurables y revisables en pruebas; no constituyen un balance definitivo. No se inicia implementación.

## 1. Moneda, patrimonio y circulación

- Créditos: moneda única universal, propiedad del personaje, cantidades enteras no negativas, sin límite máximo como mecánica, sin ocupación de carga. Sin bancos, préstamos, deudas, intereses, monedas raciales ni moneda prémium en v1.
- Inicio: 5.000 créditos, multipropósito propia, diez componentes I comunes, ambos depósitos llenos, hangar nivel 1 con 200 unidades, inventarios de carga y almacén vacíos, sistema natal conocido y planeta natal explorado.
- Extracción, comercio, exploración y combate son estilos de juego combinables, no profesiones seleccionables. Se puede vivir exclusivamente del comercio.
- Generan créditos las ventas a NPC (recursos, componentes, naves), recompensas de primer descubrimiento, misiones y posibles recompensas de combate. Retiran créditos las compras a NPC, ampliaciones, reparación, combustible, transporte y comisión del bazar. Comercio directo entre jugadores conserva el total de créditos. No hay costes periódicos obligatorios ni mantenimiento durante desconexión.

## 2. Mercados NPC y reseteo

Cada instalación comercial posee un inventario base persistente y otro actual compartido. Las compras reducen existencias; las ventas las aumentan, incluso para artículos no habituales. El reseteo nocturno sustituye íntegramente el inventario actual por el base, eliminando los excedentes y los artículos no habituales, sin cambiar coeficientes comerciales. No acumula sobrantes. Precios fijos frente a stock y transacciones en v1 (pueden variar por relación personal y ajustes administrativos). Inventario NPC sin límite de capacidad ni presupuesto de compra; el límite de oferta viene de las existencias reales. Los centros comerciales compran cualquiera de los 25 recursos, aunque no los vendan habitualmente. Nul no son comerciantes. Horario exacto, atomicidad del reset y operaciones concurrentes pendientes de diseño técnico.

## 3. Valor base de recursos naturales

| Rareza | Mineral | Créditos/u | Gas | Créditos/u |
|---|---|---:|---|---:|
| Común | Hierro | 10 | Hidrógeno | 10 |
| Común | Cobre | 12 | Nitrógeno | 12 |
| Común | Silicio | 14 | — | — |
| Poco común | Aluminio | 35 | Oxígeno | 35 |
| Poco común | Titanio | 45 | Metano | 40 |
| Poco común | Níquel | 40 | — | — |
| Raro | Cobalto | 120 | Helio | 130 |
| Raro | Litio | 140 | Argón | 150 |
| Raro | Plata | 160 | — | — |
| Muy raro | Oro | 450 | Neón | 500 |
| Muy raro | Platino | 550 | Xenón | 600 |
| Muy raro | Iridio | 650 | — | — |
| Excepcional | Krysalita | 2.000 | Eterión | 2.500 |
| Excepcional | Asterita | 2.500 | Nihilium | 4.000 |
| Excepcional | Umbracita | 4.000 | — | — |

Umbracita y Nihilium solo se extraen en Nul (también posible botín de combate Nul) y nunca se generan en inventarios base NPC. Sí pueden venderse a NPC, recomprarse durante el ciclo y comerciarse entre jugadores. El reset elimina existencias remanentes de ambos. Su valor más alto compensa el riesgo.

## 4. Generación de centros comerciales

Al generar la instalación se fijan su afiliación, catálogo base de 1–8 recursos diferentes, cantidades base y coeficientes individuales de TODOS los recursos (incluidos no habituales). Se seleccionan según rareza y disponibilidad del recurso: peso ×4 si existe en el propio cuerpo, ×2 si existe en otro cuerpo del sistema, ×1 si no existe en el sistema; categorías excluyentes, no acumulativas. Se excluyen los dos exclusivos Nul de la selección base. Los pesos de rareza del bloque 06 son referencia para el algoritmo; detalles de normalización y distribución exacta pendientes.

| Rareza | Cantidad de referencia | Intervalo base (×0,50 a ×2,00) |
|---|---:|---:|
| Común | 2.000 | 1.000–4.000 |
| Poco común | 1.000 | 500–2.000 |
| Raro | 400 | 200–800 |
| Muy raro | 100 | 50–200 |
| Excepcional | 20 | 10–40 |

El multiplicador se sortea al generar el comerciante y la cantidad resultante queda fija como stock base. No se resortea de noche.

| Disponibilidad | Intervalo de coeficiente comercial |
|---|---|
| Cuerpo propio | 0,50–1,20 |
| Otro cuerpo del sistema | 0,70–1,60 |
| Fuera del sistema | 1,00–2,00 |

Los intervalos se solapan deliberadamente; no todos los mercados serán rentables. Precios independientes por instalación. No se obliga a vender un recurso local ni se impide vender uno no local (excepto exclusivos Nul en base).

## 5. Precios y diplomacia

Sea V el valor base unitario y C el coeficiente del comerciante. Precio de compra del jugador = redondeo hacia arriba de V × C × 1,20 × (1 − M). Precio de venta del jugador = redondeo hacia abajo de V × C × 0,80 × (1 + M). M es el modificador aditivo diplomático y racial. Cantidades monetarias finales enteras; implementar aritmética exacta para no introducir errores de coma flotante.

Reputación personal independiente por cada una de las seis civilizaciones: −100 a +100, inicialmente 0 en todas. Afinidad histórica: propia +20, aliada +20, neutral 0, enemiga −20. Relación efectiva E = limitar(reputación personal + afinidad, −100, +100).

| E | Denominación | Acceso comercial |
|---|---|---|
| −100 a −60 | Hostil | Denegado |
| −59 a −21 | Desfavorable | Permitido |
| −20 a +20 | Neutral | Permitido |
| +21 a +59 | Favorable | Permitido |
| +60 a +100 | Aliado | Permitido |

Modificador diplomático E/100 × 0,10. Modificador racial independiente: Humanos +0,05, Varkhan −0,05, resto 0. M entre −0,15 y +0,15. En santuarios los mercados neutrales no aplican afinidad, reputación ni bloqueo diplomático; el modificador racial propio se mantiene. Incluso con máximo beneficio combinado compra al 102 % y vende al 92 % del valor comercial antes del redondeo, evitando arbitraje inmediato en un mismo mercader, incluso entre jugadores con distinto trato.

- Pantalla Diplomacia: seis emblemas oficiales, afinidad histórica, denominación de relación efectiva y acceso comercial; no mostrar puntos exactos ni barras que los revelen. Nul: hostilidad permanente, sin reputación negociable. Notificar cambios de denominación y consecuencias relevantes. La compra/venta ordinaria no modifica reputación. Misiones y encargos aplican las cuantías y reglas cruzadas del [bloque 10](npcs-missions.md); combate definido en [bloque 11](combat.md). Comercio entre jugadores sin restricciones diplomáticas.

## 6. Combustible y abastecimiento

| Combustible | Valor base por unidad | Stock base de referencia |
|---|---:|---:|
| Veltrio (pulso) | 5 | 10.000 |
| Astralio (hipermotor) | 20 | 5.000 |

Centros de abastecimiento: coeficientes independientes 0,50–2,00, mismo margen, modificadores y redondeos, existencias compartidas y reseteo nocturno completo. Repostar directamente al depósito o comprar reservas para la carga cuesta lo mismo por unidad y consume el mismo stock. T04.5.4: repostaje ordinario en unidades enteras completas, sin desperdicio; ECO-17. Se compran a jugadores reservas de carga, nunca combustible de depósitos. Ambos combustibles garantizados en inventario base de los seis centros natales, no stock ilimitado ordinario. Bloque 12 aprueba ambos combustibles en todos los centros, 50–200 % de cantidades de referencia en procedurales. No hay fabricación ni extracción de estos combustibles. Revisar valores con consumo y capacidad de motores/depósitos.

## 7. Comercio directo entre jugadores

- Ambos conectados y físicamente en la misma ubicación (planeta, luna o punto de entrada de sistema); no durante viajes ni combate. No requiere instalación. Se cancela negociación si alguien se desconecta, se marcha o inicia una acción principal incompatible. T04.5.4: caduca tras 5 min de inactividad comercial válida, configurable; GET/heartbeat no renuevan. Versión de oferta y revisión de estado separadas.
- Pueden intercambiar minerales, gases, reservas de combustible, componentes sin instalar, créditos y copia de cartografía. No naves, componentes instalados, combustible en depósitos, vestigios, reputación, hangar o derechos de descubrimiento. Mercancías físicas solo de la carga de las naves activas, nunca del almacén remoto.
- Oferta bilateral libre: compraventa, trueque, mezcla, donación; no impuestos/comisiones ni restricciones por raza o reputación. Ambos aceptan exactamente la misma versión; cualquier cambio invalida ambas aceptaciones. Servidor valida saldos, existencias, capacidad resultante de ambas naves, ubicación, conexión y acciones; transacción indivisible o rechazo íntegro. Historial de ambos y administración.

## 8. Cartografía transferible (sustituye reglas anteriores de bloques 02/03)

Se comparte una copia completa del conocimiento cartográfico de sistemas y conexiones, nombres, coordenadas y distancias, afiliación y clasificación (santuario/Nul) si conocidas. No se comparten estrellas, planetas, lunas, recursos, instalaciones, comerciantes, precios ni estado de exploración personal. El receptor fusiona conocimiento sin perder el suyo; deberá llegar y explorar individualmente los cuerpos. El vendedor conserva el mapa; no hay sincronización futura ni transferencia de autoría, derechos de renombrado, recompensas o condición de visitado. Antes de aceptar mostrar número de sistemas y conexiones nuevos sin revelar su contenido; se elimina la anterior propuesta de mostrar planetas/lunas nuevos. Los datos económicos personales de comerciantes visitados pueden consultarse posteriormente: inventario base y precios de referencia, no stock actual remoto; no se transfieren. Cartografía solo en comercio directo, no bazar. No ocupa espacio.

## 9. Bazar universal (incluido en v1)

Sexta instalación exclusiva de los seis planetas natales: Tierra, Nexum, Varkara, Neridia, Elyria, Krysal. Un único mercado universal compartido, acceso presencial desde el propio planeta natal. La entrega a través del bazar es excepción al transporte físico habitual. Sin restricciones diplomáticas. Venta asíncrona incluso si el vendedor/comprador está desconectado; no afectada por reseteo NPC.

- Publicar únicamente mercancías de nave activa: minerales, gases, combustible de reserva, componentes sin instalar. No cartografía ni trueques. Un tipo de mercancía por lote, cantidad entera positiva, venta íntegra del lote sin compras parciales. Precio de salida y compra directa enteros positivos, segundo estrictamente superior al primero. Ambos libres. Al publicar se retira inmediatamente la mercancía y queda en custodia.
- Pujas iguales o superiores a salida e inferiores a compra directa; no se exige superar la mayor puja. Una puja activa por jugador y publicación, modificable/retirable antes de venta. Se retienen los créditos inmediatamente; devolución íntegra al retirar, perder puja, cancelar o caducar. El vendedor elige cualquier puja, no necesariamente la mayor. Compra directa liquida automáticamente aun desconectado el vendedor. No se vende al mejor postor automáticamente al caducar.
- Duración inicial uniforme 72 horas reales, configurable (T04.5.4). Cancelación por vendedor o expiración devuelve el lote a recogidas pendientes y libera pujas. Mercancías compradas o devueltas quedan pendientes de recogida; no se destruyen por tiempo. Créditos de venta abonados automáticamente al saldo. Recogida presencial en planeta natal, en nave activa con espacio; se permiten cantidades parciales respetando indivisibilidad de componentes. No se deposita directamente en almacén.
- Límite conjunto inicial de diez lotes por jugador: publicaciones activas + pujas activas + lotes pendientes de recogida. Reservar plaza antes de compra/puja/publicación y sustituir plaza por recogida al liquidar o devolver; detalles concurrentes pendientes. Sin acceso remoto a realizar operaciones del bazar; notificaciones de resultados pueden recibirse fuera.
- Comisión inicial del 2 % del precio final redondeada hacia abajo, deducida del abono al vendedor. El porcentaje se fija al crear la publicación y permanece inmutable; cambios de equilibrio afectan únicamente a nuevas publicaciones (T04.6.4, ECO-08). Publicación, pujas, cancelación y recogida gratuitas. Custodia, devolución, expiración, venta y entrega deben ser atómicas, idempotentes, registradas y sin duplicación ni doble gasto. El bazar no es un almacén adicional ilimitado.

## 10. Naves y astilleros

| Clase | Valor base nave nueva equipada | Estructura (sin 22.000 de equipamiento I) | Transporte (fuera natal) |
|---|---:|---:|---:|
| Multipropósito | 50.000 | 28.000 | 1.500 |
| Exploración | 120.000 | 98.000 | 3.600 |
| Minería | 180.000 | 158.000 | 5.400 |
| Recolección de gases | 180.000 | 158.000 | 5.400 |
| Transporte | 300.000 | 278.000 | 9.000 |
| Combate | 400.000 | 378.000 | 12.000 |

Multipropósitos iniciales equivalentes y mismo valor base; otros modelos pueden variar ligeramente con prestaciones. Astilleros: 1–6 modelos distintos, preferencia fabricante de la civilización del sistema, posibles otros fabricantes, 1–3 ejemplares por modelo en stock base, los seis modelos propios garantizados en el astillero natal. Existencias compartidas finitas, reseteo nocturno completo; coeficientes por modelo 0,80–1,20. Compra con margen y modificadores comerciales; no se generan naves Nul adquiribles. Cada nueva lleva diez componentes I y depósitos llenos. Precio de transporte instantáneo = ceil(3 % del valor base del modelo adquirido), mínimo 1.000, gratuito si compra en planeta natal propio, independiente de distancia, reputación y raza. Se mantienen condiciones de compra, venta, cambio de nave y recuperación de carga de bloques 05/07.

Reventa desde taller: 50 % de (valor estructura × proporción de integridad actual del casco + suma del valor base de todos los componentes instalados), con modificadores comerciales. Combustible restante se entrega pero no añade valor. Naves usadas vendidas desaparecen y no se incorporan a stock de astillero. ECO-10/T04.5.4: precio=floor(V×C×(1+M)), V ya incluye 50 %, sin segundo margen 0,80. Verificar equilibrio y prevención de arbitrajes en simulaciones.

## 11. Componentes y talleres

| Tipo | Valor base I |
|---|---:|
| Generador de escudo | 1.500 |
| Depósito Veltrio | 1.000 |
| Depósito Astralio | 2.000 |
| Extractor gaseoso | 2.000 |
| Extractor mineral | 2.000 |
| Motor de pulso | 2.000 |
| Hipermotor | 4.000 |
| Almacenamiento | 3.000 |
| Blindaje | 2.500 |
| Armamento | 2.000 |
| Total | 22.000 |

Multiplicadores I–V: ×1, ×3, ×8, ×20, ×50. Variantes de mismo tipo y categoría inicialmente al mismo valor base, revisable por prestaciones. Talleres coeficientes 0,80–1,20 y mismos márgenes comerciales que recursos. Componentes vendidos por jugadores pasan al stock actual incluso si no habituales y el reset nocturno restaura exclusivamente el inventario base. La categoría limita solo catálogo base; se revenden componentes de cualquier categoría comprados a jugadores. Categoría natal I y cantidades aprobadas en bloque 12. No deterioro ni daño de componentes.

## 12. Reparaciones y descubrimientos

Reparación base del casco: 10 % del valor de estructura si se reparara el 100 % del casco, proporcional al daño reparado, sin incluir componentes. Aplicar modificadores raciales pertinentes (desventaja Nexari); cuantías concretas, duración, escudos, consecuencias de derrota y redondeo final en bloque 11.

| Primer descubrimiento global | Recompensa única |
|---|---|
| Sistema | 2.000–4.000 |
| Planeta | 500–1.000 |
| Luna | 200–500 |

Independiente de rareza de los recursos, solo primer descubridor/explorador global, sin recompensa por adquirir mapa. Se mantienen excepciones natales aprobadas. Distribución aleatoria concreta pendiente.

## 13. Recuperación económica

Rescate de emergencia de una hora al planeta natal sin combustible ni créditos (bloque 04). Encargo especial de asistencia económica en el propio planeta natal, disponible con saldo inferior a 500 créditos: una acción de 10 minutos, 500 créditos, sin combustible, recursos ni reputación, sin restricciones diplomáticas. Abastecimiento de emergencia natal para recuperar movilidad incluso agotado stock ordinario: directamente a depósitos, nunca mercancía ni posibilidad de extraerlo para venta, sin restricciones diplomáticas. Cantidad, tarifa, condiciones, repetibilidad y garantía de que un jugador con 500 créditos pueda salir (incluso si necesita ambos combustibles o reparaciones) deben resolverse con consumo, misiones y combate; no dar por cerrado ese detalle. Evitar explotación mediante donaciones/pujas sin bloquear la recuperación legítima.

## 14. Pendientes y siguiente bloque

Bloque 08 cerrado conceptualmente con parámetros iniciales aprobados. Quedan ajustes de balance, generación detallada de stocks y coeficientes, importes por modelo, definición de consumo, reparación, acceso a servicios no comerciales, condiciones de emergencia, reglas de concurrencia, seguridad y administración. No hay precios dinámicos por stock, mercado de naves usadas, refinado ni fabricación en v1. El bloque 09 queda fuera de alcance; el [bloque 10](npcs-missions.md) ya está cerrado conceptualmente y concreta estructura de NPC, encargos, recompensas y reputación. No iniciar código hasta completar diseño y planificación.

## 15. Integración con misiones (v0.27.0)

El bloque 10 define recompensas de encargos y compensación de suministro del 120 % del valor base, asistencia ordinaria con intervalos propios, ocho encargos de iniciación por 5.000 cr. en conjunto y reconciliación sin créditos. La carga especial de transporte no puede venderse ni intercambiarse ni ponerse en el bazar. La regeneración nocturna de ofertas personales de misiones no es reposición de inventario base y no afecta a encargos aceptados. Reputación por misiones al entregar; restricciones al aceptar, no al entregar. Véase [NPC y misiones](npcs-missions.md).

## 16. Integración de combate (v0.28.0)

[Bloque 11](combat.md) aprueba pérdida de créditos por toda derrota: min(saldo disponible excluyendo reservas, floor(precio base de nave nueva×porcentaje entero uniforme 10–50 %)). PvP transfiere íntegro al vencedor, no crea dinero; PvE derrota destruye créditos y victoria genera 10–50 % de valor de referencia Nul I–V (10.000/25.000/50.000/100.000/200.000). Adicional a botín y pérdidas del 50 % de mercancías. Huida/empate no transfieren. Sin deuda. Reputación agresor −10 raza víctima, −5 aliada, +5 enemiga al inicio; positivo limitado por pareja/24 h y civilización 10/24 h; defensa sin cambio. Precios de componentes de combate mantienen tablas; 7 básicos I en taller natal. Reparación 10 % de valor estructural proporcional, Nexari +10 % coste, 10 min/100 % mínimo 1 min; reserva y consumo al completar, hangar sin bloqueo diplomático, tarifa externa aprobada en bloque 12. Rescate tras derrota gratis 60 min con casco 10 % sin combustible/créditos; abastecimiento de emergencia cuantitativo pendiente. Umbracita/Nihilium también posibles como botín dentro de Nul, no stock base NPC. Revisión de inflación, balance y colusión pendiente.

## Integración del bloque 12 (v0.29.0)

[Instalaciones §2–5](installations.md) concreta categorías de talleres, catálogos, reventa de cualquier categoría (límite solo base), preferencia de astilleros 70 %, clases equiprobables, fórmula de venta de nave usada sin factor 0,80 adicional, reparación pública con coeficiente 0,80–1,20 y factor (1−M), sin margen 1,20; hangar precio base + Nexari. Abastecimiento ambos combustibles, cantidades natales y procedurales, emergencia natal mínimo viable hasta 500 cr sin modificadores ni stock ordinario (cuantificación pendiente). Reset comercial y ciclo de misiones a 03:00 UTC. Hostilidad bloquea servicios públicos de taller y comercio; informador y entregas de misión permitidos. Bases y ampliaciones consumen créditos/materiales sin generación pasiva; comercio siempre desde bodega activa. Ver reglas completas; mantener valores previos no sustituidos.

## Integración social (v0.30.0)

[Interacción social](social.md): negociación informal por mensajes sin contratos ni transferencia de bienes/mapas/créditos; comercio directo mantiene presencia y confirmación. Si cualquiera bloquea socialmente al otro, no pueden iniciar comercio directo y se cancela la negociación pendiente liberando reservas; no se revierte una transacción ejecutada. Amistad/bloqueo no modifican diplomacia, precios o comisiones. Bazar universal independiente del bloqueo social; suspensiones no alteran transacciones ya iniciadas. Sin tesorerías ni almacenes colectivos.

## Integración con progresión (bloque 14)

Estadísticas privadas de créditos ingresados/gastados/perdidos, operaciones efectivas de NPC, comercio directo y bazar, recompensas y pérdidas por origen, máximo saldo. Reservar/liberar créditos no es gasto/ingreso. No calcular patrimonio monetario total ni ranking económico. Logros de ventas a NPC y saldo alcanzado sin recompensas adicionales, reconocimiento voluntario del hito no revela saldo actual. [Progresión](progression.md) y [logros](achievement-catalog.md).

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta catálogos, precios/stock local vs referencia remota, comparación de nave/componentes, resumen y consecuencias de transacción, depósitos vs reservas, comercio directo bilateral y cuatro pestañas de bazar. No cambia precios, reglas de acceso, comisión ni custodia.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.6](technical/universe-generation/06-playable-content.md) concreta generación base, rareza primero y disponibilidad local dentro de rareza, catálogo sin reemplazo, coeficientes para todos los recursos y garantía taller. No altera fórmulas de precio, reset ni límites; distribución fina y equilibrio D/E/T05.8.

## Precisión técnica T05.6D–E (v0.15.0)

[T05.6D](technical/universe-generation/06d-abundance-distribution.md) fija sorteos comerciales; [E](technical/universe-generation/06e-homeworlds.md) fija catálogos natales, coeficientes y cantidades. 13000 unidades base por mercado, 6 modelos propios ×3; no se modifican precios efectivos ni modificadores. Equilibrio/recuperación pendientes.

## Precisión técnica T05.7–8 (v0.16.0)

[T05.7](technical/universe-generation/07-materialization.md): premio global uniforme reproducible, misma transacción de llegada/exploración, correlación única; [T05.8](technical/universe-generation/08-validation.md) conserva coeficientes/recursos natales y analiza rentabilidad, asistencia/reconciliación y suministro emergencia. No garantizar recuperación universal ni cambiar tarifas.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.1](consolidation/01-ships-races.md) conserva precios base por clase y estructura inicial; [R01.2](consolidation/02-components.md) conserva precios por tipo/categoría, equipo I 22.000. [R01.3](consolidation/03-navigation-recovery.md) fija autonomía y política especial ECO-15, no tarifa libre. Cierra condiciones conceptuales de rescate ordinario. La garantía de liveness bajo stock/ingresos/compromisos y prevención de abuso, versionado de estructura, rentabilidad y balance quedan R01.4/6. No alterar márgenes ni reglas de pujas/asistencia. No prueba de economía integrada.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.4](consolidation/04-economy-extraction.md) conserva precios y márgenes. ECO-11 estructura independiente: equipado=estructura+valor conjunto inicial misma versión, publicación preserva estructura salvo cambio explícito. Compra/venta vigente, reparación/combate/misión/comisión snapshot según contrato. Ingreso futuro no veto absoluto a emergencia; alternativas ordinarias comprobables tienen prioridad. [R01.6](consolidation/06-engine-consistency.md) revalida y confirma crédito/depósito juntos. Sin ajuste automático inflación ni garantía exhaustiva antiarbitraje.
