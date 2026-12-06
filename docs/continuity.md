# Void Universe — Guía de continuidad

**Punto de recuperación:** 6 de diciembre de 2026 · GDD v0.22.0.

[Índice documental](README.md) · [GDD maestro](void-universe-gdd.md) · [Catálogo de naves](ship-catalog.md)

Este documento permite continuar el diseño sin depender de la disponibilidad del chat original. Complementa el GDD y sus documentos especializados; no sustituye sus reglas detalladas. Si se detecta una discrepancia o un acuerdo no documentado, consultar al usuario antes de cambiar reglas.

## 1. Punto exacto para continuar

Estamos en el **bloque 05 — Naves y equipamiento**, creando el catálogo de 36 naves de las seis civilizaciones jugables. Las reglas generales de naves, hangar, equipamiento y catálogo funcional están aprobadas; las estadísticas, precios y detalles de combate siguen pendientes.

- Humanos: Pionero, Horizonte, Forja, Céfiro, Atlas y Centinela (HU-01 a HU-06), imágenes aprobadas y subidas a GitHub.
- Nexari: Nexus, Vector, Ferrum, Helix, Matrix y Praetor (NX-01 a NX-06), nombres y dirección artística aprobados. Nexus aprobada y guardada por el usuario. No se ha confirmado su subida a GitHub.
- **La siguiente tarea es entregar el prompt de texto de NX-02 Vector, clase exploración.** Después validar individualmente Vector, Ferrum, Helix, Matrix y Praetor. No generar las cinco imágenes juntas. Continuar con Varkhan, Aqualis, Elyth y Kryon, aprobando previamente nombres y dirección artística. Los Nul se diseñan aparte y su número de modelos no está fijado.
- Seguir el formato, paleta y convenciones de [ship-catalog.md](ship-catalog.md). El usuario solicita explícitamente el prompt y luego introduce ese prompt para generar la imagen. Guardar los PNG en `docs/races/<raza>/ships/` con código en minúsculas. No regenerar imágenes aprobadas.
- No iniciar desarrollo, elegir stack, introducir nuevas mecánicas ni cerrar el bloque 05 prematuramente.

## 2. Fuentes de verdad y estado de bloques

| Bloque | Estado y documento |
|---|---|
| 01 Jugador y civilizaciones | Cerrado conceptualmente y gráficamente. [GDD](void-universe-gdd.md), fichas raciales e [historia](lore/history.md). |
| 02 Universo y generación procedural | Cerrado conceptualmente. [Universo](universe.md). |
| 03 Estrellas, planetas y lunas | Cerrado conceptualmente. [Cuerpos celestes](celestial-bodies.md). |
| 04 Tiempo, acciones y navegación | Cerrado conceptualmente. [Navegación](time-actions-navigation.md). |
| 05 Naves y equipamiento | En curso. [Reglas](ships-equipment.md) y [catálogo](ship-catalog.md). |
| 06 Recursos y extracción | Pendiente. |
| 07 Inventarios y almacenamiento | Pendiente. |
| 08 Economía y comercio | Pendiente. |
| 09 Refinado y fabricación | Fuera de v1; posible ampliación posterior, sin renumerar. |
| 10 NPC y misiones | Pendiente. |
| 11 Combate | Pendiente. |
| 12 Instalaciones, bases y construcción | Por evaluar, sin estaciones espaciales jugables. |
| 13 Interacción social | Pendiente. |
| 14 Progresión y objetivos | Pendiente. |
| 15 Interfaz y experiencia de usuario | Pendiente. |
| 16 Administración y equilibrio | Pendiente. |

4 de los 15 bloques del alcance de v1 cerrados conceptualmente; 26,7 % por número de bloques, no por esfuerzo de desarrollo. Después del diseño conceptual: diseño funcional, visual, planificación de MVP/hitos, técnico y desarrollo, sin iniciar código hasta acordar diseño y planificación.

## 3. Recordatorio de reglas fundamentales

- Universo persistente web, móvil y ordenador, recursos, comercio, exploración y combate sin pilotaje manual. Un personaje por cuenta, raza irreversible, avatar de su raza y nombre único modificable. Sin experiencia del personaje. Seis razas jugables, Nul hostiles no jugables; reputación por raza y matriz diplomática en el GDD. Jugadores desconectados no reciben nuevos ataques; natales y santuarios sin combate. Nul territoriales permanentes, temporizadores y autorreparación individuales; reconexión/reentrada reinician cuenta inicial. Derrota y combate ya iniciado al desconectar pendientes.
- Universo bidimensional de coordenadas enteras, Sol (0,0), seis sistemas natales iniciales. Separación mínima 10 al, conexiones de 10 a 30 al; 1–3 conexiones permanentes bidireccionales incluyendo llegada, 3 en natales. Generación a primera llegada, escaneo gratuito instantáneo, mapa personal y compartible, garantía de expansión y futura conexión de las regiones; objetivo aproximado 20–30 saltos entre natales vecinos. Sin estaciones espaciales jugables.
- 1–3 objetos centrales, 0–10 planetas y 0–5 lunas por planeta en sistemas procedurales. Condiciones astronómicas influyen en generación, no producen peligros jugables; catálogo fijo de recursos e instalaciones. Exploración de cada cuerpo gratuita, duración según radio con límites configurables. Recompensas únicas por primer descubrimiento, derechos de renombrado del descubridor del sistema; natal fijo. Gráficos SVG procedurales para cuerpos celestes.
- Acciones en tiempo real persistentes durante desconexión, una principal a la vez, sin colas. Los trabajos cancelados no entregan resultados parciales; viajes no cancelables. Barra global, historial y resultados automáticos. Pantalla Sistema: tres niveles con zoom y migas de pan, órbitas lentas circulares y sincronizadas, ficha contextual; selección visual no equivale a viajar. Distancia dinámica interna en UA, duración y consumo fijados al iniciar viaje; saltos en al por conexiones conocidas. Saltos múltiples hasta tres enlaces con intermedios ya visitados, tránsito Nul sin parada permitido. Veltrio para pulso, Astralio para hipermotor, depósitos separados. Recarga de emergencia solo pulso: 10 min, +10 puntos porcentuales, disponible por debajo del 10 %. Rescate de una hora al planeta natal sin combustible; condiciones detalladas pendientes.
- Naves: seis clases, seis modelos por raza, tecnología universal y diez huecos fijos, una nave activa. Multipropósito inicial equivalente por raza antes de modificadores. Naves nuevas con diez componentes básicos idénticos y depósitos llenos. Componentes no se fabrican ni desgastan, no reciben daños individuales; instalación gratuita e instantánea en taller o hangar. Cinco categorías de componentes y talleres; existencias finitas compartidas, reposición nocturna. Hangar natal de diez niveles, ampliación presencial instantánea por créditos y recursos; nivel 1 una nave/200 de almacén, nivel 2 dos/500; activa cuenta. No comprar con hangar lleno. Compra con envío al hangar o estreno enviando la anterior, transporte instantáneo con coste excepto planeta natal. Venta desde cualquier taller, mínimo una nave; vender activa traslada inmediatamente al natal. Carga se transfiere al almacén en orden de inventario y se pierde exceso; combustible en depósitos y componentes instalados se venden con la nave. Inventarios independientes, almacén consultable remotamente y transferencias ordinarias presenciales. No reducir capacidades por debajo del contenido.

## 4. Pendientes que no deben resolverse por suposición

- Bloques 02/03/04: coordenadas natales definitivas, algoritmo de generación y garantías de expansión, condicionantes y parámetros astronómicos, categorías lunares asignadas revisables, reglas detalladas de cartografía, velocidades y redondeos, punto de entrada, condiciones de rescate y recuperación incluso sin créditos, combate durante acciones. Mantener los acuerdos actuales.
- Bloque 05: completar catálogo gráfico y nombres, estadísticas y multiplicadores exactos, componentes comerciales, naves Nul, detalles de escudo/armamento/blindaje (bloque 11). No deducir prestaciones a partir del arte. Las cinco categorías de talleres y la reposición nocturna están confirmadas, pero categoría inicial de talleres natales, visibilidad en mapa, horario exacto, precios, cantidades y algoritmos de stock son propuestas o pendientes. Alcance de existencias finitas en otros comerciantes se definirá en 08.
- Bloques 06/07/08: catálogo de recursos y extracción, cantidades y agotamiento/regeneración, capacidad de inventario y orden estable de carga, objetos indivisibles, capacidades del hangar desde nivel 3, costes y materiales, origen de recursos para ampliaciones, valoración de naves/componentes, costes de transporte, abastecimiento y prevención de abusos. Los precios de prototipos son ilustrativos.
- Bloques 10–16: completar misiones, combate y derrota, instalaciones, interacción social, progresión, interfaz y administración. No añadir fabricación ni refinado a v1.
- Vestigios históricos: concepto aprobado, catálogos preparados; contenido definitivo, duplicados, probabilidades, comercio y almacenamiento pendientes. La historia de los Nul permanece deliberadamente misteriosa.

## 5. Repositorios, recursos y procedimiento

Frontend: https://github.com/igorosabel/Void. Backend: https://github.com/igorosabel/ApiVoid. Se empieza de cero. El usuario realiza todas las subidas y commits; el asistente solo revisa en lectura cuando se solicita y prepara ZIPs o archivos. No consultar ni recuperar el código antiguo como fuente de reglas vigentes. Última revisión del frontend: rama `main`, commit `37529b918357bb673da8484c373892a6e4a75a0a`, v0.21.0, 58 archivos (22 Markdown y 36 PNG). Se comprobaron seis PNG humanos, 7 emblemas, 7 ilustraciones, 12 avatares individuales (Humanos y Aqualis) y cuatro lienzos pendientes de separar (Nexari, Varkhan, Elyth, Kryon). Los 36 diseños de avatares están aprobados; quedan 24 recortes. Nul no tiene avatares. No quedan `.gitkeep`. El backend no se ha revisado en esta fase.

La v0.22.0 incluye los 22 documentos de la base verificada (actualizados donde corresponde) y dos nuevos archivos: catálogo y continuidad. No incluye imágenes. Conservar los PNG que ya están en el repositorio y subir Nexus cuando proceda. La versión 0.22.0 aún no está subida al momento de preparar este archivo. No confundir versión preparada con versión verificada en GitHub. En otra conversación, leer primero este archivo, el GDD y el bloque actual; comprobar los archivos nuevos si el usuario comunica que los ha subido. Preparar versiones acumulativas y registrar los cambios sin modificar el repositorio directamente.
