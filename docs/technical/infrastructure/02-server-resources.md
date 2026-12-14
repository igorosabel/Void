# T14.2 — Servidor, recursos efectivos, LXC y cgroups

**Aprobado · TDD v0.45.0 · 14/12/2026.** [T14](../infrastructure.md) · [T12.2](../performance/02-server-resources.md) · [Baseline T12](../performance/validation/server-baseline.md) · [Nueva evidencia](validation/server-baseline.md) · [INF](decision-registry.md).

## Diagnóstico y límites de observación

OVH, Debian 13.8/Plesk Obsidian 18.0.83 declarados, LXC (kernel compartido), kernel 6.17.13-1-pve, cgroups v2. AMD EPYC4244P visible según T12, nproc2 y afinidad6,8 reconfirmadas. La raíz visible de cgroups presenta cpuset efectivo6,8, cpu.max `max 100000`, cpu.weight100, nr_throttled0, throttled_usec0, memory.max/high `max`, swap.max `max`. No prueba ausencia de cuotas/contención en ancestros no visibles, CPU físicas exclusivas ni capacidad garantizada. Una cuota numérica Q/P equivale a CPU agregadas, acotadas también por afinidad/cpuset y ancestros. PSI expresa tiempo de presión, no utilización CPU. Para utilización, usar deltas de cpu.stat en intervalo medido monotónico y denominador de CPU observado, indicando ámbito y limitaciones. No dividir contador acumulado por un intervalo de captura sin segundo punto. No volver a investigar hipervisor para alcance inicial ni ejecutar carga artificial. [Linux cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [PSI](https://docs.kernel.org/accounting/psi.html).

14/12/2026 14:14:17 UTC: MemTotal4096MiB, MemAvailable2546MiB (antes2608; -62), swap0 visible. memory.current raíz2059538432B (1964,13MiB), peak4295458816B (4096,47MiB); no equiparar a free ni interpretar pico como límite. system.slice1430704128B, user.slice612823040B, init.scope10244096B; lecturas no simultáneas. Raíz y system.slice `oom_kill=1`, init/user0: contador jerárquico no sumar, al menos un proceso históricamente terminado en esa jerarquía, sin fecha/causa/identidad ni asociación a Void. `oom=0` no invalida kill por OOM de otro ámbito. Baseline histórico1 de raíz visible, alertar incremento posterior confirmado, no alerta permanente por histórico; detectar reinicio/recreación/reset de contador y establecer baseline nuevo, sin inferir que bajó el número histórico de incidentes. Ninguna presión de memoria registrada en ventanas PSI de captura. Comparación anterior init.scope no demuestra evento nuevo. `systemd --version` no disponible en PATH de la sesión, no prueba ausencia de gestor; T14.4 comprobar `systemctl --version`, identidad PID1 y permisos/delegación efectivos. No instalar nada ni modificar controladores. Identificadores privados de volumen y sesión omitidos del repo público.

## Presupuestos candidatos

RAM incremental objetivo512–768MiB, no reserva ni límite físico. Sobre MemAvailable2546MiB, si resto constante, 768 adicionales dejarían1778MiB (2546−768). T12 distribución:

| Componente | MiB |
|---|---:|
| FPM + OPcache incremental | 256 |
| WS | 96 |
| Game Worker | 96 |
| MariaDB incremental | 128 |
| Tasks | 64 |
| Margen interno y auxiliares | 128 |
| Total | 768 |

Outbox integrado en WS (T14.3), contabilizar coste real junto a WS; T14.4 afinar. Medir PSS/RSS y cgroup, evitar doble conteo de páginas compartidas. PHP memory_limit128M candidato no reserva ni techo RSS. Argon2id64MiB/3/1 y dos plazas compartidas mediante flock candidatos T12.10, validar FPM/CLI y contención. Conexiones BD orientativas T12, no garantía, no cambios de pool global151 conexiones o buffer128MiB. CLI8.6.0 comprobado previamente, FPM efectivo y versión MariaDB aún no reconfirmados en captura T14. log_bin OFF observado en T12, revisar recuperación T14.9/10. No cambiar servicios ajenos.

Disco raíz nominal30GiB, 19 usados,12 disponibles redondeados,64% ocupado, inodos3%. Objetivo incremental2GiB, incluye DB, recursos/builds/vendor, logs, temporales, versiones previas y margen de despliegue. No cuota impuesta. No inferir porcentaje libre exacto de cifras df -h redondeadas, medir bytes y porcentaje según df. No borrar automáticamente datos al superar umbral.

## Control y observación

Estudiar `void.slice` en systemd para CLI WS (Outbox integrado), Game Worker y tareas pertinentes, no asumir permisos/controladores delegados. CPUWeight, CPUQuota, MemoryHigh, MemoryMax, TasksMax y accounting candidatos; medir antes de límites estrictos. No incluye por defecto MariaDB/Nginx/FPM Plesk compartidos; medir incrementalmente. No reinicios, cambios de modo ni sanciones por umbral aislado. Ventanas, recuperación, alertas T14.7/8.

| Indicador | Advertencia | Intervención / crítico |
|---|---|---|
| MemAvailable | <1024MiB | <512MiB crítico |
| CPU sostenida del ámbito | >70% | >90% crítico |
| Disco libre | <25% | <20% intervención; <15% crítico |
| Conexiones MariaDB | >70% | >90% crítico |
| OOM | — | Incremento confirmado crítico |

Priorizar otras aplicaciones y private; no estrés host, no inferir capacidad de 5–10 jugadores. Preservar margen orientativo30% de capacidad sostenible conjunta cuando se mida (T12/T13), no fijar RPS ni SLA. Compilar Angular local o GitHub Actions, despliegue de artefactos preparados; Composer install desde lock y comprobar plataforma efectiva. Sin runner CI en OVH. No ampliar ni modificar límites globales sin evidencia y decisión.

INF-13–22 aprobadas. Sin nuevas sugerencias OFW/plugin, tablas, rutas, código o pruebas reales de capacidad.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[Diagnóstico ampliado](validation/server-baseline.md): systemd PID1/257.13, gestor running, system.slice accounting CPU/Memory/Tasks yes, MariaDB activo, PHP CLI8.6.0 NTS PCNTL/POSIX/PDO MySQL disponibles. No root ni cambio de configuración, no delegación de controladores probada. [T14.4](04-runtime-processes.md): void.slice objetivo WS+Outbox96/Worker96/Scheduler64 =256MiB CLI, total768MiB con otros componentes; no cuota ni medición. PHP desarrollo directamente en OVH, Angular local, Composer/PHPUnit bajo demanda, no pruebas intensivas concurrentes con private, no CI runner/compilación Angular habitual en servidor. Atom habitual; Remote SSH opcional con coste de memoria, no asumir que es necesario. Preservar OOM histórico y diagnóstico T12/T14.2. T14.7/8 medir recursos y alertas.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

Preservar baseline, presupuestos y OOM histórico como evidencia pasiva y criterios de pruebas. No convertir umbrales ni cgroups en monitor propio; Plesk y herramientas existentes gestionan métricas/avisos del servidor. void.slice candidato para agrupación, no sistema de recopilación. [T14.7](07-game-monitoring.md).
