# R01.1 — Naves y modificadores raciales

**Aprobado por el usuario · 13 de diciembre de 2026 · TDD 0.38.0 / recuperación GDD 0.33.1 parcial.** Los nombres, códigos, imágenes, precios de referencia, carga por clase, estadísticas Nul y siete modificadores raciales se recuperaron de los documentos publicados; los perfiles jugables, variaciones de fabricante y nueve porcentajes perdidos son reconstrucciones nuevamente aprobadas, no transcripciones del bloque 16 original. Parámetros iniciales revisables por pruebas de equilibrio. No es implementación ni seed SQL.

[Índice R01](../design-consolidation.md) · [Catálogo original](../ship-catalog.md) · [Naves](../ships-equipment.md) · [Economía](../economy-trade.md) · [Combate](../combat.md) · [JSON de naves](../catalogs/ship-stats.json) · [JSON racial](../catalogs/race-modifiers.json).

## Perfiles de clase

Orden de columnas: VP velocidad pulso, CP consumo Veltrio, VH velocidad hiper, CH consumo Astralio, C carga, M mineral, G gas, A ataque, E escudo, B blindaje. Todos son multiplicadores relativos; casco absoluto. Los precios son créditos base. La estructura inicial es el precio equipado menos 22.000; transporte fuera del natal = ceil(3 % del precio), mínimo 1.000, gratuito en natal propio. Versionado económico de estructura R01.4.

| Clase | Casco | Precio | Estructura | Transporte | VP | CP | VH | CH | C | M | G | A | E | B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Multipropósito | 500.000000 | 50000 | 28000 | 1500 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| Exploración | 400.000000 | 120000 | 98000 | 3600 | 1.300000 | 0.800000 | 1.350000 | 0.800000 | 0.800000 | 0.850000 | 0.850000 | 0.800000 | 0.800000 | 0.800000 |
| Minería | 800.000000 | 180000 | 158000 | 5400 | 0.850000 | 1.050000 | 0.900000 | 1.050000 | 1.250000 | 1.500000 | 0.850000 | 0.850000 | 1.000000 | 1.150000 |
| Gases | 500.000000 | 180000 | 158000 | 5400 | 0.950000 | 1.000000 | 0.950000 | 1.000000 | 1.250000 | 0.850000 | 1.500000 | 0.850000 | 1.000000 | 1.000000 |
| Transporte | 1000.000000 | 300000 | 278000 | 9000 | 0.750000 | 1.150000 | 0.850000 | 1.100000 | 2.500000 | 0.800000 | 0.800000 | 0.800000 | 1.000000 | 1.000000 |
| Combate | 800.000000 | 400000 | 378000 | 12000 | 1.100000 | 1.150000 | 0.950000 | 1.100000 | 0.750000 | 0.750000 | 0.750000 | 1.450000 | 1.350000 | 1.300000 |

## Fabricantes

Las seis multipropósito son neutras y equivalentes. En las otras treinta, multiplicar cada perfil por las siguientes variaciones; no reaplicar perfil ni fabricante durante el juego. No hay requisitos raciales de equipamiento ni variaciones de depósitos/huecos.

| Fabricante | Variación relativa |
|---|---|
| humans | cargo_multiplier ×1.05, pulse_consumption_multiplier ×1.05 |
| nexari | mineral_extraction_multiplier ×1.08, gas_extraction_multiplier ×.92 |
| varkhan | attack_multiplier ×1.08, warp_speed_multiplier ×.92 |
| aqualis | gas_extraction_multiplier ×1.08, attack_multiplier ×.92 |
| elyth | pulse_speed_multiplier ×1.05, warp_speed_multiplier ×1.05, cargo_multiplier ×.92 |
| kryon | shield_multiplier ×1.05, armor_multiplier ×1.05, pulse_speed_multiplier ×.95, warp_speed_multiplier ×.95 |

## 36 perfiles finales jugables

| Código | Nombre | Casco | Precio | VP | CP | VH | CH | C | M | G | A | E | B |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HU-01 | Pionero | 500.000000 | 50000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| HU-02 | Horizonte | 400.000000 | 120000 | 1.300000 | 0.840000 | 1.350000 | 0.800000 | 0.840000 | 0.850000 | 0.850000 | 0.800000 | 0.800000 | 0.800000 |
| HU-03 | Forja | 800.000000 | 180000 | 0.850000 | 1.102500 | 0.900000 | 1.050000 | 1.312500 | 1.500000 | 0.850000 | 0.850000 | 1.000000 | 1.150000 |
| HU-04 | Céfiro | 500.000000 | 180000 | 0.950000 | 1.050000 | 0.950000 | 1.000000 | 1.312500 | 0.850000 | 1.500000 | 0.850000 | 1.000000 | 1.000000 |
| HU-05 | Atlas | 1000.000000 | 300000 | 0.750000 | 1.207500 | 0.850000 | 1.100000 | 2.625000 | 0.800000 | 0.800000 | 0.800000 | 1.000000 | 1.000000 |
| HU-06 | Centinela | 800.000000 | 400000 | 1.100000 | 1.207500 | 0.950000 | 1.100000 | 0.787500 | 0.750000 | 0.750000 | 1.450000 | 1.350000 | 1.300000 |
| NX-01 | Nexus | 500.000000 | 50000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| NX-02 | Vector | 400.000000 | 120000 | 1.300000 | 0.800000 | 1.350000 | 0.800000 | 0.800000 | 0.918000 | 0.782000 | 0.800000 | 0.800000 | 0.800000 |
| NX-03 | Ferrum | 800.000000 | 180000 | 0.850000 | 1.050000 | 0.900000 | 1.050000 | 1.250000 | 1.620000 | 0.782000 | 0.850000 | 1.000000 | 1.150000 |
| NX-04 | Helix | 500.000000 | 180000 | 0.950000 | 1.000000 | 0.950000 | 1.000000 | 1.250000 | 0.918000 | 1.380000 | 0.850000 | 1.000000 | 1.000000 |
| NX-05 | Matrix | 1000.000000 | 300000 | 0.750000 | 1.150000 | 0.850000 | 1.100000 | 2.500000 | 0.864000 | 0.736000 | 0.800000 | 1.000000 | 1.000000 |
| NX-06 | Praetor | 800.000000 | 400000 | 1.100000 | 1.150000 | 0.950000 | 1.100000 | 0.750000 | 0.810000 | 0.690000 | 1.450000 | 1.350000 | 1.300000 |
| VK-01 | Kargan | 500.000000 | 50000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| VK-02 | Rakhon | 400.000000 | 120000 | 1.300000 | 0.800000 | 1.242000 | 0.800000 | 0.800000 | 0.850000 | 0.850000 | 0.864000 | 0.800000 | 0.800000 |
| VK-03 | Durgath | 800.000000 | 180000 | 0.850000 | 1.050000 | 0.828000 | 1.050000 | 1.250000 | 1.500000 | 0.850000 | 0.918000 | 1.000000 | 1.150000 |
| VK-04 | Sarthak | 500.000000 | 180000 | 0.950000 | 1.000000 | 0.874000 | 1.000000 | 1.250000 | 0.850000 | 1.500000 | 0.918000 | 1.000000 | 1.000000 |
| VK-05 | Ghorvan | 1000.000000 | 300000 | 0.750000 | 1.150000 | 0.782000 | 1.100000 | 2.500000 | 0.800000 | 0.800000 | 0.864000 | 1.000000 | 1.000000 |
| VK-06 | Drakhar | 800.000000 | 400000 | 1.100000 | 1.150000 | 0.874000 | 1.100000 | 0.750000 | 0.750000 | 0.750000 | 1.566000 | 1.350000 | 1.300000 |
| AQ-01 | Nereon | 500.000000 | 50000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| AQ-02 | Ondaris | 400.000000 | 120000 | 1.300000 | 0.800000 | 1.350000 | 0.800000 | 0.800000 | 0.850000 | 0.918000 | 0.736000 | 0.800000 | 0.800000 |
| AQ-03 | Abyssal | 800.000000 | 180000 | 0.850000 | 1.050000 | 0.900000 | 1.050000 | 1.250000 | 1.500000 | 0.918000 | 0.782000 | 1.000000 | 1.150000 |
| AQ-04 | Thalor | 500.000000 | 180000 | 0.950000 | 1.000000 | 0.950000 | 1.000000 | 1.250000 | 0.850000 | 1.620000 | 0.782000 | 1.000000 | 1.000000 |
| AQ-05 | Pelagos | 1000.000000 | 300000 | 0.750000 | 1.150000 | 0.850000 | 1.100000 | 2.500000 | 0.800000 | 0.864000 | 0.736000 | 1.000000 | 1.000000 |
| AQ-06 | Leviathan | 800.000000 | 400000 | 1.100000 | 1.150000 | 0.950000 | 1.100000 | 0.750000 | 0.750000 | 0.810000 | 1.334000 | 1.350000 | 1.300000 |
| EL-01 | Astra | 500.000000 | 50000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| EL-02 | Altheon | 400.000000 | 120000 | 1.365000 | 0.800000 | 1.417500 | 0.800000 | 0.736000 | 0.850000 | 0.850000 | 0.800000 | 0.800000 | 0.800000 |
| EL-03 | Sideris | 800.000000 | 180000 | 0.892500 | 1.050000 | 0.945000 | 1.050000 | 1.150000 | 1.500000 | 0.850000 | 0.850000 | 1.000000 | 1.150000 |
| EL-04 | Nebularis | 500.000000 | 180000 | 0.997500 | 1.000000 | 0.997500 | 1.000000 | 1.150000 | 0.850000 | 1.500000 | 0.850000 | 1.000000 | 1.000000 |
| EL-05 | Celestium | 1000.000000 | 300000 | 0.787500 | 1.150000 | 0.892500 | 1.100000 | 2.300000 | 0.800000 | 0.800000 | 0.800000 | 1.000000 | 1.000000 |
| EL-06 | Eclipse | 800.000000 | 400000 | 1.155000 | 1.150000 | 0.997500 | 1.100000 | 0.690000 | 0.750000 | 0.750000 | 1.450000 | 1.350000 | 1.300000 |
| KY-01 | Lithon | 500.000000 | 50000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| KY-02 | Prismaris | 400.000000 | 120000 | 1.235000 | 0.800000 | 1.282500 | 0.800000 | 0.800000 | 0.850000 | 0.850000 | 0.800000 | 0.840000 | 0.840000 |
| KY-03 | Terrak | 800.000000 | 180000 | 0.807500 | 1.050000 | 0.855000 | 1.050000 | 1.250000 | 1.500000 | 0.850000 | 0.850000 | 1.050000 | 1.207500 |
| KY-04 | Auroris | 500.000000 | 180000 | 0.902500 | 1.000000 | 0.902500 | 1.000000 | 1.250000 | 0.850000 | 1.500000 | 0.850000 | 1.050000 | 1.050000 |
| KY-05 | Monolith | 1000.000000 | 300000 | 0.712500 | 1.150000 | 0.807500 | 1.100000 | 2.500000 | 0.800000 | 0.800000 | 0.800000 | 1.050000 | 1.050000 |
| KY-06 | Bastion | 800.000000 | 400000 | 1.045000 | 1.150000 | 0.902500 | 1.100000 | 0.750000 | 0.750000 | 0.750000 | 1.450000 | 1.417500 | 1.365000 |

## Modificadores del personaje

Doce códigos reconocidos, dieciséis entradas no neutras. `trade_bonus` se expresa como fracción aditiva del margen (+0,05 equivale a +5 puntos porcentuales), no como multiplicador; resto neutral 1. Ausencia de código reconocido = neutral; código desconocido = inválido. El catálogo no permite inventar códigos desde administración. Rango de edición y publicación se valida por fórmula y transición (T06.9, R01.4/6).

| Raza | Código | Valor exacto | Procedencia |
|---|---|---:|---|
| humans | `trade_bonus` | 0.050000 | Recuperado |
| humans | `pulse_consumption_multiplier` | 1.100000 | Reconstruido |
| humans | `warp_consumption_multiplier` | 1.100000 | Reconstruido |
| nexari | `repair_cost_multiplier` | 1.100000 | Recuperado |
| nexari | `mineral_extraction_multiplier` | 1.100000 | Reconstruido |
| varkhan | `trade_bonus` | -0.050000 | Recuperado |
| varkhan | `attack_multiplier` | 1.100000 | Recuperado |
| aqualis | `gas_extraction_multiplier` | 1.100000 | Reconstruido |
| aqualis | `attack_multiplier` | 0.900000 | Recuperado |
| elyth | `pulse_speed_multiplier` | 1.100000 | Reconstruido |
| elyth | `warp_speed_multiplier` | 1.100000 | Reconstruido |
| elyth | `cargo_multiplier` | 0.900000 | Reconstruido |
| kryon | `shield_multiplier` | 1.100000 | Recuperado |
| kryon | `armor_multiplier` | 1.100000 | Recuperado |
| kryon | `pulse_speed_multiplier` | 0.900000 | Reconstruido |
| kryon | `warp_speed_multiplier` | 0.900000 | Reconstruido |

Prestación efectiva = componente × modelo persistido × raza del personaje; no multiplicar clase/fabricante de nuevo. Capacidad de carga floor una sola vez; cantidades de extracción no alteran duración; blindaje relativo limitado a 75 %. Casco no depende de raza. Velocidad +10 % implica tiempo /1,10; Kryon /0,90. Al modificar reglas usar versiones y snapshots aprobados.

## Cinco Nul (recuperados)

| Código | Nombre | Ataque | Escudo | Casco | Blindaje % | Velocidad relativa | Arma | Valor | Peso condicional % |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| NL-01 | Specter | 70.000000 | 240.000000 | 500.000000 | 10.000000 | 1.100000 | balanced | 10000 | 40 |
| NL-02 | Stalker | 140.000000 | 650.000000 | 1000.000000 | 25.000000 | 1.200000 | rapid | 25000 | 30 |
| NL-03 | Ravager | 230.000000 | 1000.000000 | 1600.000000 | 35.000000 | 0.950000 | heavy | 50000 | 15 |
| NL-04 | Oblivion | 350.000000 | 1800.000000 | 2200.000000 | 45.000000 | 0.800000 | balanced | 100000 | 10 |
| NL-05 | Extinction | 520.000000 | 2600.000000 | 3000.000000 | 55.000000 | 1.000000 | heavy | 200000 | 5 |

No son comprables, no llevan componentes intercambiables ni modificadores raciales de jugador. Pesos condicionados a sistema Nul. Las siete simulaciones iniciales con Specter se reproducen en [validación](validation/README.md), no certifican los niveles II–V. Casco base 500, ataque básico 120, escudo 500, blindaje 15 %, carga 100 antes de raza. Sin cambios de tablas ni endpoints. Los códigos de clase/fabricante de JSON son lógicos; conservar los IDs y slugs publicados al mapear seeds en T15.
