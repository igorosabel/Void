# T06.10 — Validación conjunta y cierre del motor temporal

**Aprobado · TDD v0.19.0.** T06 cerrado como diseño, 10/10; T01–T06 6/15 (40% por bloques). Siguiente T07 comunicación en tiempo real. No código de ApiVoid ni DDL hasta T15. [Índice](../action-engine.md) · [Validaciones](validation/README.md).

## RNG privado de acontecimientos v1

Separado de RNG procedural T05 (no modificar sus recompensas, ámbitos y versiones) y de tokens criptográficos. HMAC-SHA256 clave raíz privada32 bytes; persistir semilla32 bytes en operations.rng_seed CHAR(64) hex minúscula, inmutable y nunca exponer en REST/WS/admin/log. Contratación HTTP estable por identidad de cuenta/ámbito, acción y UUID idempotente; no ID autoincremental transitorio. Automáticas por identidad lógica estable de origen (ciclo Nul, combate→rescate). Clave raíz fuera de repo, respaldada; rotación preserva semillas comprometidas. Sorteos fuera de operaciones y persistencia/rotación de identidad antes de commit, incl. reintento de contratación durante rotación, pendientes T11: no sustituir clave histórica silenciosamente. Versión v1 no se cambia para contratos pendientes.

Contrato exacto y vectores: [README de referencia](validation/temporal/README.md). F(s)=longitud4 bytes unsigned BE + ASCII [a-z0-9._:-], 1–256 bytes; enteros decimales canónicos y UUID minúsculo. Semilla HMAC(raíz, `void-game-seed-v1` + NUL + F(campo1)...F(campoN)); palabra HMAC(semilla cruda, `void-game-draw-v1` + NUL + F(scope) + contador8 bytes BE), primeros8 bytes con bit superior descartado. Rango 0..2^63−1. Contadores por ámbito desde0, consumir cada palabra incluso rechazada, no desbordar. Uniforme 0..n−1, 1<=n<=2^63−1: rechazar x < 2^63 mod n, devolver x mod n; PHP umbral ((PHP_INT_MAX % n)+1)%n, incluso n=1 consume palabra. Intervalos inclusivos no negativos con ancho validado. Sin floats ni sesgo módulo. Orden canónico por catálogo, probabilidades/pesos enteros, acumulación. Ámbitos independientes extraction.quantity/lore.chance/lore.selection, combat.initiative, loss.credits/parity/items, reward.credits, loot.1.resource/quantity y loot.2.chance/resource/quantity; identidad de combate en semilla de operación, no confundir con ejemplos anteriores que incluían ID en ámbito. Reconstruir cada acontecimiento desde contador0 de su ámbito, no reiniciar entre sus selecciones sucesivas; preservar decisiones ya persistidas. Registro cerrado y pruebas ponderadas pendientes antes de implementación. No usar clave pública de prueba en producción.

## Precisiones finales

- `operation_attempts.executor_type` identifica intento administrativo, correlacionar auditoría/solicitud, recuperar intento vigente por operación y secuencia bajo lock. Original +5 adicionales por paso, 1/2/4/8/16s desde fallo. Aplazamiento no consume nuevo presupuesto, éxito intermedio restablece para siguiente paso. Abandono administrativo vuelve a review sin presupuesto extra. Para eventos externos `attempt_mode` persistente automatic/administrative incluso antes de ejecutar; si dependencia impide intento manual vuelve a review. Tareas conservan origen manual en result_data tipado. Validar recuperación y fencing reales antes de desplegar.
- `direct_trades.expires_at` DATETIME(3) NOT NULL; actualizar sólo con interacción legítima, no modificar plazos existentes por configuración. Identidad vencimiento incluye ID y fecha canónica UTC ms; si misma fecha por dos acciones no crea dos acontecimientos independientes. Evento Nul identidad personaje+ciclo; revalidar presencia/eligibilidad en admisión, no reiniciar por fallo técnico. Especificar formato final de claves y comprobar tamaño/collation en preparación de esquema. No duplicar estado de negocio en event_resolution_runs.
- Historial de transiciones de gameplay_epoch auditado; recuperar primera invalidación, no último modo_changed_at. Conservar hasta resolver todas las referencias. No revivir generación anterior; T07 concreta proyecciones y reconexión.

## Validación reproducible

Paquetes originales de combate y temporal preservados byte a byte; comando conjunto `python3 docs/technical/action-engine/validation/validate-temporal.py` (Python3.10+ y PHP CLI64bits). Combat-turns 30 comprobaciones, 1680 combinaciones; combat-outcomes 26 comprobaciones, 20 secuencias exhaustivas, 60000 selecciones y 60000 redondeos impares, 250000 botines; temporal 23 comprobaciones y 4096 combinaciones de reservas serializadas; RNG 38 tiradas,48 palabras,6 secuencias, Python/PHP coinciden (PHP8.4.24 en referencia original). Reproducción JSON exacta. Frontera reset -1/0/+1ms→10000/9970/9970 con entrega30, repetición idempotente, rechazo token antiguo, revisión admin y generación. Total79 comprobaciones específicas de modelos. No pruebas MariaDB/OFW, carga, concurrencia, seguridad, presencia ni balance; no certificar motor implementado.

## Ampliación aprobada

209 tablas,2146 columnas,371 REST (208 juego,163 admin),119 IDs cálculo. +1 tabla event_resolution_runs (17 columnas finales), +7 columnas existentes: runtime gameplay_epoch y resolution_suspended, conexiones y presencia gameplay_epoch, trades gameplay_epoch y expires_at, operations rng_seed. +1 endpoint retry-work en T04.6.6. Comentarios SQL castellano, PK y timestamps OFW, FK/tipos/índices/checks físicos pendientes. No nuevos cálculos numerados. Ver diccionarios 06,07,11,12. No migraciones ejecutadas.

## Criterios de aceptación antes de implementar/desplegar

Pruebas con reloj controlado y conexiones PDO independientes a MariaDB: vencimiento -1/0/+1ms, UTC y saltos; estados y ocupación; prioridades/latencia/recuperación; jerarquía global, deadlocks, rollback y reintentos; barreras llegada y exploración, precursores y causalidad; claims y fencing antes/durante/después commit, caída abrupta, intento administrativo, replay mismo/diferente hash, commit incierto; conservación de seis reservas y exceso legítimo; combate/huida/pérdidas/Nul/rescate; reset y vencimientos, tareas parciales; mantenimiento, publicación y compensación; reproducir vectores históricos. No sólo mocks ni carga sin intercalaciones controladas.

Pendientes transversales explícitos: registro exhaustivo por tabla de locks, dependencias/fechas efectivas y correlaciones permanentes, pruebas de presupuesto y recuperación de todos los proveedores; canonicalización exacta HTTP y JSON duplicado en OFW; T07 presencia/Outbox/sincronización, T08–09 privacidad/UI, T11 claves/rotación/colusión, T12 EXPLAIN y rendimiento, T13 pruebas reales, T14 supervisión/despliegue/transiciones. T05 catálogos definitivos, topología opcional, recuperación/autonomía y equilibrio; rescate ordinario pendiente; GDD v0.33.0 parcial. No dar por resueltos mediante referencias aisladas. Sin implementación hasta T15.

## Precisión T11.9 (v0.33.0)

Sin modificar contrato RNG privado v1 ni vectores: raíz independiente de generación procedural, estable y privada. Acontecimientos fuera de operations con RNG utilizan `event_resolution_runs.rng_seed CHAR(64) NULL`, persistido antes del primer intento; misma semilla en todos los reintentos. Registro de identidades lógicas y ámbitos aún pendiente. Rotación controlada en mantenimiento: cerrar admisión, drenar/revertir transacciones, verificar compromisos y semillas, cambiar raíz coherentemente. Operaciones/eventos persistidos conservan semilla; repetición idempotente confirmada recupera resultado. Si contratación nunca confirmó ni reveló resultado ni dejó reserva persistente, un nuevo intento tras rotación puede derivar otra semilla (precisión aprobada). No modificar decisiones ya comprometidas. [T11.9](../security/09-cryptography-secrets.md).



## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../../consolidation/06-engine-consistency.md) y [registro](../../consolidation/07-engine-registry.md) preservan framing,13 ámbitos y semillas históricas; familias de nuevas identidades, fecha event_key T/Z incompatible si se pasa literalmente a F(s) minúscula, resolver representación separada/vectores R01.8–9, no cambiar v1. Nuevos validadores aislados separados, no reemplazan 79 comprobaciones T06 ni demuestran concurrencia.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01.8–9 resuelve identidad RNG externa/diaria y escapes canónicos sin cambiar v1; [contenido](../../consolidation/10-content-missions.md), [auditoría](../../consolidation/12-final-audit.md), [vectores](../../consolidation/validation/r01-7-9/results.json). Pendientes T13–15 siguen explícitos, no certificar motor.
