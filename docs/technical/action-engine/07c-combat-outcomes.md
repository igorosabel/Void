# T06.7C — Encuentros Nul, resultados, botín y rescate

**Aprobado · TDD v0.18.0.** [Combate funcional](../../combat.md) · [T06.7B](07b-combat-turns.md) · [Referencia](validation/combat-outcomes/README.md).

## Ciclo Nul individual

`player_nul_encounters` un registro por personaje, inactive/alert/pending_attack/combat/repairing; `cycle_number` creciente invalida trabajo antiguo. Sistema y modelo del ciclo; enemigo no compartido, sin conquista, sin voluntariamente atacar Nul. Entrada/reconexión elegible 300s alerta, victoria 1800s reparación (sin alerta adicional al vencer), huida/timeout nueva alerta 300s, derrota rescate3600s e inactivar. Reentrada/reconexión antes de contratar combate reinicia alerta completa incluso en reparación; llegada offline alerta al reconectar, no tránsito intermedio salto múltiple. Combate contratado continúa offline y reconexión no reinicia; victoria offline y reconexión posterior alerta completa. No modificar por abuso sin aprobación. Protección huida 120s concurrente, no sumar.

Al vencer alerta/reparación: si conectado, estacionario y elegible, iniciar; interrumpir acciones cancelables conforme T06.7A; tránsito interno espera llegada, interestelar no interrumpir, PvP/protección/revisión incompatible espera; pending_attack no reinicia plazo. Si sale, invalidar ciclo. Antes de nueva acción reconciliar encuentro elegible. Instante efectivo, mientras elegibilidad y presencia continuas: vencimiento original, o desaparición efectiva del último impedimento (ej. fin viaje interno 12:00:05 tras alerta 12:00:00, procesado :07, inicio :05, turno :08). Si desconexión confirmada ANTES de contratar combate, no crear retroactivamente; excepción explícita a cronología de alertas, reconexión reinicia. Si después de contratación, continúa. No confundir alerta vencida con combate contratado. Mantener fecha efectiva recuperable tras reintento y validar orden de transiciones de presencia/impedimentos T07/T06.10; no se demuestra con estos simuladores. Revisión incompatible no consume reintentos de operación ajena. Nul pendiente elegible prioritario frente a nueva agresión PvP.

## Resultados y créditos

combat_results único por combate, defeat (ganador/derrotado), flee (escapado, sin ganador), mutual_flee (IDs singulares NULL, dos intentos completed), timeout. Todos operation completed. Sólo casco cero concede victoria, sin derrota mutua. Pérdida COM-08 = min(saldo−reservas legítimas, floor(V*p/100)), V precio catálogo base nave nueva equipada del modelo derrotado (snapshot, no mejoras posteriores ni precio real); p uniforme entero 10..50; saldo al resolver, sin deuda. PvP transferencia íntegra al vencedor, Δ monetaria global 0; derrota PvE destrucción; victoria PvE emisión floor(valor Nul*p/100), sin capacidad ni saldo enemigo. Huida/timeout no créditos ni mercancías perdidas; sólo daños, coste si huida exitosa y diplomacia inicial. Registrar resultados y libro con correlación única.

## Selección de mercancías

Mitad del N de unidades comerciales de bodega activa derrotada, no volumen ni valor; impar floor/ceil con probabilidad 1/2. Candidatas minerales, gases, combustible en bodega, componentes sin instalar (pieza indivisible). No depósitos, equipamiento instalado, naves, almacenes privados, custodia bazar, cartografía o vestigios. Carga especial excluida y destruida íntegramente en derrota. Resolver reservas incompatibles previamente; reserva inexplicable → revisión, no pérdida selectiva nueva. Orden canónico `entry_order` (ID desempate defensivo). Seleccionar rango entero uniforme 0..N_restante−1, localizar grupo por sumas acumuladas y descontar peso; repetir k veces sin reemplazo. Árbol Fenwick memoria O(m), tiempo O(m log m+k log m), m entradas, k seleccionadas. Subconjuntos de unidades etiquetadas equiprobables; distribución hipergeométrica multivariante. No array por unidad, redondeo por entrada ni binomial independiente. Medir grandes cantidades, optimización sólo con distribución exacta validada; no se presupone aptitud BIGINT extremos.

PvP retirar todas las pérdidas, repartir al vencedor por orden de origen, INV-03: rec=min(q,libre//espacio), reducir libre, saltar piezas que no caben y continuar, destruir exceso. No botín reclamable. Derrota PvE destruye todas. Cada línea perdido+generado=recuperado+destruido; capacidad libre excluye otros compromisos. Orden Nul principal antes adicional. No alterar resultados al repetir.

## Botín Nul aprobado

| Modelo | Valor cr | Principal garantizado | Adicional | Probabilidad adicional | P(exclusivo) |
|---|---:|---|---|---:|---:|
| I Specter | 10000 | 20–40 poco comunes | 3–6 raros | 25% | 0% |
| II Stalker | 25000 | 12–24 raros | 2–4 muy raros | 25% | 0% |
| III Ravager | 50000 | 8–15 muy raros | 1–2 excepcionales | 15% | 6% |
| IV Oblivion | 100000 | 15–25 muy raros | 2–4 excepcionales | 35% | 14% |
| V Extinction | 200000 | 25–40 muy raros | 3–6 excepcionales | 100% | 40% |

Un recurso uniforme entre cinco de rareza por lote, cantidad entera uniforme inclusive; excepcional Krysalita/Asterita/Eterión/Umbracita/Nihilium, últimos dos exclusivos. Sin componentes ni planos. Snapshot de reglas/catálogos. Créditos p uniforme 10..50, medios 3000/7500/15000/30000/60000. Generar antes de aplicar capacidad; orden principal primero, destrucción exceso. No cambiar probabilidades ni orden por resultados preliminares.

Ámbitos RNG independientes orientativos `combat.<id>.loss.credits`, `.loss.parity`, `.loss.items`, `.reward.credits`, `.loot.1.resource`, `.loot.1.quantity`, `.loot.2.chance`, `.loot.2.resource`, `.loot.2.quantity`; identidad/versión/entradas estables bajo locks, reintentos mismas tiradas subyacentes; contrato binario y claves T06.10/T11. Python usa semilla pública únicamente de prueba.

## Rescate, misiones y protecciones

Derrota casco cero, iniciar automáticamente rescate gratuito no cancelable 3600s desde final efectivo, sin hueco de disponibilidad, inmune a nuevos ataques, continúa offline; resolver pérdidas y botín y crear ocupación rescate en el commit terminal. Al completar traslado personaje y nave activa a planeta natal propio, restaurar casco al 10% máximo (precisión exacta a validar con catálogo), escudo regenera normalmente (con reglas actuales completo a llegada), sin créditos ni combustible, conserva bienes restantes/instalados. No confundir rescate ordinario (condiciones pendientes, no restaura casco y conserva carga misión). Derrota destruye toda carga especial de misiones portadas, fracasa encargo, libera espacio, sin penalización diplomática adicional ni apropiación por vencedor; otras misiones conservan progreso/plazo. Victoria/huida/timeout conservan carga.

Protección desde final efectivo: cualquier PvP ambos 120s PvP y pareja bidireccional 30min; quien huye además Nul 120s (ambos si mutual). Victoria Nul reparación 30min, sin nueva protección PvP; huida Nul ambas protecciones 120s y alerta 300s concurrente; timeout Nul alerta 300s, sin nueva protección PvP; derrota Nul inmunidad rescate. No acortar protección legítima anterior al crear otra; vigencia por fecha, sin task de expiración. Revocación voluntaria sólo ataque confirmado. Registrar historial.

## Atomicidad e informes

Último acontecimiento y estado final, resultado único, reservas huida, movimientos créditos/inventario, lotes, misiones, estadísticas/logros, protecciones, cooldown, ciclo Nul, rescate, liberación/sustitución ocupación y Outbox en una transacción. Fallo revierte ese paso, conserva turnos confirmados. Claves únicas por efecto. Informes privados por participante (fecha/ubicación, modelos, agresor, iniciativa, turnos/eventos/duración, daños y resultado, bienes propios, botín/pérdidas/créditos reales, misión/rescate/protección/temporizador), no saldo/compromisos/porcentaje privado ni inventario restante del adversario, no datos privados de reputación. Referencia económica como tal. Notificaciones y reconexión T07. Estadísticas separadas, logros/ranking Nul según GDD, no ranking PvP.

## Pruebas y límites

Referencia Python 26 comprobaciones específicas, 20 secuencias exhaustivas N5 k2, 60000 selecciones y 60000 sorteos impar, 250000 botines (50000 por nivel), JSON reproducido. Medias pérdidas [39.9948,7.5011167,2.5040833] vs [40,7.5,2.5]. Exclusivos generados III 5.976%, IV 14.004%, V 40.03%; con 30 libres V recuperación al menos una unidad 12.514%. I/II ninguno. No equilibrio real, no presencia/rescate/atomicidad/DB ni prueba del RNG de producción. T06.10 contrato RNG y pruebas; T07 presencia y privacidad; T11 colusión; T12 rendimiento; T13 MariaDB. No tablas/columnas/endpoints nuevos.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.4](../realtime/04-presence.md): sólo reconexión global efectiva reinicia alerta Nul300s; nueva pestaña sin hueco de presencia no reinicia. Reconciliar hueco incluso antes de worker; no resucitar conexión vencida. Combate iniciado continúa, no crear retroactivamente Nul tras desconexión confirmada. No cambiar fórmulas ni referencias.
