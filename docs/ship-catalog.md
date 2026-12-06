# Catálogo de naves e identidad gráfica

**Estado:** en curso · 6 de diciembre de 2026 · GDD v0.22.0.

[Índice](README.md) · [Naves y equipamiento](ships-equipment.md) · [Continuidad](continuity.md)

## 1. Reglas y convenciones

- 36 modelos iniciales jugables: seis clases por cada una de las seis civilizaciones jugables. Los Nul tienen un catálogo enemigo separado, de tamaño aún no acordado.
- Cada modelo tendrá código estable, nombre comercial, clase, fabricante racial, descripción narrativa, imagen, integridad máxima del casco, multiplicadores y precio base. Los parámetros numéricos y nombres de componentes quedan pendientes; las ilustraciones no los determinan.
- Se permiten pequeñas diferencias de prestaciones entre modelos de distintas civilizaciones de la misma clase. Las seis multipropósito iniciales son equivalentes antes de aplicar los modificadores raciales del personaje. Todas las razas pueden adquirir y utilizar modelos de las seis civilizaciones jugables y equiparlos con tecnología universal.
- Imagen estática común a todas las naves del mismo modelo; los componentes no modifican su apariencia. Sin cambio de color ni personalización visual en v1. Los elementos visibles (p. ej., cañones dobles, módulos y extractores) son parte del arte y no añaden huecos ni restricciones de equipamiento.
- Archivo: `docs/races/<raza>/ships/<codigo-en-minusculas>.png`. PNG cuadrado, resolución objetivo 1024 × 1024; no se exige redimensionar los originales ahora ni se asegura que los archivos existentes tengan esa resolución. Mantener originales; preparar versiones optimizadas para producción más adelante.
- Código independiente del nombre comercial y del nombre personalizado de cada nave. Prefijos confirmados: HU, NX; VK, AQ, EL y KR son propuestas para las otras razas. Prefijo Nul pendiente.
- Flujo gráfico acordado: el asistente redacta un prompt de texto para un modelo; el usuario lo introduce en un turno de generación de imagen, valida o solicita cambios, guarda el PNG y lo sube personalmente al repositorio. No generar imagen cuando solo solicita el prompt. No rehacer diseños aprobados sin petición.

## 2. Estado gráfico

| Civilización | Nombres aprobados | Imágenes aprobadas | PNG verificados en GitHub |
|---|---:|---:|---:|
| Humanos | 6/6 | 6/6 | 6/6 |
| Nexari | 6/6 | 1/6 | 0/6 (Nexus pendiente de confirmar subida) |
| Varkhan | 0/6 | 0/6 | 0/6 |
| Aqualis | 0/6 | 0/6 | 0/6 |
| Elyth | 0/6 | 0/6 | 0/6 |
| Kryon | 0/6 | 0/6 | 0/6 |
| Total jugable | 12/36 | 7/36 | 6/36 |

La última comprobación del repositorio corresponde al commit `37529b918357bb673da8484c373892a6e4a75a0a`. La imagen NX-01 fue aprobada y guardada después de dicha revisión. Faltan 29 imágenes jugables por aprobar, más las naves enemigas Nul. No confundir aprobación con subida ni con equilibrio jugable completado.

## 3. Humanos

[Ficha racial](races/humans/race.md) · [Directorio de imágenes](races/humans/ships/)

**Dirección artística aprobada:** ingeniería humana funcional, modular y utilitaria; paneles metálicos visibles, cabina reconocible, estructuras mecánicas creíbles, tonos gris, blanco roto y azul, motores y luces azules. Paleta empleada en prompts: `#8C9EAE`, `#DCE5EC`, `#659BD3`, `#344153`. Pequeños detalles amarillos de seguridad industrial cuando proceda. Estilo semirrealista cinematográfico, materiales realistas, acabado detallado de catálogo. Cada clase tiene silueta diferenciada. Las seis imágenes se aprobaron individualmente y constan en GitHub; se verificaron rutas, tamaños y hashes distintos, no dimensiones ni comparación visual de los PNG remotos.

| Código | Nombre | Clase | Identidad visual aprobada | PNG |
|---|---|---|---|---|
| HU-01 | Pionero | Multipropósito | Compacta y versátil; estructura modular, cabina frontal, alas cortas y propulsores azules; nave inicial humana. | [hu-01.png](races/humans/ships/hu-01.png) |
| HU-02 | Horizonte | Exploración | Fuselaje más estrecho, alargado y estilizado; alas inclinadas, grandes motores, antenas y sensores científicos. | [hu-02.png](races/humans/ships/hu-02.png) |
| HU-03 | Forja | Minería | Ancha y pesada, brazos extractores con perforadoras, módulos de almacenamiento mineral, refuerzos y marcas industriales. | [hu-03.png](races/humans/ships/hu-03.png) |
| HU-04 | Céfiro | Recolección de gases | Dos grandes colectores circulares de captación, depósitos cilíndricos presurizados, tuberías; sin perforadoras. | [hu-04.png](races/humans/ships/hu-04.png) |
| HU-05 | Atlas | Transporte | Gran carguero alargado, contenedores rectangulares apilados, estructura central reforzada, cabina pequeña respecto al conjunto. | [hu-05.png](races/humans/ships/hu-05.png) |
| HU-06 | Centinela | Combate | Angular, compacta y acorazada; armamento visible, mayor proporción de grafito y motores azules. | [hu-06.png](races/humans/ships/hu-06.png) |

La Centinela tiene un único hueco de armamento como todas las naves, aunque en su arte se vean varios cañones. Las especializaciones visuales de los otros modelos tampoco alteran la regla de los diez huecos. La identidad visual no fija sus capacidades o estadísticas.

## 4. Nexari

[Ficha racial](races/nexari/race.md)

**Dirección artística aprobada:** seres sintéticos conscientes; diseño mecánico más limpio y geométrico que el humano, simetría precisa, formas angulares y hexagonales, paneles de metal frío, núcleos energéticos visibles, sensores y luces cian o azul pálido, menos piezas industriales expuestas. Sin cabinas acristaladas convencionales: módulos de control y visores sensoriales integrados, sin restringir el uso de la nave a los Nexari. No parecer biológica, orgánica, cristalina ni Nul. Paleta de los prompts: gris `#8C9EAE`, plata `#DCE5EC`, grafito `#232A32`, cian `#7EE7F2`, azul pálido `#B8ECFF`.

| Código | Nombre aprobado | Clase | Estado de imagen | Archivo previsto |
|---|---|---|---|---|
| NX-01 | Nexus | Multipropósito | Aprobada y guardada por el usuario | `races/nexari/ships/nx-01.png` |
| NX-02 | Vector | Exploración | Siguiente prompt, aún no redactado | `races/nexari/ships/nx-02.png` |
| NX-03 | Ferrum | Minería | Pendiente | `races/nexari/ships/nx-03.png` |
| NX-04 | Helix | Recolección de gases | Pendiente | `races/nexari/ships/nx-04.png` |
| NX-05 | Matrix | Transporte | Pendiente | `races/nexari/ships/nx-05.png` |
| NX-06 | Praetor | Combate | Pendiente | `races/nexari/ships/nx-06.png` |

**Nexus, referencia visual aprobada:** nave generalista compacta con geometría simétrica, placas plata/grafito, dos grandes propulsores cilíndricos cian, núcleo energético visible en el centro del fuselaje, extensiones laterales funcionales y visor sensorial frontal luminoso en lugar de cabina acristalada. Acabado metálico limpio y tecnológico. Guardada por el usuario tras la última revisión de GitHub. Próxima acción: redactar el prompt de Vector, utilizando Nexus como referencia de familia, con silueta más alargada, estilizada y especializada en exploración de largo alcance; esta descripción de Vector es una dirección de diseño para desarrollar, no una imagen ya aprobada.

## 5. Familias restantes

Las direcciones visuales generales se mantienen como base de trabajo; sus nombres y modelos concretos no están aprobados todavía.

| Civilización | Dirección visual |
|---|---|
| Varkhan | Robusta, acorazada, agresiva, formas angulares, cobre y bronce. |
| Aqualis | Fluida, aerodinámica, formas inspiradas en vida marina, tecnología anfibia, turquesa. |
| Elyth | Ligera, elegante, estilizada, tonos violetas, tecnología de exploración. |
| Kryon | Geometrías minerales y cristalinas, dorados, estructuras sólidas; identidad distinta a metal Nexari. |
| Nul | Mecánica oscura, formas angulares amenazantes, núcleos rojos, sin cabina reconocible. No jugables. |

## 6. Plantilla reutilizable para prompts

Redactar en español, un modelo por turno. Incluir: videojuego Void Universe, código, nombre comercial, civilización y clase; diseño general y silueta; identidad racial y diferencias respecto a modelos anteriores; paleta y materiales; detalles funcionales visibles; estilo semirrealista cinematográfico detallado, iluminación profesional de estudio; requisitos y exclusiones específicos de clase y raza. Mantener composición cuadrada 1:1, una sola nave completa, vista elevada de tres cuartos con parte delantera orientada hacia la esquina inferior derecha, aproximadamente 85 % del espacio, margen alrededor de silueta, fondo oscuro neutro grafito con degradado sutil, sin escenarios, planetas, estrellas, plataformas, otras naves, texto, marcos ni interfaz. No introducir características jugables nuevas en los prompts. Guardar según código y validar cada imagen antes de continuar.
