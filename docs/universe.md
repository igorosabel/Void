# Bloque 02 — Universo y generación procedural

**Estado:** cerrado a nivel conceptual · 5 de diciembre de 2026 · GDD v0.26.0.

[Volver al GDD](void-universe-gdd.md) · [Índice documental](README.md) · [Historia común](lore/history.md)

Este documento registra las decisiones de diseño conceptual del nuevo Void Universe. Las propuestas y ejemplos no son reglas aprobadas. No se fija todavía una arquitectura, algoritmo de generación, esquema de datos ni stack tecnológico.

## 1. Estructura y estado inicial (confirmado)

- Universo único, compartido y persistente, representado a efectos jugables en dos dimensiones mediante coordenadas X e Y. Narrativamente no se limita a dos dimensiones.
- No existe un límite preestablecido visible para los jugadores. El espacio contiene zonas vacías y se amplía con la exploración, no mediante la generación previa de todos los sistemas.
- Al inaugurar el juego solo existirán seis sistemas estelares, los natales de las razas jugables, diseñados manualmente. El resto de sistemas se descubrirán a medida que se explora. No habrá sistemas Nul ni santuarios adicionales materializados inicialmente.
- Los sistemas generados permanecen en el universo compartido. Su ubicación es estable y no se modifica al cambiar su nombre.
- La distancia objetivo entre sistemas natales vecinos será de aproximadamente 20–30 saltos básicos; los no vecinos pueden quedar más alejados. Se distribuirán aproximadamente en hexágono, sin centro privilegiado y favoreciendo la proximidad de las parejas aliadas (Humanos–Nexari, Varkhan–Aqualis y Elyth–Kryon). Las coordenadas exactas y la validación del objetivo sobre la red quedan pendientes del diseño técnico. No equivale necesariamente a una distancia geométrica fija.

| Raza | Sistema natal | Planeta de origen |
|---|---|---|
| Humanos | Sol | Tierra |
| Nexari | Axiom | Nexum |
| Varkhan | Kharos | Varkara |
| Aqualis | Thalassa | Neridia |
| Elyth | Aetheris | Elyria |
| Kryon | Litharis | Krysal |
| Nul | No existe | Desconocido |

Los seis sistemas natales son seguros y no permiten combates. Sus estrellas, planetas, lunas y demás elementos se detallarán en el bloque 03. En el caso de Sol, se conservan los planetas reales y una selección de lunas según los acuerdos anteriores. Narrativamente, los jugadores redescubren sistemas existentes antes o después de la Gran Ruptura; no crean físicamente nuevas estrellas al explorar.

## 2. Conexiones (confirmado)

- Cada sistema ordinario tendrá entre una y tres conexiones totales con otros sistemas estelares. Los seis sistemas natales tendrán siempre tres.
- Las conexiones son bidireccionales y permanentes. La conexión de llegada cuenta dentro del límite del sistema de destino.
- No se permite conectar un sistema consigo mismo ni duplicar una conexión entre dos sistemas.
- Una conexión puede conducir a un nuevo sistema o a otro sistema ya existente. Si conduce a uno existente, debe respetar la capacidad total disponible de ambos extremos. Las conexiones se realizan entre sistemas estelares, no entre planetas individuales.
- Se permiten sistemas terminales (una conexión), de tránsito (dos) y de bifurcación (tres). También rutas alternativas entre distintos sistemas. Ejemplo: A–B–C y C–A forman un circuito, sin que ningún sistema se conecte consigo mismo.
- Debe ser posible conectar las seis regiones de origen. El número de conexiones no se puede ampliar por encima de tres para resolver problemas de generación.

**Garantía de expansión aprobada:** limitar la aleatoriedad para que ningún componente de origen quede permanentemente cerrado antes de conectarse con el resto y permanezca una frontera global capaz de crecer indefinidamente. El generador podrá reservar conexiones hacia sistemas futuros y recorridos de enlace entre regiones, sin materializar los sistemas ni revelar anticipadamente las rutas al jugador. Se permiten ramas terminales y circuitos siempre que no consuman todas las posibilidades de expansión o impidan conectar las regiones natales. No se modifica una conexión existente ni se añade una cuarta. El método concreto y su validación están pendientes del diseño técnico.

### 2.1. Coordenadas, distancias y tiempos (confirmado)

- Coordenadas X e Y enteras, positivas, negativas o cero; Sol en (0, 0). Una unidad equivale a un año luz (al).
- Separación mínima de 10 al entre cualquier par de sistemas, incluidas las posiciones reservadas. Conexiones directas de entre 10 y 30 al, ambos extremos incluidos.
- Distancia euclídea: `d = sqrt((x2 - x1)^2 + (y2 - y1)^2)`. La cercanía física no implica una conexión. No se fija todavía la precisión de presentación de distancias.
- Duración de un salto: `t = d / v`, con distancia en al, velocidad en al/s y tiempo en segundos. Ejemplo: 10 al / 0,5 al/s = 20 s. Las velocidades concretas, el redondeo y los valores de consumo quedan pendientes de equilibrio. Las reglas de combustible y saltos múltiples están aprobadas en el bloque 04. Se confirma una velocidad interna independiente en UA/s; véase [Tiempo, acciones y navegación](time-actions-navigation.md) para las reglas de llegada, órbitas y viajes internos.

### 2.2. Probabilidades iniciales (confirmado)

| Conexiones totales | Probabilidad inicial |
|---|---:|
| 1 (terminal) | 15 % |
| 2 (tránsito) | 45 % |
| 3 (bifurcación) | 40 % |

Por cada conexión adicional: 85 % de destino nuevo y 15 % de destino existente. Son probabilidades nominales configurables desde administración, no proporciones garantizadas del universo resultante. Los natales tienen tres conexiones; se respetarán los enlaces ya asignados y reservados, la capacidad de ambos extremos, las distancias, la unicidad y la expansión garantizada. Si no hay destino existente válido, se buscará uno nuevo válido. El generador deberá resolver también la ausencia de posiciones nuevas válidas sin incumplir restricciones. Las garantías prevalecen sobre los porcentajes; el método de selección, las reservas y su tratamiento concurrente se detallarán y probarán en diseño técnico. Los cambios administrativos no alteran sistemas ni conexiones ya establecidos.

## 3. Exploración, escáner y navegación

**Confirmado:**

- El escáner estelar permite descubrir destinos conectados al sistema actual. La exploración avanza paso a paso, sistema a sistema. El escáner no concede saltos de exploración hacia sistemas no adyacentes.
- Las naves de exploración se diferenciarán por su rapidez, no por mayor alcance de escaneo. No se ha aprobado un sistema de mejoras de escáner para revelar más información.
- Los hipermotores avanzados pueden recorrer dos o tres conexiones conocidas en una acción, con sistemas intermedios visitados personalmente, sin parada ni activación de ataques Nul intermedios. Se suman distancias para calcular duración y consumo. Véase [bloque 04](time-actions-navigation.md#9-rutas-y-saltos-múltiples). Las estadísticas de los motores se concretarán en el bloque 05.

### 3.1. Escaneo y primera llegada (confirmado)

- Escanear es gratuito e instantáneo. T04.5.2: puede utilizarse desde el punto de entrada, planeta o luna del sistema actual con nave activa y personaje disponible; no en tránsito, extracción, exploración, combate o rescate. Al escanear se determinan las conexiones todavía no establecidas, respetando cualquier reserva o conexión previa. La conexión de llegada cuenta en el total. Los destinos quedan fijados y son comunes a todos los jugadores; repetir el escaneo no vuelve a sortearlos.
- El escáner revela las coordenadas y distancia de los destinos desconocidos conectados. No revela su civilización, tipo (incluidos Nul y santuario), planetas, lunas ni recursos. Esta información se obtiene visitando el sistema o mediante información cartográfica compartida, en función de su contenido.
- Si el destino es nuevo, se reserva una posición válida y su conexión, sin materializar el sistema completo. Una señal reservada no es un sistema descubierto. Se aplica la separación mínima también a las reservas y se impiden duplicidades.
- Al completarse la primera llegada se genera el sistema completo y sus características, se registra el descubridor y se entrega la recompensa. Si otro jugador ya lo descubrió, se recupera el mismo sistema, se incorpora su conocimiento al mapa personal y no se repite la recompensa.
- Debe haber un solo primer descubridor y un solo pago por sistema incluso con llegadas simultáneas. La generación, autoría y recompensa deben ser consistentes e idempotentes; el criterio técnico de desempate queda pendiente.
- No se fija aún cómo se persiste internamente una reserva, cómo se determina un grado compatible con conexiones previas o cómo se coordina la generación simultánea. El diseño técnico deberá asegurar que las rutas garantizadas no queden bloqueadas por reservas ordinarias.

## 4. Descubrimientos, nombres y recompensas

**Confirmado:**

- Los nuevos sistemas reciben automáticamente un nombre a partir de sus coordenadas, con el patrón `S#{X}#{Y}`. Ejemplo: `S#132#-87` para X=132, Y=-87. No se usará IA para generar nombres. Los sistemas natales conservan sus nombres propios.
- Los nombres de los sistemas son únicos en todo el universo.
- El primer descubridor se registra permanentemente, recibe una recompensa en créditos de cuantía variable y puede cambiar el nombre del sistema en cualquier momento, respetando la unicidad.
- El descubrimiento no otorga propiedad territorial, derechos exclusivos sobre recursos ni cambio de pertenencia racial. Las mismas reglas de nombre inicial, autoría, recompensa variable y renombrado se aplican a sistemas ordinarios, santuarios y Nul descubiertos proceduralmente.

**Confirmado (bloques 13 y 14):** identidad estable, fecha de descubrimiento, autoría vinculada al identificador permanente; mostrar nombre vigente y fecha en la ficha una vez disponible su información. Independiente de rankings; no buscador por descubridor ni registro público que revele regiones desconocidas. Véase [progresión](progression.md). **Propuesta pendiente:** reservar el patrón automático para el juego para evitar colisiones con futuros sistemas.  El renombrado sin coste, las normas de contenido y normalización, quedan pendientes de concreción. Los sistemas natales y sus cuerpos carecen de descubridor y sus nombres son inmutables para jugadores (bloque 03). La recompensa inicial aprobada en el [bloque 08](economy-trade.md) es de 2.000–4.000 créditos, independiente de rareza de recursos.

## 5. Conocimiento individual e intercambio cartográfico

**Confirmado:** el universo es común, pero cada jugador dispone de su propio mapa. El conocimiento de otro jugador no aparece automáticamente en el mapa personal. Los jugadores podrán compartir o intercambiar sus mapas completos mediante el comercio. No se seleccionarán sistemas individuales para ocultarlos en el intercambio.

**Alcance actualizado y aprobado en el bloque 08 (sustituye el alcance del bloque 03):** se comparten solo sistemas, conexiones, nombres, coordenadas, distancias, afiliación racial y clasificación de santuario/Nul si conocidas. No se comparten estrellas, planetas, lunas, recursos, instalaciones, comerciantes, precios ni estado de exploración individual. Es necesario visitar el sistema y explorar personalmente cada cuerpo. Véase [economía y comercio](economy-trade.md#8-cartografía-transferible-sustituye-reglas-anteriores-de-bloques-0203).

**Confirmado en bloque 08:** compartir copia del conocimiento en el momento del intercambio, sin perder el propio ni recibir automáticamente futuras actualizaciones. Incorporar el mapa completo a la oferta comercial, a cambio de otro mapa, créditos, recursos o como regalo; al recibirlo se fusiona con el conocimiento ya disponible. No se transfieren autoría del descubrimiento ni derechos de renombrado. Se muestra antes de aceptar el número de sistemas y conexiones nuevos sin revelar su contenido. Comercio directo solamente, no bazar. Tratamiento de información desactualizada y estados precisos pendientes.

Estados de conocimiento propuestos (por jugador): desconocido, detectado por escáner, cartografiado mediante información recibida y visitado personalmente. Se distinguirá el estado personal de la existencia y descubrimiento global del sistema. Estadísticas de exploración sin experiencia ni niveles: visitados, cartografiados y primeros descubrimientos, como propuesta.

## 6. Distribución racial y seguridad

**Confirmado:**

- Los sistemas natales y ordinarios pertenecen a una de las seis civilizaciones jugables. Los sistemas hostiles pertenecen a los Nul. Los santuarios son neutrales, sin pertenencia racial. El tipo y la pertenencia, cuando exista, son permanentes; no dependen de la raza del descubridor.
- Existen zonas de influencia alrededor de los sistemas natales: cerca de un sistema natal es más probable encontrar sistemas de su civilización. Se permiten otras razas en esas zonas, fronteras irregulares y mezclas, sin fronteras rígidas.
- Los Nul son poco frecuentes cerca de los sistemas natales y más frecuentes en regiones alejadas de las seis civilizaciones. Ninguno de los tres vecinos directos de cada sistema natal podrá ser Nul, incluso si se llega desde otra dirección.
- Los santuarios se generan proceduralmente, sin raza propietaria. Los sistemas natales y santuarios no permiten combates. No se presupone que los sistemas ordinarios sean seguros frente a PvP.
- Los sistemas Nul no se conquistan ni liberan. Sus reglas PvE y temporizadores se concretan en [combate](combat.md).
- Las probabilidades de generación racial, de santuarios y Nul serán configurables desde administración, sin modificar los sistemas ya generados. No se han aprobado valores numéricos concretos ni radios para estas probabilidades; las tablas de ejemplo de la conversación eran ilustrativas.

## 7. Instalaciones y exploración de cuerpos celestes

**Confirmado:** no existirán estaciones espaciales como destinos ni instalaciones jugables en el universo. Los jugadores tendrán que explorar los planetas y lunas para localizar las instalaciones y servicios. No se garantiza una instalación de comercio, reparación o abastecimiento en cada santuario. Su distribución definitiva y reglas están en [instalaciones](installations.md). Las imágenes conceptuales y las referencias históricas a estaciones no establecen que existan estaciones espaciales jugables.

**Confirmado en el bloque 03:** la exploración individual gratuita revela los recursos e instalaciones; la imagen y categoría son visibles antes de explorar. El descubridor del sistema es el único que puede renombrar sus planetas y lunas; las recompensas de primer descubrimiento son independientes. Véase [celestial-bodies.md](celestial-bodies.md).

## 8. Cierre y cuestiones diferidas

El bloque 02 queda cerrado a nivel conceptual el 5 de diciembre de 2026. Las reglas anteriores constituyen restricciones de diseño. Se difieren las siguientes cuestiones, sin considerarlas decisiones ya aprobadas:

- Diseño técnico: coordenadas natales definitivas, método procedural, garantía verificable de conectividad y expansión, reservas y selección de destinos válidos, concurrencia, persistencia, precisión de distancias y límites técnicos.
- Equilibrio y administración: porcentajes de pertenencia, santuarios y Nul por zona; configuración de distancias de influencia; distribución exacta de recompensas dentro de los intervalos aprobados; velocidades y costes. Los porcentajes de conexiones sí están aprobados como valores iniciales.
- Cartografía y economía: estados personales, actualización de nombres y precisiones de intercambio según bloque 08; reglas de normalización y coste de renombrado. Se conservan las propuestas de los apartados 4 y 5 como tales.
- Navegación, combate, naves y equipamiento: las reglas de saltos múltiples y tránsito Nul sin parada están aprobadas en el bloque 04; estadísticas, tiempos y costes concretos y combate quedan diferidos.
- Los acuerdos del bloque 03 están en [celestial-bodies.md](celestial-bodies.md).

No se inicia la implementación ni se selecciona tecnología. Los acuerdos de navegación se mantienen en el bloque 04.

## Integración de combate (v0.28.0)

[Bloque 11](combat.md): peligrosidad Nul I–V permanente por sistema, 40/30/15/10/5 % entre Nul, independiente de distancia dentro de su distribución y de recursos. Nivel/modelo enemigo conocido forma parte de cartografía transferible, no cuerpos ni recursos. Alerta 5 min, autorreparación 30 min tras victoria, reinicio por reconexión/reentrada; tránsito sin parada no activa. PvP en ordinarios y Nul, misma ubicación y condiciones de conexión/protección; natales/santuarios seguros.

## Integración del bloque 12 (v0.29.0)

La distribución pública definitiva se define en [instalaciones §1](installations.md#1-instalaciones-públicas-y-distribución): 10 % por cuerpo sólido convencional u otro natal, 15 % santuario, máximo cinco públicas distintas por sistema procedural; natales hasta tres adicionales sin otro comercio de recursos; Nul cero. Se barajan candidatos, instalaciones permanentes, sin propiedad territorial. Bases privadas solo en cuerpos sólidos explorados de convencional/santuario, no afectan límite público, afiliación, recursos ni cartografía compartida.

## Integración social (v0.30.0)

La presencia de jugadores conectados se muestra solo en la ubicación real actual (punto de entrada, planeta o luna); no listado ni recuento remoto por sistema/cuerpo. Compartir ubicación por mensaje es texto voluntario y estático, sin desbloqueos ni seguimiento. No cartografía colectiva ni desplazamiento automático en grupo. Las reglas de intercambio de mapas del bloque 08 se mantienen. Véase [social.md](social.md).

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta mapa 2D personal a escala espacial uniforme, tres estados (señal, cartografiado, visitado), color de afiliación conocida, seguridad separada, buscador/filtros/listado, escáner y rutas guardadas manuales. No radar ni fronteras rígidas dibujadas; no ampliar conocimiento por UI.

## Precisión técnica T05.1–T05.3 (11/12/2026)

La nomenclatura vigente es S#X#Y (ejemplo S#-32#14). Las coordenadas natales, circuito reservado, corredores, regiones y RNG se concretan en [T05](technical/universe-generation.md), checkpoint reconstruido parcialmente. No altera los pesos nominales funcionales ni la visibilidad de reservas. Pendiente completar el algoritmo exacto antes de implementar.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.5](technical/universe-generation/05-affiliation.md) concreta influencia y probabilidades por distancia, protección natal y dificultad Nul. No cambia cartografía ni topología previa. T05.4/A–C en [T05](technical/universe-generation.md).


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.5](consolidation/05-procedural-generation.md) completa planificador de conexiones opcionales con retroceso y grados viables, orden numérico, RNG, versiones, catálogo real y privacidad. Conserva geometría inicial, corredor y referencias T05. Topología depende del orden de exploración, contenido persistido compartido; no garantizar infinitud de ramas.
