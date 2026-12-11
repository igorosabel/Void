# Bloque 03 — Estrellas, planetas y lunas

**Estado:** cerrado a nivel conceptual · 5 de diciembre de 2026 · GDD v0.27.0.

[Volver al GDD](void-universe-gdd.md) · [Índice documental](README.md) · [Universo](universe.md) · [Tiempo, acciones y navegación](time-actions-navigation.md)

Las reglas aprobadas se distinguen de los valores pendientes y de las asignaciones manuales de categorías de lunas, preparadas para revisión. No se inicia implementación.

## 1. Composición y generación

- Cada sistema procedural tiene de 1 a 3 objetos estelares, de 0 a 10 planetas y de 0 a 5 lunas por planeta. Se permiten sistemas sin planetas. Los sistemas natales se diseñan manualmente y pueden constituir excepciones.
- Las estrellas son exclusivamente visuales e informativas: no se visitan, exploran ni extraen recursos de ellas. No se simula la gravedad; los planetas y lunas sí tienen movimiento orbital circular, bidimensional y persistente según el bloque 04. Los planetas pertenecen al sistema en su conjunto, incluso en sistemas múltiples, y orbitan un centro común con los objetos estelares agrupados.
- Los objetos estelares y cuerpos celestes se generan al llegar el primer jugador al sistema. Su contenido es común a todos y persistente. En el bloque 03 se aprobó que el tipo estelar y la posición orbital condicionen las probabilidades planetarias. Confirmado en el bloque 04: el objeto central condiciona la generación de planetas y cada planeta la de sus lunas. Una vez generado el sistema, los objetos centrales son exclusivamente estéticos e informativos, sin efectos directos sobre la nave. El movimiento orbital sí determina las distancias internas. Las reglas precisas de coherencia siguen pendientes.
- Las probabilidades iniciales son configurables administrativamente y no modifican cuerpos existentes. Son distribuciones nominales antes de condicionantes, no cuotas exactas.

### 1.1. Número de objetos estelares

| Cantidad | Probabilidad |
|---:|---:|
| 1 | 75 % |
| 2 | 20 % |
| 3 | 5 % |

### 1.2. Catálogo estelar

| Categoría jugable | Color o rasgo | Probabilidad inicial |
|---|---|---:|
| Clase O | Azul intensa | 1 % |
| Clase B | Blanco azulada | 3 % |
| Clase A | Blanca | 5 % |
| Clase F | Blanco amarillenta | 8 % |
| Clase G | Amarilla | 16 % |
| Clase K | Naranja | 22 % |
| Clase M | Roja | 38 % |
| Gigante roja | Expandida y rojiza | 3 % |
| Enana blanca | Remanente compacto | 2 % |
| Estrella de neutrones | Remanente denso | 1 % |
| Agujero negro | Objeto compacto | 1 % |

Catálogo simplificado para el juego, no clasificación astrofísica exhaustiva ni frecuencias astronómicas reales. No se aprueban peligros ambientales derivados de estos objetos.

### 1.3. Cantidades de planetas y lunas

| Planetas por sistema | Probabilidad |
|---:|---:|
| 0 | 3 % |
| 1 | 5 % |
| 2 | 8 % |
| 3 | 12 % |
| 4 | 16 % |
| 5 | 18 % |
| 6 | 15 % |
| 7 | 10 % |
| 8 | 7 % |
| 9 | 4 % |
| 10 | 2 % |

Media nominal: 4,83 planetas por sistema. (Cálculo ponderado de la tabla; sustituye estimaciones anteriores.)

| Lunas por planeta | Probabilidad |
|---:|---:|
| 0 | 40 % |
| 1 | 25 % |
| 2 | 15 % |
| 3 | 10 % |
| 4 | 7 % |
| 5 | 3 % |

Media nominal: 1,28 lunas por planeta. La distribución puede condicionarse al tipo de planeta (por ejemplo, más lunas en gigantes); parámetros pendientes.

## 2. Catálogo planetario

| Categoría | Probabilidad | Característica orientativa |
|---|---:|---|
| Terrestre | 4 % | Condiciones templadas, diversidad |
| Desértico | 15 % | Árido |
| Helado | 12 % | Bajas temperaturas |
| Oceánico | 5 % | Predominio de agua |
| Volcánico | 7 % | Actividad geológica |
| Rocoso | 20 % | Mineral, poca o ninguna atmósfera |
| Selvático | 3 % | Vegetación abundante |
| Pantanoso | 3 % | Humedad elevada |
| Tóxico | 6 % | Gases peligrosos |
| Radiactivo | 5 % | Radiación elevada |
| Gigante gaseoso | 12 % | Extracción atmosférica desde la nave |
| Gigante helado | 8 % | Extracción atmosférica desde la nave |

Las lunas reutilizan las diez categorías sólidas, con igual importancia jugable; distribución específica pendiente. No hay instalaciones en gigantes gaseosos o helados; pueden explorarse desde la nave y extraer gases, y visitar sus lunas. Los anillos son exclusivamente estéticos.

## 3. Propiedades y recursos

Cada planeta o luna tiene categoría, radio en km, gravedad en g, temperatura media en °C, presión en atm, composición atmosférica (gases y porcentajes), agua superficial cuando proceda, radiación, toxicidad, anillos cuando proceda, recursos, instalaciones, registro de primer descubrimiento y fecha. No todas las propiedades son aplicables a todos los tipos. Las condiciones físicas/ambientales son informativas, no restricciones jugables de supervivencia; la categoría del cuerpo sí determina la dificultad y duración de extracción (bloque 06). No hay exploración a pie, equipamiento ambiental obligatorio ni penalizaciones por gravedad, presión, radiación, toxicidad o temperatura. No se simulan ecosistemas.

La categoría, composición atmosférica y reglas de generación condicionan el catálogo fijo de recursos de cada cuerpo. Se generan individualmente los gases y sus concentraciones, en coherencia con los gases extraíbles. Ejemplo: rocoso sin gases, selvático con minerales y gases; el catálogo de 15 minerales y 10 gases está aprobado en [resources.md](resources.md). Todos los jugadores encuentran el mismo catálogo, sin resorteo al explorar. Reservas compartidas limitadas, reseteo diario, extracción aleatoria y dificultad según categoría aprobados en [bloque 06](resources.md). El tamaño sí condiciona el tiempo de exploración, según la regla aprobada en §4.

## 4. Exploración, cartografía y nombres

- Al llegar a un sistema, el jugador puede ver los cuerpos celestes, su imagen y categoría, pero los recursos e instalaciones de los planetas y lunas no conocidos están ocultos. Cada cuerpo requiere exploración individual. Explorar es gratuito y tiene una duración dependiente de su tamaño; la fórmula basada en el radio con límites mínimo y máximo configurables está aprobada en el [bloque 04](time-actions-navigation.md); los parámetros definitivos siguen pendientes. Al completar la acción se revelan todos sus recursos e instalaciones. No hay búsqueda adicional obligatoria de instalaciones.
- La existencia global de un cuerpo y su primer descubrimiento son independientes del conocimiento personal. El descubridor del sistema no se convierte automáticamente en descubridor de sus planetas o lunas. El primer jugador que completa la exploración de cada cuerpo recibe la recompensa correspondiente, una sola vez globalmente. Se mantiene la recompensa variable del sistema; la escala aprobada es sistema > planeta > luna, con intervalos iniciales de 2.000–4.000 / 500–1.000 / 200–500 créditos respectivamente ([bloque 08](economy-trade.md)). Los seis planetas natales no conceden recompensa de primer descubrimiento; los restantes cuerpos natales sí. Las visitas posteriores no repiten la recompensa.
- Desde el bloque 08, los mapas compartidos solo contienen sistemas y conexiones, nombres, coordenadas, distancias y afiliación/clasificación conocida. No incluyen estrellas, planetas, lunas, recursos, instalaciones ni comerciantes. El receptor debe visitar los sistemas y explorar personalmente cada cuerpo; recibir el mapa no concede autoría, recompensa ni condición de visitado. Véase [economía y comercio](economy-trade.md).
- Nombres iniciales automáticos: números romanos I, II, III… para planetas y letras minúsculas a, b, c… para lunas de un planeta. Ejemplo: `S#132#-87 II-a`. Los nombres de sistema, planeta y luna son individuales, globales para todos los jugadores y no se cambian en cascada. El prefijo basado en coordenadas originales es una convención de implementación propuesta, no una regla adicional ratificada.
- Solo el descubridor del sistema procedural puede renombrar el sistema y cualquiera de sus planetas o lunas, en cualquier momento, aunque otro jugador haya explorado esos cuerpos. El primer descubrimiento de un planeta/luna no concede permiso de renombrado. Los sistemas natales no tienen descubridor y sus nombres y los de sus cuerpos son inmutables para jugadores. Unicidad de nombres de sistemas confirmada; ámbito de unicidad para nombres personalizados de planetas y lunas, normalización, moderación y tratamiento de colisiones quedan pendientes.

## 5. Instalaciones

Catálogo inicial aprobado: centro comercial (compra/venta de recursos), astillero (compra/venta de naves), taller (reparación y equipamiento), centro de abastecimiento (combustible y suministros), centro de misiones (NPC y encargos). Son accesibles mediante interfaz y acciones, sin desplazamiento a pie. Un cuerpo sólido puede carecer de instalaciones o tener varias. No hay estaciones espaciales jugables. Los santuarios no garantizan instalaciones. Cada planeta natal tendrá los cinco servicios básicos y un acceso al bazar universal, sexta instalación exclusiva de planetas natales (bloque 08) y comenzará completamente explorado para sus jugadores de origen; los demás cuerpos del sistema no. No se deduce que los planetas natales de otras razas sean conocidos desde el registro. Los mercados, precios, catálogos comerciales y acceso por reputación se detallan en [economía y comercio](economy-trade.md). NPC y misiones definidos en [bloque 10](npcs-missions.md), seis NPC natales por raza (cinco servicios e informador; informador en centro de misiones según bloque 12). Bazar sin NPC específico. Distribución y servicios aprobados en [instalaciones](installations.md).

## 6. Sistemas natales

Composición, nombres y categorías de planetas aprobados. Se conservan las categorías de lunas ficticias asignadas manualmente a continuación como propuesta concreta revisable; el método de definición manual sí está aprobado. Para las lunas solares se incluyen equivalentes de las categorías jugables, también revisables. Los datos físicos exactos, recursos e instalaciones fuera de los cinco servicios básicos y el bazar de cada planeta natal quedan pendientes. Los seis sistemas mantienen protección frente al combate, tres conexiones y acceso equilibrado a recursos básicos como objetivo de diseño, sin recursos exclusivos Nul. El inventario completo es la fuente de referencia para las fichas raciales.

### Sol

**Humanos** · Estrella(s): G · 8 planetas · 12 lunas.

| Planeta | Categoría | Lunas (categoría asignada) |
|---|---|---|
| Mercurio | Rocoso | — |
| Venus | Tóxico | — |
| **Tierra** | Terrestre | Luna (rocosa) |
| Marte | Desértico | Fobos (rocosa), Deimos (rocosa) |
| Júpiter | Gigante gaseoso | Ío (volcánica), Europa (helada), Ganímedes (helada), Calisto (helada) |
| Saturno | Gigante gaseoso | Titán (helada), Encélado (helada) |
| Urano | Gigante helado | Titania (helada), Oberón (helada) |
| Neptuno | Gigante helado | Tritón (helada) |

### Axiom

**Nexari** · Estrella(s): G/K, binario (Axiom A y Axiom B) · 5 planetas · 8 lunas.

| Planeta | Categoría | Lunas (categoría asignada) |
|---|---|---|
| Ferron | Rocoso | — |
| Vultrix | Volcánico | — |
| **Nexum** | Rocoso | Cyron (rocosa), Mekra (rocosa) |
| Halion | Gigante gaseoso | Orix (volcánica), Taron (rocosa), Vexis (tóxica), Lumek (helada) |
| Cryon | Helado | Nivex (helada), Silex (rocosa) |

### Kharos

**Varkhan** · Estrella(s): K · 6 planetas · 8 lunas.

| Planeta | Categoría | Lunas (categoría asignada) |
|---|---|---|
| Ghorak | Rocoso | — |
| **Varkara** | Volcánico | Khar (rocosa), Drakk (volcánica) |
| Tharok | Desértico | Morgh (desértica) |
| Rhaegar | Radiactivo | — |
| Zarkhan | Gigante gaseoso | Korg (volcánica), Vhar (radiactiva), Drax (rocosa) |
| Urgath | Helado | Nark (helada), Throk (rocosa) |

### Thalassa

**Aqualis** · Estrella(s): G · 6 planetas · 9 lunas.

| Planeta | Categoría | Lunas (categoría asignada) |
|---|---|---|
| Coralis | Rocoso | — |
| **Neridia** | Oceánico | Lyria (oceánica), Nerea (rocosa) |
| Pelagia | Selvático | Undara (pantanosa) |
| Maris | Pantanoso | — |
| Hydaron | Gigante gaseoso | Ocea (oceánica), Sirena (terrestre), Naia (rocosa), Delphia (helada) |
| Glacialis | Gigante helado | Borealis (helada), Nivalis (helada) |

### Aetheris

**Elyth** · Estrella(s): F · 7 planetas · 9 lunas.

| Planeta | Categoría | Lunas (categoría asignada) |
|---|---|---|
| Astrion | Rocoso | — |
| Caelaris | Desértico | — |
| **Elyria** | Terrestre | Lythe (rocosa), Aelora (terrestre) |
| Sylvaris | Selvático | Elun (selvática) |
| Nebyra | Gigante gaseoso | Vespera (tóxica), Orialis (oceánica), Nyxara (rocosa) |
| Celestia | Gigante helado | Aster (helada), Selaris (rocosa) |
| Veloria | Helado | Eonis (helada) |

### Litharis

**Kryon** · Estrella(s): K · 6 planetas · 8 lunas.

| Planeta | Categoría | Lunas (categoría asignada) |
|---|---|---|
| Basalor | Volcánico | — |
| **Krysal** | Rocoso | Quartzis (rocosa), Amberis (rocosa) |
| Granith | Desértico | Sendar (desértica) |
| Obsidaris | Rocoso | Onyx (rocosa) |
| Aurion | Gigante gaseoso | Berylis (rocosa), Topazis (volcánica), Rubaris (radiactiva) |
| Silicor | Helado | Diamaris (helada) |

Inventario total: 6 sistemas, 7 estrellas, 38 planetas y 54 lunas (92 cuerpos explorables; 86 con recompensa de primer descubrimiento, excluyendo los seis planetas natales).

## 7. Identidad gráfica procedural

Confirmado: generador gráfico común basado en SVG para estrellas, planetas y lunas, incluidos los seis planetas natales; no se crearán imágenes especiales para estos últimos ni un catálogo de imágenes estáticas por cuerpo. Cada cuerpo tendrá aspecto permanente compartido entre jugadores, con variaciones coherentes con su categoría. Una semilla visual estable permite reproducir las variaciones de colores, patrones, relieve visual, bandas, nubes, anillos e iluminación según proceda. Los bocetos SVG interactivos de la conversación son referencias estéticas, no código de producción. Se deberá preservar la apariencia al renombrar y considerar versionado del generador para que las actualizaciones no cambien inadvertidamente cuerpos existentes. Especificación gráfica, arquitectura y rendimiento se detallarán posteriormente; no se ha seleccionado una implementación ni un stack técnico.

## 8. Cierre y cuestiones diferidas

Bloque 03 cerrado conceptualmente. Pendientes: revisión de categorías de lunas asignadas, distribución de tipos de lunas y condicionantes orbitales, valores físicos y coordenadas definitivas natales; parámetros de exploración y navegación ([04](time-actions-navigation.md)); equipamiento (05); asignación concreta de recursos natales, compatibilidades y parámetros de generación (06); recompensas y comercio (08); servicios y NPC (10/12); diseño visual y técnico del generador. Bloque 04 cerrado conceptualmente; incluye combustibles y rescate de emergencia.

## Integración del bloque 12 (v0.29.0)

[Instalaciones](installations.md) aprueba probabilidades, límites por sistema, buscador personal, NPC responsables e informador en centro de misiones (garantizado natal, 50 % procedural). Base logística privada construible en cuerpo sólido explorado de convencional o santuario, no natal/Nul. Sin propiedad territorial, instalaciones públicas no modificables; no estaciones espaciales. No penalizar generación por entorno.

## Integración con progresión (bloque 14)

Mostrar nombre público vigente del primer explorador global y fecha de descubrimiento en la ficha del cuerpo cuando el jugador tenga acceso a su información; no revelar datos desconocidos ni otorgar cartografía, recompensas o derechos de nombre adicionales. Los cuerpos natales mantienen sus reglas. Contadores individuales de planetas/lunas explorados y descubiertos separados; natal preexplorado no cuenta como acción. [Progresión](progression.md).

## Integración de interfaz (bloque 15)

Cada planeta y luna dispone de radio orbital propio persistente en UA, diferente de radio físico en km; modelo de movimiento conforme a [navegación](time-actions-navigation.md). En [interfaz](interface-ux.md) se aprueba escala relativa comprimida con separaciones no homogéneas, conservando orden, diferencias entre radios y legibilidad; agrupaciones próximas y órbitas externas más separadas son ejemplos, no nuevas condiciones astronómicas. Generador SVG reproducible, tres niveles y listados alternativos. No revelar número de recursos/instalaciones de cuerpos desconocidos. No se fija esquema técnico ni catálogo natal nuevo.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.4/A](technical/universe-generation/04-stellar-content.md) concreta propiedades, distribución orbital, tamaño, gravedad, índices ambientales, anillos y condicionantes lunares; [T05.6C](technical/universe-generation/06c-atmospheres.md) fija composición y presión. Estas precisiones sustituyen los pendientes correspondientes del diseño conceptual. Natales manuales T05.6E, no cambiar inventario funcional.

## Precisión técnica T05.6D–E (v0.15.0)

[Configuración manual de los seis sistemas](technical/universe-generation/06e-homeworlds.md) y [JSON](technical/universe-generation/homeworlds/README.md). 92 cuerpos y 7 estrellas, propiedades/órbitas/recursos/atmósferas definidos; nombres y categorías originales preservados. Excepciones manuales a perfiles procedurales conservadas. Sin recompensa de primer descubrimiento para planetas natales.
