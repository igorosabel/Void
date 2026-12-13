# T06.1 — Reloj, precisión temporal y vencimientos

**Aprobado · TDD v0.17.0.** [Índice T06](../action-engine.md) · [Tiempo y navegación](../../time-actions-navigation.md) · [Fórmulas](../calculation-rules.md)

## Reloj autoritativo

- Juego en tiempo real, acontecimientos programados. No actualizaciones periódicas del progreso por personaje. Persistir contrato, inicio, vencimiento y siguiente ejecución; el cliente representa progreso, el servidor confirma resultados.
- `ClockInterface`, `SystemClock`, `TestClock` sustituible por DI, común a REST, WS, worker y tasks. Fuente producción: reloj UTC del Debian sincronizado. PHP y sesiones MariaDB en UTC. No usar fecha del cliente ni servicio de hora externo como autoridad.
- MariaDB DATETIME(3), PHP DateTimeImmutable UTC, duraciones internas enteras ms, REST/WS ISO 8601 UTC con tres decimales (ej. 2026-12-11T12:00:00.125Z). Truncar reloj de mayor precisión al ms inferior. No timestamps de 32 bits. Presentación local solo UI.
- `hrtime()` para medición de duración técnica/esperas/presupuestos; no persistir reloj monotónico como fecha UTC ni comparar sus valores entre procesos/reinicios. Angular usa referencia de servidor y `performance.now()` para estimar progreso; resincronizar al iniciar, reconectar, actualización relevante o deriva. Compensación latencia/pestañas suspendidas T07/T08.

## Campos y semántica

| Campo | Significado |
|---|---|
| started_at | Inicio efectivo del contrato |
| scheduled_end_at | Fin previsto (NULL cuando no se conozca de antemano) |
| next_run_at | Próxima ejecución necesaria, incluye espera técnica |
| completed_at | Finalización efectiva satisfactoria técnicamente |
| cancelled_at | Cancelación efectiva |
| resolved_at | Instante real registrado por el resolutor al resolver definitivamente, no fecha causal ni garantía de medición exacta de COMMIT |
| claim_expires_at | Caducidad técnica de reclamación |

Ejemplo viaje 45s, iniciado 12:00:00.000, vencido 12:00:45.000, confirmado a 12:00:47.000: completed_at 12:00:45.000, resolved_at 12:00:47.000. El cliente no puede usar el resultado antes de confirmarse. Un paso intermedio tiene fecha efectiva propia; su persistencia/derivación en combate se cerrará en T06.7. `next_run_at` de reintento no cambia la fecha efectiva.

Vencida cuando now >= fecha efectiva de vencimiento. Cancelación voluntaria únicamente si instante autoritativo < vencimiento y acción elegible; empate gana finalización. Reintento tardío no reabre cancelación. Antes de contratar/cancelar: validar formato, adquirir locks, tomar instante UTC, comprobar/reconciliar antecedentes, revalidar y calcular usando una sola referencia coherente. Si se sueltan locks o se reconcilia en otra transacción, volver a tomar referencia. No fijar instante de contratación antes de una espera por locks.

## Duración

`duration_ms = ceil(duration_seconds * 1000)`; mínimo técnico 1000 ms para acciones temporales. Acciones instantáneas permanecen instantáneas; límites específicos más restrictivos prevalecen. Redondear una sola vez, usar aritmética escalada/racional cuando corresponda, evitar errores de coma flotante (precisión exacta de distancias DOUBLE y tolerancias pendientes). 12,3456 s → 12346 ms; 0,0004 s → 1 ms antes de mínimo, 1000 ms si acción temporal. Posición de origen/destino calculada al mismo instante de partida. Viaje conserva duración/coste pactados, llegada al destino móvil según reglas de T05.

## Worker, reconciliación y cliente

5 s polling desarrollo no cuantiza duraciones ni garantiza límite de retraso. Vencimiento 7,2 s y consulta a 10 s implica retraso de detección 2,8 s ideal, no demora de juego. REST puede resolver antecedentes mediante el mismo resolutor y confirmar esos efectos en transacción independiente de la petición nueva; sin saltar dependencias ni crear cola. Cliente al llegar a cero muestra «Finalizando…», estado derivado, espera confirmación WS/REST; nunca concede carga o ubicación por sí mismo.

## Ciclos y anomalías

Ciclo diario = fechaUTC(now - 3 horas), reset a 03:00:00.000 UTC; antes sigue ciclo anterior. No horario de verano. T06.8 define recuperación y reservas. Ajustes pequeños del reloj no reescriben contratos; comparar reloj UTC con monotónico, monitorizar sincronización. Anomalía grave: suspender admisión/resolución sensibles hasta verificar; umbrales y recuperación T06.9/T14. No reloj virtual que congele el universo.

## Pruebas previstas

TestClock: avanzar 44999 ms de una acción 45 s, no vencida; +1 ms, vencida; resolver una vez y repetir, sin duplicados. Probar cancelación -1/0/+1 ms, ciclos a 02:59:59.999 y 03:00:00.000, UTC, duraciones fraccionales, salto de reloj, retraso worker y reinicio. No pruebas MariaDB ejecutadas en este apartado.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](../../consolidation/03-navigation-recovery.md) concreta cuantización de distancias/prestaciones9, ceil ms mín1000, ceil combustible micro mín1. Mantiene reloj y causalidad T06.1; precisión trigonométrica y edición futura >9 decimales a validar. No cambio de fecha/estado.
