# Bloque 02 — Universo y generación procedural

**Estado:** en curso · Acuerdos hasta el 5 de diciembre de 2026 · GDD v0.13.0.

[Volver al GDD](void-universe-gdd.md) · [Índice documental](README.md) · [Historia común](lore/history.md)

Este documento registra las decisiones de diseño conceptual del nuevo Void Universe. Las propuestas y ejemplos no son reglas aprobadas. No se fija todavía una arquitectura, algoritmo de generación, esquema de datos ni stack tecnológico.

## 1. Estructura y estado inicial (confirmado)

- Universo único, compartido y persistente, representado a efectos jugables en dos dimensiones mediante coordenadas X e Y. Narrativamente no se limita a dos dimensiones.
- No existe un límite preestablecido visible para los jugadores. El espacio contiene zonas vacías y se amplía con la exploración, no mediante la generación previa de todos los sistemas.
- Al inaugurar el juego solo existirán seis sistemas estelares, los natales de las razas jugables, diseñados manualmente. El resto de sistemas se descubrirán a medida que se explora. No habrá sistemas Nul ni santuarios adicionales materializados inicialmente.
- Los sistemas generados permanecen en el universo compartido. Su ubicación es estable y no se modifica al cambiar su nombre.
- La distancia orientativa entre sistemas natales será de unos 20–30 saltos. El objetivo debe medirse sobre la red de conexiones, con saltos básicos; está pendiente precisar si se aplica a los natales vecinos o a todos los pares y cómo se situarán exactamente. No equivale necesariamente a una distancia geométrica fija.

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

**Propuesta de garantía de expansión:** limitar la aleatoriedad para que ningún componente de origen quede permanentemente cerrado antes de conectarse con el resto y permanezca una frontera global capaz de crecer indefinidamente. Una posibilidad es reservar conexiones hacia sistemas futuros y recorridos de enlace entre regiones, sin materializarlos ni revelarlos al jugador hasta explorarlos. Se permiten ramas terminales y circuitos siempre que no consuman todas las posibilidades de expansión o impidan conectar las regiones natales. No se modifica una conexión existente ni se añade una cuarta. El método concreto está pendiente.

**Pendiente:** asignar el grado objetivo y las conexiones desde el principio o reservar parte de ellas hasta la exploración; probabilidad de enlazar con un sistema existente; distancia geométrica máxima de una conexión; coordenadas iniciales y reglas para garantizar conectividad, separación y expansión. La restricción de tres se aplica también a conexiones futuras reservadas cuando estas ocupen un enlace definitivo. No se presupone que una señal detectada pueda cambiar arbitrariamente.

## 3. Exploración, escáner y navegación

**Confirmado:**

- El escáner estelar permite descubrir destinos conectados al sistema actual. La exploración avanza paso a paso, sistema a sistema. El escáner no concede saltos de exploración hacia sistemas no adyacentes.
- Las naves de exploración se diferenciarán por su rapidez, no por mayor alcance de escaneo. No se ha aprobado un sistema de mejoras de escáner para revelar más información.
- Se contempla que motores más avanzados permitan recorrer varias conexiones de rutas conocidas, sin sustituir el descubrimiento individual de nuevos sistemas. El alcance, tiempos, costes, tratamiento de sistemas intermedios y Nul se resolverán en los bloques de navegación y naves.

**Propuesta de funcionamiento:** el escáner revela las conexiones aún desconocidas del sistema; su resultado debe ser coherente para todos los jugadores y no cambiar por repetir la operación. Las señales revelan posición o destino potencial, sin desvelar necesariamente raza o composición. Los detalles de información y persistencia de señales quedan por concretar. Al llegar por primera vez a unas coordenadas no materializadas se genera y registra el sistema; si ya existe se reutiliza sin duplicarlo. Si dos jugadores llegan simultáneamente, solo uno puede ser el primer descubridor y recibir la recompensa; la resolución de empates queda pendiente. Si un jugador llega a un sistema ya descubierto por otro, obtiene conocimiento personal pero no una nueva recompensa de primer descubrimiento. El momento exacto de reserva y materialización se definirá en el diseño funcional.

## 4. Descubrimientos, nombres y recompensas

**Confirmado:**

- Los nuevos sistemas reciben automáticamente un nombre a partir de sus coordenadas, con el patrón `S-{X}#{Y}`. Ejemplo: `S-132#-87` para X=132, Y=-87. No se usará IA para generar nombres. Los sistemas natales conservan sus nombres propios.
- Los nombres de los sistemas son únicos en todo el universo.
- El primer descubridor se registra permanentemente, recibe una recompensa en créditos de cuantía variable y puede cambiar el nombre del sistema en cualquier momento, respetando la unicidad.
- El descubrimiento no otorga propiedad territorial, derechos exclusivos sobre recursos ni cambio de pertenencia racial.

**Propuestas:** usar identidad estable independiente del nombre, conservar fecha de descubrimiento y vincular el descubridor a la identidad del personaje aunque cambie su nombre público. Reservar el patrón automático para el juego para evitar colisiones con futuros sistemas. Valorar características del sistema para calcular la recompensa (planetas, rareza o peligrosidad). El renombrado sin coste, las normas de contenido y normalización, y la gestión de nombres de sistemas natales quedan pendientes de concreción. No se ha fijado ninguna cantidad de créditos.

## 5. Conocimiento individual e intercambio cartográfico

**Confirmado:** el universo es común, pero cada jugador dispone de su propio mapa. El conocimiento de otro jugador no aparece automáticamente en el mapa personal. Los jugadores podrán compartir o intercambiar sus mapas completos mediante el comercio. No se seleccionarán sistemas individuales para ocultarlos en el intercambio.

**Propuesta de detalle:** compartir copia del conocimiento en el momento del intercambio, sin perder el propio ni recibir automáticamente futuras actualizaciones. Incorporar el mapa completo a la oferta comercial, a cambio de otro mapa, créditos, recursos o como regalo; al recibirlo se fusiona con el conocimiento ya disponible. No se transfieren autoría del descubrimiento ni derechos de renombrado. Las condiciones de comercio, alcance de los datos compartidos, posibilidad de reenviar mapas adquiridos y tratamiento de información desactualizada quedan pendientes.

Estados de conocimiento propuestos (por jugador): desconocido, detectado por escáner, cartografiado mediante información recibida y visitado personalmente. Se distinguirá el estado personal de la existencia y descubrimiento global del sistema. Estadísticas de exploración sin experiencia ni niveles: visitados, cartografiados y primeros descubrimientos, como propuesta.

## 6. Distribución racial y seguridad

**Confirmado:**

- Cada sistema pertenece a una civilización y esa pertenencia es fija. No se genera en función de la raza del jugador que lo descubre.
- Existen zonas de influencia alrededor de los sistemas natales: cerca de un sistema natal es más probable encontrar sistemas de su civilización. Se permiten otras razas en esas zonas, fronteras irregulares y mezclas. No se han definido fronteras rígidas.
- Los Nul son poco frecuentes cerca de los sistemas natales y más frecuentes en regiones alejadas de las seis civilizaciones. Se quiere evitar que un principiante se enfrente a Nul en su primer salto.
- Los sistemas Nul no se conquistan ni liberan. Sus reglas PvE y temporizadores confirmados permanecen en el [GDD](void-universe-gdd.md); no se cambian aquí.
- Sistemas natales y santuarios no permiten combates. No se presupone que todos los sistemas ordinarios no Nul sean seguros frente a PvP.

**Propuestas pendientes:** excluir a los Nul de los vecinos directos de los seis natales; incrementar su probabilidad gradualmente fuera de una zona inicial de protección; usar distancia a los sistemas natales y variación espacial estable para asignar probabilidades raciales. La distancia relevante (geométrica, por saltos u otra) y los porcentajes se definirán posteriormente. El límite de presencia Nul en regiones muy alejadas, el tratamiento de la influencia de las seis razas en un universo abierto, la proporción y distribución de santuarios y su pertenencia racial se deben acordar. No se han fijado probabilidades ni radios de protección.

## 7. Próximas decisiones

1. Coordenadas enteras o continuas; escala, separación mínima y distancia máxima de conexiones; disposición de sistemas natales y significado exacto de 20–30 saltos.
2. Generación con conexiones definitivas o reservas, reglas para conectar con sistemas existentes, y garantías de expansión y conectividad sin alterar el límite de tres.
3. Protección Nul de los vecinos directos y distribución progresiva de razas y santuarios.
4. Información concreta que devuelve el escáner, estados del mapa, contenido completo del intercambio y reglas de renombrado y recompensa.
5. Detalles de estrellas, planetas, lunas, navegación, combate, economía y equipamiento en sus bloques correspondientes.

El bloque 02 no se considera cerrado. Los ejemplos gráficos y cifras de la conversación, salvo los acuerdos expresos, no son parámetros definitivos.
