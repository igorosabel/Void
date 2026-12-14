# R01.2 — Catálogo completo de componentes

**Aprobado · 13 de diciembre de 2026.** [JSON completo](../catalogs/components.json) · [Naves](../ships-equipment.md) · [Inventarios](../inventory-storage.md) · [Combate](../combat.md) · [Economía](../economy-trade.md). 10 posiciones, 19 familias, 93 modelos (35 bélicos recuperados y 58 no bélicos reconstruidos). 18 de I, 18 de II, 19 de III/IV/V. Los nombres comerciales y códigos son nuevos acuerdos; no se atribuyen al bloque 16 perdido. Nombres comerciales no traducidos; tipo, variante, descripción y categoría traducibles. Los códigos lógicos de tipo/variante y rutas futuras de arte se mapean antes de seeds; `standard` representa variante única y mapea el selector histórico null.

## Reglas comunes

Universal, sin restricción de raza ni experiencia. No desgaste, mantenimiento ni daño individual. Instalar/sustituir instantáneo y gratis únicamente en taller/hangar; no recortar combustible/carga; conservar pieza retirada, vender al taller o cancelar, almacén privado si procede. Diez posiciones siempre ocupadas; piezas instaladas no ocupan bodega. Las variantes de una misma categoría/tipo comparten precio inicial y ocupación; multiplicadores de precio 1/3/8/20/50 sirven para construir precios persistidos, no se reaplican durante compra. Conjunto I 22.000 cr, II 66.000, III 176.000, IV 440.000, V 1.100.000. Conjunto sin instalar 158 unidades.

## Tipos, precio I y ocupación

| Tipo lógico | Precio I | Carga sin instalar |
|---|---:|---:|
| `pulse_engine` | 2000 | 18 |
| `warp_engine` | 4000 | 20 |
| `veltrio_tank` | 1000 | 12 |
| `astralio_tank` | 2000 | 14 |
| `storage` | 3000 | 25 |
| `mineral_extractor` | 2000 | 10 |
| `gas_extractor` | 2000 | 8 |
| `weapon` | 2000 | 16 |
| `shield_generator` | 1500 | 5 |
| `armor` | 2500 | 30 |

## Propulsión

Pulso: velocidad UA/s, consumo Veltrio/UA; hiper al/s y Astralio/al. Las variantes equilibrada/rápida/eficiente tienen factores velocidad 1/1,25/0,90 y consumo 1/1,20/0,75; múltiple hiper 0,85/1,15. Hiper normal I–III un enlace, IV–V dos; múltiple III dos, IV–V tres; no Relay I/II. No nueva frecuencia de disparo. Las 33 estadísticas finales exactas están en la tabla de abajo. Consumo solo por distancia, no por tiempo. Depósitos independientes de bodega y raza. Rendimiento de extracción afecta cantidad, no tiempo ni consumo. RES-03 exacta en R01.4.

## Tabla completa de 93 modelos

Estadísticas: motores velocidad/consumo/máximo conexiones; capacidad en unidades; extractor multiplicador; arma ataque/factor escudo/factor casco; escudo capacidad/% regeneración por minuto; blindaje % base. Los 35 WebP bélicos permanecen en sus rutas publicadas; 58 rutas de arte no bélico son planificadas, no existentes.

| Código | Nombre | Tipo | Precio | Carga | Estadísticas | Inicial |
|---|---|---|---:|---:|---|---|
| `pulse-balanced-01` | Impulse I | pulse_engine | 2000 | 18 | 0.200000000 / 1.500000000 / — | Sí |
| `pulse-balanced-02` | Impulse II | pulse_engine | 6000 | 18 | 0.250000000 / 1.350000000 / — | No |
| `pulse-balanced-03` | Impulse III | pulse_engine | 16000 | 18 | 0.320000000 / 1.200000000 / — | No |
| `pulse-balanced-04` | Impulse IV | pulse_engine | 40000 | 18 | 0.400000000 / 1.050000000 / — | No |
| `pulse-balanced-05` | Impulse V | pulse_engine | 100000 | 18 | 0.500000000 / 0.900000000 / — | No |
| `pulse-fast-01` | Surge I | pulse_engine | 2000 | 18 | 0.250000000 / 1.800000000 / — | No |
| `pulse-fast-02` | Surge II | pulse_engine | 6000 | 18 | 0.312500000 / 1.620000000 / — | No |
| `pulse-fast-03` | Surge III | pulse_engine | 16000 | 18 | 0.400000000 / 1.440000000 / — | No |
| `pulse-fast-04` | Surge IV | pulse_engine | 40000 | 18 | 0.500000000 / 1.260000000 / — | No |
| `pulse-fast-05` | Surge V | pulse_engine | 100000 | 18 | 0.625000000 / 1.080000000 / — | No |
| `pulse-efficient-01` | Glide I | pulse_engine | 2000 | 18 | 0.180000000 / 1.125000000 / — | No |
| `pulse-efficient-02` | Glide II | pulse_engine | 6000 | 18 | 0.225000000 / 1.012500000 / — | No |
| `pulse-efficient-03` | Glide III | pulse_engine | 16000 | 18 | 0.288000000 / 0.900000000 / — | No |
| `pulse-efficient-04` | Glide IV | pulse_engine | 40000 | 18 | 0.360000000 / 0.787500000 / — | No |
| `pulse-efficient-05` | Glide V | pulse_engine | 100000 | 18 | 0.450000000 / 0.675000000 / — | No |
| `warp-balanced-01` | Transit I | warp_engine | 4000 | 20 | 0.250000000 / 1.000000000 / 1 | Sí |
| `warp-balanced-02` | Transit II | warp_engine | 12000 | 20 | 0.320000000 / 0.900000000 / 1 | No |
| `warp-balanced-03` | Transit III | warp_engine | 32000 | 20 | 0.400000000 / 0.800000000 / 1 | No |
| `warp-balanced-04` | Transit IV | warp_engine | 80000 | 20 | 0.500000000 / 0.700000000 / 2 | No |
| `warp-balanced-05` | Transit V | warp_engine | 200000 | 20 | 0.650000000 / 0.600000000 / 2 | No |
| `warp-fast-01` | Velocity I | warp_engine | 4000 | 20 | 0.312500000 / 1.200000000 / 1 | No |
| `warp-fast-02` | Velocity II | warp_engine | 12000 | 20 | 0.400000000 / 1.080000000 / 1 | No |
| `warp-fast-03` | Velocity III | warp_engine | 32000 | 20 | 0.500000000 / 0.960000000 / 1 | No |
| `warp-fast-04` | Velocity IV | warp_engine | 80000 | 20 | 0.625000000 / 0.840000000 / 2 | No |
| `warp-fast-05` | Velocity V | warp_engine | 200000 | 20 | 0.812500000 / 0.720000000 / 2 | No |
| `warp-efficient-01` | Horizon I | warp_engine | 4000 | 20 | 0.225000000 / 0.750000000 / 1 | No |
| `warp-efficient-02` | Horizon II | warp_engine | 12000 | 20 | 0.288000000 / 0.675000000 / 1 | No |
| `warp-efficient-03` | Horizon III | warp_engine | 32000 | 20 | 0.360000000 / 0.600000000 / 1 | No |
| `warp-efficient-04` | Horizon IV | warp_engine | 80000 | 20 | 0.450000000 / 0.525000000 / 2 | No |
| `warp-efficient-05` | Horizon V | warp_engine | 200000 | 20 | 0.585000000 / 0.450000000 / 2 | No |
| `warp-multi-03` | Relay III | warp_engine | 32000 | 20 | 0.340000000 / 0.920000000 / 2 | No |
| `warp-multi-04` | Relay IV | warp_engine | 80000 | 20 | 0.425000000 / 0.805000000 / 3 | No |
| `warp-multi-05` | Relay V | warp_engine | 200000 | 20 | 0.552500000 / 0.690000000 / 3 | No |
| `veltrio-01` | V-Cell I | veltrio_tank | 1000 | 12 | 120.000000 | Sí |
| `veltrio-02` | V-Cell II | veltrio_tank | 3000 | 12 | 200.000000 | No |
| `veltrio-03` | V-Cell III | veltrio_tank | 8000 | 12 | 320.000000 | No |
| `veltrio-04` | V-Cell IV | veltrio_tank | 20000 | 12 | 480.000000 | No |
| `veltrio-05` | V-Cell V | veltrio_tank | 50000 | 12 | 700.000000 | No |
| `astralio-01` | A-Cell I | astralio_tank | 2000 | 14 | 80.000000 | Sí |
| `astralio-02` | A-Cell II | astralio_tank | 6000 | 14 | 140.000000 | No |
| `astralio-03` | A-Cell III | astralio_tank | 16000 | 14 | 220.000000 | No |
| `astralio-04` | A-Cell IV | astralio_tank | 40000 | 14 | 340.000000 | No |
| `astralio-05` | A-Cell V | astralio_tank | 100000 | 14 | 500.000000 | No |
| `storage-01` | CargoGrid I | storage | 3000 | 25 | 100.000000 | Sí |
| `storage-02` | CargoGrid II | storage | 9000 | 25 | 200.000000 | No |
| `storage-03` | CargoGrid III | storage | 24000 | 25 | 350.000000 | No |
| `storage-04` | CargoGrid IV | storage | 60000 | 25 | 550.000000 | No |
| `storage-05` | CargoGrid V | storage | 150000 | 25 | 800.000000 | No |
| `mineral-01` | Litho I | mineral_extractor | 2000 | 10 | 1.000000 | Sí |
| `mineral-02` | Litho II | mineral_extractor | 6000 | 10 | 1.250000 | No |
| `mineral-03` | Litho III | mineral_extractor | 16000 | 10 | 1.500000 | No |
| `mineral-04` | Litho IV | mineral_extractor | 40000 | 10 | 2.000000 | No |
| `mineral-05` | Litho V | mineral_extractor | 100000 | 10 | 2.500000 | No |
| `gas-01` | Aero I | gas_extractor | 2000 | 8 | 1.000000 | Sí |
| `gas-02` | Aero II | gas_extractor | 6000 | 8 | 1.250000 | No |
| `gas-03` | Aero III | gas_extractor | 16000 | 8 | 1.500000 | No |
| `gas-04` | Aero IV | gas_extractor | 40000 | 8 | 2.000000 | No |
| `gas-05` | Aero V | gas_extractor | 100000 | 8 | 2.500000 | No |
| `weapon-balanced-01` | Equinox I | weapon | 2000 | 16 | 120.000000 / 1.000000 / 1.000000 | Sí |
| `weapon-balanced-02` | Equinox II | weapon | 6000 | 16 | 180.000000 / 1.000000 / 1.000000 | No |
| `weapon-balanced-03` | Equinox III | weapon | 16000 | 16 | 260.000000 / 1.000000 / 1.000000 | No |
| `weapon-balanced-04` | Equinox IV | weapon | 40000 | 16 | 380.000000 / 1.000000 / 1.000000 | No |
| `weapon-balanced-05` | Equinox V | weapon | 100000 | 16 | 540.000000 / 1.000000 / 1.000000 | No |
| `weapon-rapid-01` | Flare I | weapon | 2000 | 16 | 120.000000 / 1.200000 / 0.900000 | No |
| `weapon-rapid-02` | Flare II | weapon | 6000 | 16 | 180.000000 / 1.200000 / 0.900000 | No |
| `weapon-rapid-03` | Flare III | weapon | 16000 | 16 | 260.000000 / 1.200000 / 0.900000 | No |
| `weapon-rapid-04` | Flare IV | weapon | 40000 | 16 | 380.000000 / 1.200000 / 0.900000 | No |
| `weapon-rapid-05` | Flare V | weapon | 100000 | 16 | 540.000000 / 1.200000 / 0.900000 | No |
| `weapon-heavy-01` | Titan I | weapon | 2000 | 16 | 120.000000 / 0.900000 / 1.200000 | No |
| `weapon-heavy-02` | Titan II | weapon | 6000 | 16 | 180.000000 / 0.900000 / 1.200000 | No |
| `weapon-heavy-03` | Titan III | weapon | 16000 | 16 | 260.000000 / 0.900000 / 1.200000 | No |
| `weapon-heavy-04` | Titan IV | weapon | 40000 | 16 | 380.000000 / 0.900000 / 1.200000 | No |
| `weapon-heavy-05` | Titan V | weapon | 100000 | 16 | 540.000000 / 0.900000 / 1.200000 | No |
| `shield-balanced-01` | Aegis I | shield_generator | 1500 | 5 | 500.000000 / 10.000000 | Sí |
| `shield-balanced-02` | Aegis II | shield_generator | 4500 | 5 | 750.000000 / 10.000000 | No |
| `shield-balanced-03` | Aegis III | shield_generator | 12000 | 5 | 1100.000000 / 10.000000 | No |
| `shield-balanced-04` | Aegis IV | shield_generator | 30000 | 5 | 1600.000000 / 10.000000 | No |
| `shield-balanced-05` | Aegis V | shield_generator | 75000 | 5 | 2300.000000 / 10.000000 | No |
| `shield-reinforced-01` | Bulwark I | shield_generator | 1500 | 5 | 650.000000 / 7.000000 | No |
| `shield-reinforced-02` | Bulwark II | shield_generator | 4500 | 5 | 975.000000 / 7.000000 | No |
| `shield-reinforced-03` | Bulwark III | shield_generator | 12000 | 5 | 1430.000000 / 7.000000 | No |
| `shield-reinforced-04` | Bulwark IV | shield_generator | 30000 | 5 | 2080.000000 / 7.000000 | No |
| `shield-reinforced-05` | Bulwark V | shield_generator | 75000 | 5 | 2990.000000 / 7.000000 | No |
| `shield-rapid-01` | Renew I | shield_generator | 1500 | 5 | 400.000000 / 15.000000 | No |
| `shield-rapid-02` | Renew II | shield_generator | 4500 | 5 | 600.000000 / 15.000000 | No |
| `shield-rapid-03` | Renew III | shield_generator | 12000 | 5 | 880.000000 / 15.000000 | No |
| `shield-rapid-04` | Renew IV | shield_generator | 30000 | 5 | 1280.000000 / 15.000000 | No |
| `shield-rapid-05` | Renew V | shield_generator | 75000 | 5 | 1840.000000 / 15.000000 | No |
| `armor-01` | Carapace I | armor | 2500 | 30 | 15.000000 | Sí |
| `armor-02` | Carapace II | armor | 7500 | 30 | 25.000000 | No |
| `armor-03` | Carapace III | armor | 20000 | 30 | 35.000000 | No |
| `armor-04` | Carapace IV | armor | 50000 | 30 | 45.000000 | No |
| `armor-05` | Carapace V | armor | 125000 | 30 | 55.000000 | No |

## Equipamiento inicial y catálogos comerciales

Toda nave nueva: diez básicos I (tabla), casco/escudo completos y depósitos llenos. Registro 5.000 cr, hangar 1 con capacidad 200, bodega y almacén vacíos. Taller I natal: 18 modelos × 5 = 90 unidades por taller, seis talleres 540. Taller II secundario: conservar los seis selectores de `homeworlds/common.json`, tres unidades de cada uno, sin alterar coeficientes. Resolver variante única null contra `standard` sin cambiar el histórico. Otros talleres: pesos I–V 40/25/18/12/5 entre elegibles, sin repetición, al menos uno del máximo, stock finito compartido y reset 03 UTC; reventa de cualquier categoría según reglas existentes. No recalcular el catálogo base cada día.

## Fase gráfica C

Doce familias no bélicas: once láminas de cinco y una de tres (Relay III–V). Estilo universal semirrealista coherente con combate, evolución geométrica/materiales, sin simple recolor, sin texto ni marcas. Generación/recorte/WebP/publicación por usuario, plan R01.8. No generar ahora. 330 recursos publicados (325 WebP + 5 PNG), 388 solo proyección después de 58 nuevos WebP. `planned_image_path` orientativo, no insertar URLs inexistentes como arte publicado.

## Persistencia

10 tipos, 93 modelos, 33 propulsion_stats, 15 capacity_stats, 10 extraction_stats, 15 weapon_stats, 15 shield_stats, 5 armor_stats y 10 starter_components. 93 filas especializadas, sin nuevo DDL. Identificadores físicos, traducciones, orden de presentación y mapeo final se preparan en T15. Véase [validación](validation/README.md).

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

Fase gráfica C cerrada: 12/12 lienzos, 58/58 WebP no bélicos publicados y aprobados (15 motores de pulso, 18 hipermotores, 10 depósitos, 5 CargoGrid, 5 extractores minerales, 5 gaseosos). Relay III–V y CargoGrid I–V corregidos. 93/93 componentes ilustrados (35 bélicos + 58 no bélicos). Inventario consolidado: 388 recursos (383 WebP + 5 PNG), sin recortes pendientes. Las 58 rutas se comprobaron en la conversación anterior según el checkpoint de continuidad; commit de publicación 51a962efe57cb4e8791626785b80ef923add32a5. Esta pausa no genera imágenes ni certifica dimensiones o contenido binario. No se modifican prestaciones, categorías, precios, códigos ni reglas.
