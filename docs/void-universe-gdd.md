# Void Universe

## Game Design Document (GDD)

| Campo                 | Valor                                                                                                                                                                                                                         |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Versión del documento | 0.33.4 (cierre gráfico, sin cambio de reglas)                                                                                                                                                                                 |
| Fecha                 | 14 de diciembre de 2026                                                                                                                                                                                                       |
| Estado                | Estado: diseño cerrado, implementación iniciada, sin validación integral. Bloque actual: A0.2.                                                                                                                                |
| Bloque actual         | Diseño funcional y técnico cerrados; T01–T15 15/15 y T15.1–12 aprobados (12/12), [TDD v0.52.0](technical-design.md), siguiente [A0.1](implementation/milestones/a0.md) según [plan técnico](technical/implementation-plan.md) |
| Repositorio frontend  | https://github.com/igorosabel/Void                                                                                                                                                                                            |
| Repositorio backend   | https://github.com/igorosabel/ApiVoid                                                                                                                                                                                         |

Este documento es la fuente de continuidad del diseño de Void Universe. Se actualizará a medida que se acuerden nuevas decisiones. No constituye todavía una especificación completa ni un plan de implementación. Para retomar el trabajo en otra conversación, véase [Continuidad del proyecto](continuity.md).

**Convenciones:** una decisión confirmada es un acuerdo de diseño vigente; una propuesta es una idea todavía no aprobada; una cuestión pendiente requiere definición posterior. Los ejemplos y valores ilustrativos no constituyen reglas del juego. Las decisiones del proyecto anterior no se incorporan automáticamente.

**Nota documental v0.48.1:** GDD v0.33.4 permanece sin cambios de reglas. Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. El estado técnico vigente está en [continuidad](continuity.md) y el [TDD](technical-design.md).

## 1. Identidad y visión

### 1.1. Concepto confirmado

Void Universe es un videojuego web multijugador de exploración y gestión espacial, accesible desde ordenadores y dispositivos móviles. Su universo es persistente y compartido. Parte de un espacio prácticamente vacío, salvo los puntos de origen necesarios para empezar a jugar, y crece conforme los jugadores lo exploran.

El nombre oficial es **Void Universe**. No es una secuela: se trata de un nuevo diseño desde cero, recuperando ideas del proyecto Void original y algunas inspiraciones de No Man's Sky, sin adoptar necesariamente sus mecánicas.

Los cuatro pilares son:

- **Recursos:** obtener y gestionar materias primas.
- **Comercio:** comprar, vender e intercambiar bienes.
- **Exploración:** descubrir el universo y contribuir a su expansión.
- **Combate:** resolver enfrentamientos sin pilotaje manual ni control directo de disparos.

### 1.2. Principios y restricciones

- Un universo común y persistente para todos los jugadores.
- Sin pilotaje manual ni combates de disparos controlados directamente por el jugador.
- Sin sistema de experiencia del personaje.
- Sin crafteo ni refinado en la versión 1; posible ampliación en una versión posterior.
- Alcance social básico, sin organizaciones ni mecánicas colectivas en v1. Evolución incremental según necesidades reales y crecimiento de la comunidad; no comprometer futuras versiones ([ideas](future-versions.md)).
- Igualdad de condiciones materiales al comenzar, con diferencias jugables según la raza escogida.
- La elección de raza y las acciones del jugador tienen consecuencias diplomáticas.
- Los jugadores desconectados no pueden ser atacados.
- Los sistemas natales y los sistemas santuario no permiten combates.

Se aprueba especialización libre, sin actividad obligatoria para todos, y progresión por patrimonio, tecnología, conocimientos, reputación y logros sin niveles tradicionales. Equilibrar las razas sin hacerlas idénticas. Véase [bloque 14](progression.md).

## 2. Bloque 01 — Jugador y civilizaciones

### 2.1. Cuenta e identidad

Reglas confirmadas:

- Cada cuenta tiene un único personaje.
- El personaje elige una raza durante el registro y no puede cambiarla posteriormente.
- El nombre público es único en todo el universo, visible para todos y modificable en cualquier momento, siempre conservando la unicidad.
- El jugador puede elegir y cambiar su avatar en cualquier momento, exclusivamente entre los disponibles para su raza.
- El catálogo inicial contará con seis avatares por raza jugable, 36 en total, y podrá ampliarse.
- No existe un sistema de experiencia del personaje.

Inventario conceptual de propiedades, sin definir todavía modelos de datos ni campos técnicos:

| Propiedad              | Regla o estado                                                                                            |
| ---------------------- | --------------------------------------------------------------------------------------------------------- |
| Identidad interna      | Identificador permanente independiente del nombre público, confirmado en bloque 13                        |
| Nombre público         | Único, visible y modificable                                                                              |
| Raza                   | Elegida al registrarse; irreversible                                                                      |
| Avatar                 | Modificable dentro de la raza                                                                             |
| Créditos               | Saldo económico del personaje                                                                             |
| Naves en propiedad     | Una o varias                                                                                              |
| Nave activa            | Seleccionable por el jugador                                                                              |
| Reputación             | Personal e independiente para cada raza, con consecuencias cruzadas                                       |
| Ubicación              | Sistema, punto de entrada, planeta, luna o viaje en curso (véase [bloque 04](time-actions-navigation.md)) |
| Fecha de incorporación | Propuesta de dato informativo                                                                             |

Decisión expresa del usuario (10 de diciembre de 2026, cierre T04.5): nombre público mínimo seis caracteres después de trim exterior, espacios interiores permitidos, sin emojis (ejemplo Sir Lancelot); máximo 32 según el modelo técnico vigente, unicidad global sin distinción de mayúsculas/minúsculas. Quedan pendientes repertorio exacto de caracteres, normalización Unicode, reutilización de nombres anteriores y comportamiento frente a abusos (T11). No se incorporarán niveles, atributos personales progresivos, árbol de habilidades ni experiencia de personaje (bloque 14).

### 2.2. Catálogo racial

Las seis razas jugables iniciales y sus nombres están aprobados. Existe además una séptima civilización no jugable, los Nul (véase §2.10). Son un catálogo predefinido, no generado proceduralmente ni creado por jugadores. Las definiciones, historias, afinidades y modificadores deberán mantenerse en datos administrables (incluidos registros en tablas), para permitir futuras incorporaciones y ajustes sin fijar el catálogo directamente en código.

Cada raza jugable tendrá una descripción, trasfondo narrativo, ventajas y desventajas jugables, afinidades y antipatías, un sistema natal y un catálogo de avatares propios. Los Nul no se ajustan a todos estos requisitos.

#### 2.2.1. Arquetipos y especializaciones de partida

Los arquetipos y nombres están confirmados; las especializaciones y penalizaciones de esta tabla son propuestas de trabajo, pendientes de especificar y equilibrar.

| Raza    | Arquetipo aprobado             | Ventaja propuesta       | Desventaja propuesta       |
| ------- | ------------------------------ | ----------------------- | -------------------------- |
| Humanos | Humanos                        | Comercio                | Eficiencia energética      |
| Nexari  | Sintéticos, robots conscientes | Extracción de minerales | Eficiencia de reparaciones |
| Varkhan | Reptilianos                    | Capacidad ofensiva      | Capacidad comercial        |
| Aqualis | Anfibios                       | Extracción de gases     | Capacidad ofensiva         |
| Elyth   | Nómadas exploradores           | Velocidad de navegación | Capacidad de carga         |
| Kryon   | Seres cristalinos              | Capacidad defensiva     | Velocidad de navegación    |

Los modificadores comerciales se concretan en bloque 08 y los de combate en [bloque 11](combat.md): Varkhan ataque ×1,10, Aqualis ×0,90, Kryon escudo y blindaje ×1,10 relativo, Nexari coste de reparación ×1,10. Otros valores pendientes según bloque correspondiente.

#### 2.2.2. Fichas de civilización

Las siete fichas están aprobadas a nivel conceptual y se conservan en archivos independientes (véase [§3.2](#32-catálogo-de-civilizaciones)). Los recursos gráficos iniciales están aprobados; las fórmulas y valores de equilibrio siguen pendientes.

### 2.3. Afinidad racial

La afinidad racial describe la relación preestablecida entre dos razas. No cambia por las acciones individuales de un jugador; podrá ajustarse administrativamente en el futuro.

Entre las seis razas jugables, la estructura inicial aprobada es una raza aliada, una enemiga y tres neutrales por cada raza, además de la relación con la propia especie. Los Nul son enemigos de las seis y constituyen una relación hostil adicional; no sustituyen a ninguna de las enemistades de la matriz. La siguiente distribución es la base acordada en el diseño, simétrica en su configuración inicial:

| Raza    | Humanos | Nexari  | Varkhan | Aqualis | Elyth   | Kryon   |
| ------- | ------- | ------- | ------- | ------- | ------- | ------- |
| Humanos | Propia  | Aliada  | Neutral | Enemiga | Neutral | Neutral |
| Nexari  | Aliada  | Propia  | Neutral | Neutral | Enemiga | Neutral |
| Varkhan | Neutral | Neutral | Propia  | Aliada  | Neutral | Enemiga |
| Aqualis | Enemiga | Neutral | Aliada  | Propia  | Neutral | Neutral |
| Elyth   | Neutral | Enemiga | Neutral | Neutral | Propia  | Aliada  |
| Kryon   | Neutral | Neutral | Enemiga | Neutral | Aliada  | Propia  |

Las alianzas iniciales son Humanos–Nexari, Varkhan–Aqualis y Elyth–Kryon. Las enemistades iniciales son Humanos–Aqualis, Nexari–Elyth y Varkhan–Kryon.

Afinidad aprobada en bloque 08: +20 propia/aliada, 0 neutral, −20 enemiga. Posible asimetría futura pendiente.

### 2.4. Reputación personal

La reputación pertenece al personaje y se registra por raza, no por NPC individual. Una acción favorable para un NPC de una raza puede mejorar la reputación ante todos los NPC de esa raza. Algunas acciones también pueden beneficiar o perjudicar la reputación ante otras razas según sus relaciones diplomáticas.

Distinguimos:

- **Afinidad racial:** relación fija entre las razas.
- **Reputación personal:** valor variable que refleja las acciones de cada jugador hacia una raza.
- **Relación efectiva:** suma de reputación personal y afinidad, limitada a −100/+100.

El objetivo de diseño confirmado es que el jugador no pueda alcanzar simultáneamente el máximo de relación con todas las razas. La regla matemática que lo garantice aún debe diseñarse: una simple suma de bonificaciones cruzadas con topes podría no bastar.

El comercio NPC aplica bloqueo desde −60 y modificadores de hasta ±10 %, más los raciales (Humanos +5 %, Varkhan −5 %). Comercio ordinario no cambia reputación. Acceso a misiones y diálogos definidos en [bloque 10](npcs-missions.md); otros servicios y comportamiento hostil pendientes.

Reputación personal inicial 0 ante cada civilización jugable, escala −100/+100. Cinco niveles efectivos visibles por denominación, no por valor numérico: Hostil, Desfavorable, Neutral, Favorable, Aliado. Notificar cambios. Umbrales y fórmulas en [economía](economy-trade.md). Ganancias/pérdidas por misiones definidas en [bloque 10](npcs-missions.md); combate y límites de abuso definidos en [bloque 11](combat.md).

### 2.5. Relaciones entre jugadores y combate

Las afinidades raciales no restringen el comercio entre jugadores. Dos personajes de razas enemigas pueden comerciar y colaborar. En cambio, las agresiones entre jugadores tienen consecuencias diplomáticas personales.

Regla confirmada para una agresión PvP:

- El atacante pierde reputación con la raza del jugador atacado.
- El atacante pierde reputación con las razas aliadas de la raza atacada.
- El atacante gana reputación con las razas enemigas de la raza atacada.
- La defensa frente a una agresión no ocasiona estas penalizaciones al jugador atacado: la responsabilidad diplomática corresponde al atacante.

Ejemplo con cantidades aprobadas en bloque 11: un jugador humano ataca a un jugador Aqualis. El atacante pierde 10 puntos con Aqualis, pierde 5 con Varkhan (aliado de Aqualis), gana 5 con Humanos (enemigo de Aqualis) y no altera su reputación con Nexari, Elyth ni Kryon.

Las consecuencias se calculan respecto de la raza atacada, no de la raza del atacante. La propia raza del atacante puede verse afectada. La regla de defensa no especifica todavía otros efectos del resultado del combate.

Aplicar al inicio efectivo de la agresión, incluso si pierde o huye; −10 raza víctima, −5 aliada, +5 enemiga, 0 neutrales. Defensor sin cambio; ataques propia raza permitidos. Ganancia positiva una vez por pareja dirigida/24 h y máximo 10 puntos positivos PvP por civilización/24 h; pérdidas siempre. Véase [combate](combat.md#52-diplomacia).

### 2.6. Jugadores desconectados

**Regla confirmada:** un jugador desconectado no puede ser atacado.

Los combates ya iniciados continúan automáticamente aunque se cierre el navegador; reconectar recupera estado o informe. La llegada offline a Nul inicia alerta al reconectar. No se admiten nuevos ataques offline; detección técnica de conexión pendiente. Viajes, exploración, extracción, reparación y rescate persisten según sus reglas. Véase [combate](combat.md).

### 2.7. Sistemas natales y santuarios

- Cada raza jugable dispone de su propio sistema estelar natal, compartido por los jugadores de esa raza.
- Los nuevos personajes comienzan en el sistema natal de su raza.
- Los sistemas natales no permiten combates, incluidos PvP y PvE.
- Los jugadores podrán visitar los sistemas natales de todas las razas, incluidas las enemigas. Deberán navegar y encontrarlos. La protección frente al combate también se mantiene para visitantes.
- Se generarán sistemas santuario, neutrales y sin pertenencia racial, igualmente sin combates, fuera de los sistemas natales.

El sistema natal humano será una representación diseñada del sistema solar real, con los ocho planetas y una selección de lunas reales (véase [ficha de Humanos](races/humans/race.md#sistema-natal-sol)). Los otros cinco sistemas natales también se diseñarán manualmente y solo esos seis existirán inicialmente. Los demás se generan con la exploración. El [bloque 02](universe.md) define las conexiones, el mapa individual e intercambio de sistemas/conexiones sin detalles de exploración (alcance revisado en bloque 08) y la garantía de conectividad y expansión. El [bloque 03](celestial-bodies.md) contiene el inventario natal aprobado (7 estrellas, 38 planetas y 54 lunas), la exploración individual, las reglas de nombres y el generador visual común. Los seis sistemas y sus cuerpos tienen nombres inmutables para jugadores; el planeta de origen comienza explorado, con cinco instalaciones básicas y el acceso al bazar universal, y el resto del sistema sin explorar. Comercio NPC bloqueado en nivel diplomático Hostil; mercados neutrales de santuarios sin bloqueo ni modificador diplomático; no se garantiza que tengan instalaciones. Acceso a otros servicios pendiente.

### 2.8. Condiciones de inicio y propiedad de naves

Todos los jugadores empiezan con una cantidad idéntica de créditos y una nave básica equivalente. Las ventajas y desventajas raciales introducen las diferencias de partida. Saldo inicial aprobado: 5.000 créditos, inventarios vacíos; estadísticas concretas de nave pendientes.

Un personaje puede poseer tantas naves como permita el nivel de su hangar natal, con una única activa que también cuenta para ese límite. Comienza con el modelo multipropósito de su propia civilización, equivalente a los demás modelos iniciales antes de aplicar los modificadores raciales. Puede adquirir modelos de cualquiera de las seis civilizaciones jugables. Cada modelo conserva su identidad visual, casco y multiplicadores de especialización; los diez huecos de equipamiento son universales, con componentes sin fabricante racial. Las reglas detalladas se recogen en el [bloque 05](ships-equipment.md).

Las naves inactivas se guardan en un hangar personal seguro situado en el planeta natal, que también sirve de taller. El hangar inicial es gratuito, con diez niveles previstos y estética racial. Nivel 1: una nave y 200 unidades de almacén; nivel 2: dos naves y 500 unidades. La ampliación es presencial, instantánea y cuesta créditos y recursos, tras adquirir el nivel anterior. No se permite comprar con todas las plazas ocupadas. Los diez niveles, capacidades, costes iniciales y recursos exigidos están aprobados en [inventarios](inventory-storage.md); las ampliaciones consumen exclusivamente materiales del almacén natal. El cambio ordinario de nave es instantáneo allí; al comprar una nueva se puede enviarla al hangar o estrenarla en el lugar de compra, enviando la anterior al hangar. Desde cualquier taller se pueden vender naves almacenadas o la activa, siempre conservando al menos una; vender la activa implica traslado al planeta natal para elegir otra. El traslado del jugador por venta es inmediato. Las naves nuevas se entregan con ambos depósitos llenos y equipamiento básico; los transportes de naves al hangar son instantáneos y tienen un coste incorporado a la compra. Cada nave conserva inventario propio. El hangar dispone de un almacén de mercancías limitado para transferencias; al vender una nave se transfiere allí su carga y se pierde lo que no cabe. Los componentes instalados y el combustible en depósitos se venden con la nave; las reservas de combustible como carga se transfieren al almacén. Se recupera carga por orden interno de incorporación de entradas, admitiendo cantidades parciales y saltando piezas indivisibles que no quepan; se previsualizan pérdidas antes de confirmar. El almacén se consulta a distancia; las transferencias ordinarias requieren presencia en el hangar. Instalar o sustituir equipamiento es instantáneo y gratuito en talleres o hangar, sin reducir capacidades por debajo del contenido actual. Si un componente sustituido no cabe, se vende al taller o se cancela la operación (también se puede usar el almacén en el hangar). No se cobra transporte al comprar en el planeta natal. Capacidades y reglas de inventario en [bloque 07](inventory-storage.md); valoración comercial y tarifas iniciales en [bloque 08](economy-trade.md).

### 2.9. Moneda, recursos y progresión

- Los **créditos** son la moneda del universo.
- El juego contará con recursos minerales y gaseosos.
- No habrá experiencia del personaje.

Se aprueba la progresión natural basada en patrimonio, naves, recursos, descubrimientos, reputación y conocimiento histórico. El [bloque 10](npcs-missions.md) aprueba misiones opcionales de suministro, extracción, exploración, cartografía, transporte, combate, investigación y asistencia, con recompensas económicas y diplomáticas, iniciación y encargos narrativos especiales sin campaña obligatoria. No se incluyen fabricación ni refinado en la versión 1. Se han aprobado dos combustibles, abastecimiento mediante compra y comercio, recarga de emergencia exclusiva del motor de pulso, rescate de emergencia de una hora al planeta natal sin combustible, y navegación con consumo por distancia; los combustibles se denominan Veltrio y Astralio; véase el [bloque 04](time-actions-navigation.md). No hay niveles ni experiencia del personaje; los diez niveles del hangar y tres de base son progresión patrimonial. [Bloque 14](progression.md) aprueba 42 logros sin recompensas, estadísticas privadas y seis rankings con exclusión voluntaria, activados por defecto.

### 2.10. Séptima civilización: los Nul

#### 2.10.1. Concepto confirmado

- Los **Nul** son una séptima civilización, no seleccionable por los jugadores y enemiga de las seis razas jugables.
- No tienen sistema natal. No se conoce su origen.
- Poseen sistemas hostiles propios, cuya pertenencia es permanente. No conquistan otros sistemas ni pueden ser expulsados definitivamente de los suyos por los jugadores.
- Sus sistemas contienen recursos exclusivos, que proporcionan un incentivo para asumir el riesgo de visitarlos. Se aprueban Umbracita y Nihilium, exclusivos de obtención original en territorio Nul (extracción y posible botín de combate), comerciables fuera; véase [recursos](resources.md).
- Al entrar por primera vez en un sistema Nul, el jugador descubre su carácter hostil, que queda identificado en el mapa para visitas posteriores. El carácter hostil conocido se incluye en el intercambio cartográfico completo, según los bloques 02 y 03.
- Introducen enfrentamientos PvE automáticos, además del PvP ya contemplado.

No existe comercio, diplomacia ni reputación modificable con los Nul; son una amenaza común, no una séptima facción diplomática jugable. La naturaleza y las motivaciones siguen deliberadamente sin resolver. Su apariencia mecánica diferenciada de los Nexari y su identidad visual conceptual están aprobadas en la [ficha Nul](races/_nul/race.md); la ilustración representativa y el emblema están aprobados; los cinco modelos de nave enemigos están aprobados (Specter, Stalker, Ravager, Oblivion, Extinction, niveles 1–5); estadísticas y recompensas de combate aprobadas en [bloque 11](combat.md).

#### 2.10.2. Ataques y autorreparación

Ciclo confirmado a nivel conceptual:

1. Al entrar en un sistema Nul comienza una cuenta atrás inicial hasta el ataque automático.
2. El jugador puede aprovechar el tiempo disponible o abandonar el sistema antes de la intercepción, de acuerdo con las futuras reglas de navegación.
3. Al concluir la cuenta atrás se inicia un enfrentamiento PvE.
4. Si el jugador vence, comienza un periodo de autorreparación de la fuerza enemiga, representado por una nueva cuenta atrás.
5. El periodo de autorreparación es más largo que la alerta inicial, para permitir explorar los planetas y lunas del sistema y obtener recursos.
6. Al terminar la autorreparación, los Nul vuelven a atacar si el jugador sigue allí y se cumplen las condiciones de ataque. El ciclo puede repetirse.

Reglas adicionales confirmadas:

- Cada jugador dispone de su propio ciclo de alerta, combate y autorreparación. El enemigo no es una entidad fija compartida; la victoria de un jugador no modifica los temporizadores ni los combates de otros jugadores presentes en el mismo sistema.
- Cerrar el navegador y volver a abrirlo mientras se permanece en un sistema Nul equivale a entrar de nuevo: comienza la cuenta atrás inicial completa, incluso si antes estaba en el periodo de autorreparación.
- Abandonar el sistema y volver a entrar también reinicia la cuenta atrás inicial completa.
- Los jugadores desconectados no pueden ser atacados.
- Los sistemas Nul pueden tener distinta dificultad, representada mediante naves enemigas de diferentes capacidades.
- Los combates pueden proporcionar recursos diferentes, escasos o difíciles de conseguir; cantidades, probabilidades, entrega y créditos definidos en [combate](combat.md).

Alerta inicial 5 min, autorreparación tras victoria 30 min, huida o sin vencedor 5 min. Nivel fijo I–V por sistema (40/30/15/10/5 %), estadísticas inherentes al modelo y sin escalado. Reentrada/reconexión mantienen reinicio original; no modificar sin acuerdo. Ataque pendiente durante viaje interno o combate, prioridad al ser elegible; derrota activa rescate. Motor común por rondas y máximo 120 s. [Reglas completas](combat.md#4-pve-nul).

Derrotar a Nul no modifica reputación directamente; las misiones entregadas sí aplican sus recompensas diplomáticas aprobadas.

### 2.11. Pertenencia y seguridad de los sistemas estelares

Los sistemas natales, ordinarios y Nul tienen pertenencia racial fija; los santuarios son neutrales y no pertenecen a ninguna raza. Descubrir un nuevo sistema de una civilización no equivale a que esta haya conquistado territorio. Se aprueban zonas de influencia alrededor de los sistemas natales, con probabilidades variables de pertenencia racial. La presencia Nul será baja cerca de los sistemas natales y aumentará hacia las regiones alejadas. Los parámetros y detalles se definirán en el [bloque 02](universe.md).

Clasificación confirmada de sistemas:

| Tipo      | Pertenencia            | Seguridad                                  |
| --------- | ---------------------- | ------------------------------------------ |
| Natal     | Raza jugable de origen | Sin combates                               |
| Santuario | Ninguna (neutral)      | Sin combates                               |
| Ordinario | Una raza jugable       | PvP según reglas                           |
| Hostil    | Nul                    | Ataques automáticos PvE y PvP según reglas |

Los santuarios se generan proceduralmente. Se excluyen los Nul de los vecinos directos de cualquier sistema natal. Las probabilidades de generación serán configurables sin alterar sistemas existentes. Su valor concreto y radio de influencia, la identificación por colores, los recursos y otros servicios quedan pendientes; la neutralidad de NPC y misiones se concreta en [bloque 10](npcs-missions.md). No habrá estaciones espaciales jugables: las instalaciones y servicios se localizarán explorando planetas y lunas.

### 2.12. Historia común: la Gran Ruptura

La historia común aprobada, sus cinco épocas, el origen de las relaciones diplomáticas y los rumores sobre los Nul se conservan en [lore/history.md](lore/history.md). La causa exacta de la Gran Ruptura y el origen de los Nul permanecen deliberadamente sin resolver, incluso a nivel de diseño.

## 3. Fichas y recursos gráficos

Con la historia común aprobada, las siete fichas conceptuales y los 50 diseños gráficos iniciales están aprobados. El bloque 01 queda cerrado a nivel conceptual y artístico; el recorte de todos los avatares ya está confirmado por el usuario; el equilibrio de mecánicas queda para las tareas correspondientes.

Cada ficha de raza jugable deberá recoger, como mínimo:

1. Nombre y naturaleza de la raza.
2. Apariencia y rasgos distintivos.
3. Historia, origen, cultura y motivaciones.
4. Sistema natal.
5. Alianzas y enemistades justificadas narrativamente.
6. Ventajas y desventajas (valores pendientes del diseño de mecánicas).
7. Ilustración representativa y seis avatares iniciales.

La ficha de los Nul tendrá su propio alcance: naturaleza, historia conocida, apariencia, hostilidad y presencia territorial; no incluirá avatares seleccionables ni sistema natal.

Las imágenes de referencia y las propuestas descartadas no son recursos oficiales. Los emblemas WebP, las ilustraciones representativas y las colecciones finales de seis avatares por raza jugable han sido aprobados por el usuario.

### 3.1. Identidad visual racial

Se confirma que cada raza tendrá una paleta cromática propia, aplicable a diálogos, menús y otros elementos de la interfaz. Se propone extenderla a fichas, mapas, emblemas y recursos gráficos de cada civilización, utilizando también nombres y símbolos para no depender exclusivamente del color. La asignación general de colores se acepta como base de trabajo; los códigos exactos de las paletas siguientes son orientativos y podrán ajustarse por legibilidad, contraste y coherencia visual.

| Raza    | Color principal         | Secundario            | Base oscura              |
| ------- | ----------------------- | --------------------- | ------------------------ |
| Humanos | Azul `#659BD3`          | Blanco `#E2E7ED`      | Grafito `#353D48`        |
| Nexari  | Gris metálico `#8C9EAE` | Plata clara `#DCE5EC` | Grafito oscuro `#232A32` |
| Varkhan | Naranja `#CE8753`       | Cobre `#854B35`       | Marrón oscuro `#302820`  |
| Aqualis | Turquesa `#4DAAA0`      | Aguamarina `#A6D9D3`  | Azul profundo `#173C49`  |
| Elyth   | Violeta `#A283CB`       | Lavanda `#DED2EF`     | Violeta oscuro `#352A49` |
| Kryon   | Dorado `#C0A054`        | Arena clara `#E5D2A0` | Mineral oscuro `#514333` |
| Nul     | Rojo `#D35A55`          | Granate `#842F39`     | Negro `#14151B`          |

Se propone, por ejemplo, que la ventana de diálogo de un NPC utilice la identidad de su raza con independencia de la raza del jugador. La aplicación exacta en la interfaz queda pendiente. El estilo artístico común aprobado es ciencia ficción semirrealista, detallada y cinematográfica, con identidad cromática y anatómica propia para cada civilización.

### 3.2. Catálogo de civilizaciones

| Civilización | Sistema natal | Planeta de origen | Especialización conceptual | Ficha                              |
| ------------ | ------------- | ----------------- | -------------------------- | ---------------------------------- |
| Humanos      | Sol           | Tierra            | Comercio                   | [Ver ficha](races/humans/race.md)  |
| Nexari       | Axiom         | Nexum             | Minería                    | [Ver ficha](races/nexari/race.md)  |
| Varkhan      | Kharos        | Varkara           | Ataque                     | [Ver ficha](races/varkhan/race.md) |
| Aqualis      | Thalassa      | Neridia           | Gases                      | [Ver ficha](races/aqualis/race.md) |
| Elyth        | Aetheris      | Elyria            | Navegación                 | [Ver ficha](races/elyth/race.md)   |
| Kryon        | Litharis      | Krysal            | Defensa                    | [Ver ficha](races/kryon/race.md)   |
| Nul          | No existe     | Desconocido       | Amenaza PvE                | [Ver ficha](races/_nul/race.md)    |

Las siete fichas están aprobadas a nivel conceptual. Las tablas de ventajas y desventajas son orientaciones de equilibrio, no cifras definitivas. Las fichas raciales enlazan al [catálogo único de vestigios](lore/fragments.md); los recursos naturales se documentan en [resources.md](resources.md).

### 3.3. Vestigios históricos y descubrimiento de lore

**Confirmado:** los vestigios históricos son conocimiento personal desbloqueado, no objetos físicos. Archivo «Vestigios encontrados» accesible desde el comienzo y durante otras acciones, con 50 huecos desconocidos iniciales: seis por cada una de las siete civilizaciones y ocho de historia común. Cada extracción mineral o gaseosa completada tiene un 1 % configurable de descubrir un vestigio aleatorio aún desconocido; nunca repetidos, sin restricciones raciales o territoriales ni modificadores por rareza o equipo. Desbloqueo automático, notificación e historial. No consume inventario, no se compra, vende, intercambia ni pierde, y no concede créditos ni ventajas adicionales. Ampliar el catálogo preserva todos los descubrimientos previos. Los textos se conservan en [lore/fragments.md](lore/fragments.md) (50 redactados para revisión editorial); no se revela el verdadero origen de los Nul. Véase [bloque 06](resources.md).

### 3.4. Catálogo gráfico inicial aprobado

| Recurso                       | Cantidad aprobada | Convención de archivo                               |
| ----------------------------- | ----------------: | --------------------------------------------------- |
| Emblemas raciales             |                 7 | `images/emblem.webp`                                |
| Ilustraciones representativas |                 7 | `images/civilization.webp`                          |
| Avatares seleccionables       |                36 | `avatars/avatar-01.webp` a `avatars/avatar-06.webp` |
| Total                         |                50 |                                                     |

- Emblemas: WebP cuadrados con fondo transparente. Se descartan los SVG reconstruidos manualmente porque no conservan fielmente los diseños aprobados.
- Ilustraciones representativas: WebP panorámicos de proporción 16:9, incluida la civilización Nul. Su emblema es una señal de identificación atribuida a las demás civilizaciones; no presupone que los Nul lo utilicen.
- Avatares: WebP cuadrados, con resolución final objetivo de 512 × 512 píxeles, retratos de cabeza y hombros y sin efectos jugables. Los nombres descriptivos de los personajes no representan clases, profesiones ni habilidades.
- Los 36 retratos individuales de las seis razas jugables están recortados y subidos según confirmación del usuario, con numeración `avatar-01.webp` a `avatar-06.webp` por raza. Los lienzos no cuentan como recursos jugables adicionales. Se han verificado las 36 rutas WebP y sus tamaños; no las dimensiones remotas.
- Los Nul no tienen avatares seleccionables. Su directorio real en el repositorio es `docs/races/_nul/`.
- La preparación de recursos de producción, optimización de peso y adaptación a la interfaz se realizará más adelante. Las imágenes no fijan reglas, estadísticas ni instalaciones del universo.

### 3.5. Catálogo gráfico de naves (cerrado)

36 modelos jugables, seis por civilización, y cinco modelos enemigos Nul de dificultad 1–5. Los 41 diseños están aprobados y las 41 rutas WebP presentes en GitHub. [Catálogo de naves](ship-catalog.md) contiene nombres, códigos, clases, identidad visual y enlaces. Sin personalización visual en v1 ni cambios de apariencia al equipar; la ilustración no determina estadísticas. WebP cuadrado por código en `docs/races/<raza>/ships/`. Optimización específica para producción diferida.

### 3.6. Recursos naturales y extracción

[Resources.md](resources.md) recoge todos los acuerdos del bloque 06: 15 minerales y 10 gases en cinco rarezas, abundancia independiente, reservas limitadas compartidas y reposición diaria simultánea configurable, sin excepciones natales ni regeneración progresiva. Umbracita y Nihilium exclusivos de territorios Nul. Catálogo planetario persistente, tipos y cantidades condicionados por categoría, atmósfera y tamaño; pesos de rareza 45/30/15/8/2 %. Extracción de un recurso elegido, sin indicar ni estimar cantidad; sorteo oculto al inicio, reserva de recurso y carga, entrega indivisible al finalizar, sin combustible. Tiempo base 1–5 minutos según rareza, multiplicadores ambientales 0,75/0,90/1, mejoras de equipo/modelo/raza aumentan rendimiento, no reducen duración. Cancelación libera reservas y pierde progreso; continúa offline. Vestigios adicionales sin inventario. Valores iniciales aprobados, ajustables. Imágenes individuales 25/25 aprobadas y subidas según confirmación del usuario; identidad gráfica en resources.md. Los 50 textos de vestigios conservan su revisión editorial pendiente.

### 3.7. Economía y comercio

[Economía y comercio](economy-trade.md) recoge los acuerdos del bloque 08: moneda única entera, 5.000 créditos iniciales, mercados independientes con stock base/actual y reset completo nocturno, precios fijos por recurso e instalación, márgenes y reputación, inventarios procedurales ligados al entorno, combustibles, precios de naves/componentes, servicios y recompensas. Comercio directo presencial bilateral con trueques y donaciones; cartografía transferible limitada a sistemas y conexiones, sin detalles de exploración. Bazar universal en v1 accesible desde el propio planeta natal, lotes en custodia, pujas retenidas, compra directa, recogida presencial, límite diez lotes, 72 h y comisión 2 %. Asistencia económica natal de 500 créditos en 10 min si saldo inferior a 500 y abastecimiento de emergencia directo a depósitos, detalles de movilidad pendientes. Los valores son iniciales y configurables.

### 3.8. NPC y misiones

[Bloque 10](npcs-missions.md) cerrado conceptualmente: seis profesiones de NPC con identidad permanente, 36 natales manuales, diálogos predefinidos y neutralidad de instalaciones en santuarios. Cinco encargos ordinarios personales por centro y ciclo diario (generación diferida al consultar), cinco activos, ocho categorías, cinco dificultades, objetivos, plazos y recompensas aprobados. Entrega presencial salvo excepciones; el reset no afecta aceptados. Reputación al entregar +2 a +10, aliados +50 % y enemigos −50 %; acceso según relación al aceptar, reconciliación diaria en hostilidad. Ocho encargos de iniciación opcionales por 5.000 cr. sin reputación. Carga de transporte especial no comerciable. Los mapas no completan objetivos de exploración. [Catálogo NPC](npc-catalog.md): 108 retratos generados en 18 láminas aprobadas; 108/108 individuales WebP presentes en GitHub; lienzos de trabajo retirados tras recorte.

### 3.9. Combate

[Combate](combat.md): motor común PvE/PvP 1 contra 1, iniciativa por velocidad efectiva de pulso y sorteo en empate; turnos de 3 s, 20 rondas máximo (120 s), escudo antes de blindaje/casco, huida manual y automática por nave. 35 componentes de combate (15 armas, 15 escudos, 5 blindajes), armamento especializado en escudo/casco en lugar de intervalos independientes. Nul alerta 5 min y autorreparación 30 min, cinco niveles fijos; PvP presencial conectado en sistemas ordinarios/Nul, reputación y bloqueos. Derrota conserva nave/equipo instalado, pierde 50 % de mercancías y 10–50 % del precio base de nave limitado a saldo disponible; PvP transfiere créditos y botín al vencedor; PvE genera botín y créditos por valor de referencia Nul, destruye pérdidas. Rescate automático gratuito 60 min a planeta natal con casco al 10 %, sin combustible ni créditos; reparación parcial o completa. [Catálogo gráfico](combat-components.md): siete láminas aprobadas, 35/35 diseños individuales WebP publicados. Estadísticas finales de modelos jugables, navegación, redondeos y balance pendientes.

### 3.10. Instalaciones, bases y catálogo gráfico

[Instalaciones](installations.md) y [catálogo](installation-catalog.md) cierran el bloque 12. En la auditoría histórica de v0.29.1 se verificaron 307 WebP, sin PNG ni lienzos. Árbol de `main` verificado el 7 de diciembre de 2026: `42a1c0f8dd0e908bd96793c3805f2d7f764889ba`. Las rutas de combate usan 01–05 (I–V) y las de instalaciones el slug racial. Los lienzos son material de trabajo, no recursos jugables.

### 3.11. Interacción social

[Bloque 13](social.md) cerrado: perfil público básico (nombre, avatar, raza y reconocimiento opcional aprobado en bloque 14), identidad permanente, búsqueda por nombre, presencia solo en ubicación actual y dos estados reales de conexión; amistades bilaterales (100), solicitudes gratuitas a desconectados, sin localización automática ni ventajas. Mensajes privados de texto entre dos, incluso desconocidos, 1.000 caracteres, 10/min, 500/día, historial 90 días; compartir ubicación como texto sin cartografía. Bloqueo social bilateral en efectos de mensajería/amistad/comercio directo, no inmunidad PvP ni cambios en bazar. Denuncias de perfiles/mensajes y sanciones manuales, privacidad y notificaciones generales. Sin organizaciones, chat público/grupal, bienes colectivos ni combate cooperativo. No consumir acción principal. Sin nuevo arte ni decisiones técnicas. [Futuras versiones](future-versions.md) recoge ideas aplazadas.

### 3.12. Progresión y objetivos

[Bloque 14](progression.md) cerrado. Progresión natural en seis dimensiones, sin nivel/XP, profesión elegible ni progresión artificial; ocho misiones de iniciación como tutorial opcional. Estadísticas privadas acumuladas, récords, historial ordinario 90 días, colecciones de 36 naves y 25 recursos, 42 logros en siete categorías sin premios, reconocimiento destacado opcional. Seis rankings históricos (descubridores, exploradores, mineros, recolectores, combatientes Nul, aventureros), top 100, actualización diaria 03:00 UTC, participación activada por defecto con exclusión inmediata voluntaria, sin premios ni clasificación global. Autoría y fecha de descubrimientos visibles solo cuando se conoce el objeto; no revelar cartografía. Sin eventos ni temporadas v1; preservar progreso en ampliaciones. Sin nuevo arte. [Catálogo de logros](achievement-catalog.md).

## 4. Índice provisional de bloques conceptuales

La siguiente organización es una propuesta de trabajo, no una lista cerrada de funcionalidades aprobadas ni de hitos de implementación.

| Bloque | Temática                                                    | Estado                                                                                                       |
| ------ | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| 01     | Jugador y civilizaciones                                    | Cerrado a nivel conceptual y gráfico; recortes terminados, equilibrio diferido                               |
| 02     | [Universo y generación procedural](universe.md)             | Cerrado a nivel conceptual; implementación y parámetros de equilibrio diferidos                              |
| 03     | [Estrellas, planetas y lunas](celestial-bodies.md)          | Cerrado a nivel conceptual; categorías de lunas revisables y detalles técnicos diferidos                     |
| 04     | [Tiempo, acciones y navegación](time-actions-navigation.md) | Cerrado a nivel conceptual                                                                                   |
| 05     | [Naves y equipamiento](ships-equipment.md)                  | Cerrado conceptual y gráficamente; [catálogo](ship-catalog.md) 41/41; equilibrio pendiente                   |
| 06     | [Recursos y extracción](resources.md)                       | Cerrado conceptual y gráficamente; imágenes 25/25; revisión editorial de vestigios pendiente                 |
| 07     | [Inventarios y almacenamiento](inventory-storage.md)        | Cerrado conceptualmente                                                                                      |
| 08     | [Economía y comercio](economy-trade.md)                     | Cerrado conceptualmente; equilibrio inicial aprobado                                                         |
| 09     | Refinado y fabricación                                      | Excluido de la versión 1; reservado para posible versión posterior                                           |
| 10     | [NPC y misiones](npcs-missions.md)                          | Cerrado conceptual y gráficamente; [catálogo gráfico](npc-catalog.md) 108/108 individuales WebP              |
| 11     | [Combate](combat.md)                                        | Cerrado conceptual y gráficamente; [35/35 individuales WebP](combat-components.md), 7/7 láminas aprobadas    |
| 12     | [Instalaciones, bases y construcción](installations.md)     | Cerrado conceptual y gráficamente; [48/48 individuales WebP](installation-catalog.md), 8/8 láminas aprobadas |
| 13     | [Interacción social](social.md)                             | Cerrado conceptualmente; alcance básico, sin nuevo arte                                                      |
| 14     | [Progresión y objetivos](progression.md)                    | Cerrado conceptualmente; [42 logros](achievement-catalog.md), estadísticas y rankings; sin nuevo arte        |
| 15     | [Interfaz y experiencia de usuario](interface-ux.md)        | Cerrado conceptualmente; [arte A/B publicado; C pendiente](interface-art.md)                                 |
| 16     | Administración y equilibrio                                 | Pendiente                                                                                                    |

Las reglas originales de Void relativas a grafos de tres conexiones, viajes de 30 segundos, regeneración nocturna y combates automáticos por rondas no se incorporan automáticamente. Se recupera expresamente la reposición nocturna de existencias finitas de talleres (bloque 05) y se aprueba el reseteo diario de reservas de recursos (bloque 06); el bloque 08 confirma reset completo de inventarios comerciales NPC. El bloque 11 aprueba expresamente combates automáticos por rondas alternas, sin importar otros elementos antiguos. El nuevo diseño confirma entre una y tres conexiones por sistema (tres en los natales), no tres obligatorias en todos.

**Integración del bloque 12 (aprobada):** bases avanzadas privadas, una por personaje, solo cuerpos sólidos convencionales/santuarios explorados; niveles 500/1.500/3.000 unidades, construcción/ampliación 50.000/100.000/250.000 cr más recursos, 10/20/30 min, una acción principal cancelable persistente. Almacén y repostaje propio, sin naves, reparación, equipamiento, comercio directo, automatización, mantenimiento ni destino de rescate alternativo. No ataque a propiedad ni protección adicional a nave. Desmantelar presencial con almacén vacío, sin devolución. Hangares conservan diez niveles, permiten equipar/reparar/repostar inactivas presencialmente; carga de misión permanece en nave portadora. Reglas completas en [instalaciones](installations.md), que concretan y prevalecen sobre propuestas anteriores.

**Integración del bloque 15 (aprobada):** interfaz oscura adaptable, cabina digital modular sin representación física 3D. Software por raza del personaje; geometría y color de marcos por fabricante de nave activa. Seis lenguajes de formas. Ocho terminales, menú lateral completo/compacto, móvil Universo/Sistema/Nave/Misiones/Más («Otros terminales»), cabecera y barra global, indicadores y alertas. Mapa personal y representación orbital de tres niveles; radios orbitales persistentes por planeta/luna, escala comprimida no homogénea, cálculos en UA independientes del dibujo. Gestión, comparación de equipo, catálogos, comercio, monitores tácticos, misión destacada opcional, perfil privado, Registro de a bordo, comunicaciones, avisos y configuración. Acceso correo/contraseña con verificación y recuperación, creación de personaje en tres pasos, iniciación opcional, castellano traducible, PWA sin juego offline. Sonido y música en v2. [Diseño completo](interface-ux.md). [Plan gráfico](interface-art.md): cinco PNG de identidad y 18 cabeceras apaisadas WebP (6 talleres, 6 hangares, 6 bases) aprobados y publicados; componentes no bélicos pendientes de catálogo. 330 recursos gráficos aprobados y publicados: 325 WebP (307 anteriores y 18 cabeceras) y cinco PNG de identidad corporativa. Cero recortes pendientes. Equipo no bélico diferido hasta cerrar el catálogo. No se inicia código.

## 5. Fases del proyecto

1. **Diseño conceptual:** identidad, mecánicas y alcance del juego.
2. **Diseño funcional:** reglas precisas, fórmulas, excepciones y relaciones entre mecánicas.
3. **Diseño visual:** identidad gráfica, pantallas y experiencia multidispositivo.
4. **Planificación:** MVP, hitos de desarrollo, versiones y dependencias.
5. **Diseño técnico:** arquitectura, tecnologías, modelos de datos, comunicaciones, seguridad y pruebas.
6. **Desarrollo:** implementación de los hitos aprobados.

El orden es una propuesta de organización. La restricción confirmada es que no se iniciará el desarrollo hasta definir y documentar el diseño y los hitos. No se han seleccionado versiones tecnológicas para este nuevo proyecto.

## 6. Repositorios y flujo de trabajo

- Frontend: `https://github.com/igorosabel/Void`.
- Backend: `https://github.com/igorosabel/ApiVoid`.

El usuario decidió vaciar los repositorios para empezar de cero. Revisión de `main` del 6 de diciembre de 2026: árbol `08ee9c7a0810af8e264295a748fdfca109fd1b33`, 24 Markdown v0.22.0, todos idénticos por SHA de blob a la base ZIP local, y 41 rutas PNG de naves presentes. No se verificaron dimensiones ni contenido visual remoto. La v0.23.0 con 26 Markdown está publicada. Para v0.24.0 se verificaron los SHA de blob de los cuatro Markdown modificados con respecto al ZIP local v0.23.0. El usuario confirma la subida de los 25 PNG de recursos; no se han comprobado individualmente las rutas ni dimensiones de los PNG remotos. La v0.24.0 incluyó cuatro Markdown modificados. Para v0.25.0 se verificaron los diez Markdown existentes modificados frente a GitHub por SHA de blob; se añade un documento de inventarios. Los 36 avatares individuales están subidos según confirmación del usuario. No se realizan escrituras en GitHub ni se presupone revisión del backend. Los archivos históricos se preservan; no se recupera código anterior.

El asistente prepara propuestas, documentos y recursos; el usuario revisa, sube y realiza los commits. El asistente podrá comprobar el contenido de los repositorios cuando el usuario lo solicite, sin realizar escrituras, commits ni publicaciones.

### 6.1. Organización documental

La versión 0.11.0 reorganiza la documentación por civilizaciones. El GDD maestro mantiene la visión, reglas transversales, matriz diplomática, índice, fases y decisiones pendientes. Desde la versión 0.13.0 el diseño detallado del bloque 02 se conserva en `docs/universe.md`; desde la 0.15.0 el bloque 03 se conserva en `docs/celestial-bodies.md`, y desde la 0.16.0 el bloque 04 en `docs/time-actions-navigation.md`, todos enlazados desde este documento. Desde la 0.19.0, el bloque 05 se desarrolla en `docs/ships-equipment.md`. Desde v0.22.0, `docs/ship-catalog.md` registra los modelos y sus imágenes, y `docs/continuity.md` el punto de reanudación. La historia común tiene su propio archivo; cada ficha racial es la referencia de su historia particular, identidad visual y avatares. Desde v0.23.0, `docs/resources.md` es la referencia de extracción y `docs/lore/fragments.md` el catálogo único de vestigios; las fichas y archivos raciales conservan enlaces y ejemplos históricos como referencia. Desde v0.25.0, `docs/inventory-storage.md` documenta el bloque 07. Desde v0.26.0, `docs/economy-trade.md` documenta el bloque 08 y sustituye el alcance anterior de cartografía compartida. Desde v0.27.0, `docs/npcs-missions.md` documenta el bloque 10, `docs/npc-catalog.md` registra su plan gráfico y cada raza jugable tiene `npcs.md`. Desde v0.30.0, `docs/social.md` documenta el bloque 13 y `docs/future-versions.md` conserva ideas aplazadas sin compromiso. Desde v0.31.0, `docs/progression.md` y `docs/achievement-catalog.md` documentan el bloque 14. Desde v0.32.0, `docs/interface-ux.md` y `docs/interface-art.md` documentan el bloque 15 y su plan gráfico.

```text
docs/
  README.md
  void-universe-gdd.md
  universe.md
  celestial-bodies.md
  time-actions-navigation.md
  ships-equipment.md
  ship-catalog.md
  continuity.md
  resources.md
  inventory-storage.md
  economy-trade.md
  npcs-missions.md
  npc-catalog.md
  combat.md
  combat-components.md
  installations.md
  installation-catalog.md
  social.md
  progression.md
  achievement-catalog.md
  future-versions.md
  interface-ux.md
  interface-art.md
  branding/
  equipment/combat/
  installations/
  resources/ (WebP aprobados)
    minerals/
    gases/
  lore/
    README.md
    history.md
    fragments.md
  races/
    humans/
      race.md
      fragments.md
      npcs.md
      images/
      avatars/
      ships/
      npcs/ (WebP publicados)
        homeworld/
        procedural/
    nexari/   (misma estructura)
    varkhan/  (misma estructura)
    aqualis/  (misma estructura)
    elyth/    (misma estructura)
    kryon/    (misma estructura)
    _nul/
      race.md
      fragments.md
      images/
      ships/
```

La copia maestra se mantiene en el frontend. Se incrementará su versión y su historial al aprobar cambios relevantes, incluso si afectan a un archivo separado. Se utilizarán enlaces relativos. Las carpetas de imágenes y avatares ya contienen recursos y no necesitan `.gitkeep`; se ha comprobado su eliminación. Son recursos de diseño, no todavía rutas de producción. No se crea una carpeta de avatares Nul.

## 7. Próximo paso

Los bloques 01, 02, 03 y 04 quedan cerrados conceptualmente el 5 de diciembre de 2026. El bloque 01 incluye los 50 diseños gráficos aprobados; los recortes de los cuatro lienzos restantes están terminados según confirmación posterior del usuario. El bloque 02 se documenta en [universe.md](universe.md), el 03 en [celestial-bodies.md](celestial-bodies.md) y el 04 en [time-actions-navigation.md](time-actions-navigation.md). Quedan diferidos la implementación y equilibrio, las categorías de lunas asignadas para revisión, los recursos concretos de los cuerpos, los parámetros numéricos de exploración, las coordenadas natales definitivas y el diseño técnico del generador SVG.

El bloque 04 tiene aprobados tiempo persistente, acciones individuales sin colas, barra global, motores y combustibles independientes, consumo por distancia, exploración gratuita, órbitas circulares y pantalla Sistema, recarga de emergencia solo de pulso (10 minutos, +10 puntos porcentuales, disponible por debajo del 10 %), cancelación indivisible de trabajos, viajes no cancelables, rutas manuales, saltos múltiples por conexiones conocidas con intermedios visitados y tránsito Nul sin parada, salida desde cualquier cuerpo y entrega automática con historial. Se aprueban los nombres Veltrio (pulso) y Astralio (hipermotor) y el rescate de emergencia: una hora de inmovilización, traslado al planeta natal sin proporcionar combustible. Las condiciones detalladas y la garantía de acceso a recursos/créditos tras el rescate se concretarán posteriormente. El bloque 05 está cerrado conceptualmente: seis clases y 36 modelos iniciales, tecnología y diez posiciones universales, cinco categorías de equipamiento, hangar natal y taller personal, compraventa con excepciones al cambio ordinario de nave, daños sin deterioro individual de componentes. Se confirman instalación gratuita e instantánea, combustible inicial lleno, transporte de naves instantáneo con coste en la compra, traslado inmediato al vender la activa, inventarios individuales y almacén natal limitado con transferencia de carga al vender y pérdida del exceso. No se permite reducir una capacidad por debajo del contenido existente. Se aprueban las precisiones de venta y transferencia, el hangar de diez niveles con ampliaciones por créditos y recursos, la compatibilidad universal, una posición de armamento, dos depósitos y extractores independientes, escudo antes de blindaje/casco, variantes de componentes y disponibilidad variable según taller. Se aprueban el catálogo funcional, cinco categorías de talleres, existencias finitas compartidas y reposición nocturna, ausencia de desgaste y los diez componentes básicos idénticos. Se aprueban pequeñas diferencias entre modelos raciales de igual clase, salvo las multipropósito iniciales equivalentes, y las imágenes estáticas sin personalización en v1. Catálogo completo 41/41, incluidas las cinco naves Nul; rutas verificadas en GitHub. Véanse [ships-equipment.md](ships-equipment.md), [ship-catalog.md](ship-catalog.md) y [continuity.md](continuity.md). El bloque 06 tiene reglas y valores iniciales aprobados: [recursos](resources.md), [vestigios](lore/fragments.md). Bloque 06 cerrado conceptual y gráficamente: 25/25 imágenes aprobadas y subidas según confirmación del usuario. Revisión editorial de los 50 textos aún pendiente como tarea independiente. Bloque 07 cerrado conceptualmente: sin inventario personal, capacidad abstracta compartida, ocupación por tipo de componente, cinco módulos, seis multiplicadores de clase, diez niveles de hangar con créditos y recursos exclusivamente del almacén, transferencias, descarte, repostaje desde reserva sin operación inversa, recuperación de carga por orden interno con parciales y salto de piezas indivisibles, previsualización, interfaz e historial. Véase [inventory-storage.md](inventory-storage.md). Bloque 08 cerrado conceptualmente: [economía y comercio](economy-trade.md). Bloque 10 cerrado conceptualmente y en generación gráfica (18/18 láminas, 108/108 retratos; 108/108 individuales WebP publicados). El total de la auditoría v0.29.1 era de 307 WebP. Bloque 11 cerrado conceptualmente y en generación gráfica: 35/35 diseños, siete láminas aprobadas, 35/35 individuales WebP publicados. No quedan recortes pendientes. Bloque 12 cerrado conceptualmente: seis servicios públicos, dos privados, generación escasa de instalaciones (10/15 %, máximo cinco sin repetición por sistema procedural), talleres I–V, catálogos y servicios, reposición a las 03:00 UTC, hangares y una base logística privada de tres niveles, sin automatización ni propiedad territorial. Véase [installations.md](installations.md). 48 imágenes individuales WebP publicadas, ocho láminas aprobadas. Bloque 13 cerrado conceptualmente en cinco partes, sin nuevos recursos gráficos. Bloque 14 cerrado conceptualmente en cuatro partes, sin nuevo arte. Bloque 15 cerrado en seis partes, 14/15 bloques (93,3 %). Fases gráficas A y B aprobadas y publicadas según [plan gráfico](interface-art.md). Árbol de `main` verificado el 8 de diciembre de 2026: `80af178aa16dd71f36e1030cf48ea7a772afcde4`. 330 recursos publicados (325 WebP y 5 PNG), con las 18 cabeceras y los cinco PNG de identidad en las rutas acordadas y tamaños no nulos. Sin lienzos gráficos pendientes. Comprobación de rutas, extensiones y tamaños; no se han inspeccionado los binarios remotos, dimensiones ni transparencia. Siguiente bloque 16 — Administración y equilibrio. El bloque 09 queda fuera de v1; se conserva su número para mantener referencias. No se inicia desarrollo ni se elige stack tecnológico todavía.

## 8. Historial de versiones

Las entradas siguientes documentan el estado de cada versión en su fecha, no las tareas vigentes.

| Versión | Fecha      | Cambios                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1.0   | 2026-12-04 | Creación del GDD. Visión del juego, reglas del personaje, seis razas, diplomacia y reputación, protección offline, sistemas natales y santuarios, condiciones iniciales, propiedad de naves, índice de bloques y flujo documental.                                                                                                                                                                                                                                                                                                                                                       |
| 0.2.0   | 2026-12-04 | Gran Ruptura como trasfondo; incorporación de los Nul, territorios fijos, descubrimiento y marcado de sistemas hostiles, recursos exclusivos, PvE con alerta y autorreparación, pertenencia racial de sistemas y cuestiones de equilibrio pendientes.                                                                                                                                                                                                                                                                                                                                    |
| 0.3.0   | 2026-12-04 | Temporizadores Nul individuales y reinicio completo por reconexión o reentrada; dificultad variable y recompensas en recursos; propuesta de cronología narrativa, origen de las alianzas y enemistades y misterio Nul.                                                                                                                                                                                                                                                                                                                                                                   |
| 0.4.0   | 2026-12-04 | Aprobación de las cinco épocas, las relaciones históricas y el origen humano de los Nexari; origen Nul deliberadamente misterioso con rumores e hipótesis contradictorias de NPC; propuesta de paleta racial y primera ficha de Humanos.                                                                                                                                                                                                                                                                                                                                                 |
| 0.5.0   | 2026-12-04 | Aprobación conceptual de Humanos y de Sol/Tierra con planetas reales y selección de lunas; paletas raciales para la interfaz; propuesta de inventario del sistema solar y ficha de Nexari (Axiom/Nexum).                                                                                                                                                                                                                                                                                                                                                                                 |
| 0.6.0   | 2026-12-04 | Aprobación conceptual de Nexari, Axiom y Nexum; propuesta de ficha Varkhan (Kharos/Varkara), historia de los clanes, cultura, estética y modificadores.                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 0.7.0   | 2026-12-04 | Aprobación conceptual de Varkhan, Kharos y Varkara; propuesta de ficha Aqualis (Thalassa/Neridia), historia oceánica, cultura, estética y modificadores. Constancia de la subida del GDD v0.6.0 comunicada por el usuario.                                                                                                                                                                                                                                                                                                                                                               |
| 0.8.0   | 2026-12-04 | Aprobación conceptual de Aqualis, Thalassa y Neridia; propuesta de ficha Elyth (Aetheris/Elyria), Gran Archivo, cultura nómada, estética y modificadores. Constancia de la subida del GDD v0.7.0 comunicada por el usuario.                                                                                                                                                                                                                                                                                                                                                              |
| 0.9.0   | 2026-12-04 | Aprobación conceptual de Elyth, Aetheris y Elyria; propuesta de ficha Kryon (Litharis/Krysal), Custodios de la Memoria, cultura, estética y modificadores. Incorporación del concepto de vestigios históricos y acuerdo de abordar la división documental tras las siete fichas. Constancia de la subida del GDD v0.8.0 comunicada por el usuario.                                                                                                                                                                                                                                       |
| 0.10.0  | 2026-12-04 | Aprobación conceptual de Kryon, Litharis y Krysal; propuesta de ficha Nul, estética, símbolo de advertencia y ejemplos de vestigios históricos. Preferencia por carpetas documentales y gráficas por raza; reorganización aplazada hasta validar Nul. Constancia de la subida del GDD v0.9.0 comunicada por el usuario.                                                                                                                                                                                                                                                                  |
| 0.11.0  | 2026-12-04 | Aprobación conceptual de los Nul y reorganización del GDD: historia común, siete fichas y siete catálogos de vestigios independientes, directorios de recursos, enlaces relativos e índice documental. Sin cambios en reglas de juego ni valores de equilibrio.                                                                                                                                                                                                                                                                                                                          |
| 0.12.0  | 2026-12-05 | Cierre del bloque 01; aprobación de 50 diseños gráficos (7 emblemas PNG, 7 ilustraciones y 36 avatares), convenciones de archivos y estado del recorte de lienzos; actualización de fichas y enlaces a `_nul`; siguiente bloque 02. Sin cambios en reglas de juego ni valores de equilibrio.                                                                                                                                                                                                                                                                                             |
| 0.13.0  | 2026-12-05 | Inicio del bloque 02: universo bidimensional sin límites visibles, seis sistemas natales, objetivo de 20–30 saltos, descubrimiento y renombrado, escáner, conexiones de 1–3 sistemas, mapas personales e intercambio completo, zonas de influencia y presencia Nul progresiva. Nuevo documento de diseño del universo, con propuestas y pendientes identificados. Incluye la actualización v0.12.0 sin necesidad de aplicarla previamente.                                                                                                                                               |
| 0.14.0  | 2026-12-05 | Cierre conceptual del bloque 02: coordenadas enteras en años luz, distancias de 10–30 al, tiempo distancia/velocidad, disposición natal hexagonal con 20–30 saltos entre vecinos, protección inicial frente a Nul, santuarios neutrales, ausencia de estaciones espaciales jugables, escaneo gratuito e instantáneo, reserva de destinos y generación a la primera llegada, probabilidades de conexiones 15/45/40 y destinos nuevos/existentes 85/15, configuración administrativa y garantías de expansión. Próximo bloque: estrellas, planetas y lunas.                                |
| 0.15.0  | 2026-12-05 | Cierre conceptual del bloque 03: catálogo y probabilidades estelares y planetarias, composición y nombres de sistemas natales, exploración individual gratuita con duración dependiente del tamaño, recursos e instalaciones ocultos y fijos, cartografía completa, recompensas sistema > planeta > luna, renombrado exclusivo del descubridor del sistema, ausencia de supervivencia ambiental y gráficos SVG procedurales comunes. Nuevo celestial-bodies.md; categorías de lunas asignadas para revisión. Siguiente bloque 04.                                                        |
| 0.16.0  | 2026-12-05 | Avance del bloque 04: tiempo real persistente, acciones individuales sin colas, barra global, navegación interestelar e interna con velocidades independientes, exploración por radio con límites configurables, órbitas circulares dinámicas, duración de viaje fijada al inicio, pantalla Sistema con tres niveles, panel contextual, migas de pan, indicador de nave y escala visual relativa. Nuevo time-actions-navigation.md y actualización de reglas transversales. Bloque 04 en curso.                                                                                          |
| 0.17.0  | 2026-12-05 | Acuerdos finales del bloque 04 sobre depósitos y combustibles independientes, compra y comercio sin fabricación, emergencia solo de pulso, trabajos indivisibles, rutas manuales, saltos múltiples y Nul, notificaciones y recompensas automáticas; coherencia astronómica durante generación y estética posterior; fabricación/refinado fuera de v1. Pendiente garantía de movilidad y nombres de combustibles. Actualizado estado de avatares Aqualis según el usuario.                                                                                                                |
| 0.18.0  | 2026-12-05 | Cierre conceptual del bloque 04: nombres Veltrio y Astralio; rescate de emergencia de una hora al planeta natal sin combustible. Revisión del repositorio y corrección de referencias desactualizadas; quedan diferidas las condiciones detalladas de rescate y la validación del abastecimiento natal. Siguiente bloque 05.                                                                                                                                                                                                                                                             |
| 0.19.0  | 2026-12-06 | Avance del bloque 05: seis clases y 36 modelos raciales; tecnología universal sin fabricantes raciales de componentes; diez huecos comunes, multiplicadores de modelo, cinco categorías, hangar natal ilimitado y taller personal, compraventa y excepciones al cambio de nave, sin daño individual de componentes. Nuevo ships-equipment.md; transacciones y catálogo pendientes.                                                                                                                                                                                                       |
| 0.20.0  | 2026-12-06 | Avance del bloque 05: instalación instantánea y gratuita; depósitos llenos en naves nuevas; transporte instantáneo con coste incluido en compra; traslado inmediato al vender nave activa; inventarios individuales y almacén natal limitado con recuperación de carga y pérdida del exceso al vender; venta con componentes instalados y prohibición de reducir capacidad bajo el contenido actual. Catálogos y precisiones pendientes.                                                                                                                                                 |
| 0.21.0  | 2026-12-06 | Avance del bloque 05: hangar ampliable en diez niveles, nave activa incluida en capacidad, ampliación presencial instantánea por créditos y recursos; estética racial y bloqueo de compras sin plaza. Consulta remota de almacén, transferencias presenciales, recuperación ordenada de carga y venta con combustible en depósitos, sustitución sin espacio y exención de transporte natal. Confirmación de diez huecos, armamento único, escudo antes del blindaje/casco, variantes y disponibilidad variable; catálogo funcional propuesto, valores pendientes.                        |
| 0.22.0  | 2026-12-06 | Validación del catálogo funcional: componentes sencillos sin variantes, motores especializados, equipamiento básico universal idéntico, cinco categorías de talleres, existencias finitas y reposición nocturna, sin desgaste. Catálogo de naves con diferencias moderadas por fabricante, códigos, imágenes estáticas y sin personalización v1. Humanos 6/6 en GitHub; Nexari nombres 6/6 aprobados e imagen Nexus aprobada (7/36 total). Nuevo catálogo gráfico y guía de continuidad; próxima imagen NX-02 Vector. Copia completa de los Markdown, sin imágenes ni cambios en GitHub. |
| 0.23.0  | 2026-12-06 | Cierre del bloque 05: 36 naves jugables y 5 Nul, 41 PNG aprobados y presentes en GitHub. Bloque 06: catálogo de 25 recursos, rareza, dificultad, reservas compartidas, reset diario, extracción aleatoria oculta con reserva y máximo cinco minutos; parámetros iniciales aprobados. Archivo personal de 50 vestigios, 1 % sin repetidos, sin carga ni recompensas adicionales; textos redactados para revisión. Nuevo resources.md y lore/fragments.md, actualización de continuidad; imágenes de recursos pendientes. ZIP acumulativo con 26 Markdown.                                 |
| 0.24.0  | 2026-12-06 | Cierre conceptual y gráfico del bloque 06: 25/25 ilustraciones aprobadas, 15 minerales y 10 gases con recipiente universal. Subida confirmada por el usuario; sin comprobación individual remota de PNG. Identidad gráfica documentada, sin cambios de mecánicas. Revisión editorial de vestigios pendiente; siguiente bloque 07. Actualización de cuatro Markdown.                                                                                                                                                                                                                      |
| 0.25.0  | 2026-12-07 | Cierre del bloque 07: unidades abstractas, ocupación diferenciada por tipo, módulos y multiplicadores de carga, diez niveles y costes/materiales del hangar, consumo solo del almacén, transferencias, descarte, repostaje, recuperación de carga, historial e interfaz. 36 avatares individuales confirmados (116 diseños aprobados). Nuevo inventory-storage.md; siguiente bloque 08.                                                                                                                                                                                                  |
| 0.26.0  | 2026-12-07 | Cierre del bloque 08: créditos, valores base, mercados NPC y reset íntegro, generación local, combustibles, reputación visible por denominación, comercio directo, cartografía limitada a sistemas/conexiones, bazar universal natal, precios de naves y componentes, transporte, reparación, recompensas y emergencia. Nuevo economy-trade.md; siguiente bloque 10. ZIP acumulativo sobre v0.24.0 que incorpora v0.25.0.                                                                                                                                                                |
| 0.27.0  | 2026-12-07 | Cierre conceptual del bloque 10: NPC, misiones personales con renovación nocturna diferida, ocho categorías, cinco dificultades, recompensas, diplomacia, iniciación, carga especial, historial y catálogo de 36 NPC natales y 72 retratos procedurales. Documentación antes de imágenes; 18 láminas pendientes.                                                                                                                                                                                                                                                                         |

| 0.27.1 | 2026-12-07 | Cierre de generación gráfica del bloque 10: 18 láminas, 108 retratos aprobados; árbol GitHub con 17 lienzos y 6 individuales humanos. 102 recortes pendientes no bloqueantes; 224 diseños totales aprobados. Hangares diferidos al bloque 12. Siguiente bloque 11. Sin cambios de mecánicas. |

| 0.28.0 | 2026-12-07 | Cierre conceptual del bloque 11: combate automático por rondas, 35 componentes, Nul, PvP, huida manual/automática, reputación, botín y pérdidas de mercancías y créditos, rescate y reparación. Nuevos combat.md y combat-components.md; arte pendiente, siguiente bloque 12. |
| 0.28.1 | 2026-12-07 | Cierre gráfico del bloque 11: siete lienzos aprobados y publicados, 35 diseños, 0 individuales de combate publicados. Total 259 diseños aprobados; 137 recortes pendientes no bloqueantes. Siguiente bloque 12. Sin cambios de mecánicas. |
| 0.29.0 | 2026-12-07 | Cierre conceptual del bloque 12: instalaciones escasas, límites por sistema, talleres y abastecimiento, servicios y diplomacia, hangares y bases logísticas privadas, construcción, administración e historial. Nuevos installations.md e installation-catalog.md. 48 imágenes previstas; generación gráfica pendiente. |
| 0.29.1 | 2026-12-07 | Cierre gráfico del bloque 12 y unificación global WebP: 307/307 individuales publicados, cero recortes pendientes, cero lienzos; rutas de combate 01–05, instalaciones por raza, fichas NPC sincronizadas. Verificación de rutas y tamaños; sin cambios de mecánicas. Siguiente bloque 13. |
| 0.30.0 | 2026-12-08 | Cierre conceptual del bloque 13: identidad, presencia, amistades, mensajes privados, bloqueo social, denuncias y moderación manual; integración sin acción principal y sin inmunidad PvP. Organizaciones y mecánicas colectivas aplazadas; nuevo registro de ideas futuras. 12/15 bloques, 307 WebP sin nuevos recursos; siguiente bloque 14. |
| 0.31.0 | 2026-12-08 | Cierre conceptual del bloque 14: progresión sin XP, estadísticas y récords, historial ordinario 90 días, colecciones, 42 logros, reconocimiento opcional, seis rankings activados por defecto con exclusión inmediata y autoría histórica. Sin nuevo arte; 13/15 (86,7 %); siguiente bloque 15. |
| 0.32.0 | 2026-12-08 | Cierre conceptual del bloque 15: cabina modular de doble identidad, ocho terminales, radios orbitales variables persistentes, UI de gestión/combate/progresión/social, acceso, castellano traducible y PWA. Sonido/música v2. Nuevos interface-ux.md e interface-art.md; 18 cabeceras y cinco entregables de identidad pendientes; 307 WebP existentes. 14/15 (93,3 %); siguiente fase gráfica y bloque 16. |
| 0.32.1 | 2026-12-08 | Cierre gráfico de interfaz: cinco PNG de identidad y 18 cabeceras WebP aprobados y publicados, 330 recursos totales (325 WebP, 5 PNG); rutas y tamaños verificados, sin recortes pendientes. Fase C pendiente; siguiente bloque 16. Sin cambios de mecánicas. |

## Precisiones posteriores del diseño técnico (T04.5 completo)

Sin cambiar la versión funcional ni declarar recuperado el bloque16 parcial: [catálogo de la API de juego](technical/game-api.md), 207 endpoints aprobados, TDD v0.9.0. [NPC/misiones](technical/game-api/07-npcs-missions.md), [progresión](technical/game-api/08-progression.md) y [social](technical/game-api/09-social-communications.md) consolidan las precisiones aprobadas en esos apartados. Las decisiones más recientes completan las anteriores; no sustituir reglas de juego ni semillas por ejemplos técnicos. Siguiente T04.6.

## Referencia técnica TDD v0.13.0 — 11/12/2026

Se adopta la nomenclatura S#X#Y (ejemplo S#-32#14) y se remite a [T05](technical/universe-generation.md) para coordenadas natales y topología. Checkpoint técnico recuperado parcialmente. No se modifica la versión funcional ni se consideran resueltos los pendientes funcionales previos.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[TDD v0.14.0](technical-design.md) y [T05](technical/universe-generation.md): precisiones técnicas aprobadas sobre contenido físico, afiliación, recursos/instalaciones/NPC, compatibilidades y atmósferas. No cambia la versión funcional; no elimina lagunas del bloque 16 ni de T05.1–T05.3.

## Precisión técnica T05.6D–E (v0.15.0)

[TDD v0.15.0](technical-design.md) · [T05.6D–E](technical/universe-generation/06e-homeworlds.md): distribución y contenido de seis sistemas consolidados. No cambia versión funcional ni elimina pendientes del bloque 16.

## Consolidación R01.1–3 y T13 — v0.38.0

Checkpoint 13 de diciembre de 2026: GDD v0.33.1 parcial (recuperación del bloque 16, no cierre documental completo), TDD v0.38.0. [R01](design-consolidation.md) 3/9 aprobados, siguiente R01.4 — Economía, extracción y equilibrio. [T13](technical/testing.md) 2/12 aprobados, T13.3 presentado y preservado como propuesta sin confirmación expresa; retomar después de R01.9. Funcional 15/15 aprobado (recuperación parcial), técnico T01–12 12/15 (80 %). Mantener los 119 IDs y precisiones hasta auditoría R01.9. 213 tablas, 2186 columnas, 378 REST (210 juego, 168 admin), 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 22 SEC, 15 middlewares, 5 familias claves, 28 rutas reauth, 330 recursos publicados (325 WebP/5 PNG), 58 WebP no bélicos pendientes, 41 naves, 93 componentes, 16 modificadores, 18 sugerencias OFW10 (S18 propuesta aceptada para backlog, no implementada), 5 plugin WS (4 publicadas 2.1.0, S05 aplazada), investigación backpressure sin ID, 18 índices candidatos, 105 escenarios rendimiento previstos, 12 TESTENV aprobados y 16 UNIT propuestos (28 previstos), 0 pruebas sobre las aplicaciones. [Catálogos](catalogs/ship-stats.json), [componentes](catalogs/components.json), [raza](catalogs/race-modifiers.json) y [referencia matemática](consolidation/validation/README.md): 7128 combinaciones propulsión, 7 Specter y 6+6 garantías de autonomía bajo cotas. No DDL, código de producción ni rutas nuevas.

Mantener pendientes explícitos del checkpoint anterior excepto lo concretado en R01.1–3. R01.4 extracción RES-03, precios/versionado, misiones, recuperación/abuso y equilibrio; R01.5 topología/ámbitos RNG/catálogos; R01.6 locks/causalidad/identidades/correlaciones/transiciones/JSON estricto/idempotencia; R01.7 T09.1–5 parcial; R01.8 arte C y revisión 50 vestigios; R01.9 consolidación. R01.3 fija política de rescate y suministro, no garantiza liveness: comprobar oportunidades remotas circulares, ingresos suficientes, saldo comprometido, DTO/auditoría/locks; T13 probar. T07 presencia/autorización/Outbox, T08 navegador/PWA, T11 seguridad/privacidad/cierre cuenta/FK/retención/aceptación términos versionados y páginas /terms /privacy, revisión jurídica, recuperación y registro independiente, T14 Plesk/cgroups/FPM/HTTPS/CSP/secretos/restauración/operación, T15 planificación de cinco proyectos y landing pública primer hito; pruebas privadas 5–10 usuarios, posible reset comunicado, sin compromiso de conservar universo. No iniciar implementación hasta T15 aprobado. El usuario aplica, revisa y publica; no escribir GitHub directamente. Siguiente pausa documental tras R01.6 o antes si volumen elevado. Prevalece este checkpoint sobre resúmenes históricos sin borrar acuerdos/evidencias.

## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

**Checkpoint histórico de esta versión:** 14/12/2026 · GDD v0.33.2 parcial · TDD v0.39.0. R01.1–6 aprobados (6/9,66,7%), siguiente **R01.7 — Sistema visual e interfaz**, después R01.8 contenido/arte y R01.9 auditoría final. T01–12 cerrados (12/15,80%); T13.1–2 aprobados (2/12,16,7%), T13.3 preservado como propuesta sin aprobación expresa, T13.4–12/T14/T15 pendientes. Diseño funcional 15/15 aprobado, recuperación bloque16 todavía parcial. No implementación hasta T15 aprobado.

[Índice R01](design-consolidation.md) · [Economía](consolidation/04-economy-extraction.md) · [Procedural](consolidation/05-procedural-generation.md) · [Motor](consolidation/06-engine-consistency.md) · [Registro técnico](consolidation/07-engine-registry.md) · [Validación](consolidation/validation/r01-4-6/README.md). RES-03 uniforme entera inclusiva, producto exacto y floor único con mínimo potencial1, límites natural/carga al final; precios y natal conservados; ECO-11 estructura preservada al cambiar equipo inicial, snapshot coherente. R01.4 prevalece sobre R01.3: ingresos futuros no garantizados y centros remotos recomendación, no veto absoluto rescate; saldo total<500 para asistencia; respetar compromisos legítimos. R01.6 formaliza revalidación y efectos atómicos. R01.5 planificador conjunto con retroceso, grados viables 15/45/40, preferencia nuevo85/existente15, 2516 desplazamientos, franjas, ámbitos/catálogo real, snapshot canónico y versionado. R01.6 jerarquía14 niveles, filas padre, causalidad/precursor, identidad y correlación, JSON estricto/idempotencia, RNG histórico, Outbox parcial y seis políticas de transición. Precisiones y límites en documentos especializados, no eliminar evidencias antiguas.

Magnitudes vigentes: 213 tablas,2186 columnas,378 REST (210 juego,168 admin),119 IDs cálculo históricos,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,22 amenazas SEC (7 críticas/15 altas diseñadas),15 middlewares,5 familias de claves,28 rutas reauth,41 naves (36+5),93 componentes,16 modificadores,19 familias componentes,25 recursos,330 gráficos (325 WebP/5 PNG),58 WebP pendientes,18 sugerencias OFW10 (ampliar S04/12/13; no S19),5 plugin WS (S01–04 publicadas2.1.0, S05 aplazada), investigación backpressure sin ID,18 índices candidatos,105 escenarios rendimiento previstos y28 T13 (12 TESTENV aprobados/16 UNIT propuestos),0 pruebas sobre aplicaciones. Nuevas referencias aisladas reproducidas: 6 economías natales,9 hangares,46500 compraventas mismo coeficiente,300 nodos resueltos,5000 talleres/59601 productos/119449 stock/465000 coeficientes,128000 combinaciones de reservas,120 permutaciones de JSON,24 de locks,6 inválidos. Sin DDL, nuevos endpoints/tablas/columnas/dependencias o IDs cálculo.

Pendientes reales: T09.1–5 tokens/UI/fabricantes/landing/responsive R01.7; 58 imágenes no bélicas, NPC nombres/biografías/diálogo, 50 vestigios revisión editorial, catálogos de misión/progresión R01.8; R01.9 revisión fila a fila119 IDs, estados históricos, consistencia y huecos. R01.5/6 no declaran exhaustivos los ámbitos ni la matriz física de locks/FK, identidad presencia, framing RNG fuera de operations (gramática minúscula y fechas T/Z deben conciliarse sin modificar contrato), efectos permanentes por dominio, parser PHP, transiciones específicas, DTO/auditoría emergencia, cierre cuenta/retención, recuperación Outbox/admin. T13 pruebas reales, T14 Plesk/cgroups/FPM/HTTPS/CSP/secretos/restauración/operación, T15 planificación de cinco proyectos y landing pública /terms /privacy primer hito, aceptación términos versionados y revisión jurídica. Sin garantía demostrada de liveness/ausencia de abuso ni equilibrio integral. Conservar supuestos y evidencia, distinguir diseño de implementación. Usuario aplica/revisa/publica, no escribir GitHub directamente. Próxima pausa tras R01.9 o antes por volumen. Método: un apartado cada vez con aprobación, continuidad y ZIP preflight/--check, código inglés estricto, SQL comentarios español, OConfig/ODB, sin librerías UI externas.

## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.3 (cierre de recuperación aprobada, no recuperación literal del chat), TDD v0.40.0, R01 9/9 aprobado. 15/15 bloques funcionales v1, bloque09 aplazado, T01–12 diseño 12/15 (80%), T13.1–2 2/12 (16,7%), T13.3 propuesta preservada. Próximo trabajo inmediato: fase gráfica C en conversación actual según decisión del usuario, después retomar T13.3. No comenzar implementación hasta T15 aprobado. Las advertencias anteriores de recuperación parcial son históricas, no repetir R01 ni asumir que los textos perdidos se recuperaron literalmente. Consultar [auditoría y pendientes](consolidation/12-final-audit.md), [R01](design-consolidation.md), [119 reglas vigentes](technical/calculation-rules-current.md), [referencia](consolidation/validation/r01-7-9/README.md).

R01.7: [interfaz](consolidation/08-interface-design.md), [landing ES](consolidation/09-landing-copy.md), [tokens y perfiles](catalogs/visual-design.json). R01.8: [NPC/misiones/progresión](consolidation/10-content-missions.md), [catálogo editorial NPC](catalogs/npc-editorial-es.json), [misiones](catalogs/mission-generation.json), [fase C](consolidation/11-equipment-art-phase-c.md), [manifiesto arte](catalogs/equipment-art-phase-c.json). R01.9 cierra redondeos, déficit real tras repostaje manual, RNG externo compatible, catálogo reducido, identidad de objetivos, canonicalización y transiciones. No sustituir evidencias históricas ni validar implementación por diseño.

213 tablas,2186 columnas,378 REST (210 juego,168 admin),119 reglas,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,22 amenazas SEC (7 críticas/15 altas diseñadas),15 middlewares,5 familias de claves,28 rutas reauth,41 naves (36+5),93 componentes,25 recursos,16 modificadores,36 NPC natales con biografías y saludos,108 retratos,42 logros,50 vestigios,330 gráficos publicados (325 WebP/5 PNG),58 pendientes en12 lienzos,18 sugerencias OFW10,5 plugin WS,18 índices candidatos,105 escenarios rendimiento previstos,28 T13 previstos (12 TESTENV aprobados/16 UNIT propuesta),0 pruebas sobre aplicaciones. Sin DDL, nuevos endpoints/tablas/columnas/dependencias ni IDs cálculo. No promesa de equilibrio, liveness ni seguridad/concurrencia verificadas.

Trabajo: un apartado cada vez con aprobación, pausa ZIP + instalador Python `--check`, usuario aplica/revisa/publica; no editar GitHub directamente. Código inglés tipado estricto, SQL comentarios español, OConfig/ODB, monolito REST+WS+worker con MariaDB, UI propia, cinco proyectos principales más librerías independientes. T13.3 siguiente técnico tras artes; T13.4–12/T14/T15 y /terms /privacy primer hito según auditoría. Conservar supuestos, catálogos y fuentes. Si hay discrepancia no resuelta, consultar usuario antes de alterar reglas.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.4 (cierre gráfico, sin cambio funcional), TDD v0.41.0, funcional 15/15, R01 9/9, técnico T01–12 12/15 (80 %). T13.1–5 aprobados (5/12, 41,7 %); siguiente T13.6 — WebSocket, AsyncAPI, presencia y Outbox. 72 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 18 sugerencias OFW, 5 plugin WS. Sin DDL, código de producción, nuevas dependencias, reglas, tablas, columnas ni rutas. T13.6–12, T14 y T15 pendientes; landing pública y /terms /privacy primer hito, no implementar antes de T15. Los checkpoints anteriores son históricos, no reabrir R01.

Fase gráfica C cerrada: 12/12 lienzos, 58/58 WebP no bélicos publicados y aprobados (15 motores de pulso, 18 hipermotores, 10 depósitos, 5 CargoGrid, 5 extractores minerales, 5 gaseosos). Relay III–V y CargoGrid I–V corregidos. 93/93 componentes ilustrados (35 bélicos + 58 no bélicos). Inventario consolidado: 388 recursos (383 WebP + 5 PNG), sin recortes pendientes. Las 58 rutas se comprobaron en la conversación anterior según el checkpoint de continuidad; commit de publicación 51a962efe57cb4e8791626785b80ef923add32a5. Esta pausa no genera imágenes ni certifica dimensiones o contenido binario.

[T13 y registro](technical/testing.md). Aclaración expresa del usuario (T13.4): OFW 10 busca mantener retrocompatibilidad sin breaking changes que obliguen a reescribir aplicaciones existentes; si hay ajustes necesarios, utilizar su sistema de migraciones. Las pruebas verifican regresiones y capacidades de la versión realmente instalada, no presuponen una reescritura. No confundir migración del framework con migraciones SQL de ApiVoid; mantener sus contratos y 18 sugerencias existentes.

Próxima pausa ordinaria tras T13.8. Mantener los pendientes de ejecución de T13.3–5, matriz física y validador OpenAPI; no confundir aprobación de diseño con pruebas superadas.
