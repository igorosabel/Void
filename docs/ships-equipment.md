# Bloque 05 — Naves y equipamiento

**Estado:** en curso · 6 de diciembre de 2026 · GDD v0.22.0.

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
- Un jugador puede adquirir y utilizar modelos de cualquier civilización jugable. Las naves Nul son enemigas; no se contempla adquisición inicial por jugadores. Su catálogo se diseñará aparte.
- La nave inicial es multipropósito de la raza del jugador; las seis variantes iniciales tienen características equivalentes antes de aplicar los modificadores raciales. Cada nave nueva se entrega con exactamente los mismos diez componentes universales básicos de categoría I instalados, independientemente de su modelo y fabricante. Se entrega con ambos depósitos completamente llenos (Veltrio y Astralio). Los créditos iniciales y estadísticas concretas siguen pendientes.
- Cada nave en propiedad conserva su nombre personalizable, modelo, componentes, combustible, daños e inventario. El nombre puede modificarse en cualquier momento; requisitos de nombre pendientes.

### 1.1. Identidad visual

Los modelos tendrán identidad visual propia de su civilización, en coherencia con las fichas raciales. Direcciones artísticas propuestas para desarrollar: Humanos, funcionales y modulares, metal y azul; Nexari, geometría mecánica y cian; Varkhan, robustez y cobre; Aqualis, formas fluidas y turquesa; Elyth, formas ligeras y violeta; Kryon, geometría mineral y dorado; Nul, estructuras oscuras, angulares, sin cabina reconocible y núcleos rojos. Las referencias externas y esquemas usados en conversación no son recursos oficiales. Se aprueban diferencias moderadas de prestaciones entre modelos de distintas civilizaciones de una misma clase; las seis multipropósito iniciales mantienen prestaciones base equivalentes. Las naves usan imágenes estáticas prediseñadas por modelo; no se generan proceduralmente ni cambian de aspecto al sustituir componentes. No se incluye personalización cromática en v1. Códigos comerciales estables por modelo, imágenes PNG cuadradas de nave completa en tres cuartos sobre fondo oscuro neutro, sin textos ni interfaz. El [catálogo de modelos y arte](ship-catalog.md) es la referencia de nombres, imágenes, convenciones y estado de aprobación: Humanos completo (6/6), Nexari con nombres aprobados y Nexus aprobada (1/6); restantes pendientes. Las estadísticas y precios concretos no se fijan en las ilustraciones.

## 2. Características inherentes y componentes

El modelo determina su aspecto, integridad máxima del casco y multiplicadores de especialización. Los componentes instalados determinan las estadísticas base de navegación, depósitos, carga, extracción y combate. Los multiplicadores del modelo permiten distinguir naves equipadas con las mismas piezas. Se conservan las ventajas y desventajas raciales del personaje; no se sustituyen por la raza fabricante de la nave. Fórmulas, combinación de modificadores, redondeo, valores iniciales y equilibrio pendientes. No se han aprobado los multiplicadores numéricos de los ejemplos.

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

Todas las naves tienen los mismos diez huecos: dos depósitos independientes, ambos extractores simultáneamente y una única posición de armamento. Un arma de mayor potencia (por ejemplo un cañón láser doble) sigue ocupando un solo hueco. El escudo absorbe daño primero; después intervienen el blindaje y el casco. La resolución concreta queda para el bloque 11. La tecnología de un tipo de componente es compatible con todos los modelos y razas, sin restricciones por fabricante ni componentes diferenciados por raza. El escáner estelar es un sistema integrado, no se introduce un hueco adicional ni mejoras de alcance. No se incorporan cuadrículas complejas de montaje. El funcionamiento de casco, escudo, blindaje y armamento se concretará en combate. Los componentes no sufren daños individuales; se mantiene la distinción entre estado del casco y escudo.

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
| Extractor mineral | Unidades por segundo | Rendimiento creciente |
| Extractor gaseoso | Unidades por segundo | Rendimiento creciente |
| Generador de escudo | Absorción de daño | Pendiente del bloque 11 |
| Blindaje | Resistencia al daño del casco | Pendiente del bloque 11 |
| Armamento | Capacidad ofensiva | Tecnologías y prestaciones, bloque 11 |

Se confirman cinco categorías de capacidad o rendimiento creciente, sin variantes dentro de cada categoría, para los dos depósitos, almacenamiento y los dos extractores. Motor de pulso: variantes equilibrada, rápida y eficiente. Hipermotor: variantes equilibrada, rápida, eficiente y de salto múltiple. Se mantiene la capacidad máxima inicial de tres conexiones; distribución exacta de variantes por categoría, prestaciones y compromisos pendientes. No se establece un componente universalmente óptimo para todos los usos. Los diez componentes iniciales de categoría I son idénticos en todas las naves nuevas; sus estadísticas efectivas dependen del modelo y del personaje. No hay desgaste por uso, mantenimiento ni daños individuales de componentes. Solo se reparan los daños de la nave según las futuras reglas de combate. Propiedades comunes propuestas: identificador, nombre, descripción, imagen, tipo, categoría, precio base, espacio ocupado como carga y disponibilidad comercial. Los nombres comerciales, estadísticas numéricas y reglas específicas de escudo, blindaje y armamento quedan pendientes de sus respectivos bloques.

### 2.4. Compra, transporte e instalación

Se pueden comprar componentes sin instalarlos, llevarlos como carga y utilizarlos posteriormente. Se permite conservar las piezas sustituidas, venderlas o montarlas en otra nave. Solo se instala o sustituye equipamiento en talleres, incluido el hangar personal. No se puede equipar desde cualquier ubicación solo por tener la pieza en el inventario. El hangar permite equipar otras naves propias allí almacenadas. La instalación o sustitución es instantánea y gratuita, tanto en talleres como en el hangar. No se permite sustituir un módulo de almacenamiento o un depósito si la capacidad efectiva resultante es inferior al contenido actual. Si el componente retirado no cabe, se permite venderlo al taller o cancelar la operación; en el hangar también se podrá utilizar el almacén si tiene capacidad. No se pierde automáticamente. No se ha aprobado un inventario ilimitado de piezas ni su volumen, peso o capacidad.

### 2.5. Talleres y existencias (confirmado)

Cinco categorías de talleres determinan la calidad máxima de los componentes que pueden comercializar: I hasta categoría I; II hasta II; III hasta III; IV hasta IV; V hasta V. No implica que todos ofrezcan todos los componentes de las categorías permitidas. Las existencias son finitas, compartidas entre jugadores y se reponen mediante una tarea recurrente nocturna. Se recupera expresamente la idea de reposición nocturna del proyecto anterior para limitar el aprovechamiento ilimitado de ofertas. No se fija hora, zona horaria, algoritmo de reposición, precios, cantidad por artículo ni tratamiento de compras/ventas concurrentes; se concretarán en comercio y diseño técnico. Los talleres natales de categoría I y mostrar la categoría de un taller en la cartografía son propuestas, no decisiones ratificadas. La aplicación de este principio a otros comerciantes NPC se desarrollará en el bloque 08 sin dar por aprobadas reglas específicas para todos sus inventarios.

## 3. Hangar personal y propiedad

- Disponible desde el registro, gratuito en nivel 1, seguro y situado en el planeta natal del jugador. También funciona como taller personal. La capacidad de naves y mercancías depende del nivel; esta regla sustituye el límite ilimitado anterior.
- Las naves inactivas permanecen almacenadas en él. Conservan estado individual y no se deterioran, consumen combustible ni pueden ser atacadas mientras están almacenadas.
- El jugador tiene una única nave activa. Puede consultar su colección desde cualquier lugar. El cambio ordinario es instantáneo únicamente estando disponible en su planeta natal; no es una convocatoria remota ni un viaje.
- Cada nave tiene inventario individual. Al cambiar de nave o enviar una al hangar conserva su carga, componentes instalados, combustible y daños. No se transfieren automáticamente objetos de una nave a otra.
- El hangar cuenta con un almacén personal de mercancías, distinto de las plazas de naves. Sirve de espacio intermedio para transferir recursos, componentes sin instalar y reservas de combustible entre naves. Puede consultarse desde cualquier ubicación; las transferencias ordinarias requieren presencia en el hangar natal. La transferencia automática al vender una nave es una excepción. Las unidades de ocupación se concretarán en el bloque 07.

### 3.1. Niveles y ampliaciones (confirmado)

- Diez niveles iniciales de hangar, ampliables desde administración. El nivel 1 incluye una nave en propiedad y 200 unidades de almacenamiento; el nivel 2, dos naves y 500 unidades. La nave activa cuenta para el límite de propiedad, incluso cuando está lejos del hangar.
- Para ampliar se requiere estar en el planeta natal, adquirir el nivel anterior y pagar créditos y recursos. La ampliación es instantánea; no hay requisitos de experiencia ni fabricación de componentes. El hangar tiene identidad visual propia de la civilización del personaje.
- No se puede comprar otra nave si se alcanza la capacidad del nivel actual, tampoco al elegir estrenarla inmediatamente: la nave anterior seguiría en propiedad. Hay que ampliar el hangar o vender una nave (sin incumplir el mínimo de una).
- Capacidades desde nivel 3, costes, recursos exigidos, origen de los recursos para pagar la ampliación y unidades de ocupación pendientes de los bloques 06/07/08/12/16. Los valores orientativos de la conversación no son definitivos. La ampliación no supone incorporar crafteo a v1.

## 4. Compra y venta de naves

### 4.1. Compra

En un astillero el comprador elige entre enviar la nueva nave al hangar natal y seguir utilizando la actual, o estrenar la nueva en el lugar de compra, enviando la anterior al hangar natal. Ambas posibilidades están aprobadas; constituyen excepciones explícitas al cambio ordinario exclusivo del hangar. No permiten convocar a distancia una nave que ya estuviera almacenada. El transporte al hangar es instantáneo y tiene un coste incluido en la operación de compra, desglosado del precio de la nave antes de confirmar. Ejemplo no definitivo: 300.000 créditos de nave + 10.000 de transporte = 310.000 créditos. La nave enviada conserva su estado e inventario; los depósitos de la nueva están llenos. No se cobra transporte si la compra se realiza en el planeta natal. Quedan por definir la tarifa y su posible relación con la distancia (bloque 08). Se comprueba que exista una plaza libre antes de comprar. Se mantiene la exclusividad de la acción principal en curso.

### 4.2. Venta

Desde cualquier taller, independientemente de su ubicación, se permite vender una nave almacenada en el hangar o la nave activa. El jugador debe conservar como mínimo una nave en propiedad. Vender una nave almacenada no requiere regresar al hangar. Vender la nave activa traslada al jugador a su planeta natal para que elija otra nave de su hangar. El traslado del personaje al planeta natal tras la venta de la nave activa es inmediato, no un rescate de una hora. Allí el jugador debe seleccionar otra nave de su propiedad; no se permite vender la última. La nave se vende con sus componentes instalados. Su inventario de carga se transfiere automáticamente al almacén personal del hangar, incluso si se vende lejos del planeta natal; lo que no quepa se pierde. Se debe distinguir la carga (incluidas las reservas de combustible transportadas como objetos) de los depósitos de la nave. El combustible de los depósitos se vende con la nave; las reservas como mercancía se transfieren al almacén natal. La carga se recupera siguiendo el orden del inventario de la nave, sin selección manual: se pierden las últimas mercancías que no quepan. La definición de un orden estable y el tratamiento de cantidades parciales y objetos indivisibles se concretarán en el bloque 07. Se propone previsualizar y confirmar las pérdidas. Quedan pendientes el coste si lo hubiera del traslado del personaje, el momento de abono, valoración y reglas de prevención de abusos (bloques 07/08).

## 5. Cuestiones pendientes antes de cerrar el bloque

- Catálogo funcional de componentes aprobado; quedan nombres comerciales, propiedades de datos definitivas, variantes concretas por categoría y estadísticas numéricas. No hay desgaste ni daños individuales.
- Completar [catálogo de naves](ship-catalog.md): 7/36 imágenes aprobadas, seis humanas en GitHub y NX-01 Nexus aprobada y guardada por el usuario, pendiente de verificar su subida. Siguiente imagen: NX-02 Vector (exploración). Nombres Humanos y Nexari aprobados. Modelos restantes y naves Nul pendientes; los valores de equilibrio se resolverán en los bloques 06, 08, 11 y 16.
- Diferidos: capacidades de hangar desde nivel 3, costes en créditos y recursos, inventario de origen de los recursos para ampliar, orden de recuperación de carga y objetos indivisibles, tarifas y reventa, parámetros de existencias y reposición nocturna de talleres, garantía de recuperación económica del jugador rescatado sin créditos. Se concretarán en sus bloques correspondientes. No se incorpora fabricación ni refinado a v1.
