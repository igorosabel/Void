# Bloque 10 — NPC y misiones

**Estado:** cerrado conceptualmente · GDD v0.29.1 · 7 de diciembre de 2026. Generación, recorte y publicación de 108/108 retratos WebP completados. Parámetros numéricos iniciales aprobados, configurables y sujetos a pruebas de equilibrio. No constituye todavía diseño técnico ni código.

[Índice](README.md) · [GDD](void-universe-gdd.md) · [Economía](economy-trade.md) · [Catálogo de NPC y seguimiento gráfico](npc-catalog.md)

## 1. Principios y NPC

Las misiones son opcionales, una alternativa a la extracción, comercio y exploración libre, y la principal forma pacífica de modificar reputación. No hay campaña obligatoria ni niveles de experiencia del personaje. Los NPC poseen identidad individual persistente, pero la reputación se registra por civilización, no por NPC.

| Perfil | Ubicación y función |
|---|---|
| Mercader | Centro comercial: minerales y gases |
| Vendedor de naves | Astillero: venta de naves |
| Ingeniero | Taller: reparación, equipamiento, componentes y servicios de venta de nave acordados |
| Proveedor | Centro de abastecimiento: combustibles |
| Agente de misiones | Centro de misiones: encargos y contratos |
| Informador | Centro de misiones: historia, rumores y consejos |

Cada NPC tiene nombre, civilización, retrato, profesión, ubicación, personalidad y saludo. Los seis NPC de cada planeta natal se diseñan manualmente, con breve biografía y diálogos propios; son los mismos para todos los jugadores. El bazar tiene interfaz propia y no NPC específico. Fuera de natales, identidad procedural a partir de catálogos predefinidos, asignada permanentemente al generar el NPC; no se regenera al visitar, reconectar ni durante el reset nocturno. Nombres no necesariamente únicos; identidad interna independiente. Véase [catálogo](npc-catalog.md) y fichas de cada raza.

Personalidades: amable, profesional, reservada, curiosa, orgullosa, desconfiada. Solo afectan a la narrativa, no a precios, recompensas ni servicios. Saludos, despedidas, diálogos profesionales y diplomáticos predefinidos, adaptados a raza, profesión, personalidad y relación efectiva; opciones de interacción cerradas, no conversación abierta ni IA generativa en tiempo real. Los textos concretos de diálogos y catálogos de nombres se desarrollarán más adelante.

En santuarios, los NPC pueden pertenecer a cualquiera de las seis razas, pero la afiliación diplomática de la instalación es neutral. Distinguir raza del NPC y afiliación del servicio. Sin requisitos ni modificadores diplomáticos en comercio o misiones neutrales, ni cambios de reputación por sus encargos; permanece el modificador comercial propio de raza según bloque 08. Nul no ofrecen NPC comerciales o diplomáticos.

Los informadores transmiten historia de su civilización, relatos de la Gran Ruptura, relaciones entre razas, consejos y teorías contradictorias sobre Nul. No revelan una verdad definitiva del origen Nul, no desbloquean vestigios, no amplían mapa ni conceden créditos.

## 2. Catálogo diario y generación

Cada centro de misiones ofrece cinco encargos ordinarios **personales** por jugador y ciclo diario. No compite con otros jugadores por aceptarlos. Los encargos disponibles sin aceptar se reemplazan por otros generados durante el reset nocturno, no por un inventario base fijo. Aceptar, entregar o abandonar no permite regenerar ofertas durante el mismo ciclo. Volver a consultar, viajar, cerrar y abrir el juego tampoco. No se repiten objetivos y condiciones idénticos dentro del catálogo ni se permite tener simultáneamente encargos idénticos.

Generación diferida aprobada: el reset abre un nuevo ciclo global; en la primera consulta de cada jugador a cada centro en ese ciclo se generan y conservan sus cinco ofertas personales. No hace falta materializar todas las combinaciones jugador-centro cada noche. Las misiones aceptadas de días anteriores mantienen todos sus datos, progreso, recompensa y plazo original. Las entregadas, abandonadas o caducadas quedan en historial; iniciación y misiones especiales tienen sus propias reglas. Horario exacto, semillas, persistencia, límites y concurrencia a concretar en diseño técnico.

Plantillas configurables desde administración: título, texto con variables, categoría, dificultad, objetivos, restricciones, plazo y recompensa. Generación con datos reales del universo, sin crear nuevos sistemas por encargo. Ejemplo: «Nuestras instalaciones necesitan una partida de [RECURSO]. Necesitamos [CANTIDAD] unidades para continuar con nuestras operaciones». Se descartan combinaciones inválidas y se prueban otras plantillas compatibles.

| Categoría | Peso inicial |
|---|---:|
| Suministro | 25 % |
| Extracción | 20 % |
| Exploración | 15 % |
| Cartografía | 10 % |
| Transporte | 10 % |
| Combate | 10 % |
| Investigación | 5 % |
| Asistencia | 5 % |

Los pesos se ajustan por entorno (planetas minerales/gaseosos, presencia de comerciantes, frontera, proximidad Nul, natal) y civilización. No es obligatorio que las cinco ofertas tengan categorías distintas. Preferencias raciales multiplican por 2 el peso de las categorías/subtipos correspondientes, sin excluir las demás:

| Civilización | Preferencias |
|---|---|
| Humanos | Suministro, transporte |
| Nexari | Extracción mineral, suministro mineral |
| Varkhan | Combate, transporte |
| Aqualis | Extracción gaseosa, suministro gaseoso |
| Elyth | Exploración, cartografía |
| Kryon | Investigación, extracción mineral |

Centros neutrales sin preferencia racial. Pesos de dificultad I–V: 35 %, 30 %, 20 %, 10 %, 5 %. Al menos un encargo ordinario de dificultad I y al menos uno accesible según relación diplomática, salvo Hostil. La dificultad pertenece al encargo, no al personaje. Una misión de alta dificultad es aceptable si cumple condiciones, aunque no tenga la nave ideal. Misiones especiales manuales no sujetas a estas distribuciones.

## 3. Ciclo de vida y entrega

Disponible → aceptada → en progreso → objetivos cumplidos (pendiente de entregar) → entregada. Desde aceptación también puede terminar abandonada o caducada. Máximo cinco misiones ordinarias activas por personaje, incluidas las pendientes de entrega; no aumenta con resets. Aceptar no constituye acción principal. Se pueden llevar varios encargos mientras se realizan las acciones normales de juego. Asistencia sí ocupa la acción principal durante su ejecución. Las acciones completadas actualizan automáticamente el progreso que corresponda.

Antes de aceptar: mostrar objetivo, requisitos, dificultad, plazo, recompensa económica y civilizaciones beneficiadas/perjudicadas, sin valores de reputación. Recompensa y condiciones fijadas al aceptar. Plazo real desde aceptación, corre también offline. Cumplir objetivos no congela el plazo. Entregar antes de caducidad; entrega presencial en centro de origen excepto transporte (destino) y excepciones de iniciación o especiales. En entrega se abonan créditos, se consumen mercancías si corresponde y se aplican consecuencias diplomáticas. Si cambia la reputación después de aceptar, incluso a Hostil, podrá completar y entregar; las restricciones de acceso a categorías se comprueban al aceptar, no al entregar.

| Dificultad | Denominación | Recompensa ordinaria (cr.) | Plazo | Reputación contratante |
|---|---|---:|---|---:|
| I | Básica | 500–1.500 | 24 h | +2 |
| II | Intermedia | 1.500–3.500 | 48 h | +4 |
| III | Avanzada | 3.500–7.500 | 72 h | +6 |
| IV | Experta | 7.500–15.000 | 120 h | +8 |
| V | Excepcional | 15.000–30.000 | 168 h | +10 |

Asistencia tiene intervalos específicos; iniciación, reconciliación y emergencia tienen reglas propias. Misiones de suministro añaden al premio ordinario una compensación del 120 % del valor base de los recursos entregados, no del precio realmente pagado por el jugador. T04.5.7: compensación redondeada hacia abajo una sola vez sobre el importe conjunto. Ejemplo: 100 Titanio × 45 × 1,20 = 5.400 cr. adicionales. No se ajustan las recompensas a los precios comerciales personales.

## 4. Categorías de misión

### 4.1. Suministro

Hasta tres recursos distintos, adquiridos por cualquier medio y también antes de aceptar. Todas las cantidades requeridas deben estar en la nave activa al entregar presencialmente; se consumen en una única entrega, nunca se cuentan las mismas unidades para dos misiones. El progreso mostrado refleja existencias disponibles, no reserva permanente. Recompensa ordinaria + compensación 120 %. Describe lo solicitado, no revela dónde encontrarlo.

### 4.2. Extracción

Un único recurso por misión. Solo contabiliza extracción personal completada después de aceptar y conforme a restricciones del encargo, no compras, existencias anteriores ni trabajos cancelados. Progreso acumulativo en varias acciones y viajes; no es necesario almacenar todo simultáneamente. El jugador conserva los recursos, incluso tras completar, entregar, abandonar o caducar. Si exige un recurso en ubicación concreta, el lugar y el recurso deben ser conocidos y realmente disponibles allí.

Intervalos de cantidad por recurso para suministro y extracción:

| Dificultad | Común | Poco común | Raro | Muy raro | Excepcional |
|---|---:|---:|---:|---:|---:|
| I | 20–50 | 10–20 | — | — | — |
| II | 50–150 | 30–80 | 10–30 | — | — |
| III | 150–350 | 80–200 | 30–80 | 10–25 | — |
| IV | 350–600 | 200–400 | 80–150 | 25–60 | 5–15 |
| V | 600–1.000 | 400–600 | 150–300 | 60–120 | 15–40 |

### 4.3. Exploración

Explorar personalmente cuerpos aún no explorados por el personaje después de aceptar. Puede requerir un número de cuerpos, tipos, ubicación concreta o todos los planetas de un sistema. No exige primer descubrimiento global; si coincide, se concede también su recompensa independiente. Puede señalar un sistema ya conocido con cuerpos pendientes, no revelar datos ocultos.

### 4.4. Cartografía

Visitar personalmente sistemas nuevos para el personaje, descubrir conexiones mediante escaneos o alcanzar una región definida, después de aceptar. Comprar/recibir mapas no satisface el objetivo automáticamente. No altera reglas de conocimiento personal (bloques 02, 03 y 08).

| Dificultad | Cuerpos por explorar | Sistemas por visitar |
|---|---:|---:|
| I | 1–2 | 1 |
| II | 2–4 | 2–3 |
| III | 4–6 | 3–5 |
| IV | 6–10 | 5–8 |
| V | 10–15 | 8–12 |

La rareza de las características solicitadas también determina dificultad; intervalos orientativos configurables.

### 4.5. Transporte

El NPC proporciona carga especial al aceptar; el jugador necesita espacio suficiente en nave activa. Ocupa capacidad normal (una unidad por unidad de recurso), identificada y vinculada al encargo/nave. No se puede comerciar, publicar en bazar, emplear en ampliaciones, transferir a otros inventarios ni reutilizar para otros objetivos. Se entrega íntegramente en instalación de destino, no en origen. Al abandonar/caducar desaparece la carga especial y se libera espacio. No se vende una nave con carga de misión sin resolver antes el encargo. Las mercancías no son un regalo. Los destinos deben existir, ser alcanzables y las instalaciones de origen/destino deben ser conocidas por el personaje. Distancia en conexiones, no recta.

| Dificultad | Carga | Distancia orientativa |
|---|---:|---|
| I | 10–40 u. | Mismo sistema |
| II | 40–100 u. | 1–2 saltos |
| III | 100–250 u. | 2–4 saltos |
| IV | 250–500 u. | 4–6 saltos |
| V | 500–1.500 u. | 6–10 saltos |

La generación no garantiza capacidad en la nave actual para cualquier misión de alta dificultad; para aceptar transporte sí se exige espacio. Tratamiento de carga de misión en derrota definido en [combate](combat.md); T04.5.5/7: rescate ordinario y cambio de nave conservan carga en portadora; no descartar/transferir/vender portadora con carga especial. Derrota de portadora fracasa, caducidad/abandono elimina incluso inactiva.

### 4.6. Combate

Objetivos contra enemigos NPC, especialmente Nul, no encargos procedurales que obliguen al PvP. Puede especificar tipo sin revelar territorios desconocidos. No asignar una nave enemiga a sistema donde no aparezca. Progreso tras aceptar; detalles de atribución de victoria y derrota, recompensas adicionales y tiempos pendientes del bloque 11.

| Dificultad | Objetivo orientativo |
|---|---|
| I | 1–2 Specter |
| II | 1–3 Stalker |
| III | 1–3 Ravager |
| IV | 1–3 Oblivion |
| V | 1–3 Extinction |

### 4.7. Investigación

Hallazgo específico, nuevo para el personaje y posterior a aceptación: p. ej., cuerpo con Asterita, gigante gaseoso con Xenón, sistema triple o territorio Nul. No revela localización del objetivo ni genera un cuerpo o sistema nuevo por sí misma. Validar viabilidad de la condición y parámetros de búsqueda, sin exigir conocer previamente lo que se pretende descubrir. No otorga vestigios por sí sola.

### 4.8. Asistencia

Trabajo temporal presencial en instalación (clasificación, documentación, mantenimiento u otros textos equivalentes). Ocupa acción principal; sin entrega de mercancías. La duración y premio propios sustituyen los intervalos ordinarios de créditos; puede tener condiciones temporales especiales. Cancelación de acción sigue las reglas generales de trabajos, sin avance parcial. Los encargos ordinarios de asistencia mantienen las consecuencias diplomáticas de su dificultad.

| Dificultad | Duración | Recompensa (cr.) |
|---|---:|---:|
| I | 5 min | 250–500 |
| II | 10 min | 500–1.000 |
| III | 20 min | 1.000–2.000 |
| IV | 30 min | 2.000–3.000 |
| V | 45 min | 3.000–4.500 |

Emergencia económica: encargo especial natal, saldo inferior a 500 cr., 10 min, 500 cr., sin combustible, recursos, reputación ni restricciones diplomáticas. No modifica reglas de abastecimiento especial; consultar [economía](economy-trade.md). T04.5.7: saldo total (incluye créditos reservados) inferior a 500 al iniciar, repetible sin límite diario si se vuelve a cumplir, fuera de huecos ordinarios, aceptación e inicio atómicos, premio automático y contratado incluso si llega otro ingreso legítimo; comprobar recuperación efectiva y casos límite en T13.

## 5. Diplomacia

Se conserva la escala personal −100/+100, afinidad histórica y relación efectiva del bloque 08. No mostrar puntos ni progreso numérico diplomático; sí denominación y notificación de cambio. Reputación ordinaria al entregar: contratante +2/+4/+6/+8/+10 según dificultad, aliado de la contratante +50 % (1/2/3/4/5), enemigo −50 %, demás sin cambios. Limitar valores a escala aprobada. Las relaciones son las de la matriz diplomática, no las del personaje con el contratante. Comercio ordinario no modifica reputación. Las misiones neutrales no aplican reputación ni requisitos diplomáticos.

| Relación efectiva | Acceso al aceptar |
|---|---|
| Hostil | Solo encargo especial de reconciliación (y excepciones de emergencia o iniciación aprobadas); permite entregar misiones ya aceptadas |
| Desfavorable | I–II |
| Neutral | I–III |
| Favorable | I–IV |
| Aliado | I–V |

Reconciliación: una vez por día mientras relación Hostil, 10 min de asistencia presencial, sin pago, +10 puntos personales solo con esa civilización, sin cambios cruzados. Permite reparar reputación incluso desde el mínimo. No usar para subir por encima de Hostil mediante aceptación de nuevos encargos. T04.5.7: fuera de huecos ordinarios, aceptación e inicio atómicos, imputar al ciclo de inicio, reservar uso y consumir al éxito, cancelar libera; conservar premio contratado aunque cambie la relación durante trabajo. No confundir reconciliación con asistencia económica.

## 6. Abandono, caducidad, compatibilidad e historial

Abandonar ordinarias es voluntario, sin penalización de créditos ni reputación; caducidad tampoco. Se pierde progreso y oportunidad de recompensa; libera hueco, queda historial y no se puede volver a aceptar el mismo encargo durante ese ciclo. Carga especial de transporte se elimina, no los recursos normales obtenidos. Las misiones narrativas manuales pueden tener reglas propias. Una misma acción puede contribuir a varias misiones compatibles (p. ej. planeta volcánico cuenta para explorar tres planetas y dos volcánicos); no aceptar simultáneamente objetivos y condiciones exactamente idénticos. Mercancías consumibles solo cuentan para una entrega. Evitar doble contabilización de un mismo evento en el mismo encargo.

Registro personal disponible desde cualquier ubicación: objetivos, progreso, NPC y raza/afiliación, dificultad, recompensa, plazo restante, estado; los objetivos cumplidos pendientes de entrega ocupan hueco. Historial de entregadas, abandonadas y caducadas: objetivo original, contratante, fechas de aceptación/finalización, recompensa obtenida y estado final. Sin puntos exactos de reputación. La interfaz conceptual se documenta en [bloque 15](interface-ux.md).

## 7. Iniciación

Ocho encargos equivalentes para todas las razas con narrativa adaptada. Opcionales, una sola vez por personaje, sin caducidad, fuera de cinco huecos ordinarios, sin reputación. Completan automáticamente al cumplir objetivo, sin entrega presencial adicional.

| Nº | Título | Objetivo | Créditos |
|---:|---|---|---:|
| 1 | Un nuevo comienzo | Consulta nave e instalaciones natales | 250 |
| 2 | Más allá de casa | Viaja a otro planeta o luna del sistema natal | 500 |
| 3 | Lo desconocido | Completa primera exploración | 500 |
| 4 | Los recursos del universo | Primera extracción mineral o gaseosa | 750 |
| 5 | Primeros negocios | Vende mercancía a NPC | 500 |
| 6 | Preparando el viaje | Reposta en centro de abastecimiento | 250 |
| 7 | Nuevos horizontes | Escanea conexiones y viaja a otro sistema | 1.500 |
| 8 | Un hogar entre las estrellas | Regresa a planeta natal y transfiere mercancías al almacén | 750 |
| | Total | | 5.000 |

Secuencia exacta, seguimiento de objetivos realizados fuera del orden y presentación a concretar en diseño funcional. No tutorial obligatorio ni XP.

## 8. Misiones narrativas y coherencia procedural

Administración puede crear misiones especiales manuales sobre Gran Ruptura, civilizaciones y Nul, con condiciones/plazos propios. Sin campaña obligatoria; los 50 vestigios siguen siendo colección independiente. Los rumores sobre el origen Nul no establecen hechos definitivos.

Validar objetivos posibles: ubicación/recurso existente, instalación de destino existente y conocida, rutas alcanzables, cuerpo pendiente de exploración, tipo Nul compatible, exclusividad de extracción Nul. No usar encargos para revelar recursos, detalles de cuerpos o instalaciones no exploradas, ni ampliar automáticamente mapas. Las búsquedas genéricas no dependen de que el objetivo ya esté identificado; no se promete un hallazgo concreto desconocido. Equilibrio de costes, tiempos, recompensas, disponibilidad y prevención de abusos a revisar con estadísticas finales y mundo real de juego.

## 9. Estado y continuación

Decisiones conceptuales del bloque 10 aprobadas. Consultar [npc-catalog.md](npc-catalog.md) para identidad y plan gráfico. 36 retratos natales + 72 procedurales = 108 individuales; 18 láminas de seis. 18/18 láminas aprobadas y 108/108 retratos generados. En GitHub están los 108 retratos individuales WebP; los lienzos de trabajo ya no están publicados. Bloques 11, 12 y 13 cerrados; siguiente bloque 14. Las misiones siguen siendo individuales; no objetivos colectivos en v1 ([social](social.md)). Pendientes: textos completos y catálogos de nombres, parámetros detallados de generación y validación, viabilidad de recuperación, equilibrio y demás interacciones, sincronización y seguridad servidor, balance e interfaz; consultar precisiones T04.5.7. No escribir código todavía.

## Integración de combate (v0.28.0)

[Bloque 11](combat.md) confirma objetivos de combate I 1–2 Specter, II–V 1–3 del modelo correspondiente. Solo victorias efectivas tras aceptar, no huida/empate. Recompensas y reputación de misión al entregar, independientes de botín y créditos de victoria Nul. Derrota destruye toda carga especial de transporte portada, marca misión fracasada sin penalización adicional; no es botín, libera espacio. Otras misiones conservan progreso y plazo. Cancelar acciones por combate sin progreso parcial; rescate ordinario y cambio de nave conservan carga vinculada a portadora.

## Integración del bloque 12 (v0.29.0)

Informador en centro de misiones, garantizado natal y 50 % en centros procedurales; consultas permitidas incluso con hostilidad. Ciclo diario de ofertas a 03:00 UTC, generación diferida. Carga de transporte puede quedar en nave almacenada al cambiar activa; entregar con nave portadora, no transferir ni descartar; caducidad/abandono elimina carga incluso inactiva, rescate ordinario conserva. Derrota destruye carga de nave derrotada y fracasa misión. [Reglas](installations.md).

## Integración con progresión (bloque 14)

Las ocho misiones de iniciación son el tutorial integrado opcional sin caducidad; no campaña ni modo tutorial obligatorio. Contadores independientes de iniciación y ordinarias, estas por estado, categoría y dificultad; completada ordinaria al entregar y conceder recompensa. Logros de misión y ranking de ordinarias completadas (activado por defecto, exclusión voluntaria), sin premios adicionales ni cambios en catálogo/recompensas. [Progresión](progression.md) y [logros](achievement-catalog.md).

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta retrato y cabecera de NPC, cuatro apartados de misiones (activas/iniciación/historial/disponibles locales), estado pendiente de entrega distinto de completada, ficha y una misión destacada opcional, tutorial integrado y libre. No cambia condiciones, plazos, recompensas o catálogo.

## Precisiones aprobadas T04.5.7 (TDD v0.9.0)

Identidad básica de NPC conocido consultable remotamente, saludo/opciones y diálogo presenciales. Catálogo diario diferido 03:00 UTC; solo excepcionalmente, tras intentos acotados y alternativas compatibles, persistir menos de cinco ofertas válidas y registrar incidencia; no reroll ni inventar destino. Asistencia ordinaria solo iniciar si fin previsto estrictamente anterior al vencimiento, cancelar trabajo no abandona encargo; entrega presencial posterior. Especiales recuperación resuelven automáticamente, no ocupan hueco ordinario; elegibilidad se comprueba al inicio y se mantiene recompensa contratada. Iniciación opcional sin caducidad, fuera de orden de presentación y secuencia interna de compuestos; «Un nuevo comienzo» reconoce consultas deliberadas de nave activa y cuerpo natal (instalaciones), no bootstrap ni precarga, premio único idempotente. Misión destacada propia activa/ready incl iniciación, persistente entre dispositivos, por defecto ninguna, retirar al terminar; no modifica objetivos ni navegación. Misiones narrativas especiales futuras con tipos implementados, sin código arbitrario ni heredar exenciones por suposición. Ver [contratos](technical/game-api/07-npcs-missions.md). Concurrencia, parámetros y balance pendientes.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.6](technical/universe-generation/06-playable-content.md) concreta identidad permanente, raza NPC neutral uniforme, personalidades uniformes y evitar retratos repetidos en sistema cuando haya alternativas. Misiones siguen diferidas; catálogos textuales en preparación de contenidos.

## Precisión técnica T05.6D–E (v0.15.0)

[Natales](technical/universe-generation/06e-homeworlds.md): 48 NPC, 36 exclusivos y 12 adicionales manuales con retratos reutilizables; informador comparte centro de misiones. Diálogos y revisión visual de adicionales pendientes. No generar misiones personales con sistema.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](consolidation/03-navigation-recovery.md) conserva MIS-07 saldo total <500, asistencia 500/600s, reconciliación +10/ciclo, sin alterar límites. Rescate ordinario conserva carga especial salvo caducidad/abandono, no completa transporte ni da premios. R01.4 revisa balance y escenarios de recuperación, no declarar liveness garantizada.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.4](consolidation/04-economy-extraction.md): recompensa ordinaria/asistencia uniforme entera inclusiva fijada en oferta, visible antes aceptar, sin resorteo. Conservar importes/plazos, compensación suministro120% según snapshot aceptar, extracción conserva mercancías. Asistencia económica especial saldo total<500, contrato fija500. [R01.5–6](consolidation/07-engine-registry.md): generación permanente NPC distinta de catálogo diario personal, ámbitos de misión/nombre/biografía/diálogo pendientes R01.8; caducidad prevalece empate, identidades de recompensa únicas.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[R01.8–9](consolidation/10-content-missions.md) cierra algoritmo diario, pesos de subtipos/entorno, garantías, 16 plantillas, RNG y condiciones de iniciación; [parámetros](catalogs/mission-generation.json), [editorial NPC](catalogs/npc-editorial-es.json). Objetivo5, catálogo reducido/0 definitivo si falta real; fallo rollback. Mantener tablas de cantidades, plazos, reputación y carga. No regenerar mismo ciclo.
