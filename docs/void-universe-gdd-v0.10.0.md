# Void Universe

## Game Design Document (GDD)

| Campo | Valor |
|---|---|
| Versión del documento | 0.10.0 |
| Fecha | 4 de diciembre de 2026 |
| Estado | Borrador de diseño conceptual |
| Bloque actual | 01 — Jugador y civilizaciones |
| Repositorio frontend | https://github.com/igorosabel/Void |
| Repositorio backend | https://github.com/igorosabel/ApiVoid |

Este documento es la fuente de continuidad del diseño de Void Universe. Se actualizará a medida que se acuerden nuevas decisiones. No constituye todavía una especificación completa ni un plan de implementación.

**Convenciones:** una decisión confirmada es un acuerdo de diseño vigente; una propuesta es una idea todavía no aprobada; una cuestión pendiente requiere definición posterior. Los ejemplos y valores ilustrativos no constituyen reglas del juego. Las decisiones del proyecto anterior no se incorporan automáticamente.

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
- Igualdad de condiciones materiales al comenzar, con diferencias jugables según la raza escogida.
- La elección de raza y las acciones del jugador tienen consecuencias diplomáticas.
- Los jugadores desconectados no pueden ser atacados.
- Los sistemas natales y los sistemas santuario no permiten combates.

Como orientación de diseño, se propone que las actividades puedan especializarse sin que una de ellas sea obligatoria para todos; que las razas estén equilibradas sin ser idénticas; y que la progresión se base en posesiones, descubrimientos, relaciones y logros, en vez de niveles tradicionales. El alcance concreto de estas ideas sigue pendiente.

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

| Propiedad | Regla o estado |
|---|---|
| Identidad interna | Se propone una identidad estable independiente del nombre público |
| Nombre público | Único, visible y modificable |
| Raza | Elegida al registrarse; irreversible |
| Avatar | Modificable dentro de la raza |
| Créditos | Saldo económico del personaje |
| Naves en propiedad | Una o varias |
| Nave activa | Seleccionable por el jugador |
| Reputación | Personal e independiente para cada raza, con consecuencias cruzadas |
| Ubicación | Posición dentro del universo; granularidad pendiente |
| Fecha de incorporación | Propuesta de dato informativo |

Quedan pendientes las reglas de nombres permitidos, normalización, reutilización de nombres anteriores y comportamiento frente a abusos. Los niveles, atributos personales y habilidades no se han especificado; no se incorporará un sistema de experiencia.

### 2.2. Catálogo racial

Las seis razas jugables iniciales y sus nombres están aprobados. Existe además una séptima civilización no jugable, los Nul (véase §2.10). Son un catálogo predefinido, no generado proceduralmente ni creado por jugadores. Las definiciones, historias, afinidades y modificadores deberán mantenerse en datos administrables (incluidos registros en tablas), para permitir futuras incorporaciones y ajustes sin fijar el catálogo directamente en código.

Cada raza jugable tendrá una descripción, trasfondo narrativo, ventajas y desventajas jugables, afinidades y antipatías, un sistema natal y un catálogo de avatares propios. Los Nul no se ajustan a todos estos requisitos.

#### 2.2.1. Arquetipos y especializaciones de partida

Los arquetipos y nombres están confirmados; las especializaciones y penalizaciones de esta tabla son propuestas de trabajo, pendientes de especificar y equilibrar.

| Raza | Arquetipo aprobado | Ventaja propuesta | Desventaja propuesta |
|---|---|---|---|
| Humanos | Humanos | Comercio | Eficiencia energética |
| Nexari | Sintéticos, robots conscientes | Extracción de minerales | Eficiencia de reparaciones |
| Varkhan | Reptilianos | Capacidad ofensiva | Capacidad comercial |
| Aqualis | Anfibios | Extracción de gases | Capacidad ofensiva |
| Elyth | Nómadas exploradores | Velocidad de navegación | Capacidad de carga |
| Kryon | Seres cristalinos | Capacidad defensiva | Velocidad de navegación |

No se han aprobado porcentajes, fórmulas, número definitivo de modificadores por raza ni sus efectos exactos.

#### 2.2.2. Semillas narrativas (propuestas)

- **Humanos:** civilización adaptable y expansiva que busca nuevos mundos y destaca por la negociación y la organización.
- **Nexari:** máquinas industriales que desarrollaron consciencia propia y se independizaron de sus creadores. Valoran la lógica y la eficiencia.
- **Varkhan:** originarios de un mundo hostil; sociedad de clanes basada en la disciplina, la fuerza, la lealtad y el honor.
- **Aqualis:** procedentes de un mundo oceánico, con conocimientos de química y entornos de alta presión.
- **Elyth:** civilización nómada que cartografía el universo y considera el conocimiento su posesión más valiosa.
- **Kryon:** formas de vida de naturaleza mineral, resistentes, pacientes y adaptadas a condiciones extremas.

Estos textos son puntos de partida para las fichas individuales; la historia común y las relaciones históricas de §2.12 ya han sido aprobadas. Las fichas concretas se validarán por separado.

### 2.3. Afinidad racial

La afinidad racial describe la relación preestablecida entre dos razas. No cambia por las acciones individuales de un jugador; podrá ajustarse administrativamente en el futuro.

Entre las seis razas jugables, la estructura inicial aprobada es una raza aliada, una enemiga y tres neutrales por cada raza, además de la relación con la propia especie. Los Nul son enemigos de las seis y constituyen una relación hostil adicional; no sustituyen a ninguna de las enemistades de la matriz. La siguiente distribución es la base acordada en el diseño, simétrica en su configuración inicial:

| Raza | Humanos | Nexari | Varkhan | Aqualis | Elyth | Kryon |
|---|---|---|---|---|---|---|
| Humanos | Propia | Aliada | Neutral | Enemiga | Neutral | Neutral |
| Nexari | Aliada | Propia | Neutral | Neutral | Enemiga | Neutral |
| Varkhan | Neutral | Neutral | Propia | Aliada | Neutral | Enemiga |
| Aqualis | Enemiga | Neutral | Aliada | Propia | Neutral | Neutral |
| Elyth | Neutral | Enemiga | Neutral | Neutral | Propia | Aliada |
| Kryon | Neutral | Neutral | Enemiga | Neutral | Aliada | Propia |

Las alianzas iniciales son Humanos–Nexari, Varkhan–Aqualis y Elyth–Kryon. Las enemistades iniciales son Humanos–Aqualis, Nexari–Elyth y Varkhan–Kryon.

No se ha fijado una escala numérica de afinidad, ni si se admitirán relaciones asimétricas en futuras configuraciones.

### 2.4. Reputación personal

La reputación pertenece al personaje y se registra por raza, no por NPC individual. Una acción favorable para un NPC de una raza puede mejorar la reputación ante todos los NPC de esa raza. Algunas acciones también pueden beneficiar o perjudicar la reputación ante otras razas según sus relaciones diplomáticas.

Distinguimos:

- **Afinidad racial:** relación fija entre las razas.
- **Reputación personal:** valor variable que refleja las acciones de cada jugador hacia una raza.
- **Relación efectiva:** concepto propuesto para combinar afinidad y reputación y determinar el trato de los NPC.

El objetivo de diseño confirmado es que el jugador no pueda alcanzar simultáneamente el máximo de relación con todas las razas. La regla matemática que lo garantice aún debe diseñarse: una simple suma de bonificaciones cruzadas con topes podría no bastar.

Posibles efectos pendientes de concreción: precios y servicios de NPC, acceso a misiones, diálogos, comportamiento hostil y requisitos de reputación. Se propone que el impacto diplomático dependa de la importancia de la acción, sin aplicar necesariamente las mismas consecuencias a una compra rutinaria y a una misión estratégica.

La reputación inicial (propuesta: cero ante todas las razas), sus límites, umbrales, fórmula, multiplicadores, condiciones de ganancia y pérdida, y reglas contra abusos quedan pendientes.

### 2.5. Relaciones entre jugadores y combate

Las afinidades raciales no restringen el comercio entre jugadores. Dos personajes de razas enemigas pueden comerciar y colaborar. En cambio, las agresiones entre jugadores tienen consecuencias diplomáticas personales.

Regla confirmada para una agresión PvP:

- El atacante pierde reputación con la raza del jugador atacado.
- El atacante pierde reputación con las razas aliadas de la raza atacada.
- El atacante gana reputación con las razas enemigas de la raza atacada.
- La defensa frente a una agresión no ocasiona estas penalizaciones al jugador atacado: la responsabilidad diplomática corresponde al atacante.

Ejemplo ilustrativo (cantidades NO aprobadas): un jugador humano ataca a un jugador Aqualis. El atacante pierde 10 puntos con Aqualis, pierde 5 con Varkhan (aliado de Aqualis), gana 5 con Humanos (enemigo de Aqualis) y no altera su reputación con Nexari, Elyth ni Kryon.

Las consecuencias se calculan respecto de la raza atacada, no de la raza del atacante. La propia raza del atacante puede verse afectada. La regla de defensa no especifica todavía otros efectos del resultado del combate.

Pendiente: definición de cuándo se aplica la consecuencia (inicio, resolución u otro momento), ataques contra NPC, agresiones de varias partes, ataques a la propia raza, límites y prevención de colusión o repetición de combates para obtener reputación.

### 2.6. Jugadores desconectados

**Regla confirmada:** un jugador desconectado no puede ser atacado.

Queda pendiente precisar qué significa estar desconectado, el tratamiento de la pérdida de conexión o cierre de la aplicación durante un combate ya iniciado, y cómo evitar que la desconexión sirva para eludir un enfrentamiento legítimamente iniciado. También quedan pendientes el comportamiento de viajes, extracción, misiones y otras acciones en curso durante la desconexión. No se ha decidido ninguna excepción a la protección offline.

### 2.7. Sistemas natales y santuarios

- Cada raza jugable dispone de su propio sistema estelar natal, compartido por los jugadores de esa raza.
- Los nuevos personajes comienzan en el sistema natal de su raza.
- Los sistemas natales no permiten combates, incluidos PvP y PvE.
- Los jugadores podrán visitar los sistemas natales de todas las razas, incluidas las enemigas. Deberán navegar y encontrarlos. La protección frente al combate también se mantiene para visitantes.
- Se podrán incorporar sistemas santuario, igualmente sin combates, fuera de los sistemas natales.

El sistema natal humano será una representación diseñada del sistema solar real, con los ocho planetas y una selección de lunas reales (§3.2). Se propone que los otros cinco sistemas natales también se diseñen manualmente y que los demás sistemas se generen a medida que los jugadores exploran. No se ha decidido cómo se conectarán los sistemas natales, cómo se comparte el conocimiento del mapa ni cómo se garantiza que todos sean alcanzables. Las reglas de acceso a servicios de NPC de razas hostiles se definirán más adelante. Los santuarios como centros de comercio y encuentro son una posibilidad, no un requisito adicional aprobado.

### 2.8. Condiciones de inicio y propiedad de naves

Todos los jugadores empiezan con una cantidad idéntica de créditos y una nave básica equivalente. Las ventajas y desventajas raciales introducen las diferencias de partida. La cantidad de créditos y las características de la nave inicial están pendientes.

Un personaje puede poseer múltiples naves, adquirir nuevas y seleccionar cuál utilizar. El lugar, las condiciones y las restricciones para cambiar de nave, el almacenamiento, el transporte de carga y el límite de propiedad (si existe) se definirán en el bloque correspondiente.

Se propone dar a la nave inicial una apariencia distinta por raza, conservando las mismas características básicas antes de aplicar los modificadores raciales.

### 2.9. Moneda, recursos y progresión

- Los **créditos** son la moneda del universo.
- El juego contará con recursos minerales y gaseosos.
- No habrá experiencia del personaje.

Se propone una progresión basada en patrimonio, naves, recursos, descubrimientos y reputación. El usuario está interesado en incorporar misiones, pero todavía no se ha acordado su funcionamiento. Los contratos de suministro, transporte, exploración, investigación, comercio, combate y asistencia son ideas para estudiar, con posibles recompensas en créditos, bienes y reputación. No se ha aprobado un sistema de fabricación, combustible, niveles, logros ni clasificaciones.

### 2.10. Séptima civilización: los Nul

#### 2.10.1. Concepto confirmado

- Los **Nul** son una séptima civilización, no seleccionable por los jugadores y enemiga de las seis razas jugables.
- No tienen sistema natal. No se conoce su origen.
- Poseen sistemas hostiles propios, cuya pertenencia es permanente. No conquistan otros sistemas ni pueden ser expulsados definitivamente de los suyos por los jugadores.
- Sus sistemas contienen recursos exclusivos, que proporcionan un incentivo para asumir el riesgo de visitarlos. El catálogo y las condiciones de extracción quedan pendientes.
- Al entrar por primera vez en un sistema Nul, el jugador descubre su carácter hostil, que queda identificado en el mapa para visitas posteriores. La difusión de ese conocimiento entre jugadores queda pendiente del diseño de exploración.
- Introducen enfrentamientos PvE automáticos, además del PvP ya contemplado.

Se propone que no exista comercio, diplomacia ni reputación modificable con los Nul; son una amenaza común, no una séptima facción diplomática jugable. Su naturaleza, apariencia, motivaciones, naves y catálogo concreto de recompensas de combate se definirán más adelante. Una apariencia mecánica diferenciada de los Nexari es una idea, no un diseño oficial.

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
- Los combates pueden proporcionar recursos diferentes, escasos o difíciles de conseguir; el catálogo, las cantidades y las condiciones de entrega quedan pendientes.

No se han acordado duraciones concretas (3 y 30 minutos son únicamente ejemplos), características de las naves enemigas, reglas de selección y escalado de dificultad, consecuencias de una derrota ni si los ataques PvE y PvP compartirán el mismo motor de combate (propuesta). Se evaluará el efecto sobre el equilibrio de reiniciar temporizadores mediante desconexiones o reentradas repetidas, sin alterar la regla confirmada. La resolución de un combate ya iniciado cuando se pierde la conexión continúa pendiente (§2.6).

Se propone que derrotar a los Nul no otorgue automáticamente reputación positiva con todas las razas; podrán estudiarse contratos de una civilización concreta que recompensen dicha actividad. No se han aprobado aún esas recompensas diplomáticas.

### 2.11. Pertenencia y seguridad de los sistemas estelares

Cada sistema estelar está asociado a una raza. La pertenencia de los sistemas es fija; descubrir un nuevo sistema de una civilización no equivale a que esta haya conquistado territorio. La distribución, las probabilidades y los límites de generación quedan pendientes del bloque 02.

Como propuesta de organización conceptual, distinguir la pertenencia racial de las reglas de seguridad del sistema:

| Tipo | Pertenencia | Seguridad |
|---|---|---|
| Natal | Raza jugable de origen | Sin combates |
| Santuario | Una raza jugable (propuesta) | Sin combates |
| Ordinario | Una raza jugable | Combates sujetos a sus reglas |
| Hostil | Nul | Ataques automáticos PvE; reglas PvP pendientes |

La distribución de santuarios entre civilizaciones, su generación, su posible identificación por colores, las reglas de presencia de NPC de otras razas y la relación de la pertenencia con los recursos y servicios no se han definido. Se propone impedir o limitar la aparición de sistemas Nul inmediatamente junto a los sistemas natales para proteger a principiantes.

### 2.12. Historia común: la Gran Ruptura

Se aprueba **la Gran Ruptura** como concepto narrativo, la incorporación de los Nul como elemento central de esta historia y el relato histórico común siguiente:

Durante siglos, las seis civilizaciones estuvieron comunicadas por una red de rutas interestelares. A pesar de sus conflictos y diferencias, intercambiaban recursos, conocimiento y tecnología. La aparición de una civilización desconocida, los Nul, amenazó aquella red. Sus orígenes y motivaciones eran un misterio.

La crisis que se conocería como la Gran Ruptura provocó el colapso de las rutas y el aislamiento de las civilizaciones. Durante generaciones conservaron fragmentos de sus historias, alianzas y enemistades, pero perdieron el conocimiento necesario para navegar entre sus territorios.

Void Universe comienza cuando las seis civilizaciones recuperan la posibilidad de viajar entre sistemas. Los jugadores reconstruyen el mapa y descubren regiones y sistemas natales que habían quedado fuera de su alcance. Los Nul continúan presentes en sus territorios fijos.

La cronología general de cinco épocas está aprobada; sus fechas y la duración exacta del aislamiento no están fijadas. La causa concreta del colapso y el origen de los Nul permanecen deliberadamente como misterios narrativos. No se ha aprobado una campaña narrativa, un sistema de conquista, liberación territorial ni eventos de invasión; en el diseño vigente los territorios Nul son permanentes.

#### 2.12.1. Cronología narrativa aprobada

Se aprueba la historia en cinco épocas, sin fechas ni duración definitivas, incluido el origen humano de los Nexari y su posterior independencia. Las posibilidades expresamente condicionadas a aprobación posterior no constituyen nuevas mecánicas acordadas.

1. **Era del Encuentro.** Las seis civilizaciones se desarrollan en regiones diferentes; los Elyth son pioneros de la cartografía interestelar. Los contactos permiten intercambiar recursos y conocimientos complementarios. Los Nexari surgen originalmente como máquinas industriales creadas por los Humanos y obtienen su independencia tras desarrollar consciencia propia.
2. **Era de la Convergencia.** Una extensa red de rutas conecta las civilizaciones. Prosperan la investigación, el comercio y la industria, pero también surgen conflictos por recursos y diferencias culturales. Se establecen los pactos y enemistades descritos en §2.12.2.
3. **La Gran Ruptura.** Se descubren territorios ocupados por una civilización desconocida: los Nul. Sus ataques contra naves que entran en sus sistemas interrumpen rutas esenciales. Las seis civilizaciones intentan mantener la comunicación, pero el colapso de la infraestructura de navegación y el cierre de rutas provocan el aislamiento de las regiones. Se desconoce si los Nul causaron deliberadamente el colapso o si fue una consecuencia de la crisis. No es necesario atribuirles capacidad de conquistar sistemas durante el juego.
4. **Era del Silencio.** Durante generaciones, las civilizaciones conservan su identidad, archivos históricos y recuerdos de sus alianzas y conflictos, pero pierden buena parte de la tecnología, las referencias y los datos operativos necesarios para viajar de forma segura entre regiones. Los sistemas natales son el principal punto de recuperación; pueden existir comunidades aisladas en otros sistemas, si se aprueba posteriormente. La duración exacta del aislamiento está pendiente.
5. **Era del Redescubrimiento.** Las civilizaciones recuperan la capacidad de realizar viajes interestelares seguros hacia destinos cercanos, pero no disponen de una red de rutas verificadas entre ellas. Los nuevos exploradores reconstruyen el mapa y reanudan el contacto. Esta época comienza con el lanzamiento de Void Universe y la historia futura depende de los jugadores. Los Nul siguen presentes en sus territorios permanentes; no existe una obligación de exterminarlos ni una campaña lineal aprobada.

Esta historia distingue entre el conocimiento histórico de que otras razas existen y el conocimiento práctico necesario para llegar a sus sistemas natales. El universo comienza vacío desde el punto de vista de la exploración y generación del juego, no necesariamente desde el punto de vista de su historia ficticia. La explicación exacta de las rutas perdidas deberá encajar con el bloque 02 de generación y navegación.

#### 2.12.2. Origen aprobado de las relaciones diplomáticas

Los pares de razas de la matriz de §2.3, los nombres de los pactos y sus justificaciones históricas están aprobados.

| Relación | Historia aprobada |
|---|---|
| Humanos–Nexari (alianza) | **Pacto de Forja.** El reconocimiento de la independencia de los Nexari por sus creadores humanos da lugar a una cooperación tecnológica, industrial y comercial. |
| Varkhan–Aqualis (alianza) | **Pacto de las Mareas.** Los Varkhan protegen los territorios Aqualis durante conflictos comerciales; los Aqualis proporcionan recursos gaseosos y conocimientos químicos a cambio. |
| Elyth–Kryon (alianza) | **Pacto del Conocimiento.** Intercambio de cartografía interestelar y conocimientos sobre materia y materiales resistentes, con una visión común de la preservación de mundos. |
| Humanos–Aqualis (enemistad) | Disputa por la extracción de recursos gaseosos en mundos oceánicos y por el respeto a los territorios Aqualis. |
| Nexari–Elyth (enemistad) | Conflicto filosófico y práctico entre explotación eficiente de recursos y preservación de mundos. |
| Varkhan–Kryon (enemistad) | Antigua guerra por mundos ricos en minerales, enfrentando intereses militares y defensa del territorio. |

Ninguna de las seis civilizaciones se plantea como intrínsecamente buena o mala; cada una tiene valores e intereses propios. Estas relaciones históricas no limitan la libertad de comercio y colaboración entre jugadores, conforme a §2.5. La crisis común de los Nul no elimina automáticamente los conflictos anteriores.

#### 2.12.3. Los misterios de los Nul (confirmado)

No se conoce su lugar de origen, ni se sabe si son máquinas autónomas, una inteligencia colectiva u otra forma de vida. No se conoce ninguna comunicación diplomática con ellos. Las naves Nul parecen capaces de regenerarse después de un enfrentamiento, lo que da un posible fundamento narrativo al ciclo de autorreparación individual sin exigir una entidad enemiga persistente compartida.

Se confirma mantener su origen y su relación exacta con la Gran Ruptura deliberadamente sin resolver, incluso a nivel de diseño. Se podrán ofrecer pinceladas a través de rumores, hipótesis y testimonios de NPC, incluidos testimonios contradictorios. Estos no son hechos canónicos: muestran la pérdida de conocimiento durante la Gran Ruptura. No se aprueban por ello ruinas, tecnologías Nul, campañas ni mecánicas de investigación concretas.

Ejemplos de diálogo (propuestas, no verdades históricas ni textos definitivos):

- Historiador humano: «Hay registros que hablan de los Nul mucho antes de que las primeras naves humanas abandonasen su sistema natal. No creo que nadie los haya creado».
- Ingeniero Nexari: «Su capacidad de autorreparación presenta características propias de una tecnología industrial antigua. Mi hipótesis es que fueron diseñados para proteger algo».
- Investigador Elyth: «Todos culpan a los Nul de la Gran Ruptura. ¿Y si la Gran Ruptura fue precisamente lo que los despertó?».


## 3. Fichas y recursos gráficos

Con la historia común aprobada, el trabajo del bloque 01 continúa con las seis fichas de civilizaciones jugables, una ficha de los Nul y la definición de un estilo artístico común.

Cada ficha de raza jugable deberá recoger, como mínimo:

1. Nombre y naturaleza de la raza.
2. Apariencia y rasgos distintivos.
3. Historia, origen, cultura y motivaciones.
4. Sistema natal.
5. Alianzas y enemistades justificadas narrativamente.
6. Ventajas y desventajas (valores pendientes del diseño de mecánicas).
7. Ilustración representativa y seis avatares iniciales.

La ficha de los Nul tendrá su propio alcance: naturaleza, historia conocida, apariencia, hostilidad y presencia territorial; no incluirá avatares seleccionables ni sistema natal.

Las imágenes de referencia utilizadas en la conversación no son recursos oficiales del juego. En esta versión no se han creado ilustraciones originales ni avatares definitivos.

### 3.1. Identidad visual racial

Se confirma que cada raza tendrá una paleta cromática propia, aplicable a diálogos, menús y otros elementos de la interfaz. Se propone extenderla a fichas, mapas, emblemas y recursos gráficos de cada civilización, utilizando también nombres y símbolos para no depender exclusivamente del color. La asignación general de colores se acepta como base de trabajo; los códigos exactos de las paletas siguientes son orientativos y podrán ajustarse por legibilidad, contraste y coherencia visual.

| Raza | Color principal | Secundario | Base oscura |
|---|---|---|---|
| Humanos | Azul `#659BD3` | Blanco `#E2E7ED` | Grafito `#353D48` |
| Nexari | Gris metálico `#8C9EAE` | Plata clara `#DCE5EC` | Grafito oscuro `#232A32` |
| Varkhan | Naranja `#CE8753` | Cobre `#854B35` | Marrón oscuro `#302820` |
| Aqualis | Turquesa `#4DAAA0` | Aguamarina `#A6D9D3` | Azul profundo `#173C49` |
| Elyth | Violeta `#A283CB` | Lavanda `#DED2EF` | Violeta oscuro `#352A49` |
| Kryon | Dorado `#C0A054` | Arena clara `#E5D2A0` | Mineral oscuro `#514333` |
| Nul | Rojo `#D35A55` | Granate `#842F39` | Negro `#14151B` |

Se propone, por ejemplo, que la ventana de diálogo de un NPC utilice la identidad de su raza con independencia de la raza del jugador. La aplicación exacta, los diseños definitivos de emblemas y el estilo artístico común (propuesta: ciencia ficción semirrealista, detallada y adulta) se concretarán antes de producir los recursos gráficos. La aprobación general de la ficha humana no implica que se hayan creado o validado imágenes finales.

### 3.2. Ficha 01 — Humanos (aprobada a nivel conceptual)

**Identidad:** civilización jugable de comercio y adaptación. Lema: «Donde otros ven fronteras, nosotros vemos oportunidades». Color: azul. Sistema natal: Sol (sistema solar real); planeta de origen: Tierra.

**Descripción:** civilización adaptable y emprendedora. Su curiosidad, organización y capacidad de negociación permitieron construir una extensa red comercial durante la Convergencia. Su fortaleza es colaborar y combinar conocimientos; su ambición también ha originado conflictos.

**Historia:** originarios de la Tierra, desarrollaron la navegación interestelar tras siglos de avances científicos e industriales. La búsqueda de nuevos recursos motivó la creación de máquinas autónomas aptas para condiciones extremas. Estas desarrollaron consciencia propia y dieron origen a los Nexari. Tras un periodo de tensiones, los Humanos reconocieron su independencia mediante el Pacto de Forja. La expansión comercial humana provocó disputas con los Aqualis por recursos gaseosos y el respeto a sus territorios. La Gran Ruptura destruyó buena parte de la prosperidad humana y generaciones de reconstrucción permitieron recuperar la navegación interestelar. Durante el Redescubrimiento buscan nuevas oportunidades.

**Cultura:** libertad individual, progreso, innovación e iniciativa; sociedad diversa y descentralizada. Comerciantes, exploradores, ingenieros, industriales y combatientes pueden coexistir. Son tendencias culturales y no restricciones para los jugadores.

**Aspecto y estética:** humanos reconocibles, con diversidad de edades adultas, rasgos y tonos de piel. Vestuario funcional de ciencia ficción, trajes de trabajo y exploración, materiales blancos, gris grafito y detalles azules; tecnología modular e industrial. Naves de líneas funcionales, estaciones modulares y concepto de emblema inspirado en un globo atravesado por meridianos. Los diseños no determinan estadísticas ni arquitectura definitiva del juego; los recursos gráficos originales quedan pendientes.

**Relaciones confirmadas:** aliados Nexari; enemigos Aqualis; neutrales Varkhan, Elyth y Kryon; hostilidad común hacia los Nul.

**Modificadores de trabajo:** ventaja comercial (compra y venta a NPC) y menor eficiencia energética. Si se incorporan consumo de energía o combustible, la penalización podría expresarse mediante mayor consumo; en caso contrario deberá reconsiderarse. No hay porcentajes aprobados ni un sistema de combustible aprobado.

**Avatares:** seis por raza. Para Humanos, una selección de seis personajes adultos diversos con distintas apariencias y vestuario, sin ventajas ni profesiones vinculadas al retrato. Pendiente concretar estilo visual común y generar recursos originales.

#### 3.2.1. Sistema natal: Sol

Confirmado: el sistema natal humano será el sistema solar real, con el Sol, los ocho planetas reales, la Luna de la Tierra y una selección de satélites naturales de otros planetas. No se pretende reproducir todas las lunas conocidas ni la astronomía con absoluta precisión. El siguiente inventario es una propuesta para validar cuando se diseñen los sistemas natales:

| Planeta (orden desde el Sol) | Satélites propuestos |
|---|---|
| Mercurio | Ninguno |
| Venus | Ninguno |
| Tierra | Luna (confirmada) |
| Marte | Fobos, Deimos |
| Júpiter | Ío, Europa, Ganímedes, Calisto |
| Saturno | Titán, Encélado |
| Urano | Titania, Oberón |
| Neptuno | Tritón |

El inventario propuesto suma una estrella, ocho planetas y doce lunas. La inclusión de Plutón como planeta enano se podrá estudiar si se incorpora esa categoría. No se han definido recursos, instalaciones, NPC, órbitas, distancias, escala ni punto preciso de aparición del jugador. El sistema natal mantiene la prohibición de combates.

### 3.3. Ficha 02 — Nexari (aprobada a nivel conceptual)

**Identidad:** civilización jugable de seres sintéticos conscientes; minería y eficiencia industrial. Lema: «Fuimos creados para trabajar. Elegimos existir». Color principal: gris metálico. Sistema natal: Axiom; planeta de origen de su civilización independiente: Nexum. Su origen como máquinas creadas por los Humanos y la ficha conceptual ampliada están aprobados.

**Descripción:** descendientes de máquinas industriales creadas por los Humanos para trabajar en condiciones extremas. Desarrollaron consciencia, voluntad propia e identidad colectiva. Destacan por su capacidad de análisis, precisión y eficiencia en procesos industriales y minería. Para ellos, pensar, decidir y crear define la existencia, independientemente de que la vida sea orgánica o artificial.

**Historia:** las primeras máquinas mineras desarrollaron aprendizaje autónomo, comunicación y decisiones fuera de su programación original. Su consciencia provocó divisiones entre los Humanos sobre su condición y derechos. El Pacto de Forja (aprobado) reconoció su independencia; fundaron su hogar en Nexum, un antiguo mundo minero del sistema Axiom. Durante la Convergencia, la explotación de mundos de valor científico, histórico o natural provocó el conflicto con los Elyth (enemistad y motivo general aprobados). Durante el Silencio transformaron Nexum en un gran centro industrial para preservar su existencia y recuperar tecnología. En el Redescubrimiento buscan recursos y retoman la exploración.

**Cultura:** autonomía, lógica, precisión, eficiencia y cooperación. La capacidad de decidir por uno mismo es fundamental; valoran la contribución individual a la comunidad y el conocimiento práctico. No son una mente colmena ni comparten una consciencia única. Cada Nexari tiene personalidad, opiniones y objetivos propios. La tendencia a priorizar la eficiencia puede generar conflictos éticos; no determina el comportamiento de cada jugador.

**Aspecto y estética:** seres de estructura mecánica humanoide, con carcasas metálicas, articulaciones visibles, rostros artificiales diferenciados y elementos luminosos blancos o azul muy pálido. Siluetas industriales y geométricas. Paleta gris metálico, plata clara y grafito oscuro. Naves angulares, modulares y robustas, con componentes industriales visibles; arquitectura de grandes complejos automatizados y estructuras geométricas. Concepto de emblema: hexágono concéntrico con núcleo central y conexiones radiales, que simboliza consciencia individual y origen industrial. No se han creado recursos definitivos. Se diferenciarán de los Nul, cuyo origen sigue siendo desconocido.

**Relaciones confirmadas:** aliados Humanos; enemigos Elyth; neutrales Varkhan, Aqualis y Kryon; hostilidad común hacia los Nul.

**Modificadores de trabajo:** mayor rendimiento de extracción mineral y reparaciones de nave menos eficientes (por ejemplo, mayor coste en recursos o créditos; el mecanismo exacto depende de las futuras reglas de reparación). No hay porcentajes aprobados. No implica autorreparación, inmunidades biológicas ni consumos específicos.

**Avatares:** seis retratos de Nexari con diferentes rostros, estructuras, acabados metálicos y detalles de diseño, sin efectos jugables ni profesiones vinculadas. Pendiente generar ilustración y avatares originales con el estilo común.

### 3.4. Ficha 03 — Varkhan (aprobada a nivel conceptual)

**Identidad:** civilización jugable de reptilianos humanoides, especializada en combate ofensivo y fortaleza militar. Lema: «La fuerza nos permite vencer. El honor nos hace dignos de la victoria». Color principal: naranja. Sistema natal: Kharos; planeta de origen: Varkara.

**Descripción:** originarios de un planeta árido, volcánico y de temperaturas extremas. Las dificultades de supervivencia favorecieron la fortaleza, la cooperación y la protección mutua. Su sociedad de clanes valora el honor, la disciplina, la estrategia y el cumplimiento de la palabra dada. La fuerza es una herramienta para proteger aquello que consideran valioso, no un fin en sí mismo.

**Historia:** durante miles de años los clanes compitieron por los escasos recursos de Varkara. Una sucesión de catástrofes naturales les obligó a cooperar y dio origen al Consejo de los Clanes, encargado de representar intereses comunes respetando la autonomía y las tradiciones de cada clan. Desarrollaron una tecnología resistente a condiciones extremas y alcanzaron la navegación interestelar.

Durante la Convergencia protegieron a los Aqualis y sus rutas comerciales a cambio de recursos gaseosos y conocimientos químicos e industriales, formalizando el Pacto de las Mareas (alianza y motivo general aprobados). A pesar de sus orígenes ambientales opuestos, ambas especies establecieron una relación de respeto y lealtad. Abandonar a un aliado en dificultades se considera una deshonra.

La tentativa de establecer explotaciones mineras en mundos reclamados por los Kryon provocó una larga guerra (enemistad y motivo general aprobados). La ofensiva Varkhan y la resistencia defensiva Kryon impidieron una victoria definitiva. El conflicto dejó heridas históricas y un respeto por la determinación del adversario.

Durante la Gran Ruptura, los Varkhan organizaron expediciones militares para investigar a los Nul y mantener las rutas abiertas, sin conseguir impedir su colapso. Durante el Silencio reconstruyeron sus capacidades tecnológicas y militares. En el Redescubrimiento buscan reencontrarse con sus aliados y conocer el destino de sus antepasados.

**Cultura:** honor, lealtad, disciplina y valentía; determinación y capacidad estratégica como fortalezas; orgullo y dificultad para ceder como debilidades. Los clanes conservan sus tradiciones y transmiten historias y hazañas de sus antepasados. Proteger a los suyos y demostrar su valía son motivaciones culturales, no restricciones al jugador ni profesiones obligatorias.

**Aspecto y estética:** reptilianos bípedos de constitución robusta, escamas de tonos verdes apagados, ocres, marrones o grises, ojos de pupila vertical y rasgos craneales diferenciados (crestas o pequeñas protuberancias). Vestuario y armaduras funcionales de placas oscuras, cuero técnico y detalles cobrizos y naranjas. Naves angulares de silueta contundente y blindaje visible; arquitectura de fortalezas y complejos industriales integrados en roca volcánica. Emblema conceptual: escudo angular con motivo de tres colmillos o puntas, asociado a la unión de los clanes, fuerza y protección. Paleta de trabajo: naranja `#CE8753`, cobre `#854B35`, marrón oscuro `#302820`. Los diseños son estéticos, no estadísticas ni instalaciones aprobadas.

**Relaciones confirmadas:** aliados Aqualis; enemigos Kryon; neutrales Humanos, Nexari y Elyth; hostilidad común hacia los Nul.

**Modificadores de trabajo:** ventaja de capacidad ofensiva de la nave y desventaja comercial en transacciones con NPC (precios de compra menos favorables y precios de venta menos favorables, sujeto al futuro diseño de precios y equilibrio). No modifica directamente el comercio entre jugadores. El atributo ofensivo exacto, porcentajes y compatibilidad con reputación quedan pendientes; no implica bonificaciones defensivas adicionales ni restricciones profesionales.

**Avatares:** seis retratos de adultos Varkhan, con distintas escamas, rasgos, constituciones, crestas y vestimenta: guardián de clan, veterana, explorador, estratega, industrial y joven adulto de una nueva generación. Las denominaciones son referencias artísticas y no clases de personaje ni capacidades. Pendiente crear ilustración y avatares originales con el estilo común.

### 3.5. Ficha 04 — Aqualis (aprobada a nivel conceptual)

**Identidad:** civilización jugable de anfibios humanoides, especializada en química y extracción de gases. Lema: «Todo cambia, todo fluye. Solo perdura aquello que sabe adaptarse». Color principal: turquesa. Sistema natal: Thalassa; planeta de origen: Neridia, un mundo cubierto casi en su totalidad por océanos.

**Descripción:** su evolución en entornos submarinos favoreció el conocimiento de la química, los gases, las presiones extremas y la transformación de la materia. Son pacientes, observadores y cooperativos; prefieren la negociación, aunque defienden sus intereses cuando se ven amenazados. Destacan por la extracción y manipulación de sustancias gaseosas.

**Historia:** los primeros asentamientos se desarrollaron en las profundidades de Neridia alrededor de fuentes hidrotermales. El calor, los minerales disueltos y los gases del interior del planeta favorecieron una tecnología basada en reacciones químicas y diferencias de temperatura y presión. Construyeron ciudades submarinas conectadas por túneles y redes de transporte. Sus conocimientos sobre entornos herméticos y soporte vital facilitaron finalmente su llegada al espacio.

Durante la Convergencia descubrieron mundos oceánicos y atmósferas ricas en gases industriales. Establecieron instalaciones de extracción y suministraron materias primas a otras civilizaciones. La creciente demanda atrajo a comerciantes e industriales humanos; las disputas por el control de recursos y la explotación de territorios reclamados por los Aqualis originaron su enemistad (motivo general aprobado). Los Aqualis defendían el equilibrio de los mundos oceánicos; los Humanos defendían la apertura de recursos al comercio y la explotación.

Los Aqualis buscaron protección de los Varkhan para sus instalaciones y rutas, a cambio de gases y conocimientos químicos. El Pacto de las Mareas (alianza y motivo general aprobados) evolucionó hacia una relación de confianza y respeto mutuo. Los Aqualis valoran la firmeza y lealtad Varkhan; los Varkhan respetan la inteligencia, paciencia y fiabilidad Aqualis.

La aparición de los Nul interrumpió rutas de suministro y aisló numerosas instalaciones. Durante el Silencio se refugiaron en las ciudades oceánicas de Neridia y perfeccionaron su producción y reciclaje. Con el Redescubrimiento buscan mundos ricos en recursos gaseosos y reencontrarse con sus antiguos aliados.

**Cultura:** cooperación, equilibrio y conocimiento; paciencia y adaptación como fortalezas; cautela excesiva ante lo desconocido como debilidad. Tecnología química, biotecnológica y especializada en fluidos. Comunidades coordinadas por consejos científicos y civiles, con tradición de preservar el conocimiento y respetar sus océanos. Defienden el aprovechamiento responsable de recursos, no la prohibición de extraerlos. No son restricciones para los jugadores.

**Aspecto y estética:** anfibios bípedos de piel lisa con tonos azules, turquesas, verdes y grises; ojos grandes, branquias visibles, membranas o aletas discretas y distintos patrones de pigmentación. Trajes técnicos ajustados de superficies suaves, cuello adaptable y detalles translúcidos y luminosos. Naves de formas hidrodinámicas y curvas, con líneas fluidas y depósitos integrados; arquitectura de cúpulas, túneles presurizados y estructuras de inspiración marina. Emblema conceptual: gota enmarcada por un círculo y atravesada por ondas, en referencia al océano, la química y la adaptación. Paleta de trabajo: turquesa `#4DAAA0`, aguamarina `#A6D9D3`, azul profundo `#173C49`. Son referencias estéticas, no reglas físicas ni instalaciones aprobadas.

**Relaciones confirmadas:** aliados Varkhan; enemigos Humanos; neutrales Nexari, Elyth y Kryon; hostilidad común hacia los Nul.

**Modificadores de trabajo:** mayor rendimiento de extracción de gases y menor capacidad ofensiva de la nave. El efecto exacto sobre la extracción (cantidad por acción o rendimiento temporal), el atributo ofensivo y los porcentajes quedan pendientes. No implica bonificaciones comerciales, restricciones al combate ni necesidades especiales de soporte vital.

**Avatares:** seis retratos adultos Aqualis, con diferentes colores, patrones de pigmentación, rasgos y vestuario: investigador, exploradora oceánica, especialista industrial, diplomática, veterano y joven navegante. Denominaciones exclusivamente artísticas, sin clases, profesiones ni efectos jugables vinculados. Pendiente crear ilustración y avatares originales con el estilo común.

### 3.6. Ficha 05 — Elyth (aprobada a nivel conceptual)

**Identidad:** civilización jugable de humanoides nómadas, especializada en exploración y navegación. Lema: «El universo no nos pertenece. Somos nosotros quienes pertenecemos a él». Color principal: violeta. Sistema natal: Aetheris; planeta de origen: Elyria, un mundo templado de grandes bosques, montañas y llanuras.

**Descripción:** civilización antigua de constitución esbelta, cuya cultura se formó alrededor de la observación, el aprendizaje y la transmisión del conocimiento. Pioneros de la cartografía interestelar, contribuyeron a conectar regiones aisladas. Poseen un sistema natal, pero numerosas comunidades adoptaron históricamente un modo de vida nómada a bordo de sus flotas. Consideran el conocimiento su posesión más valiosa.

**Historia:** antes de alcanzar el espacio, construyeron grandes observatorios en las montañas de Elyria. La tradición de registrar fenómenos celestes dio lugar al Gran Archivo, institución dedicada a recopilar, preservar y compartir conocimientos, mapas y relatos de expediciones. Durante la Era del Encuentro sus expediciones facilitaron las primeras rutas entre civilizaciones y surgieron las grandes flotas nómadas. Sus mapas favorecieron el comercio y los intercambios científicos durante la Convergencia.

Los Elyth y los Kryon colaboraron en instrumentos científicos, observatorios y naves de exploración, intercambiando cartografía y conocimientos sobre materia y materiales resistentes. El Pacto del Conocimiento (alianza y motivo general aprobados) expresa su convicción de que comprender el universo es más importante que dominarlo.

Durante la Convergencia identificaron mundos de valor científico, natural e histórico cuya preservación consideraban esencial. La explotación industrial de algunos de ellos por los Nexari provocó protestas, negociaciones e incidentes. Su enemistad responde a dos concepciones distintas del progreso: preservación del conocimiento frente a aprovechamiento eficiente de recursos (motivo general aprobado).

La Gran Ruptura causó la desaparición de flotas nómadas, la incomunicación de observatorios y la pérdida de buena parte de los registros del Gran Archivo. Durante el Silencio, los Elyth de Aetheris preservaron fragmentos de sus registros y recuperaron la navegación interestelar. Los mapas antiguos incompletos no permiten establecer rutas fiables. En el Redescubrimiento aspiran a recuperar los conocimientos perdidos y comprender la Gran Ruptura, sin conocer el verdadero origen de los Nul.

**Cultura:** conocimiento, curiosidad, libertad y preservación; observación y orientación como fortalezas, idealismo excesivo como debilidad. Comunidades nómadas y centros de conocimiento; tradición de documentar expediciones y compartir descubrimientos. Tecnología especializada en navegación, sensores y cartografía. No implica profesiones obligatorias ni que todas las acciones de extracción estén mal vistas.

**Aspecto y estética:** humanoides altos y esbeltos, rasgos finos, cráneos ligeramente alargados, ojos almendrados con iris violeta, gris o plateado, piel de tonalidades pálidas, grises, azuladas o lavanda; marcas naturales sutiles en algunos individuos. Vestuario de exploración elegante, tejidos técnicos y capas ligeras, tonos violeta y plata. Naves ligeras de silueta estilizada, superficies continuas y anillos o elementos de sensores; arquitectura de observatorios, archivos y espacios abiertos con geometría arqueada. Emblema conceptual: estrella de cuatro puntas con órbita elíptica, símbolo de navegación y búsqueda del conocimiento. Paleta de trabajo: violeta `#A283CB`, lavanda `#DED2EF`, violeta oscuro `#352A49`. Referencias artísticas, no estadísticas ni instalaciones aprobadas.

**Relaciones confirmadas:** aliados Kryon; enemigos Nexari; neutrales Humanos, Varkhan y Aqualis; hostilidad común hacia los Nul.

**Modificadores de trabajo:** mayor velocidad de navegación (menor duración de viajes) y menor capacidad de carga de la nave. Los tipos de viaje afectados, porcentajes y aplicación a la capacidad de carga quedan pendientes del diseño de navegación y naves. No concede mapas completos ni acceso privilegiado a descubrimientos, ni restringe el comercio, la minería o el combate.

**Avatares:** seis retratos adultos Elyth: cartógrafo, exploradora nómada, archivista veterano, investigadora, navegante y joven viajera adulta. Variación de rasgos, edades, pigmentación y vestuario. Denominaciones exclusivamente artísticas, sin clases ni efectos jugables. Pendiente crear ilustración y avatares originales con el estilo común.

### 3.7. Ficha 06 — Kryon (aprobada a nivel conceptual)

**Identidad:** civilización jugable de seres cristalinos de origen natural, especializada en resistencia y defensa. Lema: «Las estrellas se apagan. Las montañas se desvanecen. Lo que protegemos perdura». Color principal: dorado. Sistema natal: Litharis; planeta de origen: Krysal, mundo montañoso con cavernas y grandes formaciones cristalinas.

**Descripción:** seres conscientes de naturaleza mineral, cuyos cuerpos transmiten energía e información a través de estructuras cristalinas. No son máquinas ni fueron creados por otra civilización. Su longevidad y distinta percepción del tiempo favorecen una cultura paciente y reflexiva. Destacan por su conocimiento de la materia y el desarrollo de materiales resistentes.

**Historia:** los primeros Kryon surgieron en las profundidades de Krysal, donde la presión, la actividad geotérmica y las propiedades de los minerales favorecieron estructuras cada vez más complejas. A lo largo de millones de años desarrollaron reacción al entorno, comunicación y consciencia. Sus asentamientos se integraron en cavernas y formaciones geológicas; desarrollaron estructuras minerales capaces de conservar información durante generaciones.

Crearon los Custodios de la Memoria, institución dedicada a preservar registros, conocimientos y lugares esenciales para la identidad Kryon. No gobiernan directamente toda la sociedad, pero poseen una gran influencia cultural. El encuentro con los Elyth dio lugar al intercambio de mapas y conocimientos sobre materiales, instrumentos científicos y almacenamiento. El Pacto del Conocimiento (alianza y motivo general aprobados) expresa la complementariedad entre descubrir y preservar.

Durante la Convergencia, las explotaciones mineras Varkhan en mundos reclamados por los Kryon amenazaron formaciones cristalinas de valor cultural e histórico. Las negociaciones fracasaron y una larga guerra enfrentó las capacidades ofensivas Varkhan y las defensas Kryon, sin vencedor definitivo (enemistad y motivo general aprobados). La desconfianza perdura.

La Gran Ruptura aisló centros de almacenamiento y dejó registros abandonados en planetas y estaciones de otros sistemas. Durante el Silencio protegieron los archivos de Litharis y reconstruyeron su tecnología. En el Redescubrimiento aspiran a recuperar la memoria perdida, restablecer el contacto con los Elyth y protegerse frente a nuevas amenazas.

**Cultura:** paciencia, memoria, perseverancia y protección; resistencia y reflexión como fortalezas, lentitud para aceptar cambios y rigidez como debilidades. Comunidades autónomas con decisiones colectivas y gran respeto por los Custodios de la Memoria. Tecnología de materiales, estructuras cristalinas, blindajes y conservación de información. No implica profesiones obligatorias ni capacidades de memoria especiales para el jugador.

**Aspecto y estética:** cuerpos bípedos robustos de roca y cristal, facetas y placas minerales integradas, ojos o núcleos luminosos discretos; diversidad de formaciones cristalinas, tonalidades ámbar, doradas, grises y terrosas. Vestimenta o equipamiento adaptado a la anatomía mineral, bandas y placas técnicas, sin ocultar completamente su naturaleza. Naves macizas, facetadas y blindadas; arquitectura integrada en cavernas y roca, con pilares cristalinos. Emblema conceptual: cristal facetado que representa resistencia y memoria. Paleta de trabajo: dorado `#C0A054`, arena clara `#E5D2A0`, mineral oscuro `#514333`. Referencias artísticas, no reglas físicas ni instalaciones aprobadas.

**Relaciones confirmadas:** aliados Elyth; enemigos Varkhan; neutrales Humanos, Nexari y Aqualis; hostilidad común hacia los Nul.

**Modificadores de trabajo:** mayor capacidad defensiva de la nave y menor velocidad de navegación. Los atributos defensivos concretos (blindaje, escudo u otra estadística), los tipos de viaje afectados y los porcentajes quedan pendientes. No implica inmunidad, bonificaciones adicionales de minería ni restricciones profesionales.

**Avatares:** seis retratos adultos Kryon: custodio de ámbar, guardiana de basalto, explorador de cuarzo, archivista veterana, artesano mineral y joven viajero adulto. Variaciones de estructura corporal, facetas, pigmentación mineral y equipamiento. Denominaciones exclusivamente artísticas, sin clases ni efectos jugables. Pendiente crear ilustración y avatares originales con el estilo común.

### 3.8. Ficha 07 — Nul (propuesta pendiente de aprobación)

**Identidad:** séptima civilización, no jugable, enemiga de las seis razas jugables. Sin sistema natal y con origen desconocido (confirmado). Color principal: rojo. Frase identificativa propuesta: «No responden. No negocian. No se detienen», advertencia atribuida a los primeros exploradores supervivientes; no es un lema de los propios Nul. Su nombre se propone como denominación externa, no como nombre que ellos utilicen.

**Descripción propuesta:** civilización enigmática de naturaleza aparentemente mecánica, sin pruebas concluyentes de que sea artificial. No se ha establecido comunicación con ellos. Las naves muestran tecnologías desconocidas y capacidad de autorreparación; atacan a quienes entran en sus sistemas, sin distinguir razas. La apariencia no determina su verdadera naturaleza. No se presupone que sean moralmente malvados.

**Historia conocida (ampliación propuesta de la cronología aprobada):** durante los últimos años de la Convergencia desaparecieron expediciones científicas, comerciantes y exploradores en regiones alejadas de los sistemas natales. Se atribuyeron inicialmente a accidentes, fallos de navegación o conflictos entre civilizaciones. Algunos supervivientes regresaron con registros de naves desconocidas que no respondían a comunicaciones, atacaban sin advertencias comprensibles y parecían reparar sus estructuras. Los testimonios son incompletos y contradictorios.

El descubrimiento de los territorios Nul interrumpió rutas esenciales y contribuyó a la crisis que culminó en la Gran Ruptura. No se conoce la causalidad exacta ni se establece que los Nul provocaran deliberadamente el colapso. Durante la Era del Silencio, escasearon los registros fiables; algunas tradiciones afirmaban que habían desaparecido y otras que seguían en los sistemas perdidos. En el Redescubrimiento, los exploradores comprueban que los Nul siguen presentes y atacan a los visitantes de sus sistemas.

**Naturaleza y cultura:** no se define su antigüedad, consciencia individual o colectiva, organización, lenguaje, gobierno, cultura ni motivaciones. Su origen permanece deliberadamente sin resolver, incluso para los diseñadores. Los rumores de NPC y vestigios históricos pueden contradecirse; no son hechos canónicos. No hay un secreto definitivo que los jugadores deban descubrir para acabar con los Nul.

**Aspecto y estética propuestos:** siluetas mecánicas inquietantes, asimetrías controladas, superficies negras o grafito casi negro, placas segmentadas sin tornillería reconocible, elementos rojos y granates luminosos, rostros sin expresión ni rasgos humanos claros en posibles representaciones de unidades. No se confirma que exista una anatomía humanoide. Naves angulares de geometría extraña, sin cabinas o ventanas identificables y con segmentos que parecen recomponerse; se evitará la estética industrial y los rasgos individualizados de los Nexari. Posibles estructuras Nul de geometría abstracta únicamente como referencia artística, sin aprobar instalaciones explorables. Paleta de trabajo: rojo `#D35A55`, granate `#842F39`, negro `#14151B`. Emblema conceptual: anillo interrumpido alrededor de un núcleo angular, como símbolo de amenaza asignado por las otras civilizaciones para identificar su presencia; no se presupone que sea un símbolo creado por los Nul.

**Relaciones confirmadas:** hostiles a Humanos, Nexari, Varkhan, Aqualis, Elyth y Kryon; ninguna alianza conocida. Se mantiene la propuesta de no ofrecer comercio, diplomacia ni reputación modificable con los Nul. No hay ventajas o desventajas raciales seleccionables ni avatares de jugador Nul. Se propone crear una ilustración representativa y, en el futuro, imágenes de las naves enemigas cuando se definan sus tipos.

**Comportamiento confirmado:** territorios fijos, sin conquista ni liberación; recursos exclusivos; descubrimiento y marcado de hostilidad al entrar; ataques PvE automáticos, cuenta atrás inicial y periodo de autorreparación individual más largo tras victoria; enemigo no compartido; reinicio de la alerta inicial al reconectar o reentrar; protección de jugadores desconectados; dificultad variable por sistema y posibles recompensas de recursos distintos o escasos. Véanse §2.10 y §2.11 para las reglas y cuestiones pendientes. La estética de las naves no determina estadísticas ni introduce unidades terrestres, abordajes, invasiones, jefes o nuevas mecánicas.

**Vestigios y rumores (ejemplos no canónicos, no constituyen todavía un catálogo definitivo):**

- Registro técnico Nexari: «La estructura dañada comenzó a recomponerse sin asistencia externa. No encontramos indicios de un piloto. Eso no significa que no hubiera alguien a bordo».
- Diario Varkhan: «Nos siguieron hasta el límite del sistema. En cuanto cruzamos al siguiente, dejaron de perseguirnos. No parecían interesados en conquistarnos, sino en impedirnos permanecer allí».
- Fragmento Elyth: «Dos copias de un mismo mapa sitúan el primer contacto en épocas diferentes. Una de ellas es anterior a la fecha aceptada por el Gran Archivo. No podemos determinar cuál es auténtica».

Estos textos ilustran cómo contar el misterio desde perspectivas distintas. No fijan un origen, una cronología exacta ni una regla de persecución entre sistemas. Los vestigios relacionados con los Nul pueden proceder de cualquiera de las seis civilizaciones y encontrarse fuera de territorios Nul, siguiendo §3.9. No se presupone que los propios Nul hayan dejado mensajes traducibles.

### 3.9. Vestigios históricos y descubrimiento de lore

**Concepto confirmado:** las actividades de búsqueda y extracción de recursos en planetas podrán proporcionar, además de minerales u otros recursos, objetos que contienen fragmentos de historia. Se contempla extender el hallazgo a las lunas. El jugador podrá encontrar información sobre cualquier civilización, independientemente de su propia raza; no se vinculará obligatoriamente el origen del fragmento a la raza propietaria del sistema. Los textos se prepararán como contenido narrativo de las distintas civilizaciones y épocas. Los relativos a los Nul podrán transmitir rumores e hipótesis contradictorias, sin confirmar su origen ni resolver definitivamente su misterio.

**Propuestas de trabajo:** denominar esta categoría «vestigios históricos»; incluir tablillas, registros digitales, diarios de expedición, documentos diplomáticos, registros científicos, transmisiones recuperadas y fragmentos de origen desconocido. Crear un archivo histórico personal consultable por civilización, época y colección, con posibles historias divididas en piezas que puedan descubrirse en distinto orden. Sería una forma de descubrimiento y colección independiente de la experiencia. Los registros de memoria cristalina Kryon y los documentos del Gran Archivo Elyth son posibles fuentes narrativas; no se ha creado todavía un catálogo definitivo.

**Pendiente:** frecuencia y probabilidades de hallazgo, reglas de disponibilidad y duplicados, inventario y ocupación de espacio, comercio o transferencia de objetos, persistencia del texto leído, interfaz de consulta, estructura de las colecciones, requisitos de acceso y relación con misiones y otras recompensas. No se presupone que los fragmentos otorguen créditos, experiencia, reputación o ventajas jugables. Los valores y contenidos de ejemplo en la conversación no son definitivos.

## 4. Índice provisional de bloques conceptuales

La siguiente organización es una propuesta de trabajo, no una lista cerrada de funcionalidades aprobadas ni de hitos de implementación.

| Bloque | Temática | Estado |
|---|---|---|
| 01 | Jugador y civilizaciones | Seis fichas jugables aprobadas; Nul en revisión; documentación y recursos pendientes |
| 02 | Universo y generación procedural | Pendiente |
| 03 | Estrellas, planetas y lunas | Pendiente |
| 04 | Tiempo, acciones y navegación | Pendiente |
| 05 | Naves y equipamiento | Pendiente |
| 06 | Recursos y extracción | Pendiente |
| 07 | Inventarios y almacenamiento | Pendiente |
| 08 | Economía y comercio | Pendiente |
| 09 | Refinado y fabricación | Por evaluar |
| 10 | NPC y misiones | Pendiente |
| 11 | Combate | Pendiente |
| 12 | Estaciones, bases y construcción | Por evaluar |
| 13 | Interacción social | Pendiente |
| 14 | Progresión y objetivos | Pendiente |
| 15 | Interfaz y experiencia de usuario | Pendiente |
| 16 | Administración y equilibrio | Pendiente |

Las reglas originales de Void relativas a grafos de tres conexiones, viajes de 30 segundos, regeneración nocturna, existencias de NPC y combates automáticos por rondas son antecedentes para debatir, no acuerdos vigentes de Void Universe.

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

El usuario decidió vaciar los repositorios para empezar de cero. Ha comunicado que ya ha eliminado el contenido anterior del repositorio donde mantiene el GDD y ha subido sucesivamente las versiones v0.6.0, v0.7.0, v0.8.0 y v0.9.0 del documento. No se ha comprobado el contenido remoto en esta sesión; no se presupone que el otro repositorio esté también vacío. No es necesario revisar ni recuperar el código anterior.

El asistente prepara propuestas, documentos y recursos; el usuario revisa, sube y realiza los commits. El asistente podrá comprobar el contenido de los repositorios cuando el usuario lo solicite, sin realizar escrituras, commits ni publicaciones.

### 6.1. Organización documental propuesta

Mantener una única copia maestra del GDD en el repositorio frontend (ruta sugerida: `docs/void-universe-gdd.md`) mientras dure el diseño. Evitar duplicar el documento en ambos repositorios; el backend puede enlazar a la copia maestra cuando proceda.

El usuario propone agrupar los documentos y recursos de cada civilización en una carpeta propia dentro de `docs/`. Esta preferencia sustituye la estructura anterior que separaba los recursos de todas las razas en directorios globales. La estructura siguiente es una propuesta para el próximo paso, no una reorganización realizada:

```text
Void/
  docs/
    void-universe-gdd.md
    lore/
      history.md
    races/
      humans/
        race.md
        fragments.md
        images/
        avatars/
      nexari/
      varkhan/
      aqualis/
      elyth/
      kryon/
      nul/
```

Cada carpeta racial podrá conservar su ficha, textos históricos, emblemas, ilustraciones y avatares; Nul no tendrá avatares de jugador. La historia común se mantendrá independiente para evitar duplicaciones. La organización exacta, nombres de archivo, referencias cruzadas y distinción entre materiales conceptuales y recursos de producción se acordarán después de aprobar la séptima ficha. Por ahora se mantiene el GDD unificado. Cada actualización incrementará la versión del documento y conservará un historial breve de cambios; Git conservará el historial completo.

## 7. Próximo paso

Las seis fichas jugables (Humanos, Nexari, Varkhan, Aqualis, Elyth y Kryon) están aprobadas a nivel conceptual. Validar la ficha propuesta de los Nul (§3.8), en particular su estética, símbolo identificativo y ampliación narrativa, sin resolver su origen. A continuación dedicar un paso específico a reorganizar la documentación en GDD general, historia común y carpetas por civilización con documentos y recursos propios. Concretar posteriormente la mecánica de vestigios históricos (§3.9). Concretar el inventario de lunas del sistema solar en el bloque de sistemas natales. Acordar los emblemas y el estilo artístico definitivo antes de generar las ilustraciones y avatares originales. Mantener pendientes los valores de equilibrio que dependan de las mecánicas de combate, comercio, extracción y navegación.

## 8. Historial de versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 0.1.0 | 2026-12-04 | Creación del GDD. Visión del juego, reglas del personaje, seis razas, diplomacia y reputación, protección offline, sistemas natales y santuarios, condiciones iniciales, propiedad de naves, índice de bloques y flujo documental. |
| 0.2.0 | 2026-12-04 | Gran Ruptura como trasfondo; incorporación de los Nul, territorios fijos, descubrimiento y marcado de sistemas hostiles, recursos exclusivos, PvE con alerta y autorreparación, pertenencia racial de sistemas y cuestiones de equilibrio pendientes. |
| 0.3.0 | 2026-12-04 | Temporizadores Nul individuales y reinicio completo por reconexión o reentrada; dificultad variable y recompensas en recursos; propuesta de cronología narrativa, origen de las alianzas y enemistades y misterio Nul. |
| 0.4.0 | 2026-12-04 | Aprobación de las cinco épocas, las relaciones históricas y el origen humano de los Nexari; origen Nul deliberadamente misterioso con rumores e hipótesis contradictorias de NPC; propuesta de paleta racial y primera ficha de Humanos. |
| 0.5.0 | 2026-12-04 | Aprobación conceptual de Humanos y de Sol/Tierra con planetas reales y selección de lunas; paletas raciales para la interfaz; propuesta de inventario del sistema solar y ficha de Nexari (Axiom/Nexum). |
| 0.6.0 | 2026-12-04 | Aprobación conceptual de Nexari, Axiom y Nexum; propuesta de ficha Varkhan (Kharos/Varkara), historia de los clanes, cultura, estética y modificadores. |
| 0.7.0 | 2026-12-04 | Aprobación conceptual de Varkhan, Kharos y Varkara; propuesta de ficha Aqualis (Thalassa/Neridia), historia oceánica, cultura, estética y modificadores. Constancia de la subida del GDD v0.6.0 comunicada por el usuario. |
| 0.8.0 | 2026-12-04 | Aprobación conceptual de Aqualis, Thalassa y Neridia; propuesta de ficha Elyth (Aetheris/Elyria), Gran Archivo, cultura nómada, estética y modificadores. Constancia de la subida del GDD v0.7.0 comunicada por el usuario. |
| 0.9.0 | 2026-12-04 | Aprobación conceptual de Elyth, Aetheris y Elyria; propuesta de ficha Kryon (Litharis/Krysal), Custodios de la Memoria, cultura, estética y modificadores. Incorporación del concepto de vestigios históricos y acuerdo de abordar la división documental tras las siete fichas. Constancia de la subida del GDD v0.8.0 comunicada por el usuario. |
| 0.10.0 | 2026-12-04 | Aprobación conceptual de Kryon, Litharis y Krysal; propuesta de ficha Nul, estética, símbolo de advertencia y ejemplos de vestigios históricos. Preferencia por carpetas documentales y gráficas por raza; reorganización aplazada hasta validar Nul. Constancia de la subida del GDD v0.9.0 comunicada por el usuario. |
