# T05.6B — Matrices de compatibilidad de recursos

Aprobado 11/12/2026 · TDD v0.14.0. [T05](../universe-generation.md). Las tablas y CSV adjuntos son datos de diseño, no seeds ejecutables. Usar códigos estables al implementar.

Pesos 0 incompatible, 1 poco favorecido, 2 compatible, 4 favorecido; proporciones dentro de rareza, no porcentajes. Valores decimales intermedios permitidos en futuras versiones. Rareza/compatibilidad/abundancia/dificultad independientes. Selección de rareza 45/30/15/8/2 normalizada sobre grupos elegibles, luego recurso por peso relativo, sin reemplazo. La fórmula y ejemplos están en [T05.6](06-playable-content.md).

Restricciones: estrellas sin recursos, gigantes sin minerales, gases extraíbles presentes en atmósfera, sin gases sin atmósfera, estériles sin recursos, únicos por cuerpo. Umbracita y Nihilium peso efectivo 0 fuera de Nul; Nihilium también ausente de atmósferas no Nul. No garantizados en Nul ni mayor peso general de rareza excepcional; independencia de dificultad y afiliación jugable. Krysalita no exclusiva Kryon. Se puede comerciar fuera; no stock base NPC exclusivo Nul.

## Minerales comunes y poco comunes

| Cuerpo | Hierro | Cobre | Silicio | Aluminio | Titanio | Níquel |
|---|---:|---:|---:|---:|---:|---:|
| Terrestre | 4 | 4 | 4 | 4 | 2 | 2 |
| Desértico | 2 | 4 | 4 | 4 | 2 | 1 |
| Helado | 2 | 2 | 2 | 1 | 2 | 4 |
| Oceánico | 4 | 2 | 2 | 2 | 2 | 2 |
| Volcánico | 4 | 4 | 2 | 2 | 4 | 4 |
| Rocoso | 4 | 2 | 4 | 2 | 4 | 4 |
| Selvático | 2 | 4 | 2 | 4 | 1 | 2 |
| Pantanoso | 4 | 2 | 2 | 1 | 1 | 2 |
| Tóxico | 2 | 2 | 2 | 1 | 4 | 4 |
| Radiactivo | 2 | 1 | 2 | 1 | 4 | 4 |
| Gigante gaseoso | 0 | 0 | 0 | 0 | 0 | 0 |
| Gigante helado | 0 | 0 | 0 | 0 | 0 | 0 |

## Minerales raros y muy raros

| Cuerpo | Cobalto | Litio | Plata | Oro | Platino | Iridio |
|---|---:|---:|---:|---:|---:|---:|
| Terrestre | 2 | 2 | 2 | 2 | 1 | 1 |
| Desértico | 1 | 4 | 2 | 2 | 1 | 1 |
| Helado | 2 | 4 | 1 | 1 | 2 | 2 |
| Oceánico | 4 | 2 | 1 | 1 | 2 | 1 |
| Volcánico | 4 | 1 | 2 | 4 | 4 | 4 |
| Rocoso | 2 | 2 | 4 | 2 | 2 | 4 |
| Selvático | 1 | 2 | 2 | 2 | 1 | 1 |
| Pantanoso | 2 | 1 | 2 | 1 | 1 | 0 |
| Tóxico | 4 | 2 | 1 | 1 | 2 | 2 |
| Radiactivo | 4 | 2 | 2 | 2 | 4 | 4 |
| Gigante gaseoso | 0 | 0 | 0 | 0 | 0 | 0 |
| Gigante helado | 0 | 0 | 0 | 0 | 0 | 0 |

## Minerales excepcionales

| Cuerpo | Krysalita | Asterita | Umbracita |
|---|---:|---:|---:|
| Terrestre | 2 | 1 | 1 |
| Desértico | 2 | 2 | 1 |
| Helado | 2 | 4 | 2 |
| Oceánico | 1 | 1 | 1 |
| Volcánico | 2 | 4 | 4 |
| Rocoso | 4 | 2 | 2 |
| Selvático | 1 | 1 | 1 |
| Pantanoso | 1 | 1 | 2 |
| Tóxico | 1 | 2 | 4 |
| Radiactivo | 2 | 4 | 4 |
| Gigante gaseoso | 0 | 0 | 0 |
| Gigante helado | 0 | 0 | 0 |

Umbracita solo Nul. Volcánico: excepcional Krysalita/Asterita fuera de Nul 2/4 → 1/3 y 2/3; dentro 2/4/4 →20/40/40%.

## Gases comunes, poco comunes y helio

| Cuerpo | Hidrógeno | Nitrógeno | Oxígeno | Metano | Helio |
|---|---:|---:|---:|---:|---:|
| Terrestre | 1 | 4 | 4 | 2 | 1 |
| Desértico | 1 | 2 | 1 | 2 | 1 |
| Helado | 2 | 2 | 1 | 4 | 2 |
| Oceánico | 1 | 4 | 4 | 2 | 1 |
| Volcánico | 2 | 2 | 1 | 1 | 2 |
| Rocoso | 1 | 1 | 0 | 1 | 2 |
| Selvático | 1 | 4 | 4 | 2 | 1 |
| Pantanoso | 1 | 2 | 2 | 4 | 1 |
| Tóxico | 2 | 2 | 1 | 4 | 1 |
| Radiactivo | 2 | 1 | 1 | 1 | 4 |
| Gigante gaseoso | 4 | 2 | 1 | 4 | 4 |
| Gigante helado | 4 | 2 | 1 | 4 | 2 |

## Gases raros restantes, muy raros y excepcionales

| Cuerpo | Argón | Neón | Xenón | Eterión | Nihilium |
|---|---:|---:|---:|---:|---:|
| Terrestre | 2 | 1 | 1 | 1 | 1 |
| Desértico | 4 | 2 | 1 | 1 | 1 |
| Helado | 2 | 1 | 1 | 2 | 2 |
| Oceánico | 2 | 1 | 1 | 2 | 1 |
| Volcánico | 4 | 2 | 2 | 1 | 4 |
| Rocoso | 4 | 2 | 1 | 1 | 1 |
| Selvático | 2 | 1 | 0 | 1 | 1 |
| Pantanoso | 2 | 1 | 0 | 1 | 2 |
| Tóxico | 2 | 2 | 4 | 2 | 4 |
| Radiactivo | 2 | 4 | 4 | 4 | 4 |
| Gigante gaseoso | 2 | 2 | 1 | 2 | 4 |
| Gigante helado | 2 | 1 | 1 | 4 | 4 |

Nihilium solo Nul. La matriz gaseosa indica compatibilidad de extracción, no presencia atmosférica (T05.6C). Los pesos de gases no presentes son cero efectivos.

## Persistencia y administración

300 registros explícitos en body_resource_compatibilities, incluso incompatibles; 180 minerales y 120 gases. UNIQUE(body_type_id,resource_id). Peso 0 → is_allowed=false y relative_weight=0; peso positivo → true; rechazar combinaciones ausentes, inconsistentes o contrarias a prohibiciones estructurales. Interfaz de matriz editable con filtros categoría, recurso y rareza; cambios en borrador, validación, nueva versión; históricos de catálogos y pesos conservados. Nuevo recurso exige doce compatibilidades (o todas las categorías vigentes). No añadir recursos a cuerpos existentes retroactivamente. ResourceCompatibilityResolver devuelve candidatos y pesos sin sortear ni acceder a DB; BodyResourceGenerator sortea, AtmosphereGenerator compone, ResourceCapacityCalculator calcula y SystemContentValidator valida. Sin cambios de esquema.

## Comprobación de candidatos

| Cuerpo | Minerales no Nul | Máx. | Gases no Nul | Máx. |
|---|---:|---:|---:|---:|
| Terrestre | 14 | 6 | 9 | 4 |
| Desértico | 14 | 5 | 9 | 2 |
| Helado | 14 | 4 | 9 | 3 |
| Oceánico | 14 | 3 | 9 | 5 |
| Volcánico | 14 | 6 | 9 | 3 |
| Rocoso | 14 | 5 | 8 | 1 |
| Selvático | 14 | 4 | 8 | 5 |
| Pantanoso | 13 | 3 | 8 | 5 |
| Tóxico | 14 | 4 | 9 | 5 |
| Radiactivo | 14 | 5 | 9 | 3 |
| Gigante gaseoso | 0 | 0 | 9 | 8 |
| Gigante helado | 0 | 0 | 9 | 6 |

Disponibilidad teórica verificada por recuento de pesos positivos, no frecuencia efectiva ni composición. CSV: [minerales](resource-mineral-compatibilities.csv), [gases](resource-gas-compatibilities.csv).
