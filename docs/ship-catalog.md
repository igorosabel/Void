# Catálogo de naves e identidad gráfica

**Estado:** cerrado a nivel conceptual y gráfico · 6 de diciembre de 2026 · GDD v0.29.1.

[Índice](README.md) · [Naves y equipamiento](ships-equipment.md) · [Continuidad](continuity.md)

## 1. Reglas y convenciones

- 36 modelos iniciales jugables: seis clases por cada una de las seis civilizaciones jugables. Cinco modelos enemigos Nul separados, no jugables, niveles de dificultad 1–5. Total: 41 modelos.
- Cada modelo tendrá código estable, nombre comercial, clase, fabricante racial, descripción narrativa, imagen, integridad máxima del casco, multiplicadores y precio base. Los parámetros numéricos y nombres de componentes quedan pendientes; las ilustraciones no los determinan.
- Se permiten pequeñas diferencias de prestaciones entre modelos de distintas civilizaciones de la misma clase. Las seis multipropósito iniciales son equivalentes antes de aplicar los modificadores raciales del personaje. Todas las razas pueden adquirir y utilizar modelos de las seis civilizaciones jugables y equiparlos con tecnología universal.
- Imagen estática común a todas las naves del mismo modelo; los componentes no modifican su apariencia. Sin cambio de color ni personalización visual en v1. Los elementos visibles (p. ej., cañones dobles, módulos y extractores) son parte del arte y no añaden huecos ni restricciones de equipamiento.
- Archivo: `docs/races/<raza>/ships/<codigo-en-minusculas>.webp`. WebP cuadrado, resolución objetivo 1024 × 1024; no se exige redimensionar los originales ahora ni se asegura que los archivos existentes tengan esa resolución. Las versiones WebP individuales son las publicadas; los originales de trabajo pueden conservarse localmente. Optimización específica para producción pendiente.
- Código independiente del nombre comercial y del nombre personalizado de cada nave. Prefijos confirmados: HU, NX, VK, AQ, EL, KY, NL.
- Flujo gráfico acordado: el asistente redacta un prompt de texto para un modelo; el usuario lo introduce en un turno de generación de imagen, valida o solicita cambios, guarda la imagen, la convierte a WebP y la sube personalmente al repositorio. No generar imagen cuando solo solicita el prompt. No rehacer diseños aprobados sin petición.

## 2. Estado gráfico

| Civilización | Nombres e imágenes aprobados | WebP presentes en GitHub |
|---|---:|---:|
| Humanos | 6/6 | 6/6 |
| Nexari | 6/6 | 6/6 |
| Varkhan | 6/6 | 6/6 |
| Aqualis | 6/6 | 6/6 |
| Elyth | 6/6 | 6/6 |
| Kryon | 6/6 | 6/6 |
| Nul | 5/5 | 5/5 |
| Total | 41/41 | 41/41 |

Árbol de `main` verificado el 7 de diciembre de 2026: `42a1c0f8dd0e908bd96793c3805f2d7f764889ba`. Las 41 rutas WebP existen, con tamaños no nulos. No se han inspeccionado las dimensiones ni el contenido visual o binario remoto. El usuario aprobó todas las imágenes individualmente y confirmó su subida. Las descripciones siguientes son resúmenes artísticos, no estadísticas ni especificaciones de combate.

## 3. Humanos

[Ficha racial](races/humans/race.md) · [Directorio de imágenes](races/humans/ships/)

**Dirección artística aprobada:** ingeniería humana funcional, modular y utilitaria; paneles metálicos visibles, cabina reconocible, estructuras mecánicas creíbles, tonos gris, blanco roto y azul, motores y luces azules. Paleta empleada en prompts: `#8C9EAE`, `#DCE5EC`, `#659BD3`, `#344153`. Pequeños detalles amarillos de seguridad industrial cuando proceda. Estilo semirrealista cinematográfico, materiales realistas, acabado detallado de catálogo. Cada clase tiene silueta diferenciada. Las seis imágenes se aprobaron individualmente y constan en GitHub; se verificaron rutas, tamaños y hashes distintos, no dimensiones ni comparación visual de los WebP remotos.

| Código | Nombre | Clase | Identidad visual aprobada | WebP |
|---|---|---|---|---|
| HU-01 | Pionero | Multipropósito | Compacta y versátil; estructura modular, cabina frontal, alas cortas y propulsores azules; nave inicial humana. | [hu-01.webp](races/humans/ships/hu-01.webp) |
| HU-02 | Horizonte | Exploración | Fuselaje más estrecho, alargado y estilizado; alas inclinadas, grandes motores, antenas y sensores científicos. | [hu-02.webp](races/humans/ships/hu-02.webp) |
| HU-03 | Forja | Minería | Ancha y pesada, brazos extractores con perforadoras, módulos de almacenamiento mineral, refuerzos y marcas industriales. | [hu-03.webp](races/humans/ships/hu-03.webp) |
| HU-04 | Céfiro | Recolección de gases | Dos grandes colectores circulares de captación, depósitos cilíndricos presurizados, tuberías; sin perforadoras. | [hu-04.webp](races/humans/ships/hu-04.webp) |
| HU-05 | Atlas | Transporte | Gran carguero alargado, contenedores rectangulares apilados, estructura central reforzada, cabina pequeña respecto al conjunto. | [hu-05.webp](races/humans/ships/hu-05.webp) |
| HU-06 | Centinela | Combate | Angular, compacta y acorazada; armamento visible, mayor proporción de grafito y motores azules. | [hu-06.webp](races/humans/ships/hu-06.webp) |

La Centinela tiene un único hueco de armamento como todas las naves, aunque en su arte se vean varios cañones. Las especializaciones visuales de los otros modelos tampoco alteran la regla de los diez huecos. La identidad visual no fija sus capacidades o estadísticas.

## 4. Nexari

[Ficha racial](races/nexari/race.md) · [Imágenes](races/nexari/ships/)

**Identidad visual:** Geometría hexagonal precisa, metal frío, cian, sin cabina convencional. Paleta empleada: `#8C9EAE #DCE5EC #232A32 #7EE7F2 #B8ECFF`.

| Código | Nombre | Clase | Identidad visual | WebP |
|---|---|---|---|---|
| NX-01 | Nexus | Multipropósito | Compacta, núcleo cian, visor sensorial frontal y propulsores cilíndricos. | [nx-01.webp](races/nexari/ships/nx-01.webp) |
| NX-02 | Vector | Exploración | Fuselaje angular alargado y sensores de exploración. | [nx-02.webp](races/nexari/ships/nx-02.webp) |
| NX-03 | Ferrum | Minería | Emisores hexagonales de extracción mineral. | [nx-03.webp](races/nexari/ships/nx-03.webp) |
| NX-04 | Helix | Recolección de gases | Colectores hexagonales y depósitos de presión encapsulados. | [nx-04.webp](races/nexari/ships/nx-04.webp) |
| NX-05 | Matrix | Transporte | Contenedores poligonales en estructura de panal. | [nx-05.webp](races/nexari/ships/nx-05.webp) |
| NX-06 | Praetor | Combate | Blindaje oscuro, escudo hexagonal y energía cian. | [nx-06.webp](races/nexari/ships/nx-06.webp) |

## 5. Varkhan

[Ficha racial](races/varkhan/race.md) · [Imágenes](races/varkhan/ships/)

**Identidad visual:** Blindaje robusto de placas superpuestas, cobre y bronce, motores ámbar; mecánica no biológica. Paleta empleada: `#CE8753 #854B35 #302820 #A49B8F #FFAD42 #FFD58A`.

| Código | Nombre | Clase | Identidad visual | WebP |
|---|---|---|---|---|
| VK-01 | Kargan | Multipropósito | Multipropósito robusta y acorazada. | [vk-01.webp](races/varkhan/ships/vk-01.webp) |
| VK-02 | Rakhon | Exploración | Exploradora angular y estilizada. | [vk-02.webp](races/varkhan/ships/vk-02.webp) |
| VK-03 | Durgath | Minería | Perforadoras cónicas y robustos brazos extractores. | [vk-03.webp](races/varkhan/ships/vk-03.webp) |
| VK-04 | Sarthak | Recolección de gases | Colectores trapezoidales y depósitos gaseosos. | [vk-04.webp](races/varkhan/ships/vk-04.webp) |
| VK-05 | Ghorvan | Transporte | Carguero pesado y acorazado. | [vk-05.webp](races/varkhan/ships/vk-05.webp) |
| VK-06 | Drakhar | Combate | Silueta de lanza, blindaje y grandes cañones. | [vk-06.webp](races/varkhan/ships/vk-06.webp) |

## 6. Aqualis

[Ficha racial](races/aqualis/race.md) · [Imágenes](races/aqualis/ships/)

**Identidad visual:** Geometrías hidrodinámicas, nacarado turquesa e iluminación verde; tecnología no orgánica. Paleta empleada: `#4DAAA0 #A6D9D3 #173C49 #E0EAE5 #62F5BC #B9FFE2`.

| Código | Nombre | Clase | Identidad visual | WebP |
|---|---|---|---|---|
| AQ-01 | Nereon | Multipropósito | Forma inspirada en manta, multipropósito. | [aq-01.webp](races/aqualis/ships/aq-01.webp) |
| AQ-02 | Ondaris | Exploración | Silueta alargada inspirada en delfín. | [aq-02.webp](races/aqualis/ships/aq-02.webp) |
| AQ-03 | Abyssal | Minería | Pinzas articuladas de extracción inspiradas en crustáceos. | [aq-03.webp](races/aqualis/ships/aq-03.webp) |
| AQ-04 | Thalor | Recolección de gases | Tomas de captación semejantes a branquias, depósitos verdes translúcidos. | [aq-04.webp](races/aqualis/ships/aq-04.webp) |
| AQ-05 | Pelagos | Transporte | Carguero ovalado inspirado en cetáceos, carga opaca. | [aq-05.webp](races/aqualis/ships/aq-05.webp) |
| AQ-06 | Leviathan | Combate | Silueta de tiburón/orca, blindaje oceánico oscuro. | [aq-06.webp](races/aqualis/ships/aq-06.webp) |

## 7. Elyth

[Ficha racial](races/elyth/race.md) · [Imágenes](races/elyth/ships/)

**Identidad visual:** Arcos y geometría astronómica, plata y violeta, sensores y grabados celestes. Paleta empleada: `#A283CB #DED2EF #352A49 #D9DDE4 #BFC7D6 #C7A6FF`.

| Código | Nombre | Clase | Identidad visual | WebP |
|---|---|---|---|---|
| EL-01 | Astra | Multipropósito | Multipropósito de geometría celeste. | [el-01.webp](races/elyth/ships/el-01.webp) |
| EL-02 | Altheon | Exploración | Exploradora esbelta de aspecto astronómico. | [el-02.webp](races/elyth/ships/el-02.webp) |
| EL-03 | Sideris | Minería | Brazos circulares de extracción óptica. | [el-03.webp](races/elyth/ships/el-03.webp) |
| EL-04 | Nebularis | Recolección de gases | Colectores tipo telescopio y depósitos de gas violeta. | [el-04.webp](races/elyth/ships/el-04.webp) |
| EL-05 | Celestium | Transporte | Carga opaca suspendida en estructuras de anillos orbitales. | [el-05.webp](races/elyth/ships/el-05.webp) |
| EL-06 | Eclipse | Combate | Arcos acorazados en media luna y cañones gemelos. | [el-06.webp](races/elyth/ships/el-06.webp) |

## 8. Kryon

[Ficha racial](races/kryon/race.md) · [Imágenes](races/kryon/ships/)

**Identidad visual:** Piedra facetada, materiales minerales, cristal dorado y vetas luminosas, sin magia. Paleta empleada: `#C0A054 #E5D2A0 #514333 #343538 #FFD76A #FFF0B5`.

| Código | Nombre | Clase | Identidad visual | WebP |
|---|---|---|---|---|
| KY-01 | Lithon | Multipropósito | Multipropósito compacta de aspecto mineral. | [ky-01.webp](races/kryon/ships/ky-01.webp) |
| KY-02 | Prismaris | Exploración | Proa prismática y alargada. | [ky-02.webp](races/kryon/ships/ky-02.webp) |
| KY-03 | Terrak | Minería | Grandes cabezales de perforación de agregados cristalinos. | [ky-03.webp](races/kryon/ships/ky-03.webp) |
| KY-04 | Auroris | Recolección de gases | Colectores facetados, láminas cristalinas, depósitos dorados translúcidos. | [ky-04.webp](races/kryon/ships/ky-04.webp) |
| KY-05 | Monolith | Transporte | Grandes módulos monolíticos de carga opaca. | [ky-05.webp](races/kryon/ships/ky-05.webp) |
| KY-06 | Bastion | Combate | Silueta defensiva de escudo, blindaje macizo y cañones gemelos. | [ky-06.webp](races/kryon/ships/ky-06.webp) |

## 9. Nul

[Ficha racial](races/_nul/race.md) · [Imágenes](races/_nul/ships/)

**Identidad visual:** mecánica oscura, placas angulares negras mate y grafito, núcleos carmesí, sin ventanas, piloto identificable, emblemas ni elementos orgánicos. Paleta `#D35A55 #842F39 #14151B #30323A #FF303F #FF8A8A`. Las denominaciones son identificaciones externas; no se presupone que los Nul las utilicen. Cinco modelos enemigos, con dificultad creciente por sistema. No se compran ni se pilotan en v1.

| Código | Nombre | Tipo | Nivel | Identidad visual | WebP |
|---|---|---|---:|---|---|
| NL-01 | Specter | Interceptor | 1 | Estrecha, dos cuchillas, núcleo pequeño, emisores y propulsores. | [nl-01.webp](races/_nul/ships/nl-01.webp) |
| NL-02 | Stalker | Cazador | 2 | Cuatro estructuras afiladas, cañones mayores, núcleo rojo. | [nl-02.webp](races/_nul/ships/nl-02.webp) |
| NL-03 | Ravager | Destructor | 3 | Punta de flecha fragmentada ancha, blindaje pesado, dos núcleos y cuatro cañones en el concepto artístico. | [nl-03.webp](races/_nul/ships/nl-03.webp) |
| NL-04 | Oblivion | Acorazado | 4 | Fortaleza móvil, capas de blindaje superpuestas, tres núcleos y seis cañones en el concepto artístico. | [nl-04.webp](races/_nul/ships/nl-04.webp) |
| NL-05 | Extinction | Aniquilador | 5 | Arquitectura envolvente colosal, núcleo central gigante, núcleos secundarios y emisor frontal. | [nl-05.webp](races/_nul/ships/nl-05.webp) |

La progresión de tamaño visual no fija medidas físicas, estadísticas, ataques especiales ni número real de armas. Se mantienen los temporizadores individuales y comportamiento aprobados. Asignación de niveles, tiempos, daños, derrota y recompensas detalladas definidos en [bloque 11](combat.md).

## 10. Plantilla reutilizable para prompts

Redactar en español, un modelo por turno. Incluir: videojuego Void Universe, código, nombre comercial, civilización y clase; diseño general y silueta; identidad racial y diferencias respecto a modelos anteriores; paleta y materiales; detalles funcionales visibles; estilo semirrealista cinematográfico detallado, iluminación profesional de estudio; requisitos y exclusiones específicos de clase y raza. Mantener composición cuadrada 1:1, una sola nave completa, vista elevada de tres cuartos con parte delantera orientada hacia la esquina inferior derecha, aproximadamente 85 % del espacio, margen alrededor de silueta, fondo oscuro neutro grafito con degradado sutil, sin escenarios, planetas, estrellas, plataformas, otras naves, texto, marcos ni interfaz. No introducir características jugables nuevas en los prompts. Guardar según código y validar cada imagen antes de continuar.

## 10. Integración de combate (v0.28.0)

[Combat.md](combat.md#4-pve-nul) fija estadísticas iniciales de los cinco modelos Nul, velocidad, arma, dificultad por sistema y valores económicos de referencia. Los 36 modelos jugables conservan catálogo, arte y equivalencia de multipropósitos iniciales; casco y multiplicadores exactos pendientes de balance. No se modifican imágenes ni nombres.


## Consolidación R01.1–3 y T13 — v0.38.0

Nombres/códigos/arte preservados. [R01.1](consolidation/01-ships-races.md) aporta los 36 perfiles jugables reconstruidos y aprobados, 5 Nul recuperados, precios y modificadores; [JSON](catalogs/ship-stats.json). No nuevas imágenes.
