# Void Universe — T06.10, referencia temporal y RNG privado v1

Propuesta de diseño, no implementación de ApiVoid. La clave y las identidades de prueba son públicas y ficticias; nunca usar la clave de esta referencia en producción.

## Contrato binario

- Clave raíz privada de 32 bytes. `F(s)` = longitud ASCII en 4 bytes unsigned big endian, seguida de los bytes de `s`; alfabeto `[a-z0-9._:-]`, 1–256 bytes. Identidades construidas por servidor, no concatenación libre de entradas del cliente. Identificadores decimales canónicos y UUID v4 minúscula.
- Semilla de operación = HMAC-SHA256(clave raíz, ASCII `void-game-seed-v1` + byte NUL + F(campo1) + ... + F(campoN)), 32 bytes. Identidad HTTP del vector: `http`, `player`, `42`, `extraction.start`, `550e8400-e29b-41d4-a716-446655440000`. Identidad real incluye ámbito de cuenta, acción y clave. Operación automática: origen/código e identificadores lógicos estables, según registro cerrado. Persistir semilla hexadecimal privada con contrato, no enviar al cliente.
- Palabra = primeros 8 bytes big endian del HMAC-SHA256(semilla cruda, ASCII `void-game-draw-v1` + NUL + F(ámbito) + contador de 8 bytes unsigned big endian), descartando el bit de mayor peso. Resultado 0..2^63-1. Contador por ámbito desde 0; incrementar por cada palabra, incluida rechazada. Fallar antes de desbordar contador firmado de 64 bits; no reutilizar contador agotado.
- Uniforme en 0..n-1: 1 <= n <= 2^63-1; rechazar palabra x si x < 2^63 mod n; devolver x mod n. En PHP calcular umbral como `((PHP_INT_MAX % n)+1)%n`. Incluso n=1 consume una palabra. Intervalo inclusivo no negativo `[a,b]`: `a+uniform(b-a+1)`, validar rango sin overflow. Probabilidades y pesos enteros, ordenar candidatos canónicamente por catálogo, seleccionar por acumulación; no floats ni modulo directo sin rechazo. La selección ponderada no se implementa en este ejemplo.
- Separar ámbitos semánticos; para un mismo ámbito repetir desde contador 0 al reconstruir todo el acontecimiento, no reiniciar entre sus extracciones sucesivas. No cambiar contrato v1 de pendientes al publicar reglas. La semilla y las decisiones ya comprometidas deben conservarse. Las recompensas procedurales sujetas a T05 permanecen en su RNG.

## Reproducción

Python 3.10+ y PHP 64 bits (sin dependencias externas):

```sh
python3 temporal_reference.py > reproduced.json
cmp results.json reproduced.json
php verify_vectors.php
```

Resultados: 38 tiradas, 48 palabras HMAC, 23 comprobaciones de modelo, 4096 combinaciones pequeñas de adquisición/liberación/consumo de reservas. Prueba PHP ejecutada en 8.4.24 CLI, no OFW/PHP de producción. JSON de resultados contiene enteros grandes como cadenas decimales.

Los modelos aislados prueban contadores, rechazo de token antiguo, retorno a revisión tras intento administrativo, reposición antes/en/después de frontera, validez de generación y conservación de reservas. No prueban intercalaciones reales, locks, transacciones, presencia, rendimiento, seguridad de gestión de secretos ni implementación de los resolutores. No implementan toda la recuperación causal. Los dos simuladores de combate de v0.18.0 se reprodujeron aparte sin modificaciones.
