# Bloque 06 — Recursos y extracción

**Estado:** reglas conceptuales y valores iniciales aprobados · catálogo gráfico completo (25/25) · 6 de diciembre de 2026 · GDD v0.26.0.

[Índice](README.md) · [GDD](void-universe-gdd.md) · [Cuerpos celestes](celestial-bodies.md) · [Naves](ships-equipment.md) · [Vestigios](lore/fragments.md)

Los valores numéricos de este documento han sido aprobados como punto de partida configurable y revisable durante las pruebas y el crecimiento de la comunidad; no son balance definitivo. No se inicia implementación.

## 1. Naturaleza y uso de los recursos

- Dos categorías naturales: minerales y gases. Los minerales se extraen de cuerpos sólidos mediante el extractor mineral; los gases, de atmósferas mediante el extractor gaseoso. Los gigantes gaseosos y helados solo permiten extracción gaseosa desde la nave. Las estrellas no ofrecen recursos.
- Los combustibles Veltrio y Astralio se compran o comercian; no se extraen como parte de este catálogo ni se fabrican. Componentes y combustibles transportados son categorías de carga distintas. No hay refinado ni fabricación en v1.
- Los recursos naturales se almacenan en la nave y podrán venderse o comerciarse. Su utilización en encargos y ampliaciones de hangar se concretará en los bloques 07, 08 y 10/12. Los vestigios son conocimiento personal, no mercancía ni carga.
- Rareza fija por tipo de recurso, abundancia propia de cada yacimiento y dificultad por tipo de cuerpo son conceptos distintos. Las rarezas son decisiones de equilibrio del juego, no afirmaciones sobre la abundancia química real en el universo.

## 2. Catálogo inicial aprobado

15 minerales y 10 gases. Nombres, rarezas y exclusividades aprobados. Nombres de archivo ingleses y en minúsculas como convención editorial. El usuario confirma que todos los WebP están aprobados y subidos; las 25 rutas individuales WebP y sus tamaños no nulos se verificaron en main el 7 de diciembre de 2026; no se comprobaron dimensiones ni contenido binario. No fijan identificadores de base de datos. El catálogo debe poder ampliarse.

| Rareza | Mineral | WebP (relativo a `docs/resources/minerals/`) |
|---|---|---|
| Común | Hierro | `iron.webp` |
| Común | Cobre | `copper.webp` |
| Común | Silicio | `silicon.webp` |
| Poco común | Aluminio | `aluminium.webp` |
| Poco común | Titanio | `titanium.webp` |
| Poco común | Níquel | `nickel.webp` |
| Raro | Cobalto | `cobalt.webp` |
| Raro | Litio | `lithium.webp` |
| Raro | Plata | `silver.webp` |
| Muy raro | Oro | `gold.webp` |
| Muy raro | Platino | `platinum.webp` |
| Muy raro | Iridio | `iridium.webp` |
| Excepcional | Krysalita | `krysalite.webp` |
| Excepcional | Asterita | `asterite.webp` |
| Excepcional | Umbracita (Nul) | `umbracite.webp` |

| Rareza | Gas | WebP (relativo a `docs/resources/gases/`) |
|---|---|---|
| Común | Hidrógeno | `hydrogen.webp` |
| Común | Nitrógeno | `nitrogen.webp` |
| Poco común | Oxígeno | `oxygen.webp` |
| Poco común | Metano | `methane.webp` |
| Raro | Helio | `helium.webp` |
| Raro | Argón | `argon.webp` |
| Muy raro | Neón | `neon.webp` |
| Muy raro | Xenón | `xenon.webp` |
| Excepcional | Eterión | `etherion.webp` |
| Excepcional | Nihilium (Nul) | `nihilium.webp` |

Cinco recursos ficticios: Krysalita (cristal dorado resistente), Asterita (mineral metálico oscuro con inclusiones azuladas), Umbracita (mineral negro con vetas rojizas y propiedades difíciles de analizar), Eterión (gas de representación violeta/plateada), Nihilium (gas carmesí de propiedades desconocidas). **Umbracita y Nihilium son exclusivos de territorios Nul**: solo pueden extraerse en sistemas Nul, no están garantizados allí y pueden transportarse y comerciarse fuera. No revelan el origen de los Nul. No se fijan usos químicos ni prestaciones de equipo a partir de sus descripciones artísticas.

Los valores económicos base y la exclusión de Umbracita/Nihilium de inventarios base NPC se detallan en [economía y comercio](economy-trade.md).

## 3. Generación y compatibilidad

El catálogo de cada cuerpo se genera al descubrir el sistema, es persistente, idéntico para todos los jugadores y se revela únicamente al explorar personalmente el cuerpo; desde el bloque 08 la cartografía compartida no contiene esos datos. No se resortea al visitarlo ni al reponer sus reservas. Los tipos compatibles dependen de la categoría, composición atmosférica y territorio. Los gases extraíbles deben estar presentes en la atmósfera; no se generan en cuerpos sin ella. Los porcentajes atmosféricos siguen siendo datos físicos/informativos, no multiplicadores de extracción acordados.

| Rareza | Peso de aparición | Reserva base | Tiempo base | Unidades mín.–máx. por acción | Media nominal |
|---|---:|---:|---:|---:|---:|
| Común | 45 % | 10.000 | 60 s | 20–40 | 30 |
| Poco común | 30 % | 5.000 | 120 s | 15–30 | 22,5 |
| Raro | 15 % | 2.000 | 180 s | 8–16 | 12 |
| Muy raro | 8 % | 500 | 240 s | 4–8 | 6 |
| Excepcional | 2 % | 100 | 300 s | 1–5 | 3 |

Pesos de rareza para seleccionar recursos compatibles, no probabilidades independientes por especie ni porcentajes de toda la masa planetaria. Total nominal 100 %. Se excluyen Umbracita y Nihilium fuera de Nul. Selección de recursos diferentes sin duplicar una entrada; normalización de pesos cuando falten candidatos, elección dentro de una rareza y compatibilidades concretas por recurso pendientes de diseño funcional. Si no existen suficientes candidatos compatibles no se inventan recursos para completar un intervalo; resolver el algoritmo exacto en diseño funcional. Los cambios de parámetros de generación afectan a nuevos cuerpos, no reescriben los existentes.

## 4. Distribución y dificultad por tipo de cuerpo

| Categoría | Nº minerales diferentes | Nº gases diferentes | Dificultad mineral | Dificultad gaseosa |
|---|---:|---:|---|---|
| Rocoso | 2–5 | 0–1 | Fácil | Normal, si hay atmósfera |
| Terrestre | 3–6 | 2–4 | Fácil | Fácil |
| Desértico | 2–5 | 0–2 | Fácil | Normal |
| Selvático | 2–4 | 2–5 | Normal | Fácil |
| Oceánico | 1–3 | 2–5 | Difícil | Fácil |
| Helado | 1–4 | 0–3 | Normal | Normal |
| Pantanoso | 1–3 | 2–5 | Difícil | Normal |
| Volcánico | 3–6 | 1–3 | Difícil | Normal |
| Tóxico | 1–4 | 2–5 | Normal | Difícil |
| Radiactivo | 2–5 | 0–3 | Difícil | Difícil |
| Gigante gaseoso | 0 | 4–8 | No disponible | Fácil |
| Gigante helado | 0 | 2–6 | No disponible | Normal |

Las lunas utilizan la misma tabla según su tipo sólido. Se admite una pequeña probabilidad de cuerpos estériles, excepción a los intervalos nominales; porcentaje pendiente. Los sistemas natales se configuran manualmente buscando acceso inicial equivalente a recursos básicos sin exclusivos Nul, pero siguen exactamente las mismas reglas de agotamiento y reposición: no hay recursos inagotables ni trato privilegiado. No se han asignado aún recursos concretos a los cuerpos natales.

## 5. Reservas, abundancia y tamaño

Cada recurso de cada cuerpo dispone de una capacidad máxima fija y una reserva disponible limitada, compartida globalmente. La abundancia se genera una vez y es independiente de la rareza.

| Abundancia | Multiplicador |
|---|---:|
| Muy escasa | 0,25 |
| Escasa | 0,50 |
| Normal | 1 |
| Abundante | 1,50 |
| Muy abundante | 2 |

| Tamaño del cuerpo | Multiplicador |
|---|---:|
| Pequeño | 0,75 |
| Mediano | 1 |
| Grande | 1,50 |

`capacidad máxima = reserva base de rareza × multiplicador de abundancia × multiplicador de tamaño`.

Ejemplo: recurso raro, muy abundante, cuerpo grande: 2.000 × 2 × 1,50 = 6.000 unidades. Umbrales de radio de cada tamaño, probabilidades de abundancia y redondeo de cantidades fraccionarias pendientes. El tamaño no introduce un multiplicador adicional de duración de extracción (sí influye en el tiempo de exploración, bloque 04). No se fijan precios por abundancia todavía.

## 6. Reposición diaria y concurrencia

- Reseteo diario simultáneo de todos los planetas y lunas, a hora configurable. No hay regeneración progresiva en v1. Se recupera la capacidad máxima; no cambian composición, recursos ni abundancia. Podrá revisarse cuando crezca la comunidad.
- Una reserva en curso se respeta durante la reposición: la cantidad disponible tras el reset es la capacidad máxima menos las cantidades ya comprometidas en acciones activas. Al completar se consumen esas reservas; al cancelar se liberan. Nunca se duplica una reserva ni se supera la capacidad máxima por cancelación o reposición.
- Al iniciar una acción se reserva la cantidad aleatoria efectiva del yacimiento y el espacio correspondiente de carga. Las cantidades reservadas no pueden asignarse simultáneamente a otro jugador. Los cambios de inventario no pueden ocupar espacio comprometido.
- El servidor controla inicio, final, cancelación y reset, garantizando que cada resultado se entrega una sola vez. La resolución atómica y los detalles de persistencia quedan para diseño técnico; el orden en coincidencias exactas de reset/finalización se fijará allí.

## 7. Extracción: duración y rendimiento

La acción consiste en elegir un recurso disponible en el cuerpo actual y pulsar «Extraer». No se elige cantidad ni duración. Debe estar disponible la nave, en la ubicación y con los requisitos de conocimiento del cuerpo cumplidos, extractor correspondiente instalado y espacio de carga libre. Se mantiene una sola acción principal, sin cola ni repetición automática. No consume combustible.

| Dificultad del entorno | Multiplicador de tiempo |
|---|---:|
| Fácil | 0,75 |
| Normal | 0,90 |
| Difícil | 1 |

`duración = tiempo base de rareza × multiplicador de dificultad`.

| Rareza | Fácil | Normal | Difícil |
|---|---:|---:|---:|
| Común | 45 s | 54 s | 60 s |
| Poco común | 90 s | 108 s | 120 s |
| Raro | 135 s | 162 s | 180 s |
| Muy raro | 180 s | 216 s | 240 s |
| Excepcional | 225 s | 270 s | 300 s |

Máximo 5 minutos. No hay daño ambiental, protección obligatoria ni penalizaciones adicionales de supervivencia. Los dos tipos de extractor tienen cinco categorías crecientes de rendimiento. La categoría del extractor, la especialización del modelo y los modificadores raciales afectan a la cantidad obtenida, **no al tiempo**. El entorno afecta a duración, no al rendimiento por acción. Los intervalos de §3 se refieren a multipropósito con extractor I, antes de modificadores raciales; sus medias corresponden a una distribución uniforme ilustrativa. Fórmula de combinación de multiplicadores, valores por categoría/modelo/raza, distribución aleatoria exacta y redondeo pendientes; no fijar estadísticas a partir de imágenes ni simuladores previos. La antigua referencia a unidades/segundo en el bloque 05 se interpreta como rendimiento efectivo derivado de cantidad por acción y duración, no como extracción gradual.

### Ciclo de una acción

1. El jugador selecciona el recurso y pulsa extraer; no se le muestra cantidad prevista, intervalo ni cantidad sorteada.
2. El servidor calcula aleatoriamente la cantidad, aplicando los modificadores, y la limita a la reserva disponible y capacidad libre real. Si no queda recurso o espacio suficiente para una unidad, no se inicia. Si solo quedan tres unidades, puede obtener esas tres aun cuando el intervalo ordinario sea mayor.
3. Se reservan atómicamente recurso y espacio de carga y comienza la acción con duración conocida. No se añade nada al inventario todavía.
4. La acción continúa desconectado; si se cancela antes de completar, se liberan reservas sin entregar resultados parciales ni conservar progreso.
5. Al completar, se añade automáticamente la cantidad al inventario, se consume la reserva y se notifica el resultado. Se registra en historial, también si estaba desconectado. Se resuelve el posible vestigio de manera adicional.

La ficha puede mostrar qué recursos existen y si están agotados; la presentación exacta de reservas y el modo de evitar que la variación visible de una reserva revele indirectamente la cantidad sorteada quedan para diseño funcional/UI. No introducir una estimación previa ni revelar el resultado antes de finalizar. Las interrupciones por combate quedan para bloque 11.

## 8. Vestigios históricos

Probabilidad inicial configurable del 1 % por extracción mineral o gaseosa completada, independiente de rareza, territorio, equipamiento y raza. No al cancelar. Un éxito desbloquea automáticamente un vestigio aleatorio entre los todavía desconocidos del personaje, sin repetidos. No consume reserva ni inventario. No hay venta, intercambio, pérdida, créditos, reputación o ventajas adicionales. La colección es la recompensa. [Catálogo y reglas](lore/fragments.md): 50 iniciales, seis por cada una de las siete civilizaciones y ocho de historia común; ampliable sin perder desbloqueos. Se consulta incluso durante otra acción. Si ya tiene todos, no se desbloquea nada hasta ampliar el catálogo. Las notificaciones e historial reflejan nuevos descubrimientos. Media teórica: 5.000 extracciones para completar 50 al 1 %, suponiendo probabilidad constante e independiente y catálogo sin ampliaciones.

## 9. Identidad gráfica y producción de imágenes

25 ilustraciones individuales aprobadas (15 minerales y 10 gases); el usuario confirma su subida a GitHub. Formato cuadrado 1:1, fondo grafito neutro, iluminación de estudio, ciencia ficción semirrealista, objeto aislado completo, sin texto ni interfaz. Minerales en bruto reconocibles, no lingotes refinados; los diez gases comparten el mismo recipiente tecnológico universal aprobado a partir del hidrógeno, con idéntica geometría, materiales, escala y presentación. Solo cambia el contenido gaseoso. Los colores son una convención artística, no el color físico real. No implica fabricación, recipientes consumibles ni equipamiento extra. Las imágenes se organizan en `docs/resources/minerals/` y `docs/resources/gases/`, con nombres del catálogo de §2. No se han comprobado individualmente las rutas ni dimensiones de los WebP remotos en esta revisión.

| Mineral | Identidad visual |
|---|---|
| Hierro | Gris metálico oscuro y pequeñas zonas de óxido rojizo. |
| Cobre | Cobrizo con oxidación verde turquesa. |
| Silicio | Gris azulado y superficies facetadas. |
| Aluminio | Beige, crema y plata mate, textura granular. |
| Titanio | Grafito metálico y reflejos irisados discretos. |
| Níquel | Gris cálido con inclusiones verde oliva y manzana. |
| Cobalto | Matriz oscura e inclusiones azul intenso. |
| Litio | Láminas cristalinas lavanda, rosa y blanco. |
| Plata | Ramificaciones y filamentos metálicos brillantes. |
| Oro | Oro nativo en matriz de cuarzo blanco. |
| Platino | Nódulos metálicos satinados sobre matriz negra. |
| Iridio | Antracita, inclusiones facetadas y matices violáceos. |
| Krysalita | Cristales dorados y ámbar con vetas internas luminosas. |
| Asterita | Matriz oscura, cavidades cristalinas y vetas azul eléctrico. |
| Umbracita | Cristales negros y fracturas carmesí luminosas. |

| Gas | Identidad visual | Color base de referencia |
|---|---|---|
| Hidrógeno | Blanco perlado | `#E5EDF2` |
| Nitrógeno | Azul suave | `#659BD3` |
| Oxígeno | Turquesa | `#49D9CF` |
| Metano | Verde manzana | `#83B957` |
| Helio | Amarillo dorado | `#E7CD68` |
| Argón | Violeta y amatista | `#A283CB` |
| Neón | Naranja intenso | `#FF914D` |
| Xenón | Azul eléctrico profundo | `#4763ED` |
| Eterión | Lavanda, blanco perlado y corrientes entrelazadas | `#DCADFF` |
| Nihilium | Gas negro con corrientes carmesí | `#FF303F` / `#14151B` |

La luminosidad de los recursos ficticios y sus similitudes cromáticas con las civilizaciones son exclusivamente estéticas; no establecen prestaciones, peligros, mecanismos energéticos ni el origen de los Nul. Conservar el procedimiento de producción de futuras imágenes: texto del prompt, solicitud explícita de generación, validación y subida por el usuario. La actualización documental no incluye WebP.

## 10. Pendientes y dependencias

- Gráficos 25/25 aprobados; textos de los 50 vestigios preparados para revisión editorial; no confundir reglas aprobadas con aprobación individual de textos.
- Parámetros de distribución (compatibilidad mineral por planeta y composición de atmósferas, probabilidad estéril, abundancia y umbrales de tamaño), selección de rarezas disponibles, redondeos y reglas concretas de sorteo/modificadores. Datos iniciales configurables; validar tiempos, reservas y rendimiento en pruebas.
- Ocupación de carga, unidades, costes iniciales y materiales de ampliación aprobados en [bloque 07](inventory-storage.md); economía y valores de compra/venta en 08, revisión de costes en equilibrio; encargos en 10. No garantizar que viajar siempre sea posible si se agota el planeta natal: puede esperarse al reset; validar recuperación de jugador sin créditos ni combustible en 08/10, sin recursos inagotables ni excepciones natales.
- Hora y zona de referencia del reset, comportamiento ante cambios de configuración, concurrencia, entrega única, interfaz y combate se concretarán en fases correspondientes. No implementar todavía.

## Integración de combate (v0.28.0)

[Bloque 11](combat.md) amplía obtención original de Umbracita/Nihilium a botín excepcional de Nul III–V, además de extracción exclusiva en territorio Nul. No cambia rareza, catálogo, pesos de generación, reservas ni distribución planetaria; dificultad Nul independiente de recursos de cuerpos. Botín principal y adicional según tablas de combate, sin extracción de reservas planetarias. Posibilidad de comerciar fuera se mantiene.

## Integración con progresión (bloque 14)

Contabilizar cantidades efectivamente obtenidas por extracción propia completada, acciones por tipo, unidades por recurso y récords; no compra, regalos ni botín. Colección visual de los 25 recursos, marcar al extraer al menos una unidad. Logros de extracción y vestigios sin premios adicionales; requisitos de conjuntos originales fijos. Rankings de minerales y gases separados, participación activada por defecto con exclusión voluntaria inmediata. [Progresión](progression.md) y [logros](achievement-catalog.md). No cambiar probabilidad de vestigios, reservas, rarezas ni recompensas.

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) integra recursos en ficha de cuerpo explorado, rareza, abundancia, disponibilidad cualitativa y duración; T04.5.4 confirma no mostrar intervalo de rendimiento ni reserva natural exacta, sin elegir cantidad ni revelar sorteo exacto mediante capacidad/reservas o valores inferibles. Archivo histórico usa arte racial y texto, sin 50 imágenes nuevas.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.6](technical/universe-generation/06-playable-content.md) concreta dos sorteos rareza/compatibilidad, tamaño físico y floor de capacidad; [B](technical/universe-generation/06b-resource-compatibilities.md) fija 300 compatibilidades; [C](technical/universe-generation/06c-atmospheres.md) coordina gases y atmósferas. Nihilium ausente de atmósferas no Nul. Abundancias/esterilidad y natales pendientes D/E.

## Precisión técnica T05.6D–E (v0.15.0)

[Abundancias y esterilidad](technical/universe-generation/06d-abundance-distribution.md) · [Yacimientos natales](technical/universe-generation/06e-homeworlds.md): 442 yacimientos (270 minerales, 172 gases), capacidad 2627629, 6 estériles, 6 recursos/47500 unidades en cada planeta natal. No cambios de compatibilidad ni dificultad. Bases privadas no permitidas en natales.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.1](consolidation/01-ships-races.md) y [R01.2](consolidation/02-components.md): extractores I–V ×1/1,25/1,50/2/2,50, modelo y raza multiplicativos de cantidad únicamente, no duración. Nexari mineral y Aqualis gas ×1,10. Sorteo exacto, orden, mínimo positivo y redondeo RES-03 pendientes R01.4, no convertir hipótesis de T05.8D en regla. Reservas T06.6 conservadas.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

RES-03 cerrado: sorteo entero uniforme inclusivo por rareza, cantidad fijada/oculta al contratar; producto exacto extractor×modelo×raza, floor único, mínimo potencial1, limitar naturaleza y capacidad real, 0 rechaza. Cancelación libera reservas sin extracción/vestigio. Duraciones existentes intactas. [R01.4](consolidation/04-economy-extraction.md).
