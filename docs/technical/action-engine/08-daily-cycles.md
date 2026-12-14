# T06.8 — Reposiciones, vencimientos y tareas periódicas

**Aprobado · TDD v0.19.0.** [Índice T06](../action-engine.md) · [Causalidad](04-transactions-causality.md) · [Recuperación](09-maintenance-recovery.md). Diseño, no DDL ni implementación.

## Ciclo común

Ciclo = fechaUTC(t−3h), frontera inclusiva 03:00:00.000 UTC; sin DST. Hora inicialmente fija, configurable únicamente con transición controlada futura. Operaciones contratadas: worker/resolutor común. Vencimientos de entidad: proveedores del worker. Tareas globales: tasks OFW, sin temporizador por entidad. Se reponen naturales, mercados, abastecimientos, talleres y astilleros; nuevo catálogo personal de misiones y derecho diplomático por ciclo; rankings. No reponer bienes privados, créditos, bazar, reputación, estadísticas, logros ni reiniciar misiones aceptadas.

## Reposición natural y comercial

- Por yacimiento, bajo lock padre: restante = capacidad máxima; last_reset_date = ciclo; preservar reservas activas. No aplicar si ciclo solicitado <= último aplicado. Validar integridad, no ocultar reserva superior a máximo. Ejemplo max10000, restante100, reservado30 → restante10000, disponible9970. Finalización 30 antes de frontera → después de reset10000; al mismo ms o después →9970. Ambas entregan30. requires_review anterior bloquea únicamente dependencias del yacimiento.
- Por mercado completo `npc_markets`, no por fila de mercancía: todas las cantidades actuales vuelven exactamente a base, incluida reducción de excedentes y no habituales a cero, conservar NULL de valoraciones de naves usadas; coeficientes, reglas de precios y repertorio no se resortean. Revisiones coherentes; comparar ciclo antes de compra/venta. Lock de mercado y revalidación; no mezclar ciclos en respuesta.
- Task programada y reconciliación bajo demanda (consultas actuales autorizadas y mutaciones) invocan el mismo servicio, mismo lock y marcador. Consulta histórica remota no repone. Nueva materialización inicial completa con ciclo de creación efectiva, recuperar evolución causal antes de admitir interacción; no reinicializar.
- Ciclos omitidos no acumulan stock. Agrupar fronteras consecutivas sólo si se verifica ausencia de acontecimientos relevantes entre ellas; resolver antecedentes efectivos antes de avanzar. Ejemplo ciclo11 restante2500; reset12→10000, extracción12 03:01 de30→9970, reset13 y14→10000, entrega30. No avanzar a14 y aplicar extracción del12 después. Conservar cronología cuando cambie capacidad/base/versiones; no reconstruir fechas ficticias. Antecesores en revisión conservan compromisos y dependencia.

## Ejecución por lotes

100 candidatos por página, ID ascendente; una transacción por yacimiento/mercado, no100 locks juntos. Saltar bloqueados, revisar pendientes antes de completar. Cursor y processed_count son optimizaciones, no prueba de finalización. Reposiciones sin pendientes no se repiten; last_reset_date autoridad. Lease task30s renovable cada10s, fencing por lote, exclusión nominal por task entre ciclos, adquirir antes de locks de negocio, liberar explícitamente; bajo demanda no adquiere exclusión global. No marcar completed mientras queden dependencias; los ciclos agrupados se documentan como cubiertos por recuperación, no ejecuciones puntuales.

## Vencimientos

- Bazar: 72h desde publicación según contrato fijado. Al vencer NO adjudicar automáticamente al mejor postor: vendedor recupera lote en custodia sin caducidad de recogida; liberar todas las pujas, cerrar publicación y registrar eventos en una transacción. Aceptación/compra sólo estrictamente antes de expires_at, hora después de locks; al mismo ms vence primero. Bazar independiente de mantenimiento y ciclo diario.
- Negociación directa: 5 min de inactividad configurables; nueva columna expires_at (T06.10) fija plazo por interacción válida. Renuevan aceptar solicitud, modificar realmente oferta, aceptar/retirar aceptación. No renuevan consultas, recepción WS, replay HTTP ni modificación idéntica. Vencimiento libera compromisos de ambos sin pérdidas. Trabajo con fecha anterior renovada queda superseded. No alterar retroactivamente plazo vigente.
- Cinco ofertas ordinarias personales por instalación y ciclo: generación perezosa en primera visita, unicidad jugador/instalación/ciclo, sin catálogo ficticio de días no visitados. Oferta anterior no aceptable; preservar referencias aceptadas. Misiones active/ready_to_deliver caducan según plazo propio incluso con objetivos completos; entrega estrictamente anterior. Carga especial se elimina de nave portadora incluso inactiva; liberar capacidad. Asistencia sólo contratar si fin previsto estrictamente anterior a vencimiento; progreso por fecha efectiva aunque worker tarde, sin entrega automática. Caducidad prevalece al mismo ms sobre contribuciones, entrega y derrota; extracción todavía entrega recursos ordinarios. No reiniciar terminales.
- Reconciliación diplomática: uso por ciclo de contratación (mission_special_daily_usage), cancelación libera uso según T06.2; puede comenzar una antes y otra después de frontera si elegible. Asistencia económica 500cr independiente.

## Rankings y métricas

Seis rankings acumulados: descubridores (sistemas), exploradores (planetas), mineros, recolectores de gas, combatientes (victorias Nul), aventureros (misiones ordinarias completas); max100 jugadores con valores positivos. Empate posición compartida 1,2,2,4, ID para orden estable. Una instantánea REPEATABLE READ coherente de datos confirmados; publicar conjunto completo, conservar anterior hasta entonces, revalidar exclusión/privacidad al publicar y consultar. Si se omiten días, no inventar snapshots: generar ciclo actual con generated_at real; efectos no confirmados quedan fuera de esa instantánea. Métricas observadas ausentes no son cero; flujos reconstruibles sólo con evidencia suficiente.

## Tasks OFW (nombres orientativos)

| Task | Frecuencia UTC |
|---|---|
| resetNaturalResources | 03:00 diaria |
| resetCommercialStocks | 03:00 diaria |
| generateLeaderboards | 03:00 diaria |
| recoverPendingWork | Cada 5 min |
| checkGameIntegrity | Horaria |
| collectGameMetrics | Horaria |
| expireSessions | Horaria (no sustituye validación inmediata) |
| cleanupTechnicalData | Diaria, 05:00 propuesta |

scheduled_task_runs UNIQUE(task_code,run_key); ciclos YYYY-MM-DD, horas YYYY-MM-DDTHH, recuperación YYYY-MM-DDTHH:mm alineado a5min UTC. Estados pending/processing/completed/requires_review/skipped; skipped documenta omisión justificada, no resultado ficticio. Historial y retenciones según dominio, HTTP 7d, no borrar registros necesarios para reconciliar. Reintento administrativo y recuperación persistente de eventos ajenos a operations: T06.9/10, event_resolution_runs sustituye propuesta provisional de guardar ejecución en JSON de incidencias. No confundir estado técnico con estado de entidad. Horarios/cron/systemd definitivos T14.

## Aceptación

Pruebas: mismo ciclo dos veces, frontera -1/0/+1ms, reserva atravesando ciclo, bloqueo local por review, stock no habitual y NULL, task parcial/reinicio, ciclos omitidos con/sin acontecimientos, concurrencia REST/task, materialización histórica, caducidad bazar con pujas/compra al límite, trade replay, misión entrega y carga en nave inactiva, generación concurrente catálogo, ranking omitido y exclusión, fencing. Modelos aislados en T06.10; integración MariaDB y rendimiento pendientes.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[R01.8–9](../../consolidation/10-content-missions.md): catálogo diario objetivo5, garantía I si viable, categoría antes de alternativas, catálogo reducido incluso vacío definitivo sólo falta real de candidatos; fallo técnico rollback. Guardar durante ciclo y referencias aceptadas. No modificar 03 UTC ni precedencias.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.4](../infrastructure/04-runtime-processes.md). Un timer systemd cada minuto UTC, Persistent true y task runScheduledTasks candidata temporal/serializada, presupuesto cooperativo20s y límite externo120s; no confiar sólo en timer para exclusión/recuperación. Ocho tareas y frecuencias intactas (364 activaciones lógicas/día nominales), alta recuperación/integridad, normal reposiciones/rankings, baja métricas/sesiones/limpieza, repartir lotes sin inanición ni alterar causalidad. scheduled_task_runs, locks, leases, marcadores de ciclo, fechas y semánticas T06.8 intactos. No recuperar ciegamente cada tick omitido ni inventar métricas; reconciliar ciclos y pendientes reales. Sin nuevos estados/tablas ni código.
