# Bloque 04 — Tiempo, acciones y navegación

**Estado:** cerrado a nivel conceptual · 5 de diciembre de 2026 · GDD v0.27.0.

[Volver al GDD](void-universe-gdd.md) · [Índice documental](README.md) · [Universo](universe.md) · [Cuerpos celestes](celestial-bodies.md)

Este documento recoge decisiones de diseño conceptual, no una especificación técnica ni una autorización para iniciar desarrollo. Los valores ilustrativos se distinguen de las reglas aprobadas.

## 1. Tiempo y persistencia

- El juego funciona en tiempo real, sin turnos. Cerrar el navegador no detiene el universo ni las acciones ordinarias que el jugador haya iniciado.
- Viajes interestelares e internos, exploración, extracción de minerales o gases, recarga de emergencia, rescate de emergencia y reparaciones continúan hasta su finalización aunque el jugador se desconecte. No se inicia automáticamente una acción siguiente ni se repite indefinidamente una acción terminada.
- El tiempo de referencia es el del servidor, no el reloj manipulable del dispositivo. Conceptualmente se conservarán inicio y fin previsto de la acción; el método de resolución persistente y de entrega de resultados queda para diseño funcional/técnico.
- Conexión y estado de actividad son conceptos independientes. Un jugador puede estar desconectado y viajando, por ejemplo.
- Se mantiene la protección frente a nuevos ataques a jugadores desconectados y la regla de reinicio de la cuenta atrás de los Nul al reconectar o volver a entrar en su sistema. El combate ya iniciado, la llegada offline a Nul y la interrupción de acciones están definidos en [combate](combat.md), conservando reglas del bloque 01.

## 2. Acciones individuales

El jugador tiene una única nave activa y solo puede iniciar una acción principal a la vez. No hay colas, automatización de cadenas de acciones ni inicio anticipado de la siguiente. La acción siguiente requiere una intervención del jugador después de concluir la anterior (o de una cancelación válida, según el apartado 8).

Estados conceptuales: disponible, viaje interestelar, viaje interno, exploración de cuerpo celeste, extracción de minerales, extracción de gases, reparación, recarga de emergencia, rescate de emergencia y combate. El catálogo definitivo se ampliará cuando corresponda; no fija todavía reglas de interrupción o combate.

Durante una acción principal se podrá consultar mapas, fichas, inventarios, vestigios, estadísticas, planificar rutas y comunicarse con otros jugadores. No se podrá iniciar otro viaje, exploración, extracción ni cambiar de nave activa mientras se usa la actual. Las reglas de cambio en hangar, compra con estreno inmediato y venta de la nave activa se recogen en el [bloque 05](ships-equipment.md); no se consideran excepciones a la exclusividad de una acción principal en curso. El traslado al hangar de una nave por compra y el traslado del personaje al planeta natal por venta de la nave activa son instantáneos; no equivalen al rescate de emergencia. La instalación de componentes en taller o hangar es instantánea y gratuita. El comercio accesible durante la recarga de emergencia está permitido; la compatibilidad de otras operaciones comerciales o instalaciones se concretará en sus bloques. No se incluyen refinado ni fabricación en la versión 1.

La interfaz conservará una barra global de acción visible independientemente de la pantalla consultada, con acción, destino/recurso cuando proceda, progreso y tiempo restante. Se muestra cancelación solo para acciones cancelables y avisos de finalización según los apartados 8 y 10. Los prototipos de conversación son referencias de interacción, no diseños definitivos.

## 3. Ubicación y navegación

### 3.1. Interestelar

- Se mantienen las coordenadas galácticas, conexiones y reglas de descubrimiento del [bloque 02](universe.md). Distancia en años luz (al), velocidad interestelar en al/s; duración de salto básico `t = d / v`.
- Al llegar a un sistema la nave queda en un punto general de entrada, no en un planeta ni luna elegidos automáticamente. Desde allí puede consultar el sistema, usar el escáner gratuito e instantáneo o iniciar un viaje permitido.
- El punto de entrada debe tener una ubicación definida para calcular desplazamientos internos; sus coordenadas y relación con el centro orbital están pendientes. Se permite iniciar un salto interestelar directamente desde cualquier planeta o luna sin regresar al punto de entrada. T04.5.2 aprueba el escáner desde cualquier ubicación estacionaria del sistema (entrada, planeta o luna), con nave activa y estando disponible.
- Las rutas y saltos múltiples se rigen por el apartado 9.

### 3.2. Interna

- No hay pilotaje manual, movimiento libre ni selección de coordenadas de destino por el jugador. Se selecciona un planeta o una luna y se inicia explícitamente el viaje. No es necesario explorar o visitar previamente el planeta padre para viajar directamente a una de sus lunas.
- La ubicación puede ser el punto general del sistema, un planeta, una luna o un desplazamiento en curso. No se viaja directamente a las estrellas ni a otros objetos centrales. Los gigantes gaseosos y helados se visitan desde la nave, sin aterrizaje en superficie.
- Las naves tienen dos características de velocidad independientes: interestelar (al/s) e interna (UA/s), conceptualmente motores distintos. Se diferencian sus depósitos y combustibles según el apartado 7; los combustibles son Veltrio (motor de pulso) y Astralio (hipermotor); las estadísticas definitivas quedan pendientes.
- Las distancias internas se expresan en unidades astronómicas (UA). Se calculan a partir de las posiciones orbitales dinámicas, no de píxeles de la pantalla ni únicamente del radio orbital respecto al centro.
- Al iniciar un desplazamiento se toma la distancia entre origen y destino en ese instante y se fija su duración `t = d / v`, con distancia en UA y velocidad interna en UA/s. El destino continúa moviéndose, pero la duración no se recalcula. Al completar la acción la nave llega al cuerpo en su posición actual. No se simulan trayectorias físicas de interceptación.
- Si el jugador está ubicado en un planeta/luna, su ubicación de referencia acompaña al cuerpo en su órbita. El indicador de nave y la animación de viaje serán representaciones visuales de estados, no un sistema de pilotaje ni una fuente de distancias. Los viajes no se pueden cancelar una vez iniciados. Duraciones mínimas y redondeos quedan pendientes.

## 4. Movimiento orbital

**Confirmado:** órbitas circulares y bidimensionales, movimiento lento, perceptible, continuo y sincronizado por tiempo del servidor. No hay simulación gravitatoria ni necesidad de ejecutar continuamente una simulación física en el servidor.

Se aprueba que cada planeta y luna tenga su radio orbital propio persistente en UA (respecto a centro del sistema o planeta padre, respectivamente); se mantiene el modelo de período, fase inicial, sentido y referencia temporal común. El esquema definitivo de entidades queda pendiente. La posición angular resulta del tiempo transcurrido y el período; las posiciones de las lunas se obtienen sumando su posición relativa a la posición actual del planeta padre. Es un modelo conceptual, no una elección de estructura de datos. Para calcular la distancia entre dos cuerpos se utilizan sus posiciones en un mismo sistema de referencia, incluidas las lunas de planetas diferentes.

Los períodos se adaptarán al ritmo del juego y serán configurables desde administración. Ejemplos orientativos: planeta interior 5 minutos, intermedio 10, exterior 20; luna interior 3 minutos, exterior 8. No son valores de equilibrio definitivos. La aplicación de cambios de configuración a órbitas existentes debe definirse sin provocar saltos de posición ni cambios inesperados en viajes en curso.

En sistemas simples, binarios, triples o con otros objetos centrales, los 1–3 objetos se muestran agrupados en el centro; todos los planetas orbitan alrededor de un centro común. No se simulan órbitas independientes de los objetos estelares. Su presencia es estética e informativa, sin interacción, peligro automático, extracción o restricciones directas de navegación. Confirmado: el tipo de objeto central y la posición orbital condicionan la generación de planetas, y cada planeta condiciona la generación de sus lunas. Una vez generado el sistema, los objetos centrales son estéticos e informativos; no producen daños, penalizaciones ni efectos especiales. El movimiento orbital sigue afectando a los desplazamientos internos.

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
- El jugador puede consultar planetas y lunas de sistemas visitados aunque esté realizando otra acción o aunque no haya explorado esos cuerpos. Para explorar, extraer y usar instalaciones se necesita estar en la ubicación correspondiente y cumplir sus requisitos; la selección de una ficha no inicia ningún viaje. Se aplican las reglas actualizadas de cartografía compartida del [bloque 08](economy-trade.md): no se reciben datos de cuerpos mediante mapas.
- Un indicador identifica la ubicación actual de la nave. Durante un viaje puede mostrarse una animación de desplazamiento, manteniendo el temporizador fijado al partir. No debe confundirse la ubicación real con el cuerpo seleccionado visualmente.
- Escritorio: representación orbital a la izquierda, ficha contextual a la derecha. Móvil: representación arriba, ficha debajo. Migas de pan arriba y barra de acción global disponible.

### 5.5. Escala visual e interacción

- Los tamaños y distancias representados no estarán estrictamente a escala astronómica. Los radios de órbita se comprimen en función de sus valores reales, adaptados al espacio sin perder el orden ni homogeneizar las separaciones: conservar agrupaciones interiores y espacios mayores entre órbitas; el tiempo de viaje usa las distancias en UA del modelo, nunca la escala dibujada.
- Sí se respetará una escala relativa de tamaños: un cuerpo físicamente mayor debe resultar visualmente mayor que otro menor en la misma vista. Se establecerán tamaños de representación mínimo y máximo y una relación porcentual dependiente del radio físico. La función exacta de normalización (lineal o comprimida), límites y tratamiento de valores iguales se definirán en el diseño visual; no se impone una escala absoluta común entre los tres niveles de zoom.
- El área interactiva será mayor que la imagen cuando sea necesario, especialmente en cuerpos pequeños y pantallas táctiles. Resaltado visual al pasar el ratón, sin exigir hover para poder seleccionar en móvil.
- La velocidad debe permitir seleccionar cómodamente todos los cuerpos sin perseguirlos con el puntero o el dedo. El movimiento seguirá siendo perceptible. Se probarán velocidades máximas en pantalla, separación entre órbitas, tamaños de objetivos, resolución de solapamientos y accesibilidad en escritorio y móvil. No se ha aprobado detener órbitas al pasar el ratón ni modificar la posición real de un cuerpo por interacción visual.
- El prototipo orbital interactivo de la conversación del 5 de diciembre de 2026 ha sido aceptado como referencia conceptual: tres niveles, cuerpos seleccionables en movimiento, órbitas visibles y migas de pan. No se considera código de producción ni fija la tecnología de renderizado de la escena. El generador de representaciones de cuerpos seguirá siendo SVG según el bloque 03.

## 6. Exploración temporal de planetas y lunas

- Acción individual gratuita; debe iniciarse explícitamente en el cuerpo correspondiente. Al finalizar, revela su catálogo fijo de recursos e instalaciones. No hay exploración a pie, supervivencia ni búsqueda adicional obligatoria de instalaciones.
- Duración dependiente del radio físico del cuerpo (km), mediante una tasa de exploración y límites mínimo y máximo configurables. Modelo aprobado: `t = max(t_min, min(t_max, radio / tasa))`, donde la tasa se expresa en km/s. Ejemplo de parámetros iniciales para revisar: 100 km/s, mínimo 5 s, máximo 180 s. No se fijan como estadísticas definitivas de las naves ni como valores de equilibrio irrevocables.
- Ejemplos con esos parámetros: Luna (1.737 km) 17,37 s; Tierra (6.371 km) 63,71 s; Júpiter (69.911 km) 180 s por el límite máximo. Tamaños y tiempos ilustrativos.
- La primera exploración global completada otorga la recompensa correspondiente una sola vez; sistema > planeta > luna. El conocimiento personal adquirido por mapas no equivale a visita física ni otorga recompensa. El permiso de renombrado pertenece al descubridor del sistema, no al explorador del cuerpo; los cuerpos natales son inmutables para jugadores. Véase [bloque 03](celestial-bodies.md) para el detalle, incluida la excepción de los seis planetas natales ya explorados sin recompensa.

## 7. Combustible y recarga (acuerdos confirmados)

- Cada nave tiene dos motores independientes, interno (motor de pulso, nombre provisional) e interestelar (hipermotor, nombre provisional), cada uno con velocidad, capacidad, consumo por unidad de distancia, depósito y tipo de combustible propios. Nombres aprobados: **Veltrio** para el motor de pulso y **Astralio** para el hipermotor. No se fabrican en la versión 1.
- El consumo se calcula como `distancia × consumo por unidad de distancia`; no depende del tiempo. La duración es `distancia / velocidad`. Antes de viajar se informa del tiempo, consumo y combustible restante. En viajes internos se fijan distancia, duración y consumo al iniciar la acción. No se puede iniciar un viaje sin combustible suficiente. Los modificadores raciales y estadísticas concretas se definirán en el bloque 05.
- Se consume combustible exclusivamente al desplazarse, no al permanecer en reposo, consultar, explorar o extraer. Se compra en centros de abastecimiento y se puede comerciar entre jugadores; no se fabrica. Puede transportarse combustible adicional en el inventario de la nave y recargar los depósitos desde cualquier ubicación cuando el jugador esté disponible. La capacidad del depósito no puede superarse. El [bloque 07](inventory-storage.md) confirma repostaje gratuito e instantáneo desde reservas sin acción principal en curso, equivalencia de una unidad de carga por unidad de combustible, y prohibición de vaciar depósitos como mercancía. Precios base y existencias de referencia aprobados en [bloque 08](economy-trade.md); capacidades concretas de depósitos y consumo pendientes.

### 7.1. Recarga de emergencia

| Parámetro | Regla aprobada |
|---|---|
| Depósito | Solo motor de pulso; nunca hipermotor |
| Requisito | Nivel del depósito de pulso estrictamente inferior al 10 % |
| Duración inicial | 10 minutos |
| Recuperación | 10 % de la capacidad máxima del depósito (10 puntos porcentuales) al completar |
| Coste | Gratuito |
| Desconexión | Continúa |
| Cancelación | Permitida; no se obtiene combustible ni se conserva progreso |

Se representa mediante despliegue de paneles solares. Disponible en cualquier ubicación válida en reposo, sin excepciones por el objeto central. Inmoviliza la nave y ocupa la acción principal: impide viajar, explorar, extraer, cambiar de nave o iniciar otros trabajos. Permite consultar información, comunicarse y comerciar si ya se está en una ubicación con servicios comerciales accesibles. Se puede repetir si vuelve a cumplirse el requisito. El hipermotor solo se repone mediante combustible obtenido por compra o comercio; la intención es que el jugador recupere movilidad local, consiga recursos/créditos y adquiera combustible interestelar. Los parámetros podrán configurarse desde administración.

### 7.2. Rescate de emergencia (confirmado)

Para evitar una inmovilización permanente, se aprueba un servicio de rescate que traslada al jugador y su nave activa a su propio planeta natal tras una hora (3.600 segundos) de inmovilización. No proporciona Veltrio ni Astralio: los niveles de combustible no se rellenan por el rescate. El jugador deberá recuperar la movilidad y obtener combustible mediante las mecánicas ordinarias, incluida la recarga de emergencia de pulso cuando corresponda.

El rescate cubre, entre otros, sistemas sin planetas o sin abastecimiento accesible y la falta de autonomía local que impide alcanzar un destino aunque el depósito de pulso esté al 10 % o más. Es una acción principal sujeta a la regla general de persistencia durante desconexiones; no se encadena con otras acciones. El destino es el planeta natal, no el punto general de entrada del sistema.

**Pendiente de concreción:** condiciones exactas de disponibilidad (cómo determinar que no hay salida viable), posible coste en créditos, cancelabilidad, interrupciones por combate y medidas contra el uso del rescate como transporte ordinario. No se aprueban automáticamente restricciones ni penalizaciones adicionales. El [bloque 08](economy-trade.md) aprueba el encargo de asistencia económica natal (500 créditos, 10 minutos, saldo inferior a 500) y abastecimiento de emergencia directo a depósitos aun con stock normal agotado, sin restricciones diplomáticas; detalles de cantidad, coste y garantía efectiva de recuperación pendientes. No se cambia el umbral ni la cantidad de la recarga de emergencia.

## 8. Cancelación y resultados indivisibles

- Viajes interestelares (incluidos múltiples) e internos: no cancelables tras su inicio.
- Exploración, extracción de minerales y gases, y recarga de emergencia: cancelables. Cualquier cancelación anterior a completar la acción pierde todo el progreso y no entrega resultados parciales, incluso al 99 %. Reiniciar exige comenzar desde cero.
- Los recursos, descubrimientos, recompensas o energía se entregan al completar la acción, no gradualmente. No se reclama manualmente. El tratamiento de insumos, reparaciones, interrupciones por combate y otras acciones futuras se concretará en sus bloques; no se presupone su cancelabilidad.
- El servidor determina el estado y la finalización; se debe garantizar entrega única e impedir que una cancelación posterior a la finalización suprima o duplique recompensas. La implementación y concurrencia quedan para diseño técnico. Para extracción, el [bloque 06](resources.md) confirma sorteo oculto al inicio, reserva de recurso y carga, entrega al final y liberación al cancelar.

## 9. Rutas y saltos múltiples

- Planificador aprobado para probar: calcula rutas por conexiones conocidas personalmente o mediante mapas compartidos, sin revelar sistemas ni datos desconocidos. Criterios iniciales: menor número de saltos, menor distancia total y evitar sistemas Nul conocidos. No garantiza evitar peligros desconocidos.
- La ruta se guarda entre sesiones, se puede modificar o eliminar y se sigue manualmente. Cada viaje requiere confirmación individual; no hay colas ni ejecución automática del siguiente tramo.
- Capacidad de salto de los hipermotores: básico 1, avanzado 2, superior 3 conexiones (nombres y catálogo provisionales). Un salto múltiple es una única acción, no una cola. La ruta debe ser conocida y los sistemas intermedios visitados personalmente antes del salto. Se suma la longitud de las conexiones recorridas para calcular tiempo y combustible; no se permite saltar por proximidad geométrica ni fuera de la red.
- El salto múltiple no se detiene en los sistemas intermedios, no activa ataques Nul allí y no otorga descubrimientos ni visitas intermedias. Si termina en un sistema Nul, se aplican las reglas ordinarias de llegada y combate. Los saltos múltiples no alteran las reglas de protección offline ni el temporizador individual. Los detalles de combate ya iniciado se difieren al bloque 11.
- El salto puede iniciarse directamente desde un planeta, luna o punto general de entrada, estando disponible. Se llega al punto general del sistema de destino. La exploración de destinos desconocidos sigue siendo individual y exige llegar efectivamente al sistema.

## 10. Finalización y notificaciones

- Al finalizar una acción, el jugador vuelve al estado disponible y recibe automáticamente los resultados correspondientes, aunque no esté conectado. No se inicia otra acción automáticamente.
- Si está conectado, se muestra una notificación temporal; si está desconectado, verá el resultado en el historial persistente de actividad al regresar. El historial incluye tipo de acción, resultado y fecha/hora. Ejemplos: llegada, extracción, exploración, recompensa por descubrimiento y recarga.
- La barra global mantiene la información de la acción activa y el tiempo restante. El bloque 14 aprueba historial ordinario privado de 90 días, 30 acontecimientos iniciales, paginación y filtros, contadores y récords permanentes; auditoría y reconciliación pendientes. Véase [progresión](progression.md). El diseño visual queda para bloque 15. No se presupone envío de notificaciones push externas.

## 11. Estado y cuestiones diferidas

El bloque 04 queda cerrado a nivel conceptual. Veltrio y Astralio están aprobados, así como el rescate de emergencia de una hora al planeta natal sin suministro de combustible. Las condiciones detalladas de rescate y la validación cuantitativa del abastecimiento de emergencia aprobado en bloque 08 se difieren a los bloques correspondientes; véase §7.2.

Se difieren al diseño técnico o a los bloques correspondientes: coordenadas del punto de entrada, escaneo desde ubicaciones internas, redondeo y mínimos de viajes, parámetros y coherencia de órbitas, rendimiento y escala visual; entrega atómica de resultados; estadísticas, depósitos y mejoras (05); parámetros funcionales de extracción e inventario (06/07; reglas aprobadas en resources.md e inventory-storage.md); precios y abastecimiento (08); combate iniciado y sus interrupciones (11); interfaz (15) y equilibrio (16). Refinado y fabricación quedan fuera de la versión 1, reservados como posible ampliación de una versión posterior, sin compromiso de implementación. Se conserva la numeración histórica de bloques para evitar romper referencias.

## Integración con misiones (bloque 10)

Aceptar y mantener encargos no constituye acción principal. La asistencia (incluida emergencia y reconciliación) sí requiere una acción temporal presencial; rigen las reglas generales de persistencia y cancelación de trabajos. Los plazos de misiones corren en tiempo real incluso desconectado; los encargos aceptados no se alteran en la renovación nocturna. Véase [NPC y misiones](npcs-missions.md).

## Integración de combate (v0.28.0)

[Bloque 11](combat.md) confirma combate automático por turnos alternos de 3 s (máximo 120 s), excepción interna al tiempo continuo del universo. Una acción principal, persiste offline; cancela exploración/extracción/recarga/reparación cancelables, viaje no cancelable protege. Nul ataque pendiente al concluir viaje interno; llegada offline alerta al reconectar. Huida prepara motor de pulso, 20 s/velocidad relativa limitado 10–40 s, coste de Veltrio 5 % de depósito I ajustado por eficiencia (unidades pendientes). Rescate por derrota automático no cancelable, gratuito, 60 min, inmune a ataques, retorno natal con casco 10 %, no rellena depósitos ni créditos. Rescate ordinario conserva reglas previas y no repara casco; condiciones pendientes. Reparación parcial/completa acción cancelable, reserva créditos y entrega al finalizar. Detalles en combate.

## Integración del bloque 12 (v0.29.0)

Construir/ampliar base 10/20/30 min, acción principal cancelable, persiste offline, reservas de créditos y materiales, consumo al completar, interrupción por ataque sin progreso. Reparación de inactiva presente en hangar usa acción principal del personaje. Modificaciones de inventario privado presenciales estando disponible; no operaciones comerciales en viajes, rescate o combate. Abastecimiento natal de emergencia instantáneo, mínimo viable hasta 500 cr, cantidades pendientes; rescate siempre natal, nunca base. [Instalaciones](installations.md).

## Integración social (v0.30.0)

[Interacción social](social.md): consulta de perfiles, amigos, mensajes, gestión de amistades, bloqueos y denuncias no consumen acción principal ni interrumpen viajes o trabajos. Compartir ubicación como texto estático no concede conocimiento cartográfico ni navegación automática. Presencia local solo de conectados en ubicación real; no radar por sistema. Notificaciones generales centralizadas para eventos de juego y solicitudes/aceptaciones/avisos administrativos; contador de mensajes sin leer separado, sin duplicar cada mensaje. Detección técnica de conexión y detalles de interfaz pendientes.

## Integración de interfaz (bloque 15)

[Interfaz y experiencia](interface-ux.md) concreta terminales Universo/Sistema, estados del mapa, controles y listados alternativos, rutas, confirmaciones, ficha de cuerpo y extracción, barras y alertas globales. La escala visual no fija distancias; los radios orbitales persistentes permiten variación no homogénea. No nuevas mecánicas ni cambios de temporizadores; punto de entrada y rescate ordinario pendientes; alcance del escáner cerrado en T04.5.2. Para confirmar un viaje interno, el servidor recalcula al iniciar y respeta los máximos explícitos de consumo y duración aceptados; no tolerancias ocultas. Véase [contratos](technical/game-api/02-universe-navigation.md).

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.4/A](technical/universe-generation/04-stellar-content.md) fija órbitas circulares, períodos, época UTC 2026-01-01, fase/sentido y punto de entrada fijo exterior. No cambia NAV-02 ni duración contratada; verificar velocidades y combustible en T05.8.

## Precisión técnica T05.6D–E (v0.15.0)

[Natales](technical/universe-generation/06e-homeworlds.md): posiciones de entrada y radios/períodos explícitos, época común. Validar viabilidad de distancias, duración, combustible y recuperación con nave inicial en T05.8; no afirmar demostrada.

## Precisión técnica T05.7–8 (v0.16.0)

[T05.7](technical/universe-generation/07-materialization.md): viaje no materializa hasta llegada final, autoría efectiva por fecha/ID, ciclos y reintentos. [T05.8](technical/universe-generation/08-validation.md): objetivos de autonomía natal ida/vuelta y conexión30 al ida/vuelta; verificar retorno desde entrada, no fijar depósitos/consumo. Condiciones rescate ordinario y recuperación pendientes T06.

## Precisión técnica T06.1–5 (v0.17.0)

[T06.1](technical/action-engine/01-clock.md): DATETIME(3), UTC ms, ceil de duración y mínimo técnico 1000ms para acciones temporales, no instantáneas; al vencimiento se pierde cancelabilidad. [T06.2](technical/action-engine/02-operation-lifecycle.md): seis estados, ocupación, offline, cancelación sin resultado parcial, revisión conserva compromisos y rescate por derrota atómico. Rescate ordinario pendiente. [T06.4](technical/action-engine/04-transactions-causality.md): finalización ordinaria prevalece sobre ataque simultáneo, autoría efectiva por fecha/ID, barrera de admisión y resolución; reglas específicas combate/reset pendientes. No alterar prestaciones de equipamiento.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](consolidation/03-navigation-recovery.md) prevalece sobre pendientes históricos: distancias a 9 decimales, duración ceil ms mínimo1000, consumo ceil micro mínimo1, exploración 100 km/s 5–180s, recarga solar conservada, rescate ordinario gratuito/no cancelable/protegido en tránsito/60min sin reparación ni combustible, elegibilidad local acotada, abastecimiento especial y límites. [Motores y depósitos](consolidation/02-components.md) y [validación](consolidation/validation/README.md). Cotas individuales sí; itinerario combinado Sol puede requerir repostaje. Trigonometría real, liveness y antiexplotación pendientes de R01.4/6 y T13.
