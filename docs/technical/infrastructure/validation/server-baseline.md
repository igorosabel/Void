# Evidencia pasiva del servidor — 14/12/2026

**TDD v0.45.0 · T14.2 · Resultados facilitados por el usuario.** [T14.2](../02-server-resources.md) · [Baseline histórico T12](../../performance/validation/server-baseline.md). Captura 2026-12-14 14:14:17 UTC (15:14:17 CET). No benchmark, no carga artificial, no configuración modificada ni ejecución de comandos desde ChatGPT. Se omiten identificadores del volumen, usuario y sesión, otros datos privados. No se repite información de otras aplicaciones.

## Sistema y ámbito

Kernel 6.17.13-1-pve; systemd-detect-virt=lxc; `systemd --version` no disponible en PATH de la sesión, pendiente systemctl/PID1/permisos. nproc2; Cpus_allowed_list6,8. findmnt: TARGET `/sys/fs/cgroup`, FSTYPE cgroup2, FSROOT `/`. PID1 `0::/init.scope`, proceso de diagnóstico en descendiente de `user.slice` (ruta concreta omitida). Raíz visible no necesariamente raíz del anfitrión; no inferir ausencia de límites superiores. Debian13.8/Plesk18.0.83, PHP8.6.0 CLI y MariaDB12.3.3 de referencia T12, no revalidados aquí.

| Campo | Raíz visible | init.scope | system.slice | user.slice |
|---|---|---|---|---|
| cgroup.controllers | cpuset cpu io memory hugetlb pids rdma misc dmem | cpu io memory pids | cpu io memory pids | cpu io memory pids |
| cgroup.subtree_control | cpu io memory pids | vacío | memory pids | cpu memory pids |
| cpu.max | max 100000 | max 100000 | max 100000 | max 100000 |
| cpu.weight | 100 | 100 | 100 | 100 |
| cpuset.cpus.effective | 6,8 | no disponible | no disponible | no disponible |
| memory.max | max | max | max | max |
| memory.high | max | max | max | max |
| memory.current (B) | 2059538432 | 10244096 | 1430704128 | 612823040 |
| memory.peak (B) | 4295458816 | 30244864 | 4245291008 | 2393890816 |
| memory.swap.max | max | max | max | max |
| pids.max | max | 76428 | max | max |
| pids.current | 354 | 1 | 304 | 42 |

`memory.events`: low/high/max/oom/oom_group_kill=0 en los cuatro ámbitos; oom_kill=1 raíz y system.slice, 0 init.scope y user.slice. Contadores jerárquicos, no sumar; no conocemos cuándo, causa ni proceso terminado. No atribuir a Void ni a intervalo entre T12/T14. Baseline1 para observar incrementos posteriores; considerar resets/recreación. No afirmar que oom=0 implica ausencia de OOM de otro ámbito. `memory.peak` no es límite y puede incluir cachés y otras categorías. Lecturas secuenciales; no sumar picos ni asumir simultaneidad de current.

## CPU y PSI

| cpu.stat | Raíz visible | system.slice |
|---|---:|---:|
| usage_usec | 945145085800 | 848244406327 |
| user_usec | 637361174035 | 548705997955 |
| system_usec | 307783911764 | 299538408371 |
| nice_usec | 2041036000 | 2006727000 |
| core_sched.force_idle_usec | 0 | 0 |
| nr_periods | 0 | 0 |
| nr_throttled | 0 | 0 |
| throttled_usec | 0 | 0 |
| nr_bursts | 0 | 0 |
| burst_usec | 0 | 0 |

PSI (% de tiempo en ventanas, total en µs):

| Ámbito/recurso | Clase | avg10 | avg60 | avg300 | total |
|---|---|---:|---:|---:|---:|---:|
| raíz CPU | some | 3.03 | 4.02 | 3.18 | 185727717131 |
| raíz CPU | full | 2.08 | 3.47 | 2.71 | 92002871190 |
| raíz memoria | some | 0.00 | 0.00 | 0.00 | 950386179 |
| raíz memoria | full | 0.00 | 0.00 | 0.00 | 839820389 |
| raíz I/O | some | 0.12 | 0.09 | 0.03 | 10335515932 |
| raíz I/O | full | 0.00 | 0.05 | 0.02 | 9255957521 |
| system.slice CPU | some | 2.79 | 3.85 | 3.02 | 172504577247 |
| system.slice CPU | full | 2.17 | 3.47 | 2.69 | 90981189204 |
| system.slice memoria | some | 0.00 | 0.00 | 0.00 | 910915775 |
| system.slice memoria | full | 0.00 | 0.00 | 0.00 | 748690620 |
| system.slice I/O | some | 0.00 | 0.07 | 0.03 | 9852301513 |
| system.slice I/O | full | 0.00 | 0.07 | 0.03 | 8893846845 |

PSI no utilización CPU. Contadores acumulados, sin delta temporal global; no comparar con init.scope anterior para calcular carga. No throttling local registrado; restricciones ancestros no visibles pendientes/limitación documentada.

## Memoria y disco

`free -m`: total4096, used1549, free2132, shared162, buff/cache576, available2546; swap0/0/0. Cifras MiB, redondeadas independientemente. MemAvailable vs total: 62,16%; diferencia T12 −62MiB, no tendencia. 4096−2546=1550MiB no disponibles según estimación, no necesariamente used. Raíz cgroup current=1964,12890625MiB y peak=4096,46875MiB; system.slice current1364,42578125MiB, user.slice584,43359375MiB, init.scope9,76953125MiB, diferencia aritmética5,5MiB (no categoría estable por lecturas secuenciales). Presupuesto adicional768MiB deja1778MiB si resto constante, no garantía.

`df -h /`: 30G, usados19G, disponibles12G, 64% ocupado. `df -i /`: inodos23683388, usados563063, libres23120325, 3% ocupado. Identificador de volumen omitido. Cifras df -h redondeadas, no calcular porcentaje exacto ni inferir velocidad/tipo de disco. Objetivo2GiB incremental, no reserva.

## Conclusión

Diagnóstico inicial suficiente para objetivo de desarrollo local y pruebas privadas en OVH. No capacidad demostrada, no SLA, no cambios de infraestructura ni pruebas masivas. FPM efectivo, MariaDB versión/estado efectivo, permisos systemd y límites superiores no verificados. Conservar evidencia T12, no sustituir sus datos históricos. Monitorizar deltas y ámbitos correctos T14.7/8, revisar OOM confirmado. No publicar salida cruda con identificadores del host.

## Evidencia adicional T14.4 — v0.46.0 (14/12/2026)

Diagnóstico pasivo ejecutado por el usuario, hora exacta no facilitada; no mezclar con timestamp de T14.2. No comandos root solicitados ni cambios. PID1 `systemd`; `command -v systemctl` = `/usr/bin/systemctl`; `systemd 257 (257.13-1~deb13u1)`; `systemctl is-system-running` = running; Version=257.13-1~deb13u1, SystemState=running. `mariadb.service`: LoadState=loaded, ActiveState=active, SubState=running. `system.slice`: ControlGroup=/system.slice, CPUAccounting=yes, MemoryAccounting=yes, TasksAccounting=yes. `/opt/plesk/php/8.6/bin/php`: PHP8.6.0 CLI NTS (built Nov23 2026 12:40:52); módulos pcntl, pdo_mysql, posix. Resultado confirma gestor activo y capacidades CLI, no creación de unidades, permisos de root/delegación efectiva, versión MariaDB, readiness, FPM ni capacidad de Void. Error anterior de comando systemd no significaba ausencia de gestor. Usuario indica disponibilidad de acceso root cuando necesario, sin utilizarlo ahora. [T14.4](../04-runtime-processes.md). No repetir diagnóstico hipervisor. Conservar evidencia OOM histórico y ámbito raíz de T14.2.
