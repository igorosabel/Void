# Void Universe — T05.8C, simulación estadística de referencia

Propuesta de diseño reproducible. No es el motor PHP de producción, no usa DB, no altera GitHub. Parámetros TDD v0.15.0 (commit f4762856057ac75d2f692aae5d41fd5fbea14cd6), complementados con T05.8A/B aprobados en conversación. Copias de `common.json`, matrices de extracción y topología propuesta incluidas; `void_rng.py` es la referencia aprobada. Los perfiles físicos, atmosféricos y comerciales se transcriben en `simulate.py` desde 04-stellar-content, 05-affiliation, 06-playable-content, 06c-atmospheres y 06d-abundance-distribution. Revisar sincronización con el snapshot definitivo antes de implementar.

## Reproducción

Python 3, solo biblioteca estándar. Desde la carpeta descomprimida:

```sh
python3 simulate.py --per-band 2000 --workers 4
python3 workshop-fixture.py
```

La primera orden sustituye `simulation-results.json` y `sample-systems.json`; conservar los resultados fijados para comparar regresiones. `--workers 1` permite reproducir sin procesos paralelos. Los hashes de contenido por tramo se calculan sobre registros JSON ordenados y separados por LF, en el orden fijo de la muestra; no son los hashes del snapshot canónico definitivo. Los ejemplos completos se generan dos veces y se comparan. `workshop-fixture-results.json` se regenera mediante la segunda orden. Semilla maestra pública de pruebas 000102...1f; nunca usar en producción.

## Diseño muestral

- 2.000 coordenadas distintas por tramo de distancia mínima a natal: <=60, (60,150], (150,300], >300 al. Muestreo uniforme de puntos enteros aceptados en rectángulo X [-1000,1400], Y [-800,1600], Python `Random(582026)` solo para elegir coordenadas. Todo contenido usa HMAC-SHA256 del contrato aprobado. No se afirma que estas coordenadas coexistan como grafo válido ni que los tramos tengan igual peso en el universo real.
- Excluir los seis natales y sus 18 vecinos exactos del circuito. Protección: prueba adicional de clasificación de los 18 vecinos bajo 100 semillas maestras públicas diferentes, 1.800 sorteos, sin generar contenido.
- Se generan objetos estelares, radios, categorías, propiedades físicas y orbitales, composición atmosférica, yacimientos, abundancia, capacidad, instalaciones, arquitectura, roles NPC, retratos, personalidades, mercados y abastecimiento, astilleros; talleres: categoría, cantidad solicitada, coeficiente de reparación y valoración de los 36 modelos. No se generan identidades definitivas de componentes ni nombres/biografías NPC (catálogos pendientes). No instanciar misiones, naves en propiedad ni encuentros Nul.
- Interpretación de instalaciones: sorteo independiente por sólido, luego cantidad positiva por cuerpo elegido; barajar cuerpos antes, tomar solo tipos todavía disponibles en el sistema, máximo cinco. Esto preserva P(al menos una) = 1-(1-p)^n. Todos los cuerpos elegibles se sortean aunque ya se haya alcanzado el límite. Esterilidad no excluye instalaciones. La afiliación no altera recursos. Selección de modelos: una clase/modelo por fabricante inicialmente; grupo local/otro y fabricante elegible. No se usa un código SQL como identidad lógica.
- Las propiedades se expresan como enteros escalados: radio planetario 1e-3 UA; lunar y entrada 1e-6 UA (entrada redondeada hacia fuera); fase microrrad; período ms; temperatura `temp2` = 2*T; gravedad 1e-4 g; agua/concentración 1e-4 puntos porcentuales; presión 1e-6 atm; coeficiente 1e-4. Capacidad exacta floor. Pesos de productos decimales reducidos por MCD. Códigos de categoría locales de referencia, pendientes de mapear al catálogo físico.

## Ámbitos de la referencia

El código constituye el registro operativo de ámbitos efectivamente probados, no un registro definitivo de T06/T09 ni de catálogos faltantes. `RNG.scope` rechaza reutilización directa dentro de un sistema; el helper `shuffle` expande su prefijo con índices Fisher–Yates. `scopes` cuenta invocaciones registradas del wrapper, no HMAC ni contadores de rechazo ni subámbitos internos de shuffle.

| Familia | Prefijos / decisiones |
|---|---|
| Sistema | system.type, system.race, system.nul_difficulty |
| Estrellas | stars.count, star.N.type/radius/temperature |
| Planetas | planets.count, planets.direction, planet.N.orbit.radius, planet.N.type, planet.N.radius, planet.N.moons.count |
| Lunas | planet.N.moon.M.type/radius/orbit.radius/orbit.same_direction |
| Cuerpos | B.density, B.temperature.0/1, B.water, B.radiation, B.toxicity, B.has_rings, B.orbit.phase |
| Atmósfera | B.atmosphere.exists/component_count/primary_gas/primary_concentration/pressure; B.atmosphere.secondary_gases.I; B.atmosphere.secondary_concentrations.CODE |
| Recursos | B.resources.sterile/mineral_count/gas_count; B.resources.mineral_selection.I.rarity/resource; B.resources.gas_selection.I.rarity/resource; B.resources.abundance.CODE |
| Instalaciones | installations.body_order (identidad de cuerpo con puntos sustituidos por guiones bajos, orden ASCII); B.installations.eligible/count/selection.I |
| NPC | B.installation.TYPE.architecture; B.installation.TYPE.npc.informant.exists; B.installation.TYPE.npc.ROLE.race/portrait/personality |
| Catálogos | B.installation.TYPE.catalog.product_count/product_selection.I.rarity/resource/base_quantity.CODE/price_coefficient.CODE/category/repair_coefficient/ship_coefficient.CODE/model_count/model_selection.I.group/manufacturer/class_model |

B = identificador lógico de cuerpo, N/M desde 1, I desde 0. Conteos/índices ponderados internamente con códigos n00, n01, etc.; personalidades enumeradas en orden aprobado amable/profesional/reservada/curiosa/orgullosa/desconfiada. Códigos de familia no son nombres traducidos. Los ámbitos de esta prueba son propuestas concretas a fijar con los catálogos definitivos. Se mantiene la independencia por decisión. No se ha certificado aún el JSON canónico ni portado toda la simulación a PHP.

## Resultados principales

8.000 sistemas, 10.353 estrellas, 38.483 planetas, 60.298 lunas, 98.781 cuerpos, 62.226 atmósferas, 3.724 estériles, 412.554 yacimientos, 2.356.398.561 unidades, 12.117 instalaciones y 13.184 NPC. 256 sistemas sin planetas. 3.460 sin instalaciones, incluyendo los 727 Nul. 260 sin recursos (256 sin cuerpos y cuatro con cuerpos). Recurso exclusivo Nul: 455/727 con al menos uno, 121 con Umbracita, 411 con Nihilium (77 con ambos). Ninguna fuga de exclusividad. Protegidos 1652 ordinarios, 148 santuarios, cero Nul.

Los asserts de la simulación comprueban viabilidad de intervalos orbitales, composición exacta/predominio, gases extraíbles presentes, no duplicados de recursos, capacidad positiva, coherencia esterilidad, exclusividad Nul, límites/tipos únicos de instalaciones y exclusión de gigantes/Nul, entre otros. No constituyen un validador de producción independiente exhaustivo. Resultados estadísticos: fluctuaciones finitas; santuario 504/725 con instalaciones frente a expectativa condicional 533,59 según sus sólidos. Revisar en muestra ampliada antes de ajustar. Rarezas observadas no son directamente comparables como cuotas finales con pesos de primera extracción. Abundancia media observada 1,024485 vs 1,025 teórica.

## Talleres sintéticos

5.000 catálogos (1.000 por categoría), pools artificiales de 19 entradas por nivel, no 95 componentes oficiales. Se prueba selección sin reemplazo, garantía de nivel máximo, cantidades de catálogo y stock, coeficientes para todas las entradas. El resultado no certifica el futuro catálogo real (que deberá comprobar disponibilidad de candidatos y variantes). No inventar nombres comerciales, IDs, estadísticas o precios.

## Límites / siguientes pasos

No prueba topología opcional ni orden de descubrimiento, accesibilidad entre estaciones, garantías de combustible, economía efectiva, dificultad de combate, persistencia MariaDB, concurrencia ni PHP 8.6. No estima proporción global de Nul a partir de muestra estratificada. No se ajustan automáticamente pesos. T05.8D deberá examinar autonomía, créditos/minuto y recuperación inicial con parámetros de equipamiento y reglas económicas; T05.8E consolidará pruebas, pendientes y pausa documental. Repetir con más semillas y distribución espacial representativa cuando exista generador topológico completo.
