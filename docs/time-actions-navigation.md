# Bloque 04 — Tiempo, acciones y navegación

**Estado:** en curso; tiempo, acciones individuales, exploración temporal, pantalla Sistema y navegación orbital aprobados · 5 de diciembre de 2026 · GDD v0.16.0.

[Volver al GDD](void-universe-gdd.md) · [Índice documental](README.md) · [Universo](universe.md) · [Cuerpos celestes](celestial-bodies.md)

Este documento recoge decisiones de diseño conceptual, no una especificación técnica ni una autorización para iniciar desarrollo. Los valores ilustrativos se distinguen de las reglas aprobadas.

## 1. Tiempo y persistencia

- El juego funciona en tiempo real, sin turnos. Cerrar el navegador no detiene el universo ni las acciones ordinarias que el jugador haya iniciado.
- Viajes interestelares e internos, exploración, extracción de minerales o gases y reparaciones continúan hasta su finalización aunque el jugador se desconecte. No se inicia automáticamente una acción siguiente ni se repite indefinidamente una acción terminada.
- El tiempo de referencia es el del servidor, no el reloj manipulable del dispositivo. Conceptualmente se conservarán inicio y fin previsto de la acción; el método de resolución persistente y de entrega de resultados queda para diseño funcional/técnico.
- Conexión y estado de actividad son conceptos independientes. Un jugador puede estar desconectado y viajando, por ejemplo.
- Se mantiene la protección frente a nuevos ataques a jugadores desconectados y la regla de reinicio de la cuenta atrás de los Nul al reconectar o volver a entrar en su sistema. El combate ya iniciado, la llegada a un sistema hostil estando desconectado y la interrupción de acciones por combate se concretarán sin modificar unilateralmente las reglas del bloque 01.

## 2. Acciones individuales

El jugador tiene una única nave activa y solo puede iniciar una acción principal a la vez. No hay colas, automatización de cadenas de acciones ni inicio anticipado de la siguiente. La acción siguiente requiere una intervención del jugador después de concluir la anterior (o de una cancelación válida, cuyas reglas están pendientes).

Estados conceptuales: disponible, viaje interestelar, viaje interno, exploración de cuerpo celeste, extracción de minerales, extracción de gases, reparación y combate. El catálogo definitivo se ampliará cuando corresponda; no fija todavía reglas de interrupción o combate.

Durante una acción principal se podrá consultar mapas, fichas, inventarios, vestigios, estadísticas, planificar rutas y comunicarse con otros jugadores. No se podrá iniciar otro viaje, exploración, extracción ni cambiar de nave activa mientras se usa la actual. Las operaciones de comercio, instalaciones independientes, refinado o fabricación deberán definir sus propias reglas de compatibilidad; no se presuponen tareas en paralelo.

La interfaz conservará una barra global de acción visible independientemente de la pantalla consultada, con acción, destino/recurso cuando proceda, progreso y tiempo restante. La posibilidad de cancelar y la forma de notificar resultados están pendientes. Los prototipos de conversación son referencias de interacción, no diseños definitivos.

## 3. Ubicación y navegación

### 3.1. Interestelar

- Se mantienen las coordenadas galácticas, conexiones y reglas de descubrimiento del [bloque 02](universe.md). Distancia en años luz (al), velocidad interestelar en al/s; duración de salto básico `t = d / v`.
- Al llegar a un sistema la nave queda en un punto general de entrada, no en un planeta ni luna elegidos automáticamente. Desde allí puede consultar el sistema, usar el escáner gratuito e instantáneo o iniciar un viaje permitido.
- El punto de entrada debe tener una ubicación definida para calcular desplazamientos internos; sus coordenadas y relación con el centro orbital están pendientes. También queda pendiente desde qué ubicaciones se permite escanear o salir del sistema sin desplazamiento previo.
- No se fija todavía el comportamiento de rutas de varios saltos ni de los motores avanzados.

### 3.2. Interna

- No hay pilotaje manual, movimiento libre ni selección de coordenadas de destino por el jugador. Se selecciona un planeta o una luna y se inicia explícitamente el viaje. No es necesario explorar o visitar previamente el planeta padre para viajar directamente a una de sus lunas.
- La ubicación puede ser el punto general del sistema, un planeta, una luna o un desplazamiento en curso. No se viaja directamente a las estrellas ni a otros objetos centrales. Los gigantes gaseosos y helados se visitan desde la nave, sin aterrizaje en superficie.
- Las naves tienen dos características de velocidad independientes: interestelar (al/s) e interna (UA/s), conceptualmente motores distintos. No se fija su denominación comercial, valores, equipo, consumo ni fórmula de mejoras.
- Las distancias internas se expresan en unidades astronómicas (UA). Se calculan a partir de las posiciones orbitales dinámicas, no de píxeles de la pantalla ni únicamente del radio orbital respecto al centro.
- Al iniciar un desplazamiento se toma la distancia entre origen y destino en ese instante y se fija su duración `t = d / v`, con distancia en UA y velocidad interna en UA/s. El destino continúa moviéndose, pero la duración no se recalcula. Al completar la acción la nave llega al cuerpo en su posición actual. No se simulan trayectorias físicas de interceptación.
- Si el jugador está ubicado en un planeta/luna, su ubicación de referencia acompaña al cuerpo en su órbita. El indicador de nave y la animación de viaje serán representaciones visuales de estados, no un sistema de pilotaje ni una fuente de distancias. El tratamiento de cancelación, viajes de duración mínima y redondeos queda pendiente.

## 4. Movimiento orbital

**Confirmado:** órbitas circulares y bidimensionales, movimiento lento, perceptible, continuo y sincronizado por tiempo del servidor. No hay simulación gravitatoria ni necesidad de ejecutar continuamente una simulación física en el servidor.

Se propone representar cada órbita mediante radio en UA, período, fase inicial, sentido y referencia temporal común. La posición angular resulta del tiempo transcurrido y el período; las posiciones de las lunas se obtienen sumando su posición relativa a la posición actual del planeta padre. Es un modelo conceptual, no una elección de estructura de datos. Para calcular la distancia entre dos cuerpos se utilizan sus posiciones en un mismo sistema de referencia, incluidas las lunas de planetas diferentes.

Los períodos se adaptarán al ritmo del juego y serán configurables desde administración. Ejemplos orientativos: planeta interior 5 minutos, intermedio 10, exterior 20; luna interior 3 minutos, exterior 8. No son valores de equilibrio definitivos. La aplicación de cambios de configuración a órbitas existentes debe definirse sin provocar saltos de posición ni cambios inesperados en viajes en curso.

En sistemas simples, binarios, triples o con otros objetos centrales, los 1–3 objetos se muestran agrupados en el centro; todos los planetas orbitan alrededor de un centro común. No se simulan órbitas independientes de los objetos estelares. Su presencia es estética e informativa, sin interacción, peligro automático, extracción o restricciones directas de navegación. El bloque 03 había aprobado además que el tipo de estrella y la posición orbital condicionaran la generación planetaria: queda por precisar si la nueva indicación de carácter puramente estético también elimina ese condicionante de generación. Hasta aclararlo no se cambia la regla anterior de generación.

## 5. Pantalla «Sistema» (aprobada conceptualmente)

Una sola pantalla con tres niveles de profundidad. Se utiliza el generador visual procedural común del bloque 03, también para los cuerpos natales. No se generan imágenes especiales para estos últimos.

### 5.1. Nivel Sistema

- Centro: estrella, estrellas u otros objetos centrales, agrupados si hay varios.
- Círculos visibles para las órbitas de los planetas, con cada planeta sobre su propia órbita en movimiento. No se muestran lunas en este nivel.
- Panel contextual: información general del sistema, objetos centrales, planetas, escáner y conexiones/acciones de viaje interestelar permitidas según el conocimiento y estado del jugador.
- Pasar el ratón sobre un planeta lo resalta; hacer clic o pulsar en táctil realiza una transición visual de zoom al planeta. Se oculta el resto del sistema.

### 5.2. Nivel Planeta

- Planeta seleccionado en el centro, con círculos de las órbitas de sus lunas y cada luna sobre su órbita en movimiento. No se muestran otros planetas ni objetos centrales del sistema.
- Las lunas se muestran directamente en esta representación; no existe una acción separada «ver las lunas». Si no tiene lunas, el planeta permanece solo en el centro.
- Panel contextual: nombre, imagen, categoría e información física; estado de conocimiento; recursos e instalaciones conocidos; acciones válidas (viajar, explorar, extraer o utilizar servicios según corresponda). Un cuerpo inexplorado y desconocido no revela sus recursos ni instalaciones. La información cartográfica recibida se puede consultar sin estar físicamente allí.
- Resaltado de luna al pasar el ratón; clic/pulsación hace zoom a la luna y oculta el resto.

### 5.3. Nivel Luna

- La luna aparece sola y centrada, sin órbitas de otros cuerpos.
- Panel contextual equivalente al de planeta, con ficha, estado de conocimiento, recursos, instalaciones y acciones válidas.

### 5.4. Navegación y estado de la nave

- Migas de pan en la parte superior (ejemplo: `Sol > Tierra > Luna`). Cada nivel anterior permite volver directamente sin desplazamiento físico. La transición de zoom no es una acción jugable ni consume tiempo, combustible o créditos de viaje.
- El jugador puede consultar planetas y lunas aunque esté realizando otra acción o aunque no haya visitado/explorado los cuerpos. Para explorar, extraer y usar instalaciones se necesita estar en la ubicación correspondiente y cumplir sus requisitos; la selección de una ficha no inicia ningún viaje. Se conservan las reglas de cartografía compartida del bloque 03.
- Un indicador identifica la ubicación actual de la nave. Durante un viaje puede mostrarse una animación de desplazamiento, manteniendo el temporizador fijado al partir. No debe confundirse la ubicación real con el cuerpo seleccionado visualmente.
- Escritorio: representación orbital a la izquierda, ficha contextual a la derecha. Móvil: representación arriba, ficha debajo. Migas de pan arriba y barra de acción global disponible.

### 5.5. Escala visual e interacción

- Los tamaños y distancias representados no estarán estrictamente a escala astronómica. Los radios de órbita se adaptan al espacio disponible sin perder el orden orbital; el tiempo de viaje usa las distancias en UA del modelo, nunca la escala dibujada.
- Sí se respetará una escala relativa de tamaños: un cuerpo físicamente mayor debe resultar visualmente mayor que otro menor en la misma vista. Se establecerán tamaños de representación mínimo y máximo y una relación porcentual dependiente del radio físico. La función exacta de normalización (lineal o comprimida), límites y tratamiento de valores iguales se definirán en el diseño visual; no se impone una escala absoluta común entre los tres niveles de zoom.
- El área interactiva será mayor que la imagen cuando sea necesario, especialmente en cuerpos pequeños y pantallas táctiles. Resaltado visual al pasar el ratón, sin exigir hover para poder seleccionar en móvil.
- La velocidad debe permitir seleccionar cómodamente todos los cuerpos sin perseguirlos con el puntero o el dedo. El movimiento seguirá siendo perceptible. Se probarán velocidades máximas en pantalla, separación entre órbitas, tamaños de objetivos, resolución de solapamientos y accesibilidad en escritorio y móvil. No se ha aprobado detener órbitas al pasar el ratón ni modificar la posición real de un cuerpo por interacción visual.
- El prototipo orbital interactivo de la conversación del 5 de diciembre de 2026 ha sido aceptado como referencia conceptual: tres niveles, cuerpos seleccionables en movimiento, órbitas visibles y migas de pan. No se considera código de producción ni fija la tecnología de renderizado de la escena. El generador de representaciones de cuerpos seguirá siendo SVG según el bloque 03.

## 6. Exploración temporal de planetas y lunas

- Acción individual gratuita; debe iniciarse explícitamente en el cuerpo correspondiente. Al finalizar, revela su catálogo fijo de recursos e instalaciones. No hay exploración a pie, supervivencia ni búsqueda adicional obligatoria de instalaciones.
- Duración dependiente del radio físico del cuerpo (km), mediante una tasa de exploración y límites mínimo y máximo configurables. Modelo aprobado: `t = max(t_min, min(t_max, radio / tasa))`, donde la tasa se expresa en km/s. Ejemplo de parámetros iniciales para revisar: 100 km/s, mínimo 5 s, máximo 180 s. No se fijan como estadísticas definitivas de las naves ni como valores de equilibrio irrevocables.
- Ejemplos con esos parámetros: Luna (1.737 km) 17,37 s; Tierra (6.371 km) 63,71 s; Júpiter (69.911 km) 180 s por el límite máximo. Tamaños y tiempos ilustrativos.
- La primera exploración global completada otorga la recompensa correspondiente una sola vez; sistema > planeta > luna. El conocimiento personal adquirido por mapas no equivale a visita física ni otorga recompensa. El permiso de renombrado pertenece al descubridor del sistema, no al explorador del cuerpo; los cuerpos natales son inmutables para jugadores. Véase [bloque 03](celestial-bodies.md) para el detalle, incluida la excepción de los seis planetas natales ya explorados sin recompensa.

## 7. Pendientes del bloque 04

La pantalla Sistema, los principios temporales y la navegación orbital quedan cerrados conceptualmente; el bloque 04 completo sigue abierto.

- Precisar el alcance de «puramente estético» de los objetos centrales frente al condicionante de generación del bloque 03.
- Combustible, energía, consumo, abastecimiento y relación con los dos motores.
- Cancelación de acciones, efectos sobre costes y resultados parciales, y ubicación tras cancelar viajes.
- Planificación de rutas, saltos múltiples, tratamiento de destinos/intermedios conocidos y Nul; no introducir colas de acciones sin nuevo acuerdo.
- Finalización estando desconectado, entrega y notificaciones de resultados, concurrencia y reconciliación al volver. El principio de persistencia sí está confirmado.
- Coordenadas del punto de entrada, requisitos de escaneo y salida, redondeo y mínimos de viajes, parámetros y coherencia de órbitas, rendimiento y escala visual. La definición de tecnología y pruebas se reserva al diseño técnico/visual.
- Combate ya iniciado e interrupciones: bloque 11; características y mejoras de naves: bloque 05; extracción: bloque 06; interfaz definitiva: bloque 15.

Siguiente parte de trabajo: resolver los detalles que queden abiertos de la pantalla/navegación y abordar combustible, cancelación y rutas antes de cerrar formalmente todo el bloque 04.
