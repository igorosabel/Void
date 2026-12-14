# T14.4 — Procesos permanentes, systemd y tareas periódicas

**Aprobado · TDD v0.46.0 · 14/12/2026.** [T14](../infrastructure.md) · [T06.3](../action-engine/03-game-worker.md) · [T06.8](../action-engine/08-daily-cycles.md) · [T06.9](../action-engine/09-maintenance-recovery.md) · [T12.6](../performance/06-game-worker-performance.md) · [T12.7](../performance/07-websocket-performance.md) · [Diagnóstico](validation/server-baseline.md). Diseño no instalación ni pruebas reales.

## Topología y evidencia

Dos procesos PHP CLI permanentes inicialmente: `startWebsocketServer` (consumidor Outbox integrado por temporizador propio) y `startGameWorker` (secuencial). FPM REST y tareas independientes, MariaDB autoritativa. Sin daemon Outbox adicional, Redis, broker, cron cada pocos segundos, Supervisor, screen/tmux/nohup obligatorios ni Node servidor. No un proceso por jugador. Compartir servicios OFW, nunca memoria de procesos ni duplicar lógica de dominio. Task OFW candidata `runScheduledTasks` temporal.

Diagnóstico pasivo facilitado por usuario: PID1 systemd, systemctl /usr/bin/systemctl, systemd 257.13-1~deb13u1 (257), manager running, mariadb.service loaded/active/running; system.slice con CPUAccounting/MemoryAccounting/TasksAccounting yes; PHP CLI8.6.0 NTS y pcntl/pdo_mysql/posix disponibles. No prueba permisos administrativos, creación de unidades, delegación efectiva de controladores, FPM ni readiness de ApiVoid. Usuario puede administrar root cuando corresponda; no hace falta más diagnóstico ahora. Ver evidencia saneada. No cambiar servicios ajenos.

| Unidad candidata | Función |
|---|---|
| void.slice | Recursos de procesos propios CLI |
| void-runtime.target | Agrupar ciclo de vida |
| void-websocket.service | WS y Outbox |
| void-game-worker.service | Worker |
| void-scheduler.service | Task planificadora temporal |
| void-scheduler.timer | Activación de calendario |

`PartOf=void-runtime.target` en servicios y timer para propagar stop/restart; `WantedBy=void-runtime.target` o Wants equivalente para arranque, habilitar target en arranque normal (p.ej. multi-user.target). Verificar grafo/orden y que parada del target no deje timer ni task activos. No dependencia de ciclo de vida que reinicie otros sitios, MariaDB, Nginx o FPM global. `After=network.target mariadb.service` orden, no prueba de disponibilidad. Target no es barrera REST ni modo de juego. Slice accounting CPU/Memory/Tasks; no MemoryMax/CPUQuota/MemoryHigh estrictos inicialmente. No confundir memoria medida en slice con todo Void; FPM/MariaDB/Nginx compartidos aparte. [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) · [systemd.unit](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html) · [systemd.resource-control](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html).

## Unidades permanentes candidatas

```ini
[Unit]
Description=Void Universe Game Worker
After=network.target mariadb.service
PartOf=void-runtime.target
StartLimitIntervalSec=300
StartLimitBurst=5

[Service]
Type=exec
User=osumi
Group=<grupo efectivo Plesk a verificar>
WorkingDirectory=/var/www/vhosts/osumi.es/apivoid.osumi.es
ExecStart=/opt/plesk/php/8.6/bin/php /var/www/vhosts/osumi.es/apivoid.osumi.es/of startGameWorker
Restart=on-failure
RestartSec=5s
TimeoutStartSec=30s
TimeoutStopSec=60s
KillSignal=SIGTERM
KillMode=control-group
Slice=void.slice
UMask=0027
NoNewPrivileges=true
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=void-runtime.target
```

Ilustración no instalable literalmente (grupo, selección de perfil y rutas de CLI a verificar). Usuario `osumi` es cuenta de desarrollo indicada por usuario; identidad runtime efectiva y limitación de permisos T14.5/6. Para WS cambiar descripción/entrada a startWebsocketServer. Binario PHP explícito, no PATH ambiguo, proceso foreground sin doble daemon. `Type=exec` verifica exec, no inicialización de aplicación; TimeoutStartSec no impone un timeout de readiness del bootstrap en este tipo. Alive/ready/healthy diferenciados. No WatchdogSec/Type=notify inicial ni dependencia adicional. `Restart=on-failure` exige salida no cero en fallo fatal; verificar propagación OFW; señal/parada deliberada sin auto restart. 5 arranques en ventana300s, 5s de espera, no garantizar nuevo intento automático al expirar ventana; alertar fallos persistentes. Config inválida/esquema incompatible rechazan arranque; recuperación operador tras corregir, no bucle infinito. OOM: investigar y recuperación supervisada, no atribuir automáticamente a Void. DB temporalmente caída: suspender trabajo dependiente y backoff interno 1/2/4/8/16/30s+jitter, no consumir reintentos de dominio masivamente, WS mediante timers no sleep. No reinicios por métrica aislada ni reinicio diario rutinario.

## Arranque, vigencia y parada

Perfil explícito completo antes de OCore, comprobar BD efectiva, esquema, reloj y barreras persistentes; fallo seguro sin fallback. UUID nuevo por ejecución (PID no identidad), service_instances heartbeat15s/60s; no sustituye lease30s/renovación10s, fencing, autorización, progreso o readiness. WS registra cinco acciones, validadores, hooks, suscripciones, temporizadores y bind loopback; Outbox integrado con addPeriodicTimer; conservar T07/T11/T12/T13. Game Worker recupera reclamaciones y commits inciertos mediante resolutores comunes; nunca ejecutar prematuramente, no restaurar timers de memoria.

| Perfil | Polling máximo worker | Polling Outbox |
|---|---:|---:|
| development | 5000ms | 5000ms |
| private | 1000ms | 250ms |
| benchmark experimental | 250ms | 100ms |

Worker adaptativo, lote100/1000ms, refresh250ms candidato, prioridades6/3/1; Outbox100 candidatos/25ms cooperativos, prioridades4/4/2. Claim individual y causalidad. Presupuestos no interrumpen I/O ni garantizan latencia. Mantener todos los parámetros de integridad, expiración y backoff T06/T07/T12. No cambio de turnos/fechas efectivas.

SIGTERM: handler worker marca solicitud, no SQL ni transacción desde señal; dejar de reclamar, concluir/revertir unidad en punto seguro, resolver commit incierto cuando viable, liberar recursos propios, registrar finalización y cerrar DB. Si no concluye antes del timeout candidato60s, systemd puede terminar forzosamente; `finally` no garantizado. Recuperación persistente con leases, fencing, transacciones, verificación de efectos y commits inciertos, no duplicar ni borrar claims indiscriminadamente. WS coordinar un único propietario del manejo de señales con plugin, detener admisiones/nuevos claims, concluir destino actual si viable, usar `OWebsocket::stop(): bool` documentado, cerrar y reconciliar presencia de instancia, liberar recursos. No vaciar Outbox entero, aceptación transporte no ACK, mantener políticas T13.6 y resync. Comprobar si el orden deseado de hooks/señales es realizable con API publicada antes de implementar; no afirmar integración probada. [API plugin 2.1.0](https://github.com/osumionline/plugin-websocket/blob/v2.1.0/docs/api.md).

Modo normal/readonly/maintenance T06.9: operaciones ya contratadas continúan con ejecutores activos; parada técnica distinta, barrera para todos los accesos incompatibles (incluido FPM) y no congelar tiempo. VoidAdmin no shell, systemctl ni restart arbitrario. Reinicio Debian activa servicios habilitados, valida configuración/DB/esquema/reloj y barreras, recupera estado; no forzar modo normal ni eliminar suspensiones/restauración pendiente. Reapertura explícita tras migración/restauración según T14.6/10.

## Tareas periódicas

| Task OFW candidata | Frecuencia UTC | Prioridad operativa |
|---|---|---|
| resetNaturalResources | 03:00 diaria | Normal |
| resetCommercialStocks | 03:00 diaria | Normal |
| generateLeaderboards | 03:00 diaria | Normal |
| recoverPendingWork | Cada 5 min | Alta |
| checkGameIntegrity | Horaria | Alta |
| collectGameMetrics | Horaria | Baja |
| expireSessions | Horaria | Baja |
| cleanupTechnicalData | 05:00 diaria | Baja |

364 activaciones lógicas nominales/día (288+72+3+1), no procesos simultáneos ni garantía de filas. Ciclo común fechaUTC(t−3h), sin DST; no cambiar frontera, retenciones, semántica, prioridad del worker ni autenticación inmediata. Scheduler un timer y una task OFW, no daemon adicional. Registro cerrado y `scheduled_task_runs` ya existente UNIQUE(task_code,run_key); ciclos YYYY-MM-DD, horas YYYY-MM-DDTHH, recuperación alineada5min UTC. Conservar estados, lease30s/renovación10s, fencing, exclusión nominal antes de locks de negocio, páginas100/una transacción por entidad y marcadores T06.8. No nuevo registro ni retry independiente. Un scheduler ordinario a la vez, presupuesto cooperativo20s, límite externo candidato120s, memory_limit128M/RSS64MiB objetivo; task oneshot con TimeoutStartSec=120s candidato, parada controlada, no cortar transacción arbitrariamente. Comprobar presupuesto entre unidades seguras; continuar pendientes en siguientes activaciones sin marcar completed incorrectamente. Repartir oportunidades y evitar inanición, respetar dependencias. Exclusión real protege también invocaciones CLI manuales, no confiar solo en timer. No ejecutar dos perfiles sobre mismos datos. Prioridad baja de expireSessions no autoriza sesión caducada.

```ini
[Unit]
Description=Void Universe Scheduled Tasks Timer
PartOf=void-runtime.target
[Timer]
OnCalendar=*-*-* *:*:00 UTC
AccuracySec=1s
Persistent=true
Unit=void-scheduler.service
[Install]
WantedBy=void-runtime.target
```

[systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html). Timer no inicia de nuevo servicio todavía activo; Persistent recupera una activación de calendario omitida, no todos los ciclos. Cada minuto consultar pendientes persistentes; no crear 1440 registros de trabajo sólo por activación. Recuperación de tareas omitidas: reposiciones respetan fronteras, dependencias, reservas y acontecimientos (sólo agrupar ciclos si T06.8 lo permite); rankings instantánea ciclo actual con generated_at real; integridad/recuperación/sesiones/limpieza examinan estado actual y políticas; métricas ausentes no son cero ni se fabrican. skipped sólo omisión justificada, historial y límites según T06.8. Ejemplo parada02:50–06:20 UTC, reposición03:00 a10000 y extracción30 efectiva03:01 ->9970 restantes, entrega30; no alterar hora efectiva. No ejecutar 42 recuperaciones ciegas por 210min de caída. Reconciliación causal prioritaria.

## Recursos, local y pendientes

Presupuesto incremental total512–768MiB: FPM+OPcache256, WS+Outbox96, worker96, MariaDB128, scheduler64, margen128; CLI slice objetivo agregado256MiB no cuota, no reserva. memory_limit128M, cachés explícitas32MiB candidatos en permanentes, muestreo memoria60s, distinguir PHP heap/RSS/PSS, descriptores/suscripciones, no reinicio preventivo diario. Desarrollo Angular local y PHP remoto en Plesk (rectificación T14.5/6); motores/tests no dependen de systemd ni PCNTL en Windows, integración señales Linux donde proceda. No imponer editor. Verificar inicio/fallo config, DB caída, SIGTERM, kill/commit incierto, restart WS/worker, límite arranques, scheduler solapamiento/recuperación, boot y restore bloqueado, métricas T14.7/8; no nuevos IDs T13/PERF. INF-39–52 aprobadas. Sin código ni DDL, nuevas sugerencias OFW/plugin o pruebas reales.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

Seis unidades candidatas intactas. Sin monitor Python ni dos unidades nuevas; no obligación de muestreo continuo de host. Medición memoria/recursos cuando se justifique en pruebas/diagnóstico, supervisión systemd acordada. OLog app y journald ejecución, no duplicación; alertas infraestructura existentes. [T14.7](07-game-monitoring.md) · [T14.8](08-logging-mail-alerts.md).
