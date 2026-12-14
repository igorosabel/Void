# T06.3 — Game Worker, planificación y prioridades

**Aprobado · TDD v0.17.0.** [Índice y parámetros](../action-engine.md) · [Arquitectura](../architecture.md) · [Servicios](../backend-services.md)

## Arquitectura

Una task CLI permanente `startGameWorker`, supervisión systemd Debian, un proceso secuencial inicial, independiente de FPM y WS (Outbox en su consumidor separado). Sin Redis, señales entre procesos, cola externa ni temporizador por jugador. Posibilidad futura de varios ejecutores, previa medición. Mismos servicios/resolutores para worker, REST, tareas y administración. No recorrer universo ni jugadores, consultar vencimientos indexados.

Proveedores `OperationWorkProvider`, `BazaarWorkProvider`, `MissionWorkProvider`, `NulEncounterWorkProvider`, `SocialWorkProvider` (negociaciones y compromisos sociales). Descriptores temporales WorkItem con provider, entityId, workType, priority, effectiveAt (fecha de juego) y availableAt (disponibilidad técnica), revision. Sin tabla duplicada de trabajos. Derivar fechas de la fuente de dominio; retry no altera effectiveAt. Proveedores devuelven candidatos vencidos y próxima fecha disponible; no adquieren claims masivos.

## Selección

Prioridad 10 alta (combate/Nul/sensible compartido), 20 normal (viajes, exploración, extracción, reparación y subastas), 30 baja (construcción, ampliación, rescate). Backend fija prioridad, no jugador. Reparto inicial 6/3/1 por selecciones cuando todas tienen candidatos ejecutables: secuencia `[10,10,20,10,10,20,10,10,20,30]`; cursor persiste en memoria entre lotes. Turno de cola vacía se presta a otra (ejemplo de referencia: primera no vacía en orden 10,20,30). Pesos configurables, construir secuencia coherente si cambian; algoritmo general pendiente. 1000 selecciones saturadas producen 600/300/100 (comprobación aritmética, no benchmark). Cuotas de selecciones, no de tiempo ni garantía de demora. Dentro de prioridad, más antigua effectiveAt, desempate estable proveedor/ID para independientes; siempre prevalece causalidad. Registro de precedencias específicas T06.4/7/8.

Ciclo: comprobar parada/salud, obtener candidatos, seleccionar, reclamar uno, ejecutar resolutor, repetir. Lote máximo 100 trabajos o presupuesto monotónico 1000ms; no interrumpir transacción en curso por presupuesto. Al terminar lote renovar vista de candidatos/control; si queda trabajo ejecutable continuar sin dormir. Reclamación individual, no retener 99 trabajos pendientes. Revalidar candidatos antes de efecto.

## Espera adaptativa y recuperación

Sin trabajo disponible: dormir hasta mínimo del intervalo de polling (5s desarrollo, 1s pruebas combate y producción provisional, 250ms experimental), próxima disponibilidad conocida y próxima comprobación técnica. No mantener transacciones durante espera, no busy loop. Nuevo combate creado desde FPM durante sueño puede tardar hasta siguiente consulta en detectarse; no se garantiza SLA ni detección instantánea. Turno combate 3s; si conocido próximo vencimiento, despertar antes. Coste ideal de polling inactivo 17280/86400/345600 ciclos por día respectivamente, no número de SQL. Medir carga servidor compartido; Outbox independiente.

Candidato obsoleto: descartar. Lease vigente ajeno: continuar. Dependencia causal pendiente: posponer sin consumir retry; exclusión local inicial 1000ms y búsqueda paginada estable/acotada de siguientes. Exclusión no altera fecha causal ni es autoridad. Evitar que exclusiones o candidatos no ejecutables causen bucle sin dormir; próximo despertar incluye caducidad de exclusión. Fallo técnico: política T06.5. Recuperar turnos atrasados uno a uno por tiempo efectivo, reevaluar fin/huida/dependencias tras cada uno; no desplazar calendario ni inventar decisiones manuales durante caída.

## Tareas y supervisión

Worker/reconciliación resuelven acciones/vencimientos sensibles (subastas, Nul, misión, negociación); tasks OFW reposición natural y comercial, rankings 03 UTC, recuperación 5min, integridad/estadísticas/sesiones horarias, limpieza diaria. Servicios comprueban ciclos antes de mutar; T06.8 concreta. `service_instances`: UUID por ejecución, heartbeat cada 15s, caducidad 60s; no fila por polling. Heartbeat no lease ni autorización, atraso no prueba caída; consultar salud del supervisor y métricas. VoidAdmin: pendientes por prioridad, reclamadas, revisión, atraso efectivo/real, última actividad, duración P50/P95/P99, carga y errores saneados. Maquetas anteriores no mediciones.

Parada systemd: no reclamar nuevo, completar/revertir actual con seguridad, liberar recursos, registrar parada y salir. Caída abrupta: recuperación por leases/efectos. Reinicio consulta BD, no restaura temporizadores en memoria. Mantenimiento no implica detener worker automáticamente; T06.9. No garantía de latencia: capacidad teórica 1000/coste medio ms trabajos/s no incluye overhead ni dependencias. Optimizar antes de ampliar procesos.

Pruebas previstas: reposo, nuevo combate, adaptación, lotes, saturación de prioridades, causalidad, candidatos bloqueados, REST concurrente, caída/turnos atrasados, WS caído, parada/lease, EXPLAIN y mediciones reales T12/T13.

## Precisión T12.6 — v0.36.0

[Plan de rendimiento](../performance/06-game-worker-performance.md): conservar T06.3 íntegro; perfiles máximo5s desarrollo/1s pruebas privadas/250ms experimental, despertar por próximo trabajo conocido y comprobaciones técnicas. Renovación candidata de candidatos cada250ms durante actividad, entre resoluciones (no interrumpir transacción, refrescar antes si se agotan o cambia disponibilidad); conservar cursor de reparto6/3/1 y causalidad. Lote100/1000ms, claim uno, lease30s/10s renovación, heartbeat15s/60s, recuperación5min. Si trabajo ejecutable continuar sin dormir; si todos bloqueados, espera acotada por exclusiones y próxima comprobación, no busy loop. CPU/RSS/lag/progreso y backlogs por prioridad; muestreo memoria60s, objetivo RSS96MiB, memory_limit128M y cachés32MiB candidatos, no reinicio horario obligatorio. Un worker inicial, no paralelismo sin medición. No SLA500ms, no modificación de tiempos efectivos ni reglas. T12.6 complementa T06, no reemplaza los parámetros de integridad, reloj, claims o recuperación.


## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.4](../infrastructure/04-runtime-processes.md). void-game-worker.service, systemd257 confirmado, PCNTL CLI disponible, permisos/delegación pendientes; SIGTERM marca parada, no nuevos claims, concluir/revertir seguro, commit incierto verificar, timeout60s candidato, recuperación no depende de finally. UUID y heartbeats/leases/causalidad/polling existentes intactos. Dos CLI permanentes, WS con Outbox integrado (precisión sobre referencia histórica a consumidor separado), timer/scheduler temporal. No congelar tiempo ni confundir maintenance/parada técnica. Reiniciar worker cuando cambia código/config/deps afectados; no reinicios diarios ni límites estrictos prematuros.
