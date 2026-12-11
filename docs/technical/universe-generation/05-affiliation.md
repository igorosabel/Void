# T05.5 — Civilizaciones, territorios y sistemas Nul

Aprobado 11/12/2026 · TDD v0.14.0. [T05](../universe-generation.md). Configuración inicial versionada.

## Clasificación

Cuatro tipos: natal (seis manuales, raza jugable, sin combate), ordinario (raza jugable, PvP), santuario (sin afiliación, sin combate), Nul (raza Nul, PvP/PvE). Tipo y afiliación permanentes; no dependen de descubridor, reputación, ruta, equipo ni nombre. No conquista, fronteras persistentes, polígonos, posesión ni cambios automáticos de afiliación. Respetar códigos físicos existentes de T03; las etiquetas `home`, `ordinary`, `sanctuary`, `nul` de la propuesta son conceptuales si difieren del diccionario.

## Influencia espacial

Distancia euclídea d_i a cada natal, usando coordenadas T05.1. Peso w_i=1/(d_i+60)^2, normalizar los seis pesos y sortear afiliación si ordinario. Suavizado 60 al y exponente 2 configurables. Cerca de cada natal domina su raza, sin exclusividad ni fronteras. A grandes distancias tienden a igualarse. Conversión a pesos enteros reproducible, precisión/redondeo pendientes junto con contrato RNG; evitar overflow y pérdida de candidatos positivos.

Clasificar primero por dmin=min(d_i):

| Distancia al natal más cercano | Ordinario % | Santuario % | Nul % |
|---|---:|---:|---:|
| ≤60 al | 90 | 8 | 2 |
| >60 y ≤150 al | 85 | 10 | 5 |
| >150 y ≤300 al | 80 | 10 | 10 |
| >300 al | 70 | 10 | 20 |

Distancia geométrica, no saltos; límites inclusivos en tramo que termina en ellos. Vecinos directos natales: transferir todo peso Nul al ordinario, mantener santuario. Inicialmente 92/8/0. Protección estructural no modificable, no inmunidad PvP. Consultar las tres conexiones reservadas o establecidas incluso si llega desde otra dirección; no columna adicional. Circuito y corredores son protecciones de expansión, no caminos seguros; resto de nodos se clasifica normalmente. No crear posteriormente conexión natal que vulnere protección.

## Dificultad Nul

| Nivel | Peso % | Prob. total hasta 60 al (excepto vecino) | Prob. total >300 al |
|---|---:|---:|---:|
| I | 40 | 0,8% | 8% |
| II | 30 | 0,6% | 6% |
| III | 15 | 0,3% | 3% |
| IV | 10 | 0,2% | 2% |
| V | 5 | 0,1% | 1% |

Independiente de distancia dentro de Nul y de recursos. Mantener catálogo de modelos Nul existente, no introducir nuevos nombres por inferencia. Persistir dificultad; no generar encuentros individuales en materialización. Reglas de combate previamente aprobadas intactas.

## Contrato de generación

Nodo reservado, distancias, protección, sorteo tipo; ordinario → sorteo raza; santuario → sin raza/dificultad; Nul → raza Nul y sorteo dificultad I–V; natal manual con raza jugable. Ámbitos candidatos `system.type`, `system.race`, `system.nul_difficulty`. Configuración validada en borrador, publicada como versión; solo nuevos nodos reservados toman versión nueva, reservas anteriores conservan la suya y materializados no cambian. Motores puros CivilizationInfluenceCalculator, SystemTypeGenerator, SystemAffiliationGenerator, NulDifficultyGenerator coordinados por UniverseGenerator.

Visibilidad: desconocido ninguna; detectado coordenadas sin tipo/afiliación/dificultad; cartografiado tipo/afiliación/dificultad conocida sin cuerpos; visitado cuerpos y datos permitidos. No áreas de influencia dibujadas ni fuga mediante escáner. Raza y dificultad solo en las combinaciones válidas del modelo. No cambios de esquema ni endpoints. Pruebas previstas: límites, coordenadas negativas/grandes, pesos, protección con llegada alternativa, invariancia ante descubridor, determinismo con contexto y versión, privacidad. Simulaciones pendientes T05.8.

## Precisión técnica T05.7–8 (v0.16.0)

[RNG](validation/rng/README.md): distancias cuantizadas a milésimas hacia abajo para influencia, peso entero relativo máximo 1000000 y mínimo1, precisión arbitraria; clasificación usa D² exacta. [Simulación](validation/procedural/README.md): 1800 clasificaciones protegidas, cero Nul. No variar pesos nominales.
