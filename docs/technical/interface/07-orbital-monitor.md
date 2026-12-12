# T09.7 — Monitor orbital y generador gráfico procedural

**Estado:** aprobado el 12/12/2026, incluida ampliación del indicador propuesta por el usuario; consolidado en TDD v0.25.0. [T09](../interface.md) · [GDD interfaz](../../interface-ux.md) · [Cuerpos](../../celestial-bodies.md) · [Modelo](../data-model/03-universe.md) · [T05.4/A](../universe-generation/04-stellar-content.md) · [Reloj T08.6](../frontend/06-time-and-timers.md).

## 1. Pantalla de tres niveles

Una pantalla Angular, navegación visual mediante migas de pan (Sistema Sol › Tierra › Luna), sin viajar/consumir/mutar ubicación por zoom o selección. Nivel sistema: objetos centrales agrupados, órbitas planetarias y planetas, sin lunas. Nivel planeta: cuerpo en centro y órbitas de sus lunas, sin otros planetas. Nivel luna: cuerpo solo ampliado. Clic/pulsación, listado alternativo, áreas de selección amplias, hover no obligatorio; si solapan áreas ofrecer selección inequívoca/listado, no alterar posiciones físicas. Monitor a la izquierda y ficha a la derecha en escritorio, arriba/abajo en móvil. Preservar selección al redimensionar. Las estrellas son informativas, no destinos ni fuentes de recursos/daño. Sistemas sin planetas válidos; también planetas sin lunas. Natales con mismo motor y renderer que procedurales, sin imágenes especiales.

## 2. Datos y determinismo visual

Campos existentes en `stellar_objects` y `celestial_bodies`: `visual_seed` CHAR(32) hexadecimal, `visual_version` entero, `visual_parameters` JSON persistente. Catálogos `stellar_types` y `celestial_body_types` tienen `visual_profile`. ApiVoid determina y conserva las características permanentes y expone sólo parámetros autorizados, Angular genera geometrías y dibuja SVG. Semilla visual separada de semilla privada del universo. No enviar información de recursos/instalaciones sin exploración personal, ni deducirlos de gráficos. No añadir tablas/columnas ni crear imágenes individuales por planeta/luna/estrella.

Generador puro y determinista por categoría, semilla, versión, parámetros persistentes y perfil congelado/coherente con versión; no usar `Math.random()`, fecha actual, nombre, ID de DOM, idioma ni tamaño viewport para cambiar identidad. Separar subsemillas/consumo aleatorio por primitivas de modo que distintos niveles de detalle no reordenen rasgos principales. El contrato concreto de PRNG visual, esquema JSON, paletas y límites de complejidad se define y prueba al implementar, no reutilizar ni exponer RNG privado por comodidad. Misma geometría/colores y rasgos entre jugadores, navegadores, dispositivos, visitas y renombres (no exigir igualdad de rasterización píxel a píxel). Las definiciones de gradientes, clips y máscaras pueden tener IDs únicos por instancia sin afectar identidad.

## 3. Perfiles de categorías

Primitivas compartidas: superficie base, continentes/relieve, bandas, nubes, cráteres, fracturas, casquetes polares, anillos, iluminación y halos. Cada perfil delimita colores y rasgos permitidos. Referencias estéticas aprobadas como dirección, no paletas hex definitivas ni configuración física:

| Planeta | Rasgos orientativos |
|---|---|
| Terrestre | Mares azules, continentes verdes, nubes |
| Desértico | Ocres, dunas/bandas y tonos arenosos |
| Helado | Claros azulados, hielo y fracturas |
| Oceánico | Azules profundos y turquesas, nubes |
| Volcánico | Superficie oscura, fracturas cálidas/lava |
| Rocoso | Tonos minerales, cráteres y relieve |
| Selvático | Verdes densos y formas continentales |
| Pantanoso | Verdes oliva, zonas húmedas |
| Tóxico | Tonos amarillentos/oliva, veladuras atmosféricas |
| Radiactivo | Verdes/oscuros y fracturas contrastadas |
| Gigante gaseoso | Bandas de gas, tonos variados |
| Gigante helado | Bandas azuladas/frías |

Lunas reutilizan las diez categorías sólidas; no gigantes gaseosos/helados lunares. Anillos sólo si `has_rings` del modelo los autoriza (no añadir anillos por preferencia del renderer, ni efectos jugables). Perfiles estelares O/B azulados, A blanca-azulada, F blanca cálida, G amarilla, K naranja, M rojiza, gigante roja amplia, enana blanca pequeña/brillante, neutrones compacta, agujero negro con disco/halo ilustrativo. No magnitudes definitivas; objetos estelares de sistemas múltiples agrupados alrededor del centro común, sin órbitas estelares/gravedad simulada.

## 4. Proyección orbital

Distinguir radio orbital (UA), radio físico (km) y radio visual (px). Orden de radios reales persistentes, no distribuir órbitas equidistantes artificialmente. Escala radial logarítmica comprimida con separación mínima, conservando orden y diferencias relativas en la medida que permite el espacio. Usar centro, número de órbitas, tamaños de cuerpos/anillos y viewport para ajustar; si no cabe, reducir detalle, adaptar vista/listado, sin cruzar ni falsear radios. Función y parámetros concretos se calibrarán con los seis sistemas natales y casos procedurales. Ilustración de escala lineal vs logarítmica de la conversación no es fórmula normativa. Tamaño gráfico sublineal con mínimos/máximos por nivel, tamaños físicos relativos en la medida compatible con legibilidad. Ningún píxel determina distancias reales, tiempos, combustible, colisiones o llegada. Mostrar magnitudes físicas autorizadas en ficha.

## 5. Movimiento orbital

Mantener T05.4/A y T04.5.2: ángulo `theta(t)=theta0+s*2*pi*(t-t0)/P`, reducir tiempo módulo período antes de evaluar, coordenadas relativas `x=r*cos(theta)`, `y=r*sin(theta)`; luna suma vector del padre en cálculo real. En representación usar radio visual y el mismo ángulo, invertir Y de pantalla. Períodos procedurales existentes 5–30 min planetas y 3–10 min lunas, respetar excepciones natales manuales y sentido/época persistentes. No recalcular períodos desde tamaño gráfico. `ServerClockService` estima hora servidor; tiempo absoluto, no integrar desplazamientos frame a frame. Un ciclo visual común por monitor visible, rAF/ticker T08 según necesidad; no intervalo por cuerpo ni bucles ocultos. Generar rasgos una vez mientras necesarios y transformar grupos SVG al mover cuerpos. Al volver tras suspensión verificar reloj/estado y recalcular posición, no simular tiempo acumulado. Movimiento reducido limita frecuencia/efectos visuales, no congela universo real. No escritura de posiciones por tick ni nuevos eventos/endpoint de tiempo.

## Indicador de posición compartido

Propuesta expresa del usuario: indicador sencillo, no modelo detallado de nave, con paleta de la nave activa. Aprobada la ampliación. `ShipPositionIndicatorComponent` único para mapa interestelar y monitor orbital, ubicado en `game/ui/indicators/ship-position-indicator/` (nombre/ruta candidatos). SVG de geometría común tipo flecha/chevrón holográfico, color principal/secundario del modelo activo, no de raza del personaje; no generar 36 WebP/iconos ni inferir paleta de píxeles de ilustración en ejecución. Fuente de paleta del catálogo/tema de nave; concretar correspondencia de colores y datos disponibles durante implementación, sin añadir campo API o esquema por suposición. Ejemplo: humano en nave Kryon mantiene identidad de software humana, marco/indicador reflejan nave Kryon. Cambio confirmado de nave actualiza indicador. Contorno contrastado y forma reconocible independientemente del color; halo opcional, tamaño en pantalla independiente de zoom (validar mínimos/máximos y accesibilidad); rotación orientativa durante desplazamiento, no pilotaje ni rumbo físico. Geometría exacta/paletas de bocetos ilustrativas, validar al implementar. No animación decorativa innecesaria si estacionada. En punto de entrada, mostrar ubicación de entrada; planeta/luna, junto al cuerpo (en nivel sistema, representar luna mediante su padre de forma contextual; no confundir con llegada al planeta); mapa interestelar, sistema actual. En tránsito, progreso representativo entre origen/destino, no simulación de interceptación; si nivel actual no contiene la ubicación, no inventar posición, ofrecer información/centrado contextual. Cero restante muestra «Finalizando…» hasta confirmación del servidor; conservar última ubicación confirmada y condición en tránsito, no habilitar interacción anticipada. No dibujar otras naves en movimiento ni ampliar presencia social. El indicador se integra con los estados existentes, no introduce acciones ni campos.

## 7. Arquitectura candidata y versiones

`features/system/components/{system-monitor,stellar-object,celestial-body,orbital-ring,orbiting-body,ship-location,celestial-body-details,celestial-body-list,orbital-breadcrumb}`; `services/{orbital-monitor.service.ts,orbital-projection.service.ts}`; `graphics/{celestial-visual-generator.ts,stellar-visual-generator.ts,planetary-visual-generator.ts,visual-seeded-random.ts,primitives/,versions/v1/}`; `interfaces/{celestial-visual.interface.ts,orbital-position.interface.ts,visual-profile.interface.ts}`. Primitivas candidatas atmosphere/surface/continents/craters/clouds/bands/rings/fractures/illumination. Generadores TypeScript puros, sin dependencias Angular; devuelven estructuras tipadas que plantillas SVG dibujan, no SVG arbitrario via innerHTML, bypass de seguridad ni recursos externos no controlados. Validar tipos y límites de parámetros, IDs únicos en múltiples instancias del mismo cuerpo (monitor/ficha/confirmación), sin comprometer semilla visual.

Iniciar `visual_version=1`. Nuevas versiones pueden aplicarse a nuevos cuerpos, conservar implementación y parámetros/perfiles compatibles de versiones anteriores. No cambiar aspecto existente al renombrar, actualizar perfil general o publicar versión del juego. No migración visual automática; cualquier modificación explícita futura requeriría decisión. Dos calidades: orbital simplificada (superficie sencilla, pocos/sin cráteres, halo/anillos/iluminación básicos) y detallada (más geometría y capas); misma identidad, no dos generaciones independientes. Cachear geometrías en memoria acotada si necesario; no cache privado persistente. No montar todos los cuerpos del universo ni lunas invisibles. No dependencias de diseño nuevas.

## 8. Validación prevista

Repetibilidad por semilla/versión, nombres/idiomas distintos y cambio de viewport, consistencia de rasgos entre calidades, perfiles 12 planetarios/10 lunares/11 estelares, seis natales (mismo generador), sistemas 0/10 planetas, 0/5 lunas, 1/2/3 estrellas, anillos autorizados, radios extremos y orden/separación, accesibilidad y foco, actualización tras suspensión, movimientos en ambas direcciones, selección/ubicación y viajes con confirmación tardía, contraste del indicador en las seis paletas y al cambiar nave. Medir geometría y coste de animación en móviles, comprobar no actividad visual oculta. Bocetos vectoriales e interacciones de conversación son referencias estéticas, no arte final ni implementación/profiling probado. Sin cambios de catálogo, reglas, DDL, API o código.

## Reutilización aprobada T10.5 (v0.28.0)

Una implementación versionada del generador visual y cálculos orbitales puros en [Void Utils](../void-utils.md) por decisión expresa del usuario; Void/ VoidAdmin consumen resultados tipados y renderizan por separado. Sin Angular/DOM/servicios ni RNG privado. Identidad persistida estable y versiones compatibles. [Monitor admin](../administration/05-universe.md) añade previsualización temporal sin mutar reloj ni estado, no cambia reglas del juego. Empaquetado y pruebas pendientes T15.
