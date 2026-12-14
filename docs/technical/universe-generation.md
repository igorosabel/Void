# T05 — Motor del universo y generación procedural

**Checkpoint histórico de cierre:** TDD v0.16.0 · 11 de diciembre de 2026.
**Estado:** T01–T05 cerrados como diseño (5/15, 33,3 %); siguiente T06 — Motor de acciones, tiempo y concurrencia. T05.7 y T05.8A–E consolidadas; referencias reproducibles, no certificación del motor. No código de producción.

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. T05 cerrado como diseño; validación del motor real pendiente.

[Índice técnico](../technical-design.md) · [Universo funcional](../universe.md) · [Diccionario](data-model/03-universe.md) · [Cálculos](calculation-rules.md) · [Continuidad](../continuity.md)

## T05.1 — Geometría y grafo

Grafo bidireccional permanente, plano cartesiano, X hacia la derecha, Y hacia arriba, coordenadas enteras BIGINT con signo en años luz. Sol es el origen. No crear conexiones automáticamente por proximidad; sin bucles propios, duplicados ni cuarta conexión. Los cruces de segmentos están permitidos y no constituyen intersecciones navegables por sí mismos. La nomenclatura definitiva es `S#X#Y`, por ejemplo `S#-32#14`; en el patrón parametrizado, `S#{X}#{Y}`. Se conserva el nombre público propio de los natales y el código original derivado de coordenadas no cambia por renombrado.

| Sistema natal | X | Y | Código original |
|---|---:|---:|---|
| Sol | 0 | 0 | S#0#0 |
| Axiom | 400 | 0 | S#400#0 |
| Kharos | 680 | 460 | S#680#460 |
| Thalassa | 480 | 800 | S#480#800 |
| Aetheris | -60 | 800 | S#-60#800 |
| Litharis | -260 | 460 | S#-260#460 |

- Distancia cuadrada `D² = (x2-x1)² + (y2-y1)²`; distancia `sqrt(D²)` en al. Separación entre cualesquiera nodos, incluso reservas: `D² >= 100`. Conexiones: `100 <= D² <= 900`, límites inclusivos. Evitar desbordamientos en la implementación; precisión a validar.
- Regiones internas 32 × 32: `region_x = floor(x / 32)` y `region_y = floor(y / 32)`. No truncar hacia cero en coordenadas negativas. Ejemplo derivado: (-1, -32) pertenece a (-1, -1). No se añaden columnas físicas de región en este checkpoint.
- Grado: `established <= committed <= target <= 3` cuando target ya está asignado. Llegadas y reservas cuentan; los natales tienen grado objetivo 3. Se mantienen los pesos nominales aprobados de UNI-02: 15/45/40 % para grado 1/2/3 y 85/15 % para destino nuevo/existente; restricciones y garantías prevalecen sobre los pesos.
- La reserva de nodo y conexión es interna; no equivale a conocimiento de jugador ni a materialización. Escaneo y primera llegada conservan las reglas de GDD y T03/T04. Topología inicial y cambios topológicos serializados; orden causal y protocolo de bloqueo en T06.

## T05.2 — Circuito natal y corredores protegidos

Circuito inicial reservado de 147 nodos y 147 conexiones, incluidos seis natales y 141 intermedios. Pasos en cuadrícula de 20 al horizontales/verticales o diagonales de `sqrt(800)` ≈ 28,284 al. Separación mínima del circuito: 20 al. Las conexiones de la cadena son bidireccionales; el tercer enlace de cada natal queda reservado para su corredor exterior.

| Tramo | Número de conexiones |
|---|---:|
| Sol → Axiom | 20 |
| Axiom → Kharos | 28 |
| Kharos → Thalassa | 22 |
| Thalassa → Aetheris | 27 |
| Aetheris → Litharis | 22 |
| Litharis → Sol | 28 |
| Total | 147 |

Seis corredores exteriores, avance de 18 a 24 al, desplazamiento perpendicular entero de -8 a +8, semianchura protegida de 18 al. Invariante de frontera: `grado_comprometido + grado_protegido <= 3`.

| Código | Natal | Dirección |
|---|---|---|
| sol_outward | Sol | south |
| axiom_outward | Axiom | south |
| kharos_outward | Kharos | east |
| thalassa_outward | Thalassa | north |
| aetheris_outward | Aetheris | north |
| litharis_outward | Litharis | west |

Estado inicial acordado: 153 nodos y 153 conexiones; seis sistemas materializados y 147 posiciones reservadas. No publicar los nodos/conexiones reservados por el mero hecho de inicializarlos. Los seis corredores se persisten en `universe_expansion_corridors`; ver diccionario del universo. No confundir la protección del corredor con un sistema santuario ni con conocimiento de jugador.

Para nuevos candidatos, enumerar desplazamientos enteros `dx,dy` del anillo `100 <= dx²+dy² <= 900`. Son 2.516 desplazamientos (comprobación aritmética reproducida enumerando el cuadrado de -30 a +30 en cada eje). A cada candidato se aplican unicidad, separación mínima respecto al resto de nodos, protección de corredores y compatibilidad del plan conjunto. No basta con validar cada candidato de forma aislada. El mecanismo de expansión no debe agotar el grado reservado para la frontera. Las decisiones topológicas se serializan inicialmente.

**Recuperación pendiente:** orden concreto de los pasos de la cadena, coordenadas exactas de los nodos intermedios y primeras puntas, fórmula completa de protección y avance y algoritmo exacto de búsqueda/selección/planificación conjunta y fallback. Los totales y restricciones están recuperados; no se sustituyen estos detalles por un algoritmo nuevo ni se da por demostrada la garantía de expansión. Se deben concretar antes de implementar o generar los seeds.

## T05.3 — Generación determinista y versiones

### Semillas y RNG

- Semilla maestra privada permanente de 256 bits (32 bytes), obtenida con `random_bytes(32)`. No se expone a los clientes ni se usa `mt_srand()` o estado aleatorio global para el generador.
- Semilla de nodo: primeros 16 bytes del HMAC-SHA256 con clave semilla maestra y mensaje canónico `void-node-v1|X|Y`, usando coordenadas enteras en decimal. Persistencia hexadecimal en minúsculas (CHAR(32) ya previsto). Clave de sorteos: los 16 bytes de la semilla de nodo, no el texto hexadecimal.
- Contrato `void-rng-v1`: HMAC-SHA256 con clave semilla de nodo y mensaje `void-rng-v1|scope|counter`, contador decimal canónico, scopes independientes. Lectura uint32 big-endian. Sorteos por ámbito e índice, independientes del orden de otros sorteos. Descarte de valores fuera de una zona equiprobable para evitar sesgo de módulo. `weightedChoice`: pesos enteros y candidatos ordenados canónicamente, sin depender de orden SQL o idioma. No se recuperó el contrato binario completo (gramática de scopes, índice de contador inicial, política de consumo de bytes y vectores exactos): no fijarlos por inferencia.

### Versionado y persistencia

- La versión de generación se fija al reservar un nodo. Nuevos nodos toman la versión activa; las reservas anteriores mantienen la asignada. Mantener algoritmos, configuraciones y catálogos históricos compatibles; no usar la versión actual como sustitución silenciosa.
- Snapshot canónico completo e inmutable de configuración con digest SHA-256 en `universe_generation_versions`. El hash no reproduce por sí solo el contenido. No confundir versión de reglas con versión procedural, ni semilla privada de nodo con semilla visual pública autorizada.
- Materializar una sola vez y persistir resultados. No regenerar contenido existente por publicar una nueva versión. Simulaciones aisladas, sin materialización persistente ni premios. Si falta semilla/algoritmo/configuración requeridos, no sustituirlos por valores arbitrarios.

### Pruebas a diseñar

Reproducibilidad cruzada Python/PHP, independencia del orden de consultas y del idioma, muestras por descarte, límites y pesos, ausencia de dependencia del RNG global, fallos/reintentos, versiones coexistentes, configuración o algoritmo ausentes, no regeneración de sistemas materializados, simulación aislada. Vectores exactos y manejo detallado de errores pendientes de recuperar/acordar. No se han ejecutado pruebas del motor.

## Continuidad histórica v0.13.0

- Base verificada: TDD v0.12.0, 207 tablas, 2114 columnas y 370 endpoints REST. Recuento recuperado para v0.13.0: 208 tablas, 2122 columnas y 370 endpoints (ocho campos de una sola tabla nueva). No se han recuperado nuevos identificadores exactos del catálogo de fórmulas; preservar los 119 anteriores y registrar estas precisiones sin asignar IDs nuevos por inferencia.
- T05.1–T05.3 aprobadas en el chat previo; consolidación parcial por pérdida del ZIP. No iniciar implementación hasta T15. Mantener pendientes previos del GDD y TDD.
- Siguiente: **T05.4 — Estrellas, planetas, lunas y órbitas**. Antes de implementar topología y RNG, cerrar las lagunas detalladas arriba y validar todas las garantías. No reabrir decisiones ya aprobadas salvo discrepancia demostrada.

## Checkpoint histórico v0.14.0

T05.1–T05.5 y T05.6 (arquitectura, A–C) aprobadas; siguiente T05.6D — Abundancia y distribución. T05.1–T05.3 conservan las lagunas de recuperación v0.13.0. 208 tablas, 2122 columnas, 370 endpoints REST y 119 identificadores previos de cálculo (precisiones nuevas en el catálogo, sin nuevos IDs en este checkpoint).

| Apartado | Estado / documento |
|---|---|
| T05.1–T05.3 | Aprobadas, recuperación parcial anterior conservada arriba |
| T05.4 | [Estrellas, planetas, lunas y órbitas](universe-generation/04-stellar-content.md) |
| T05.5 | [Civilizaciones, territorios y sistemas Nul](universe-generation/05-affiliation.md) |
| T05.6 | [Recursos naturales, instalaciones y NPC](universe-generation/06-playable-content.md) |
| T05.6A | [Propiedades físicas y orbitales](universe-generation/04-stellar-content.md#t056a--escalas-y-propiedades-físicas) |
| T05.6B | [Compatibilidad de recursos](universe-generation/06b-resource-compatibilities.md) |
| T05.6C | [Generación de atmósferas](universe-generation/06c-atmospheres.md) |
| T05.6D | Siguiente: abundancia y distribución |
| T05.6E | Pendiente: configuración manual natales |
| T05.7 | Pendiente: materialización, persistencia e integración |
| T05.8 | Pendiente: simulaciones y validación |

[Validación matemática del checkpoint](universe-generation/checkpoint-validation.md). CSV de matrices en el mismo directorio, datos de diseño no SQL ni seeds ejecutables. Las tablas textuales de las propuestas aprobadas son normativas frente a los simuladores de conversación. Los parámetros no definidos (precisión exacta RNG, densidad/temperatura y órbitas, catálogo NPC, balance) no se consideran cerrados por inferencia. Las lagunas de topología y RNG de v0.13.0 siguen pendientes antes de implementar. Los recuentos anteriores se conservan; no DDL ni código de producción.

## Checkpoint histórico v0.15.0

T05.1–T05.5 y T05.6 (arquitectura, A–E) aprobadas y consolidadas; siguiente T05.7 — Materialización, persistencia e integración. T05.1–T05.3 conservan las lagunas de recuperación v0.13.0. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 6 sistemas natales, 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC.

| Apartado | Estado |
|---|---|
| T05.1–T05.6C | Aprobadas; ver índices históricos y lagunas v0.13.0 |
| T05.6D | [Abundancia y distribución](universe-generation/06d-abundance-distribution.md) |
| T05.6E.1–7 | [Seis sistemas natales y consolidación](universe-generation/06e-homeworlds.md) |
| T05.7 | Siguiente: materialización, persistencia e integración |
| T05.8 | Pendiente: simulaciones y validación |

[JSON y validador](universe-generation/homeworlds/README.md). No SQL ni semillas privadas ni topología ejecutable. Validación estática; equilibrio, T09 y catálogos finales pendientes.

## Checkpoint vigente v0.16.0

T01–T05 cerrados como diseño (5/15, 33,3 %); siguiente T06 — Motor de acciones, tiempo y concurrencia. T05.7 y T05.8A–E consolidadas; referencias reproducibles, no certificación del motor. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 153 nodos y conexiones comprometidas; seis sistemas natales materializados, 147 posiciones reservadas; 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC.

| Apartado | Referencia vigente |
|---|---|
| T05.1–2 y T05.8A | [Topología reconstruida y aprobada](universe-generation/validation/topology/README.md) |
| T05.3 y T05.8B | [RNG y contrato](universe-generation/validation/rng/README.md) |
| T05.4–6 | Documentos v0.14–15 y precisiones de cuantización en RNG |
| T05.7 | [Materialización y persistencia](universe-generation/07-materialization.md) |
| T05.8C | [Simulación procedural](universe-generation/validation/procedural/README.md) |
| T05.8D | [Balance natal](universe-generation/validation/balance/README.md) |
| T05.8E | [Criterios y cierre](universe-generation/08-validation.md) |

[Validación conjunta](universe-generation/validation/README.md). Las precisiones de A/B sustituyen las lagunas recuperadas de geometría/contrato binario; no afirmar recuperadas todas las decisiones originales. Pendientes trasladados: catálogo final, serialización canónica y ámbitos RNG restantes, búsqueda topológica opcional de producción, orden causal/locks/fencing/reset, cuantificación de recuperación y equipamiento, validación de equilibrio, PHP objetivo y MariaDB, visual T09, seguridad y pruebas. Bloque16 funcional parcial conservado. No implementación hasta T15.

## Precisión de seguridad T11.9 (v0.33.0)

Semilla maestra privada permanente 32 bytes, respaldada fuera del repo; T05.8B preservado byte a byte. No rotación rutinaria ni regeneración de sistemas materializados; compromiso/pérdida exige transición excepcional explícita. `generation_seed` privada 16 bytes hex, nunca API. Para objetos nuevos, `visual_seed` independiente de 16 bytes CSPRNG persistida al materializar, conservar semillas fijas de objetos manuales; no derivar directamente de generación privada. Apariencia reproducible desde datos visuales persistidos, no exigir reconstruir esa semilla aleatoria a partir de la maestra procedural. Topología y ámbitos pendientes sin cambios. [T11.9](security/09-cryptography-secrets.md).



## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.5](../consolidation/05-procedural-generation.md) y [ámbitos](../consolidation/07-engine-registry.md): completan planificación conjunta, anillo2516, grado condicionado, scopes, serialización y taller93. Preservar todos los paquetes T05.8; nuevos 300 nodos resueltos sintéticos/5000 talleres reales comprobados aislados, no grafo integrado ni DB. NPC/editorial R01.8, pruebas T13.8.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.8 aprobado](testing/08-simulations-balance.md). T13.8: 32 SIM aprobados/previstos; seis corredores integrados desde natales reales, políticas de exploración, tamaños candidatos1000/10000/100000 resueltos condicionados a coste, cinco perfiles×seis civilizaciones, horizontes1/5/10/25/50h y poblaciones1/6/30/100/500 agentes. Tiempo natural/conectado/activo, sólo conocimiento legítimo, no bots reales. Invariantes estrictos vs distribución estadística vs experiencia humana; economía/escasez, autonomía y recuperación, arbitraje, misiones/vestigios, combate, comparación versionada. No cambio automático ni garantía universal de recuperación/equilibrio; simulación integrada pendiente. Referencias aisladas v0.42.0 no pruebas de aplicación ni carga.
