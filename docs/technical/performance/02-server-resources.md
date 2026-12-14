# T12.2 — Servidor y presupuesto de recursos

**Aprobado · TDD v0.35.0.** [Índice](../performance.md) · [Baseline](validation/server-baseline.md) · [Desarrollo público](../public-development.md).

## Alcance de infraestructura

Usuario confirma servidor actual OVH/Plesk para desarrollo, primera implantación y pruebas privadas con 5–10 usuarios autorizados, comprobar funciones, textos y experiencia. Sólo si se valida y se ve potencial, plantear mejor servidor, dominio propio y apertura pública. No dimensionar ahora para escenarios de cientos de usuarios ni contratar recursos anticipadamente. Código/documentación públicos, juego privado hasta lanzamiento; conservar requisitos seguridad/privacidad también para pruebas. Landing primer hito T15 y páginas legales según T11. No cambios de configuración realizados.

## Baseline y limitaciones

AMD EPYC4244P (6 núcleos/12 hilos modelo visible), nproc2, CPU lógicas6 y8, LXC. Debian13.8 y Plesk18.0.83 declarados. 4096MiB RAM, MemAvailable2608MiB, sin swap visible, 30GiB asignados con df64% ocupado y 12GiB disponibles redondeados (11,07 según Plesk previo). Dispositivos no rotacionales, no deducir NVMe/rendimiento ni sumar discos del anfitrión. Cgroup v2 última captura /init.scope, no contenedor entero: cuota global, OOM global y uso CPU real pendientes T14; loadavg/vmstat/PSI pueden no corresponder al mismo ámbito. No concluir saturación ni ausencia de throttling global. Una captura no describe horas punta. MariaDB12.3.3 referencia previa; SHOW recibido incompleto no reconfirma versión. Resultados exactos y cálculos en baseline.

## Presupuestos candidatos

CPU: 2 lógicas visibles para modelos (cuota efectiva pendiente). Tiempo CPU REST / capacidad = RPS × CPU_ms / (2×1000); ejemplo30RPS×10ms =15% de dos CPU, no incluye MariaDB/WS/worker/otras apps. Tiempo CPU distinto de duración de petición. Margen aproximado 30% de capacidad sostenible conjunta, no límite rígido. No estrés en servidor compartido.

Memoria adicional Void objetivo inicial 512–768MiB. Sobre captura MemAvailable2608, con 768 incrementales quedarían1840 si resto constante. No reserva ni garantía de RSS. Distribución orientativa:

| Componente | MiB |
|---|---:|
| FPM + OPcache incremental | 256 |
| WS | 96 |
| Worker | 96 |
| MariaDB incremental | 128 |
| Tasks | 64 |
| Margen interno Void | 128 |
| Total | 768 |

Medir picos, PSS/RSS y memoria cgroup, no sumar RSS compartido como consumo exclusivo. memory_limit128M por proceso candidato no reserva ni techo de RSS/nativo. Mantener max_execution_time CLI0, OPcache CLI desactivado inicialmente, comprobar configuración FPM efectiva. Argon2id64MiB/3/1: 2 simultáneos candidato128MiB nominales + overhead, mecanismo compartido y prueba pendientes; no locks BD mientras hash/espera. No tocar pools ajenos.

FPM ApiVoid propio (candidato, no aplicado): pm=ondemand, pm.max_children=3, pm.process_idle_timeout=30s, pm.max_requests=500, memory_limit=128M, opcache.enable=1. Considerar dynamic sólo si tráfico sostenido medido. 33 pools observados ondemand, máximos suman314 (31×10+2×2); no simultaneidad real. OPcache compartido según instancia FPM, no 128MiB por hijo. Una instancia WS y un Game Worker. Aproximadamente6 conexiones SQL adicionales (3 FPM +1 WS +1 worker +1 task), depende de ODB y solapamientos, no límite garantizado; no PDO persistente FPM inicial. Mantener max_connections151 y buffer pool128MiB, no ajustes globales, revisar 256/512 sólo con necesidad medida. Durabilidad innodb_flush_log_at_trx_commit=1; log_bin OFF implica no recuperación PITR mediante binlogs existentes, revisar backups T14 sin cambiar sistema externo del usuario. No inferir ausencia de SQL lento por Slow_queries=0.

Disco: objetivo 2GiB iniciales para Void, revisar tamaño físico y logs/históricos/índices/recursos/deploy/temporales/backups. Mantener20% libre (~6GiB sobre30), crecimiento compartido, no asignación exclusiva. Normal >25% libre; advertencia <25%; intervención prioritaria <20%; crítico <15%; tratar fronteras conforme política de monitorización T14. Inodos3%. No eliminación automática por umbral.

| Indicador | Advertencia | Crítico |
|---|---|---|
| RAM disponible | <1GiB | <512MiB |
| CPU sostenida del entorno | >70% | >90% |
| Disco libre | <25% | <15% |
| Conexiones MariaDB | >70% | >90% |
| OOM | — | nuevo evento confirmado |

Candidatos, ventanas de observación y ámbito correcto pendientes T14. No reinicios, sanciones ni cambios de modo automáticos. Mantener 512MiB mínimo deseado disponible, no swap dentro LXC sin conocer anfitrión. Decisión: ninguna ampliación, Redis ni ajuste global inicialmente. No capacidad de jugadores demostrada; primera prueba privada de tamaño reducido, no requiere investigar ahora más el contenedor.

## Precisión T12.10 — v0.37.0

Argon2id: dos plazas compartidas candidatas mediante `flock(LOCK_EX|LOCK_NB)` sobre dos archivos estables en directorio privado del entorno, mismo host/sistema de archivos compatible, sin unlink/recrear mientras exista uso. Todos los flujos hash/verify/dummy/rehash y CLI aplicables respetan el mismo límite, no locks/transacciones SQL durante hash o espera. Liberar en finally/cerrar descriptor, salida del proceso también libera. Si ocupadas o mecanismo no disponible, fallo cerrado 503 temporal con Retry-After apropiado sin distinguir existencia de cuenta; 429 separado para cuota individual. Validar permisos de FPM y CLI, fallos y concurrencia real antes de uso, considerar una plaza si mediciones lo aconsejan. No mecanismo distribuido, ni garantía de tercer FPM libre. [T12.10](10-validation-closure.md). Cgroups efectivos siguen pendientes T14.

## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](../infrastructure.md). [Evidencia ampliada](../infrastructure/validation/server-baseline.md) raíz visible cgroup2, CPU6,8, max local y throttling0, ancestros no visibles, MemAvailable2546MiB, oom_kill1 histórico jerárquico raíz/system.slice. No nuevo OOM demostrado respecto a T12 (ámbito distinto). Mantener baseline T12 y presupuestos512–768MiB/2GiB; margen hipotético1778MiB tras768. Desarrollo local y una instalación private; Outbox integrado WS; void.slice candidato. FPM efectivo, MariaDB y permisos systemd pendientes, no carga ni cambios globales.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

T14.7 delega monitorización de host en Plesk/herramientas existentes. Baseline, objetivos, umbrales orientativos y límites de observación se mantienen como referencia de diagnóstico y pruebas; no colector nuevo ni gráficas host en VoidAdmin. [T14.7](../infrastructure/07-game-monitoring.md).
