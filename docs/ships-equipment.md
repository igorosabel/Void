# Bloque 05 — Naves y equipamiento

**Estado:** cerrado a nivel conceptual y gráfico · 6 de diciembre de 2026 · GDD v0.26.0.

[Volver al GDD](void-universe-gdd.md) · [Índice documental](README.md) · [Tiempo, acciones y navegación](time-actions-navigation.md)

Reglas conceptuales acordadas. Los nombres, estadísticas, precios e imágenes de ejemplo de los prototipos de conversación no son valores definitivos. No se inicia implementación.

## 1. Clases y modelos

Se aprueban seis clases de nave: todas pueden realizar cualquier actividad para la que dispongan del equipamiento necesario, sin exclusividad de clase, pero con distinta eficiencia.

| Clase | Especialización conceptual |
|---|---|
| Multipropósito | Equilibrio general; nave inicial |
| Exploración | Rapidez y autonomía de navegación |
| Minería | Extracción mineral |
| Recolección de gases | Extracción gaseosa |
| Transporte | Capacidad de carga |
| Combate | Capacidades ofensivas y defensivas |

- Cada una de las seis civilizaciones jugables tiene inicialmente un modelo de cada clase: 36 modelos. Cada modelo tendrá nombre, imagen, precio y características propias; el catálogo será ampliable. No se confunde clase funcional con modelo concreto ni con nave individual en propiedad.
- Un jugador puede adquirir y utilizar modelos de cualquier civilización jugable. Las naves Nul son enemigas; no se contempla adquisición inicial por jugadores. Cinco modelos de dificultad 1–5, catálogo separado aprobado.
- La nave inicial es multipropósito de la raza del jugador; las seis variantes iniciales tienen características equivalentes antes de aplicar los modificadores raciales. Cada nave nueva se entrega con exactamente los mismos diez componentes universales básicos de categoría I instalados, independientemente de su modelo y fabricante. Se entrega con ambos depósitos completamente llenos (Veltrio y Astralio). El saldo inicial aprobado es 5.000 créditos (bloque 08); estadísticas concretas pendientes.
- Cada nave en propiedad conserva su nombre personalizable, modelo, componentes, combustible, daños e inventario. El nombre puede modificarse en cualquier momento; requisitos de nombre pendientes.

### 1.1. Identidad visual

Los modelos tendrán identidad visual propia de su civilización, en coherencia con las fichas raciales. Direcciones artísticas propuestas para desarrollar: Humanos, funcionales y modulares, metal y azul; Nexari, geometría mecánica y cian; Varkhan, robustez y cobre; Aqualis, formas fluidas y turquesa; Elyth, formas ligeras y violeta; Kryon, geometría mineral y dorado; Nul, estructuras oscuras, angulares, sin cabina reconocible y núcleos rojos. Las referencias externas y esquemas usados en conversación no son recursos oficiales. Se aprueban diferencias moderadas de prestaciones entre modelos de distintas civilizaciones de una misma clase; las seis multipropósito iniciales mantienen prestaciones base equivalentes. Las naves usan imágenes estáticas prediseñadas por modelo; no se generan proceduralmente ni cambian de aspecto al sustituir componentes. No se incluye personalización cromática en v1. Códigos comerciales estables por modelo, imágenes WebP cuadradas de nave completa en tres cuartos sobre fondo oscuro neutro, sin textos ni interfaz. El [catálogo de modelos y arte](ship-catalog.md) es la referencia de nombres, imágenes, convenciones y estado de aprobación: 36 jugables y cinco Nul, 41/41 aprobadas y rutas WebP verificadas. Las estadísticas y precios concretos no se fijan en las ilustraciones.

## 2. Características inherentes y componentes

El modelo determina su aspecto, integridad máxima del casco y multiplicadores de especialización. Los componentes instalados determinan las estadísticas base de navegación, depósitos, carga, extracción y combate. Los multiplicadores del modelo permiten distinguir naves equipadas con las mismas piezas. Se conservan las ventajas y desventajas raciales del personaje; no se sustituyen por la raza fabricante de la nave. Las capacidades de carga y multiplicadores de clase están aprobados en [bloque 07](inventory-storage.md), con redondeo hacia abajo. Las estadísticas individuales de modelos y demás fórmulas, combinación de modificadores y equilibrio siguen pendientes.

### 2.1. Diez posiciones universales

| Hueco | Función |
|---|---|
| Motor de pulso | Velocidad interna (UA/s), consumo de Veltrio |
| Hipermotor | Velocidad interestelar (al/s), consumo de Astralio y capacidad de salto |
| Depósito de Veltrio | Capacidad de combustible interno |
| Depósito de Astralio | Capacidad de combustible interestelar |
| Almacenamiento | Capacidad de carga |
| Extractor mineral | Rendimiento de extracción de minerales |
| Extractor gaseoso | Rendimiento de extracción de gases |
| Generador de escudo | Protección mediante escudo |
| Armamento | Capacidad ofensiva |
| Blindaje | Protección estructural, independiente del escudo |

Todas las naves tienen los mismos diez huecos: dos depósitos independientes, ambos extractores simultáneamente y una única posición de armamento. Un arma de mayor potencia (por ejemplo un cañón láser doble) sigue ocupando un solo hueco. El escudo absorbe daño primero; después intervienen el blindaje y el casco. La resolución concreta está en [bloque 11](combat.md). La tecnología de un tipo de componente es compatible con todos los modelos y razas, sin restricciones por fabricante ni componentes diferenciados por raza. El escáner estelar es un sistema integrado, no se introduce un hueco adicional ni mejoras de alcance. No se incorporan cuadrículas complejas de montaje. El funcionamiento de casco, escudo, blindaje y armamento está definido en [combate](combat.md). Los componentes no sufren daños individuales; se mantiene la distinción entre estado del casco y escudo.

### 2.2. Categorías de equipamiento

Cinco categorías de calidad con posibles especializaciones dentro de cada una. Se propone la nomenclatura I (básica), II (mejorada), III (avanzada), IV (superior), V (excepcional). Un componente de categoría superior no tiene por qué superar a otro en todos los parámetros; por ejemplo, hipermotores orientados a velocidad, eficiencia o capacidad de salto. No son niveles ni requisitos de experiencia del personaje. La capacidad de salto sigue expresándose en conexiones enteras, con máximo inicial de tres según bloque 04. Se aprueba una disponibilidad comercial variable según el taller, con componentes más difíciles de encontrar para incentivar la exploración. La calidad no impone un único mejor componente en todas las prestaciones. Primero se definirán tipos y funciones, más adelante los nombres comerciales. Catálogo, precios, disponibilidad concreta y estadísticas definitivos pendientes. No hay fabricación ni refinado en v1.

### 2.3. Catálogo funcional aprobado

| Tipo | Estadísticas funcionales | Variantes |
|---|---|---|
| Motor de pulso | UA/s y unidades de Veltrio por UA | Equilibrado, rápido, eficiente |
| Hipermotor | al/s, unidades de Astralio por al, conexiones por salto | Equilibrado, rápido, eficiente, salto múltiple |
| Depósito de Veltrio | Capacidad | Creciente por categoría |
| Depósito de Astralio | Capacidad | Creciente por categoría |
| Almacenamiento | Capacidad de carga | Creciente por categoría |
| Extractor mineral | Unidades por acción (bloque 06) | Rendimiento creciente |
| Extractor gaseoso | Unidades por acción (bloque 06) | Rendimiento creciente |
| Generador de escudo | Absorción de daño | Equilibrado, reforzado, regeneración rápida |
| Blindaje | Resistencia al daño del casco | Una variante por categoría |
| Armamento | Capacidad ofensiva | Equilibrado, rápido (escudo), pesado (casco) |

Se confirman cinco categorías de capacidad o rendimiento creciente, sin variantes dentro de cada categoría, para los dos depósitos, almacenamiento y los dos extractores. Motor de pulso: variantes equilibrada, rápida y eficiente. Hipermotor: variantes equilibrada, rápida, eficiente y de salto múltiple. Se mantiene la capacidad máxima inicial de tres conexiones; distribución exacta de variantes por categoría, prestaciones y compromisos pendientes. No se establece un componente universalmente óptimo para todos los usos. Los diez componentes iniciales de categoría I son idénticos en todas las naves nuevas; sus estadísticas efectivas dependen del modelo y del personaje. No hay desgaste por uso, mantenimiento ni daños individuales de componentes. Solo se reparan los daños de la nave según las futuras reglas de combate. Propiedades comunes propuestas: identificador, nombre, descripción, imagen, tipo, categoría, precio base, espacio ocupado como carga y disponibilidad comercial. Los nombres comerciales, estadísticas numéricas y reglas específicas de escudo, blindaje y armamento quedan pendientes de sus respectivos bloques.

### 2.4. Compra, transporte e instalación

Se pueden comprar componentes sin instalarlos, llevarlos como carga y utilizarlos posteriormente. Se permite conservar las piezas sustituidas, venderlas o montarlas en otra nave. Solo se instala o sustituye equipamiento en talleres, incluido el hangar personal. No se puede equipar desde cualquier ubicación solo por tener la pieza en el inventario. El hangar permite equipar otras naves propias allí almacenadas. La instalación o sustitución es instantánea y gratuita, tanto en talleres como en el hangar. No se permite sustituir un módulo de almacenamiento o un depósito si la capacidad efectiva resultante es inferior al contenido actual. Si el componente retirado no cabe, se permite venderlo al taller o cancelar la operación; en el hangar también se podrá utilizar el almacén si tiene capacidad. No se pierde automáticamente. La ocupación de piezas por tipo y las capacidades abstractas están aprobadas en [bloque 07](inventory-storage.md).

### 2.5. Talleres y existencias (confirmado)

Cinco categorías de talleres determinan la calidad máxima de los componentes de su catálogo base: I hasta categoría I; II hasta II; III hasta III; IV hasta IV; V hasta V. No implica que todos ofrezcan todos los componentes de las categorías permitidas. Las existencias son finitas, compartidas entre jugadores y se reponen mediante una tarea recurrente nocturna. Se recupera expresamente la idea de reposición nocturna del proyecto anterior para limitar el aprovechamiento ilimitado de ofertas. El [bloque 08](economy-trade.md) aprueba reposición completa al inventario base, precios por tipo/categoría y coeficientes 0,80–1,20. Bloque 12 aprueba hora 03:00 UTC, cantidades, talleres natales I y consulta de categoría en mapa personal. Concurrencia pendiente. El principio de inventario base/actual y reseteo completo se aplica a mercados, abastecimiento, talleres y astilleros según bloque 08.

## 3. Hangar personal y propiedad

- Disponible desde el registro, gratuito en nivel 1, seguro y situado en el planeta natal del jugador. También funciona como taller personal. La capacidad de naves y mercancías depende del nivel; esta regla sustituye el límite ilimitado anterior.
- Las naves inactivas permanecen almacenadas en él. Conservan estado individual y no se deterioran, consumen combustible ni pueden ser atacadas mientras están almacenadas.
- El jugador tiene una única nave activa. Puede consultar su colección desde cualquier lugar. El cambio ordinario es instantáneo únicamente estando disponible en su planeta natal; no es una convocatoria remota ni un viaje.
- Cada nave tiene inventario individual. Al cambiar de nave o enviar una al hangar conserva su carga, componentes instalados, combustible y daños. No se transfieren automáticamente objetos de una nave a otra.
- El hangar cuenta con un almacén personal de mercancías, distinto de las plazas de naves. Sirve de espacio intermedio para transferir recursos, componentes sin instalar y reservas de combustible entre naves. Puede consultarse desde cualquier ubicación; las transferencias ordinarias requieren presencia en el hangar natal. La transferencia automática al vender una nave es una excepción. Las unidades de ocupación y transferencias directas están aprobadas en [bloque 07](inventory-storage.md).

### 3.1. Niveles y ampliaciones (confirmado)

- Diez niveles iniciales de hangar, ampliables desde administración. El nivel 1 incluye una nave en propiedad y 200 unidades de almacenamiento; el nivel 2, dos naves y 500 unidades. La nave activa cuenta para el límite de propiedad, incluso cuando está lejos del hangar.
- Para ampliar se requiere estar en el planeta natal, adquirir el nivel anterior y pagar créditos y recursos. La ampliación es instantánea; no hay requisitos de experiencia ni fabricación de componentes. El hangar tiene identidad visual propia de la civilización del personaje.
- No se puede comprar otra nave si se alcanza la capacidad del nivel actual, tampoco al elegir estrenarla inmediatamente: la nave anterior seguiría en propiedad. Hay que ampliar el hangar o vender una nave (sin incumplir el mínimo de una).
- Los diez niveles, capacidades, costes iniciales, materiales y unidades de ocupación están aprobados en [bloque 07](inventory-storage.md). Los materiales se consumen exclusivamente del almacén personal. El coste en créditos se conserva como valor inicial revisable en equilibrio; no hay fabricación.

## 4. Compra y venta de naves

### 4.1. Compra

En un astillero el comprador elige entre enviar la nueva nave al hangar natal y seguir utilizando la actual, o estrenar la nueva en el lugar de compra, enviando la anterior al hangar natal. Ambas posibilidades están aprobadas; constituyen excepciones explícitas al cambio ordinario exclusivo del hangar. No permiten convocar a distancia una nave que ya estuviera almacenada. El transporte al hangar es instantáneo y tiene un coste incluido en la operación de compra, desglosado del precio de la nave antes de confirmar. Tarifa aprobada: 3 % del valor base del modelo adquirido, mínimo 1.000 créditos; no depende de distancia, reputación ni raza. La nave enviada conserva su estado e inventario; los depósitos de la nueva están llenos. No se cobra transporte si la compra se realiza en el planeta natal. Véase [economía y comercio](economy-trade.md). Se comprueba que exista una plaza libre antes de comprar. Se mantiene la exclusividad de la acción principal en curso.

### 4.2. Venta

Desde cualquier taller, independientemente de su ubicación, se permite vender una nave almacenada en el hangar o la nave activa. El jugador debe conservar como mínimo una nave en propiedad. Vender una nave almacenada no requiere regresar al hangar. Vender la nave activa traslada al jugador a su planeta natal para que elija otra nave de su hangar. El traslado del personaje al planeta natal tras la venta de la nave activa es inmediato, no un rescate de una hora. Allí el jugador debe seleccionar otra nave de su propiedad; no se permite vender la última. La nave se vende con sus componentes instalados. Su inventario de carga se transfiere automáticamente al almacén personal del hangar, incluso si se vende lejos del planeta natal; lo que no quepa se pierde. Se debe distinguir la carga (incluidas las reservas de combustible transportadas como objetos) de los depósitos de la nave. El combustible de los depósitos se vende con la nave; las reservas como mercancía se transfieren al almacén natal. La carga se recupera siguiendo el orden del inventario de la nave, sin selección manual: se pierden las últimas mercancías que no quepan. Se aplica el orden interno de incorporación, con recuperación de cantidades parciales y salto de piezas indivisibles que no quepan. Se muestran las pérdidas antes de confirmar; véase [bloque 07](inventory-storage.md). Valoración de reventa aprobada en bloque 08: 50 % de estructura ajustada por integridad más componentes instalados, con modificadores comerciales; fórmula final y prevención de abusos pendientes. Las naves usadas vendidas no entran en stock comercial.

## 5. Cuestiones diferidas a diseño funcional y equilibrio

- Catálogo funcional de componentes aprobado; quedan nombres comerciales, propiedades de datos definitivas, variantes concretas por categoría y estadísticas numéricas. No hay desgaste ni daños individuales.
- Catálogo de naves completo (41/41). Estadísticas y precios pendientes, véase [catálogo](ship-catalog.md), [recursos](resources.md) y bloques 08, 11 y 16.
- Diferidos: ajuste económico de costes iniciales de ampliación, estadísticas individuales, tarifas y reventa, parámetros de existencias y reposición nocturna de talleres, garantía de recuperación económica del jugador rescatado sin créditos. Se concretarán en sus bloques correspondientes. No se incorpora fabricación ni refinado a v1.

## 6. Integración de combate (v0.28.0)

El bloque 11 define 15 armas (equilibrada/rápida/pesada por I–V), 15 generadores (equilibrado/reforzado/regeneración rápida), cinco blindajes, precios y estadísticas en [combat.md](combat.md). Armas atacan una vez por turno, factores escudo/casco, no intervalos independientes. Casco inherente, modificaciones raciales, recuperación pasiva de escudo, equipo inicial I equilibrado y blindaje I; taller natal oferta base de siete componentes I. Derrota conserva nave y equipo instalado; rescate y reparación según combate. [35 diseños](combat-components.md) aprobados, siete láminas aprobadas; 35/35 individuales WebP publicados (v0.29.1). Estadísticas individuales de naves jugables y resto de componentes pendientes.

## Integración del bloque 12 (v0.29.0)

[Instalaciones §2–6](installations.md): talleres natales I con todos los productos I (cinco unidades); categorías procedurales 50/25/15/8/2 %, catálogo base limitado, admite reventa de cualquier categoría. Instalación/retirada y reparación de cualquier categoría, tarifa pública aprobada, hostilidad bloquea servicio público. Astillero 70 % preferencia local; valoración de reventa sin margen adicional. Hangar puede equipar, reparar o repostar inactivas presentes, con una única acción principal; sin transferencias remotas, diez componentes obligatorios. Bases avanzadas no guardan naves ni ofrecen taller. Reset 03:00 UTC.

## Integración con progresión (bloque 14)

Sin requisitos de nivel/experiencia ni profesión personal; se permite adquirir e instalar directamente categorías superiores según disponibilidad, precio y servicios aprobados. Colección privada de 36 modelos jugables poseídos alguna vez, incluye inicial y persiste tras venta; reutilizar arte. Contadores de compras/ventas, modelos de componente instalados por primera vez, récord de posesión simultánea y logros de patrimonio/tecnología. [Progresión](progression.md) y [logros](achievement-catalog.md).

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta ficha de nave, diez tarjetas, desglose de prestaciones, comparador y consecuencias de sustitución/compra/venta. Software por civilización del personaje, marcos geométricos por fabricante de activa. [Arte](interface-art.md) deja componentes no bélicos pendientes del catálogo definitivo; no fijar estadísticas por ejemplos.


## Consolidación R01.1–3 y T13 — v0.38.0

Prevalecen las tablas aprobadas de [R01.1](consolidation/01-ships-races.md) y [R01.2](consolidation/02-components.md): 36 perfiles, 5 Nul, 93 componentes, precios/ocupaciones/estadísticas/nombres/códigos y 10 I iniciales. Seis multipropósito neutras; treinta con variación de fabricante incluida en el modelo persistido. Relay III–V, 58 no bélicos pendientes de ilustrar. No nuevas mecánicas. [Navegación](consolidation/03-navigation-recovery.md).


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[Fase gráfica C](consolidation/11-equipment-art-phase-c.md) y [manifiesto](catalogs/equipment-art-phase-c.json): 58 ilustraciones no bélicas,12 lienzos 3×2; no alterar estadísticas ni marcar arte publicado sin archivo comprobado. Próximo trabajo inmediato.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

Fase gráfica C cerrada: 12/12 lienzos, 58/58 WebP no bélicos publicados y aprobados (15 motores de pulso, 18 hipermotores, 10 depósitos, 5 CargoGrid, 5 extractores minerales, 5 gaseosos). Relay III–V y CargoGrid I–V corregidos. 93/93 componentes ilustrados (35 bélicos + 58 no bélicos). Inventario consolidado: 388 recursos (383 WebP + 5 PNG), sin recortes pendientes. Las 58 rutas se comprobaron en la conversación anterior según el checkpoint de continuidad; commit de publicación 51a962efe57cb4e8791626785b80ef923add32a5. Esta pausa no genera imágenes ni certifica dimensiones o contenido binario. No se modifican prestaciones, categorías, precios, códigos ni reglas.
