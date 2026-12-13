# T12.6 — Rendimiento del Game Worker

**Aprobado · TDD v0.36.0.** [T12](../performance.md) · [T06.3 original](../action-engine/03-game-worker.md) · [Reclamaciones](../action-engine/05-claims-idempotency.md) · [Recuperación](../action-engine/09-maintenance-recovery.md).

Un proceso CLI `startGameWorker`, supervisado por systemd, secuencial, arranca OFW una vez, independiente FPM/WS y consumidor Outbox. No cron cada pocos segundos, ni temporizador por jugador ni recorridos de todo universo. Cinco proveedores existentes: OperationWorkProvider, BazaarWorkProvider, MissionWorkProvider, NulEncounterWorkProvider, SocialWorkProvider. WorkItem contiene identidad, prioridad, effectiveAt, availableAt, revisión; origen de dominio y event_resolution_runs según T06, no duplicar cola. Consultar vencidos/fecha próxima indexados, seleccionar/reclamar uno, resolver y confirmar, métricas y volver a comprobar. Reutilizar resolutores REST/admin/tasks. Causalidad prevalece. Sin cambios de T06, DDL ni reglas.

## Espera y selección

Sin trabajo ejecutable: despertar al mínimo del intervalo de polling, próxima disponibilidad conocida, vencimiento de exclusión local, heartbeat/comprobación técnica. Calcular duraciones con reloj monotónico, fechas efectivas UTC; revalidar al despertar, no resolver antes de fecha efectiva ni availableAt; comprobar reloj T06.9. No mantener transacciones durante sueño. Nuevos trabajos de FPM durante sueño pueden descubrirse hasta siguiente consulta, no notificación entre procesos, Redis Pub/Sub ni SLA instantáneo. Ante candidatos bloqueados, exclusiones y paginación acotadas, no bucle activo.

| Perfil | Polling máximo |
|---|---:|
| Desarrollo ordinario | 5000ms |
| Pruebas privadas5–10 | 1000ms |
| Experimental | 250ms |

Si vence antes, despertar antes. 500ms P95 de combate es objetivo T12.1, no garantía con polling1s ni scheduler real; medir descubrimiento de trabajos nuevos vs vencimientos ya conocidos. Ajustar sólo tras pruebas. Hipótesis cinco consultas/ciclo (una/proveedor, no medición): 5s ->17280 ciclos/día,86400 SQL/día,1SQL/s; 1s ->86400/432000/5; 250ms ->345600/1728000/20. Reales pueden incluir más consultas y otros despertares, no número de escrituras. No polling de 10–20ms anticipado.

## Lotes, prioridades, reclamaciones

Lote máximo100 trabajos y presupuesto monotónico1000ms (primero que se alcance); no interrumpir trabajo/transacción en curso arbitrariamente (ej. inicio980ms+50ms=1030ms). Comprobar salud/parada y vencimientos entre resoluciones; renovar vista al terminar lote, continuar sin dormir si ejecutables. Reclamación individual, no100 leases. Nuevo candidato: refresh de vista cada250ms en carga continuada, entre trabajos, antes si se agota vista o es necesario; no implica latencia garantizada si un trabajo tarda más, no polling de todos los proveedores por trabajo. Mantener boundedness y revisar al conocer nueva disponibilidad, sin reintroducir trabajo ya resuelto. 

Prioridades10/20/30 (combate/Nul/sensible; viajes/exploración/extracción/reparación/subastas; construcción/ampliación/rescate), reparto6/3/1 por selecciones cuando todas tienen ejecutables. Secuencia [10,10,20,10,10,20,10,10,20,30]. Cursor persiste entre lotes y refresh; cola vacía presta turno según T06.3. No son cuotas de CPU, no garantizan demora; orden efectiva más antigua y desempate estable proveedor/ID dentro de prioridad; precedencia causal superior. Algoritmo pesos alternativos pendiente T13. Descartar obsoleto; lease ajeno vigente respetar; dependencia local delay1000ms sin consumir retry ni cambiar fecha efectiva; buscar candidatos siguientes, esperar si todos bloqueados. No autoridad en exclusión local.

Mantener lease30s y renovación10s si procede, fencing y comprobación token/estado/paso/vigencia bajo lock antes de efectos y commit; no resucitar lease ni renovar desde otra conexión bloqueada por propia transacción. Recuperación5min y bajo demanda según T06, reintentos SQL max3 con esperas20–50/50–100ms, lock waits2s, reconciliación10 eventos/500ms, cinco retries adicionales por paso1/2/4/8/16s, semilla y reservas inmutables. Ante caída global backoff1/2/4/8/16/30s con jitter, no consumir retry indiscriminadamente, recuperar commit incierto primero. No modificar T06 para rendimiento.

## Modelos de capacidad (hipotéticos)

B combates activos, turnos3s -> B/3 turnos/s; diez PvE simultáneos como escenario sintético del grupo privado, 3,33/s. Con duración uniforme10/25/50/100ms, ocupación nominal worker3,33/8,33/16,67/33,33%, no CPU. Si 10 turnos vencen a la vez y duran50ms, confirmaciones ideales50..500ms sin overhead/otros trabajos; media baja no implica P95 bajo. No desplazar turnos para mejorar métrica. Lote ideal = min(100,floor(1000/coste_ms)), sin overhead ni sobrepaso flexible. Recuperación backlog B, capacidad μ, llegadas λ: T=B/(μ−λ) si μ>λ, flujo constante homogéneo; B=300, μ20/s, λ5/s ->20s. A igualdad no margen para reducir backlog positivo; si μ<λ crece. No tratar estos modelos como capacidad medida. Recuperar turnos uno a uno por tiempo efectivo y revalidar final/huida/dependencias; no multiplicar daño ni cambiar tiempo efectivo. 

## Tareas y proceso

Worker resuelve operaciones y vencimientos; tareas OFW estadísticas/rankings/limpieza/reposiciones/integridad/recuperación periódica (03UTC, lotes de reposición100 por página y transacción por entidad, reglas T06.8 intactas). No calcular paneles costosos dentro del ciclo temporal. Reconciliación usa mismos resolutores y protección, no trabajo duplicado. Supervisión systemd T14, parada sin nuevos claims, completar/revertir seguro y liberar recursos. Reinicio consulta BD, no restaura temporizadores en memoria. 

| Parámetro | Candidato |
|---|---:|
| memory_limit PHP | 128MiB |
| RSS objetivo | 96MiB |
| Cachés explícitas | 32MiB |
| Comprobación memoria | 60000ms |
| Duración máxima | Sin límite fijo inicial |

Evitar acumulación ORM (S15), objetos y referencias a actor/sentencias/filas, cachés sin límite. Medir RSS y PHP memory_get_usage/peak por separado, no equiparar 128M a RSS; presupuesto incluye límites estimados no reserva. Sin reinicio horario/diario preventivo. Si crecimiento sostenido, investigar y salida ordenada antes de límite peligroso cuando sea viable, systemd y umbrales definitivos T14, no asumir que protege de todo OOM. No recortar checks ni integridad.

## Métricas y configuración

Heartbeat service_instances cada15s/caducidad60s/UUID por ejecución, no sustituye lease, progreso ni salud. Medir última confirmación, vencidas, antigüedad más antigua, resoluciones/s, backlog y errores por prioridad, duración, tiempo hasta selección/lock/commit y lag efectivo, RSS y CPU, percentiles con muestras. No contar trabajo futuro como vencido; distinguir no ejecutable/revisión, no escanear masivamente para métricas. VoidAdmin panel existente, valores de boceto ficticios; no nuevos endpoints. Nombres de métricas y clases candidatos, sin cambiar contratos. OConfig técnico orientativo:

```json
{
  "gameWorker": {
    "idlePollIntervalMs": 1000,
    "adaptiveWaitEnabled": true,
    "maxBatchSize": 100,
    "batchTimeBudgetMs": 1000,
    "candidateRefreshIntervalMs": 250,
    "priorityWeights": {"high": 6, "normal": 3, "low": 1},
    "blockedCandidateDelayMs": 1000,
    "heartbeatIntervalMs": 15000,
    "heartbeatExpirationMs": 60000,
    "claimDurationMs": 30000,
    "claimRenewalIntervalMs": 10000,
    "memoryCheckIntervalMs": 60000
  }
}
```

No config completa ni valores aplicados; parámetros T06 no listados permanecen. WorkScheduler, WorkProviderInterface, WorkItem, AdaptiveWaitPolicy, WorkResolverRegistry, WorkerMetricsService candidatos/reutilizar existentes. Scheduler no conoce fórmulas. Antes de varios workers medir, optimizar SQL y cálculo, ajustar lote/poll, luego evaluar paralelismo y locks/fencing; no asumir duplicar capacidad. No necesidad demostrada para cinco a diez usuarios.

## Escenarios WORKERPERF — pendientes

| ID | Comprobación |
|---|---|
| WORKERPERF-01 | CPU y SQL en reposo |
| WORKERPERF-02 | Espera adaptativa y vencimiento conocido |
| WORKERPERF-03 | Trabajo nuevo durante espera |
| WORKERPERF-04 | Límites lote |
| WORKERPERF-05 | Refresh y prioridades |
| WORKERPERF-06 | Bloqueados sin busy loop |
| WORKERPERF-07 | Turnos simultáneos |
| WORKERPERF-08 | Recuperación backlog |
| WORKERPERF-09 | Turnos atrasados individuales |
| WORKERPERF-10 | Estabilidad memoria prolongada |
| WORKERPERF-11 | Indisponibilidad y recuperación BD |
| WORKERPERF-12 | Parada ordenada |
| WORKERPERF-13 | Contención REST/tasks |
| WORKERPERF-14 | Heartbeat vs progreso |

Complementar T06/T11/T13, no sustituir integridad por rendimiento. Sin benchmark nuevo ni implementación, sin cambios de tablas/columnas/API. S17 OCache aprobada como sugerencia independiente, no requisito de Game Worker.
