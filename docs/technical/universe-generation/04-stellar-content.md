# T05.4 y T05.6A — Contenido físico y orbital

**Estado:** aprobado en conversación, 11/12/2026, TDD v0.14.0. Valores iniciales configurables, sujetos a simulación y equilibrio. [T05](../universe-generation.md). No implementación.

## T05.4 — Estructura y generación

Orden lógico: nodo reservado (semilla y versión), clasificación, objetos estelares, planetas (radios orbitales antes de categorías), lunas, punto de entrada, recursos/instalaciones y demás contenido, validación, persistencia atómica. Ámbitos RNG independientes por código estable y posición lógica; no usar IDs autoincrementales. Los motores puros generan estructuras tipadas en memoria; el servicio materializa todo en una transacción. No generar posiciones por tick, gravedad dinámica ni órbitas de estrellas. No regenerar contenido existente.

Objetos centrales: cantidad 1/2/3 con pesos 75/20/5; categorías O/B/A/F/G/K/M/gigante roja/enana blanca/neutrones/agujero negro con pesos 1/3/5/8/16/22/38/3/2/1/1. Sorteos independientes entre categorías permitidas; inicialmente todas las combinaciones admitidas. Todos los planetas orbitan el centro común. Objetos estelares informativos y visuales, no destinos ni fuentes de recursos o daño.

Planetas 0–10, pesos 3/5/8/12/16/18/15/10/7/4/2 (media 4,83). Sistemas sin planetas válidos; sin recursos naturales ni instalaciones. Radios positivos y estrictamente crecientes, separaciones variables con tendencia a aumentar. Tres zonas internas de generación (no entidades ni fronteras UI). Pesos planetarios nominales y factores aprobados:

| Categoría | Peso base | Interior | Templada | Exterior |
|---|---:|---:|---:|---:|
| Terrestre | 4 | 0,2 | 3 | 0,1 |
| Desértico | 15 | 2 | 1 | 0,4 |
| Helado | 12 | 0,1 | 0,5 | 3 |
| Oceánico | 5 | 0,1 | 3 | 0,3 |
| Volcánico | 7 | 3 | 1 | 0,3 |
| Rocoso | 20 | 2 | 1 | 1 |
| Selvático | 3 | 0,1 | 3 | 0,1 |
| Pantanoso | 3 | 0,2 | 2 | 0,2 |
| Tóxico | 6 | 1,5 | 1 | 0,8 |
| Radiactivo | 5 | 1,5 | 1 | 1 |
| Gigante gaseoso | 12 | 0,3 | 1 | 2 |
| Gigante helado | 8 | 0,1 | 0,5 | 3 |

Peso final = base × factor zona × factor estelar, normalizar y sortear. Lunas: solo diez tipos sólidos, pesos base renormalizados y ajustados por zona y planeta padre; no lunas de lunas. El árbol de cuerpos tiene tres niveles (sistema/planeta/luna). Los gigantes tienden a tener más lunas; concreción abajo.

Natales mediante semillas de datos JSON explícitas: 6 sistemas, 7 objetos centrales, 38 planetas y 54 lunas; nombres/categorías, propiedades, órbitas, recursos e instalaciones. Mismo modelo, motor orbital, servicios y generador gráfico SVG; excepciones manuales justificadas. Conservar nombres y composición funcional, sin premios para los seis planetas natales. No fijar todavía asignación completa (T05.6E).

Clases candidatas: UniverseGenerator, StellarSystemGenerator, StellarObjectGenerator, PlanetGenerator, MoonGenerator, OrbitalLayoutGenerator, OrbitCalculator, SystemEntryCalculator, StellarContentValidator. No nuevas tablas, columnas ni endpoints. Configuración en snapshot histórico.

## T05.6A — Escalas y propiedades físicas

Escala interestelar al, interna UA, física km, representación visual independiente. No usar píxeles para viajes. Una UA = 149597870,7 km como constante de conversión (precisión de implementación a validar).

### Objetos estelares

| Categoría | Radio km | Temperatura K |
|---|---:|---:|
| O | 4000000–15000000 | 30000–50000 |
| B | 1500000–5000000 | 10000–30000 |
| A | 900000–2000000 | 7500–10000 |
| F | 750000–1200000 | 6000–7500 |
| G | 550000–900000 | 5200–6000 |
| K | 350000–650000 | 3700–5200 |
| M | 80000–450000 | 2400–3700 |
| Gigante roja | 7000000–150000000 | 2500–5000 |
| Enana blanca | 4000–12000 | 5000–40000 |
| Estrella de neutrones | 10–16 | 100000–1000000 |
| Agujero negro | 10–200 | NULL |

Sorteos enteros uniformes inclusivos. Agujero negro: radio del horizonte de sucesos, temperatura no aplicable. Intervalos de juego, no catálogo astrofísico exhaustivo. Perfil dominante por prioridad (menor número gana); Axiom G/K → templado.

| Prioridad | Perfil | Tipos | Fin interior UA | Fin templada UA |
|---:|---|---|---:|---:|
| 1 | Remanente extremo | Agujero negro, neutrones | 0,50 | 1,50 |
| 2 | Expandido | Gigante roja | 2,50 | 6,50 |
| 3 | Muy caliente | O, B | 2 | 6 |
| 4 | Caliente | A, F | 0,80 | 2,50 |
| 5 | Templado | G | 0,65 | 1,80 |
| 6 | Frío | K, M | 0,25 | 0,85 |
| 7 | Remanente compacto | Enana blanca | 0,20 | 0,70 |

Límites inclusivos en zona que termina en ellos; exterior por encima del segundo límite. Factores estelares adicionales: remanente extremo radiactivo ×3, tóxico ×1,5, terrestre/oceánico/selvático/pantanoso ×0,4; remanente compacto radiactivo ×1,5; expandido volcánico/desértico ×1,5; resto ×1. Sin riesgos ambientales.

### Radios, densidad y temperatura

| Categoría | Radio planeta km | Radio luna km | Densidad relativa terrestre | Temperatura °C | Presión con atmósfera atm |
|---|---:|---:|---:|---:|---:|
| Terrestre | 3000–10000 | 500–6000 | 0,75–1,25 | −15 a 45 | 0,60–2,00 |
| Desértico | 1500–8000 | 100–4000 | 0,65–1,20 | −30 a 90 | 0,01–2,00 |
| Helado | 1000–8000 | 100–4000 | 0,20–0,65 | −230 a −20 | 0,001–3,00 |
| Oceánico | 3000–12000 | 500–5000 | 0,40–0,90 | 5–50 | 0,80–5,00 |
| Volcánico | 1500–8000 | 200–4000 | 0,80–1,40 | 80–600 | 0,01–20,00 |
| Rocoso | 1000–7000 | 50–3000 | 0,55–1,35 | −180 a 200 | 0,001–0,50 |
| Selvático | 3000–10000 | 500–5000 | 0,70–1,15 | 15–45 | 0,80–3,00 |
| Pantanoso | 2500–9000 | 400–4500 | 0,50–1,00 | 5–50 | 0,80–4,00 |
| Tóxico | 1500–10000 | 200–4000 | 0,50–1,30 | −50 a 250 | 0,10–100,00 |
| Radiactivo | 1000–9000 | 100–4000 | 0,60–1,50 | −100 a 200 | 0,001–10,00 |
| Gigante gaseoso | 25000–85000 | — | 0,10–0,35 | −180 a 300 | 1,00 |
| Gigante helado | 15000–35000 | — | 0,20–0,45 | −240 a −80 | 1,00 |

Luna procedural ≤60 % del radio físico del padre; recortar intervalo máximo antes del sorteo, eliminar categorías inviables y normalizar. Tamaño de reserva: pequeño r<2500 km ×0,75; mediano 2500≤r≤10000 ×1; grande r>10000 ×1,50. Id de tamaño persistente, sin diferencia intrínseca planeta/luna. Cambios no retroactivos. Gravedad g=(radio/6371)×densidad relativa, persistir resultado a 4 decimales (no densidad); gigante: referencia a radio nominal. Temperatura T=min+(max−min)×(u1+u2)/2, dos uniformes independientes, distribución triangular. No simular transferencia térmica. Presión 0 si no hay atmósfera; gigantes a 1 atm de referencia. Concreción atmosférica en T05.6C.

### Agua, radiación, toxicidad, anillos

| Categoría | Agua líquida superficial % | Radiación 0–100 | Toxicidad 0–100 (con atmósfera) |
|---|---:|---:|---:|
| Terrestre | 20–80 | 0–15 | 0–10 |
| Desértico | 0–5 | 5–30 | 0–20 |
| Helado | 0–5 | 0–25 | 0–15 |
| Oceánico | 85–100 | 0–15 | 0–15 |
| Volcánico | 0 | 10–45 | 25–70 |
| Rocoso | 0–2 | 5–40 | 0–25 |
| Selvático | 20–60 | 0–15 | 0–20 |
| Pantanoso | 40–90 | 0–20 | 10–45 |
| Tóxico | 0–30 | 10–50 | 70–100 |
| Radiactivo | 0–20 | 70–100 | 10–60 |
| Gigante gaseoso | NULL | 10–70 | 30–90 |
| Gigante helado | NULL | 5–50 | 20–70 |

Toxicidad NULL sin atmósfera; agua líquida no incluye hielo ni agua subterránea. Índices informativos propios (no unidades físicas), denominaciones: 0–19 muy bajo, 20–39 bajo, 40–59 moderado, 60–79 alto, 80–100 extremo. No efectos sobre supervivencia ni motor; dificultad extracción sigue categoría. Anillos visuales: gigante gaseoso 40%, gigante helado 30%, planeta sólido 3%, luna 0%. Parámetros gráficos T09.

### Órbitas planetarias

Primera órbita: a=max(0,25 UA, 3×radio del mayor objeto central convertido a UA); r1 uniforme [a,a+0,40]. Siguientes r(i+1)=r(i)+U(0,25;0,80)+0,20×r(i). Precisión 0,001 UA durante generación; punto fijo donde posible; política exacta de cuantización y redondeo por cerrar con RNG. Límite externo procedural 40 UA, validar el peor caso en el borrador, sin recortar arbitrariamente. Hasta diez planetas; no órbitas si cero.

### Lunas

| Cantidad | Sólidos % | Gigantes % |
|---:|---:|---:|
| 0 | 40 | 15 |
| 1 | 25 | 20 |
| 2 | 15 | 20 |
| 3 | 10 | 20 |
| 4 | 7 | 15 |
| 5 | 3 | 10 |

Medias 1,28 y 2,30. Pesos base de diez categorías sólidas × factor de zona del padre × factor específico del padre, normalizar candidatos con radio viable. Factores del padre (resto ×1):

| Padre | Multiplicadores |
|---|---|
| Terrestre | Rocoso 2; terrestre 1,5 |
| Desértico | Rocoso 2; desértico 2 |
| Helado | Helado 3 |
| Oceánico | Oceánico 2; helado 1,5 |
| Volcánico | Volcánico 3; rocoso 1,5 |
| Rocoso | Rocoso 2; desértico 1,5 |
| Selvático | Terrestre 2; selvático 1,5 |
| Pantanoso | Oceánico 2; pantanoso 2 |
| Tóxico | Tóxico 3 |
| Radiactivo | Radiactivo 3 |
| Gigante gaseoso | Rocoso 2; volcánico 2; helado 1,5 |
| Gigante helado | Helado 3; rocoso 1,5 |

Intervalo lunar: mínimo=max(0,002 UA, 3×radio del padre en UA); máximo=min(0,08 UA, 0,10×radio orbital del padre, 0,10×separación planetaria vecina mínima si existe). Dividir intervalo entre N lunas, sortear en el 60% central de cada segmento (margen 20% a cada lado); radios estrictamente crecientes. N=0: omitir. Validar viabilidad y precisión antes de publicar; no reducir número de lunas silenciosamente. La precisión planetaria de 0,001 UA no se impone automáticamente a lunas; concretar resolución lunar con RNG para evitar colisiones de cuantización.

### Períodos y posiciones

P planeta (s)=clamp(240+120r,300,1800); P luna (s)=clamp(150+6000r,180,600). Guardar milisegundos. Límites 5–30 min y 3–10 min. Fase uniforme [0,2π), sentido planetario común por sistema 50/50; luna 90% mismo sentido,10% opuesto. Época común 2026-01-01T00:00:00Z. Reducir tiempo transcurrido módulo período antes de evaluar θ=θ0+s×2π×(t−época)/P, x=r cosθ, y=r sinθ; luna suma vector del padre. Calcular bajo demanda; servidor autoritativo, cliente visual. Cambio administrativo excepcional mantiene fase vigente y nueva época; viajes contratados no se recalculan.

### Entrada

Rmax=max(r_planeta+radio de su luna más exterior o 0), cero si no hay planetas. x=−max(1 UA,3×radio estelar máximo en UA,Rmax+0,50 UA); y=0. Persistir `entry_x_au`, `entry_y_au`. Punto fijo, no destino estelar. Si no hay planetas usar igualmente protección por tamaño estelar.

### Validación pendiente

0–10 planetas, 0–50 lunas, 0–60 cuerpos; radios planetarios físicos 1000–85000 km, lunares 50–6000 km; sin peligro ambiental. Verificar límites de cuantización, separación/viabilidad lunar, coherencia física simplificada y compatibilidad de tiempos/consumos de viajes con motores, depósitos y recuperación natal en T05.8. Natales manuales pueden tener excepciones justificadas. No se han ejecutado pruebas del motor. Las precisiones de discretización, round y contrato RNG pendientes no se sustituyen por decisiones inferidas.

## Precisión técnica T05.6D–E (v0.15.0)

[Natales](06e-homeworlds.md): seis sistemas y 92 cuerpos manuales, mismos períodos y época, excepciones físicas a rangos procedurales documentadas. La posición de entrada se recalcula de extensión máxima incluyendo lunas. T09 pendiente.

## Precisión técnica T05.7–8 (v0.16.0)

[RNG y cuantización](validation/rng/README.md): radios orbitales planetarios 0,001 UA, lunares 0,000001 UA, fase microrrad y períodos ms, límites y redondeos exactos; mantener natales manuales. [Simulación](validation/procedural/README.md) reproduce referencias. No prueba PHP de producción.
