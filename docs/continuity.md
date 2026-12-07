# Void Universe — Guía de continuidad

**Punto de recuperación:** 7 de diciembre de 2026 · GDD v0.27.1.

[Índice documental](README.md) · [GDD maestro](void-universe-gdd.md) · [Catálogo de naves](ship-catalog.md)

Este documento permite continuar el diseño sin depender de la disponibilidad del chat original. Complementa el GDD y sus documentos especializados; no sustituye sus reglas detalladas. Si se detecta una discrepancia o un acuerdo no documentado, consultar al usuario antes de cambiar reglas.

## 1. Punto exacto para continuar

Bloque 05 cerrado conceptual y gráficamente (41/41, rutas verificadas en la revisión anterior). Bloque 06 cerrado conceptualmente y gráficamente: reglas y valores iniciales aprobados y 25/25 ilustraciones de recursos aprobadas y subidas según confirmación del usuario. Los 50 vestigios están redactados para revisión editorial del usuario; sus reglas y reparto están aprobados. El bloque 07 está cerrado conceptualmente. El bloque 08 también está cerrado conceptualmente. El **bloque 10 — NPC y misiones está cerrado en diseño conceptual y generación gráfica**: 18/18 láminas aprobadas, 108/108 retratos generados. En GitHub hay 17 lienzos y los seis NPC natales humanos individuales; restan 102 recortes. El bloque 09 queda fuera de v1.

- Consultar primero [economy-trade.md](economy-trade.md), [inventory-storage.md](inventory-storage.md), [resources.md](resources.md), [ships-equipment.md](ships-equipment.md) y [GDD](void-universe-gdd.md). No redefinir reglas aprobadas.
- Siguiente: publicar v0.27.1 y comenzar bloque 11 Combate. Leer GDD, ships-equipment.md, time-actions-navigation.md, economy-trade.md y npcs-missions.md antes de proponer reglas. El usuario recortará los 102 NPC restantes con GIMP y avisará cuando los suba; no bloquea el combate. Registrar recorte y subida por separado. Seis hangares previstos en bloque 12, una imagen por raza independiente del nivel.
- Los 50 vestigios conservan su revisión editorial independiente. No iniciar código hasta acordar diseño y planificación.

## 2. Fuentes de verdad y estado de bloques

| Bloque | Estado y documento |
|---|---|
| 01 Jugador y civilizaciones | Cerrado conceptualmente y gráficamente. [GDD](void-universe-gdd.md), fichas raciales e [historia](lore/history.md). |
| 02 Universo y generación procedural | Cerrado conceptualmente. [Universo](universe.md). |
| 03 Estrellas, planetas y lunas | Cerrado conceptualmente. [Cuerpos celestes](celestial-bodies.md). |
| 04 Tiempo, acciones y navegación | Cerrado conceptualmente. [Navegación](time-actions-navigation.md). |
| 05 Naves y equipamiento | Cerrado conceptual y gráficamente. [Reglas](ships-equipment.md) y [catálogo](ship-catalog.md). |
| 06 Recursos y extracción | Cerrado conceptual y gráficamente (25/25); textos de vestigios en revisión. [Recursos](resources.md). |
| 07 Inventarios y almacenamiento | Cerrado conceptualmente. [Inventarios](inventory-storage.md). |
| 08 Economía y comercio | Cerrado conceptualmente. [Economía](economy-trade.md). |
| 09 Refinado y fabricación | Fuera de v1; posible ampliación posterior, sin renumerar. |
| 10 NPC y misiones | Cerrado conceptualmente y en generación; 108/108 retratos, 18/18 láminas; 6/108 individuales publicados. [Reglas](npcs-missions.md) · [Catálogo](npc-catalog.md). |
| 11 Combate | Pendiente. |
| 12 Instalaciones, bases y construcción | Por evaluar, sin estaciones espaciales jugables; seis ilustraciones de hangar previstas (una por raza, todos los niveles). |
| 13 Interacción social | Pendiente. |
| 14 Progresión y objetivos | Pendiente. |
| 15 Interfaz y experiencia de usuario | Pendiente. |
| 16 Administración y equilibrio | Pendiente. |

9 de los 15 bloques del alcance de v1 cerrados conceptualmente; 60 % por número de bloques, no por esfuerzo de desarrollo. Después del diseño conceptual: diseño funcional, visual, planificación de MVP/hitos, técnico y desarrollo, sin iniciar código hasta acordar diseño y planificación.

## 3. Recordatorio de reglas fundamentales

- Universo persistente web, móvil y ordenador, recursos, comercio, exploración y combate sin pilotaje manual. Un personaje por cuenta, raza irreversible, avatar de su raza y nombre único modificable. Sin experiencia del personaje. Seis razas jugables, Nul hostiles no jugables; reputación por raza y matriz diplomática en el GDD. Jugadores desconectados no reciben nuevos ataques; natales y santuarios sin combate. Nul territoriales permanentes, temporizadores y autorreparación individuales; reconexión/reentrada reinician cuenta inicial. Derrota y combate ya iniciado al desconectar pendientes.
- Universo bidimensional de coordenadas enteras, Sol (0,0), seis sistemas natales iniciales. Separación mínima 10 al, conexiones de 10 a 30 al; 1–3 conexiones permanentes bidireccionales incluyendo llegada, 3 en natales. Generación a primera llegada, escaneo gratuito instantáneo, mapa personal y compartible, garantía de expansión y futura conexión de las regiones; objetivo aproximado 20–30 saltos entre natales vecinos. Sin estaciones espaciales jugables.
- 1–3 objetos centrales, 0–10 planetas y 0–5 lunas por planeta en sistemas procedurales. Condiciones astronómicas influyen en generación, no producen peligros jugables; catálogo fijo de recursos e instalaciones. Exploración de cada cuerpo gratuita, duración según radio con límites configurables. Recompensas únicas por primer descubrimiento, derechos de renombrado del descubridor del sistema; natal fijo. Gráficos SVG procedurales para cuerpos celestes.
- Acciones en tiempo real persistentes durante desconexión, una principal a la vez, sin colas. Los trabajos cancelados no entregan resultados parciales; viajes no cancelables. Barra global, historial y resultados automáticos. Pantalla Sistema: tres niveles con zoom y migas de pan, órbitas lentas circulares y sincronizadas, ficha contextual; selección visual no equivale a viajar. Distancia dinámica interna en UA, duración y consumo fijados al iniciar viaje; saltos en al por conexiones conocidas. Saltos múltiples hasta tres enlaces con intermedios ya visitados, tránsito Nul sin parada permitido. Veltrio para pulso, Astralio para hipermotor, depósitos separados. Recarga de emergencia solo pulso: 10 min, +10 puntos porcentuales, disponible por debajo del 10 %. Rescate de una hora al planeta natal sin combustible; condiciones detalladas pendientes.
- Naves: seis clases, seis modelos por raza, tecnología universal y diez huecos fijos, una nave activa. Multipropósito inicial equivalente por raza antes de modificadores. Naves nuevas con diez componentes básicos idénticos y depósitos llenos. Componentes no se fabrican ni desgastan, no reciben daños individuales; instalación gratuita e instantánea en taller o hangar. Cinco categorías de componentes y talleres; existencias finitas compartidas, reposición nocturna. Hangar natal de diez niveles, ampliación presencial instantánea por créditos y recursos; nivel 1 una nave/200 de almacén, nivel 2 dos/500; activa cuenta. No comprar con hangar lleno. Compra con envío al hangar o estreno enviando la anterior, transporte instantáneo con coste excepto planeta natal. Venta desde cualquier taller, mínimo una nave; vender activa traslada inmediatamente al natal. Carga se transfiere al almacén en orden de inventario y se pierde exceso; combustible en depósitos y componentes instalados se venden con la nave. Inventarios independientes, almacén consultable remotamente y transferencias ordinarias presenciales. No reducir capacidades por debajo del contenido.

- Recursos: 15 minerales, 10 gases, rareza fija y abundancia independiente; dos exclusivos Nul. Reservas compartidas limitadas, reseteo diario configurable, incluso natales sin excepción. Seleccionar recurso sin cantidad; sorteo oculto al iniciar, reserva de recurso y carga, entrega al completar, cancelación pierde progreso. Tiempo por rareza y dificultad de cuerpo, máximo 5 minutos; equipo, modelo y raza afectan cantidad. Vestigios: 50 huecos personales, 1 % por acción completada, sin repetidos, sin objeto ni recompensa adicional, ampliables. Tablas y valores en resources.md.

- Inventarios: sin inventario físico del personaje; unidades abstractas, recursos y combustible de reserva 1 unidad, diez ocupaciones de componentes por tipo. Módulos I–V: 100/200/350/550/800; multiplicadores por clase y niveles 1–10 de hangar aprobados, 200 a 20.000 de almacén. Ampliaciones solo consumen recursos del almacén; sin exclusivos Nul. Transferencias directas entre naves en hangar, descarte irreversible con confirmación, repostaje de reservas sin vaciar depósitos, recuperación ordenada parcial con salto de piezas indivisibles y confirmación de pérdidas, historial y validación servidor. Véase [inventarios](inventory-storage.md).

- Economía: créditos enteros, inicio 5.000; mercados NPC con base/actual y reset íntegro nocturno, stock y coeficientes según entorno, precios fijos y márgenes 1,20/0,80. Reputación −100/+100, afinidad ±20, denominación visible, bloqueo desde −60, modificador ±10 % más racial ±5 %. Comercio directo presencial sin impuestos; mapas solo sistemas/conexiones, clasificación conocida, sin información de cuerpos. Bazar universal en natal propio, custodia, pujas, compra directa, recogidas, diez lotes conjuntos, 72 h, 2 %. Precios de naves/componentes, transporte 3 %, reventa 50 %, reparación 10 % de estructura proporcional, recompensas 2.000–4.000 / 500–1.000 / 200–500, asistencia 500 cr./10 min si saldo inferior a 500 y abastecimiento de emergencia. Véase [economía](economy-trade.md).

- NPC y misiones: seis profesiones, NPC persistentes, 36 natales, neutralidad de santuarios; cinco ofertas personales por centro y ciclo diario con regeneración diferida, cinco activas, ocho categorías, cinco dificultades, plazos reales y recompensas fijas. Progreso personal, entregas presenciales, carga de misión protegida, reputación cruzada +100/+50/−50 % (proporciones), requisitos al aceptar, reconciliación diaria y ocho misiones de iniciación por 5.000 créditos. Ver [reglas](npcs-missions.md) y [catálogo](npc-catalog.md).

## 4. Pendientes que no deben resolverse por suposición

- Bloques 02/03/04: coordenadas natales definitivas, algoritmo de generación y garantías de expansión, condicionantes y parámetros astronómicos, categorías lunares asignadas revisables, reglas detalladas de cartografía, velocidades y redondeos, punto de entrada, condiciones de rescate y recuperación incluso sin créditos, combate durante acciones. Mantener los acuerdos actuales.
- Bloque 05: estadísticas y multiplicadores exactos, componentes comerciales, niveles Nul por sistema y detalles de escudo/armamento/blindaje (bloque 11). No deducir prestaciones a partir del arte. Las cinco categorías de talleres y la reposición nocturna están confirmadas, pero categoría inicial de talleres natales, visibilidad en mapa, horario exacto, precios, cantidades y algoritmos de stock son propuestas o pendientes. El bloque 08 ya define existencias y reset de otros comerciantes.
- Bloques 06/07/08: compatibilidades, umbrales de tamaño, probabilidades de abundancia y esterilidad, redondeos y sorteo, asignación natal, estadísticas por modelo y ajustes de balance, equilibrio de ampliaciones, valoración y tarifas iniciales aprobadas en bloque 08; fórmulas finales, cantidad de emergencia y prevención de abusos pendientes. Seis ilustraciones de hangar diferidas al bloque 12. Detalles técnicos de inventario y concurrencia pendientes.
- Bloque 10: catálogo de textos y nombres, parámetros detallados y equilibrio, excepciones de asistencia/reconciliación, tratamiento de carga de misión en derrota y rescate; recortar y subir 102 retratos restantes, verificar y registrar estado; tarea independiente del avance conceptual. Bloques 11–16: combate y derrota, instalaciones, interacción social, progresión, interfaz y administración. No añadir fabricación ni refinado a v1.
- Vestigios históricos: reglas aprobadas; 50 textos preparados para revisión editorial. No duplicados, comercio ni almacenamiento físico. La historia de los Nul permanece deliberadamente misteriosa.

## 5. Repositorios, recursos y procedimiento

Frontend: https://github.com/igorosabel/Void. Backend: https://github.com/igorosabel/ApiVoid. Se empieza de cero. El usuario realiza todas las subidas y commits; el asistente solo revisa en lectura cuando se solicita y prepara ZIPs o archivos. No consultar ni recuperar el código antiguo como fuente de reglas vigentes. Última revisión del frontend: árbol `08ee9c7a0810af8e264295a748fdfca109fd1b33`, rama main, documentación v0.22.0 (24 Markdown coinciden con ZIP anterior), 41 rutas PNG de naves verificadas. 7 emblemas y 7 ilustraciones aprobados; 36 avatares individuales aprobados, recortados y subidos según confirmación del usuario. Nul no tiene avatares. El backend no se ha revisado en esta fase.

La v0.27.0 está publicada; los 17 Markdown que modifica esta v0.27.1 coinciden en SHA con la copia ZIP v0.27.0 antes de editar. Revisión del árbol main el 7 de diciembre de 2026: 17 lienzos NPC y 6 PNG individuales natales humanos presentes. Los dos lienzos procedurales humanos no llevan sufijo -lienzo; conservar sus rutas reales. No se ha comprobado contenido binario ni dimensiones remotas. Las 18 láminas están aprobadas según el usuario, y los 116 diseños anteriores permanecen aprobados: total 224 diseños. No se ha escrito en GitHub. Conservar todos los PNG y otros Markdown. En otra conversación, leer este archivo y el GDD para iniciar combate; consultar el catálogo NPC al completar los recortes.
