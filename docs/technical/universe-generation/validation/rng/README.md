# Void Universe — T05.8B: contrato RNG propuesto

Referencia de diseño, sin escritura en MariaDB ni cambios en GitHub. No es el motor de producción.

## Contrato binario

- Maestro de 32 bytes, privado, único. `node_seed = HMAC_SHA256(master, ASCII("void-node-v1|X|Y"))[0:16]`. Coordenadas BIGINT con signo, representación decimal canónica (sin +, ceros iniciales, espacios, -0). Hexadecimal minúsculo para persistencia, decodificar a bytes para HMAC.
- `raw32 = uint32_be(HMAC_SHA256(node_seed, ASCII("void-rng-v1|scope|counter"))[0:4])`. Los otros 28 bytes se descartan. Counter decimal canónico 0..4294967295. Un ámbito por decisión lógica, sin estado global; contador empieza en cero para cada decisión, avanza únicamente por rechazo. Agotar contador es fallo técnico, nunca fallback aleatorio.
- Scope ASCII de 1..256 bytes, segmentos separados por punto, cada segmento `[A-Za-z][A-Za-z0-9_-]*` o `0|[1-9][0-9]*`. Case-sensitive, sin espacios, Unicode, separadores extra ni IDs SQL. Índices de cuerpos desde 1, índices de selección desde 0; registrar ámbitos estables en cada versión. Código de catálogo exacto, no nombre traducido. Repetir un ámbito reproduce el mismo sorteo, no crea una nueva decisión.
- M=4294967296. Para `below(n)`, 1<=n<=M: L=M-(M mod n). Aceptar x<L; devolver x mod n. Intervalos enteros inclusivos: lo+below(hi-lo+1), ancho <=M, extremos BIGINT. Probabilidad a/b: below(b)<a, 0<=a<=b, b<=M. 0% y 100% son constantes lógicas. No usar `rand`, `mt_rand` ni float para selección.
- Elección ponderada: códigos ASCII únicos, ordenar por bytes, pesos enteros >=0, suma 1..M, intervalos acumulados semiabiertos. Cero nunca seleccionable. Para factores decimales (1..4 por candidato, hasta seis decimales, parte entera de hasta seis cifras), multiplicar enteros escalados, alinear denominadores, dividir todos los numeradores por MCD común; preservar proporciones exactas. Si suma reducida supera M, rechazar configuración en publicación. No truncar ni convertir a float. Candidatos sin reemplazo: eliminar elegido, siguiente índice lógico; dos fases de rareza y recurso mantienen sus ámbitos separados.
- Fisher–Yates: ordenar candidatos inicialmente por identidad estable; para i=N-1..1, j=below(i+1) con ámbito `base.i`; intercambiar i,j. Para pares de coordenadas usar orden numérico X,Y (no el texto del nombre); el helper de referencia implementa códigos ASCII. Cada decisión usa su ámbito propio. Nunca depender del orden SQL. Estado topológico requiere mismo contexto y orden causal, no solo semilla.

## Influencia espacial

Distancia euclídea cuantizada hacia abajo a milésimas de al: D_i=isqrt(1000000*((x-x_i)^2+(y-y_i)^2)). S=60000 por defecto, suavizado en milésimas de al; propuesta 1..1000000000. E=2 por defecto; propuesta exponente entero 1..4. A=min(D_i+S), B_i=D_i+S. Peso entero W_i=max(1,floor((2*1000000*A^E+B_i^E)/(2*B_i^E))). Todos positivos, máximo 1000000, suma <=6000000. La cuantización es deliberada y versionada; no redondear las distancias para las fronteras de clasificación 60/150/300 al (comparar D² exacto). Requiere aritmética de enteros amplios en los extremos BIGINT. Python usa sus enteros nativos; PHP de referencia incluye aritmética decimal independiente, sin GMP/BCMath. No se fija todavía la implementación optimizada de producción.

## Cuantización propuesta de los datos

- Usar representación decimal exacta antes de sortear; intervalo continuo [a,b] en unidades 1/K se convierte a [ceil(aK),floor(bK)], inclusivo; vacío = configuración inválida. Precios/multiplicadores comerciales 4 decimales; presión 6, densidad relativa 4; temperatura media de dos sorteos enteros (puede ser semientera); gravedad a 4 decimales, redondeo más próximo con empate hacia +infinito. Porcentajes atmosféricos 4 decimales (1.000.000 unidades=100%). Reparto por restos mayores y empate por código ASCII según T05.6C. Capacidad natural floor una sola vez. No introducir concentraciones como multiplicador de extracción.
- UA = 149597870,7 km exactamente. Radio planetario en milésimas de UA: primer radio uniforme entre ceil(1000*a) y floor(1000*(a+0,4)), a=max(0,25;3*radio_estelar_max/UA). Siguientes, en unidades enteras: round_half_up(6*r_anterior/5)+U[250,800]. Redondeo al entero más próximo con empate hacia +infinito.
- Luna: radio en millonésimas de UA. Usar límites racionales exactos a=max(0,002;3*radio_padre/UA), b=min(0,08;0,1*r_padre;0,1*menor separación orbital vecina si existe). Para N>0 y j=0..N-1, segmento interior [a+(j+1/5)*(b-a)/N, a+(j+4/5)*(b-a)/N]; cuantizar hacia dentro y sortear uniforme. No alterar N si intervalo vacío. Período planetario ms clamp(240000+120*r_ticks,300000,1800000); lunar ms clamp(150000+6*r_ticks,180000,600000). Fase en microrradianes: U[0,6283185], dividir por 1e6 para almacenar radianes; siempre inferior a 2π. Operaciones de trigonometría posteriores son aproximadas y no intervienen en sorteos; comparación de posiciones con tolerancia. Natales manuales conservados.

## Ámbitos

Ejemplos de nomenclatura estable: `system.type`, `system.race`, `system.nul_difficulty`, `stars.count`, `star.1.type`, `star.1.radius`, `planets.count`, `planets.direction`, `planet.1.orbit.radius`, `planet.1.orbit.phase`, `planet.1.temperature.0`, `planet.1.temperature.1`, `planet.1.moons.count`, `planet.1.moon.2.type`, `planet.1.moon.2.atmosphere.exists`, `planet.1.resources.mineral_selection.0.rarity`, `planet.1.resources.mineral_selection.0.resource`, `planet.1.resources.abundance.iron`, `planet.1.atmosphere.secondary_concentrations.argon`, `installations.body_order.3`, `installation.market.npc.merchant.name.0`, `installation.market.catalog.product_selection.0.rarity`, `installation.market.catalog.price_coefficient.iron`, `topology.degree`, `topology.frontier.advance`, `topology.frontier.lateral`, `topology.optional.0.kind`, `rewards.system`, `rewards.planet.3.moon.2`. Estos son ejemplos de asignación, no registro exhaustivo: fijar lista completa durante T05.8C antes de certificar el generador. No reutilizar un ámbito para dos decisiones diferentes. Ámbitos de catálogo e instalaciones usan códigos lógicos definitivos, no etiquetas de interfaz. Recompensas: semilla del nodo, intervalo según reglas de la operación. Semillas visuales separadas; T09 define su contrato.

## Snapshot de configuración

Propuesta: UTF-8 sin BOM, objetos con claves ASCII únicas ordenadas por bytes, arrays en orden semántico (catálogos normalizados por código antes de serializar), sin espacios ni salto final, valores boolean/null, enteros exactos y decimales como cadenas de escala contractual; no números float/NaN/Infinity; BIGINT de coordenadas como cadena. Strings Unicode válidos sin normalización implícita, escapar comillas, barra inversa y controles JSON; no escapar barra normal, Unicode no ASCII ni U+2028/U+2029. SHA-256 de los bytes exactos. Rechazar claves duplicadas antes de parseo destructivo. Guardar bytes canónicos del snapshot junto a digest y referencia de algoritmo. No se ha implementado aquí serializador canónico.

## Reproducción

Los 1.080 vectores (1.048 resultados válidos, 32 errores esperados) contienen semillas públicas de pruebas, no secretos reales. Comparación realizada con Python 3.13.5 y PHP 8.4.24 CLI de 64 bits, hash y JSON. Incluyen 1.000 límites variados, rechazo múltiple, extremos BIGINT, pesos, permutaciones, influencia y conversiones decimales. No son pruebas estadísticas ni de MariaDB; PHP 8.6 pendiente de ejecutar en entorno objetivo.

```sh
python3 void_rng.py > /tmp/void-python.out
php void_rng.php > /tmp/void-php.out
cmp /tmp/void-python.out /tmp/void-php.out && echo 'RNG OK'
sha256sum /tmp/void-python.out /tmp/void-php.out
```

Digest de la salida comparada (incluye LF): `9af896c1e61440613660d56057d7bf26e3127fe414f8a5fbdbec8ca2c4d4892b`. `make_vectors.py` permite regenerar los vectores, pero para comprobar regresiones usar siempre primero los vectores fijados. Los resultados esperados se generaron en Python y fueron contrastados con una implementación PHP separada. No sustituir automáticamente los vectores cuando falle una prueba.
