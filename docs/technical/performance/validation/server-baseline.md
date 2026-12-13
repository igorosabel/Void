# Evidencia pasiva del servidor — 13/12/2026

**TDD v0.35.0 · Resultados facilitados por el usuario.** [T12.2](../02-server-resources.md). Capturas puntuales, no benchmark de ApiVoid ni prueba de capacidad. Se conservan datos técnicos agregados, sin dominios de otras aplicaciones, rutas de volumen identificativas, IP, credenciales ni datos de clientes. No se ejecutaron comandos desde ChatGPT, no se cambió configuración. OVH declarado, entorno LXC detectado; uso desarrollo y pruebas privadas5–10 usuarios, no dimensionamiento público.

## Equipo y memoria

Debian13.8/Plesk Obsidian18.0.83 declarados. AMD EPYC4244P 6-Core Processor; x86_64; lscpu CPU(s)12, online6,8, threads/core2, cores/socket6, socket1; nproc2. No afirmar dos núcleos físicos exclusivos ni cuota global. Loadavg10.87/12.14/11.67 (15/3932 tareas en captura); no atribuirlo a contenedor sin verificar ámbito. free -m: total4096, used1487, free2105, shared162, buff/cache665, available2608; Swap0. swapon no disponible, no instalar. df -h raíz30G/19G usados/12G disponibles/64%; Plesk previo30GB/11.07GB libres, redondeo/unidades; inodos23770269, usados562443, libres23207826,3%. Cuatro dispositivos visibles894.3G ROTA0, no capacidad asignada ni prueba de NVMe.

vmstat -w 1 5 (primera fila no representa un intervalo de un segundo; ámbito no confirmado):

| r | b | free KiB | cache KiB | bi | bo | us | sy | id | wa | st |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|15|0|2155400|681236|42370|7354|11|6|83|0|0|
|15|0|2156288|681234|4988|56|36|20|43|0|0|
|17|0|2156540|681234|15092|18|22|6|72|1|0|
|19|0|2156600|681234|3904|27144|49|6|45|0|0|
|14|0|2156596|681233|2512|0|33|18|49|0|0|

PSI /proc: CPU some avg10/60/300=11.46/9.81/11.78, full0; memory some/full0; io some0/0.05/0.06, full0. No extrapolar presión o ausencia de OOM a todo el contenedor. RSS agregado por grupo:

| Grupo | Procesos | RSS MiB |
|---|---:|---:|
| Plesk |5|58.52|
| MariaDB |1|393.14|
| PHP CLI |1|13.46|
| Apache |5|633.74|
| Otros |54|524.46|
| PHP-FPM |3|57.82|
| Nginx |2|78.20|

RSS cuenta páginas compartidas varias veces. MemAvailable2608/4096=63.67%, no disponible1488MiB; 768MiB incrementales dejarían1840 si resto constante. No garantía de margen futuro.

## PHP/Plesk

PHP8.6.0 CLI NTS built23/11/2026 por Plesk, Zend Engine4.6.0, Zend OPcache8.6.0. memory_limit128M, max_execution_time0, opcache.enable1, opcache.enable_cli0, opcache.memory_consumption128, interned_strings_buffer8, max_accelerated_files10000. No garantiza FPM efectivo. Pools configurados PHP8.5:31 ondemand,30 max_children10 y1 max_children2; PHP8.6:2 ondemand,1 máximo10 y1 máximo2; PHP8.3 sin resultados. Total33 y máximos314, no procesos activos. CLI Argon2id y Sodium previamente comprobados en T11, FPM pendiente.

## MariaDB

Referencia versión12.3.3 de acuerdos anteriores; el fragmento SHOW VARIABLES recibido no incluye version ni varias variables solicitadas, no completar por inferencia.

| Variable | Valor |
|---|---|
| binlog_expire_logs_seconds |864000|
| innodb_buffer_pool_size |134217728 (128MiB)|
| innodb_flush_log_at_trx_commit |1|
| innodb_log_file_size |100663296 (96MiB)|
| log_bin |OFF|
| long_query_time |10.000000|
| max_connections |151|
| max_heap_table_size |16777216 (16MiB)|

| Contador | Valor |
|---|---:|
| Created_tmp_disk_tables |6819796|
| Created_tmp_tables |7432448|
| Innodb_buffer_pool_pages_free |3061|
| Innodb_buffer_pool_pages_total |8112|
| Innodb_buffer_pool_read_requests |9056978212|
| Innodb_buffer_pool_reads |4706|
| Innodb_deadlocks |0|
| Innodb_row_lock_time |231068|
| Innodb_row_lock_waits |290|
| Max_used_connections |74|
| Questions |188283632|
| Slow_queries |0|
| Threads_connected |2|
| Threads_running |1|
| Uptime |5714130|

Cálculos: uptime/86400=66.136 días; Questions/Uptime=32.9505/s si mismos periodos sin reset; no throughput máximo. Pool páginas ocupadas5051/8112=62.27%; libres37.73%. Ratio histórico estimado hit100×(1−4706/9056978212)=99.999948%. No demuestra latencia ni capacidad futura. Máximo conexiones74/151=49.01%, diferencia77 no capacidad reservada. Espera media231068/290=796.79ms, no percentiles; cero deadlocks registrados no predice Void. Temporales en disco6819796/7432448=91.76%; resto612652; ~1.193/s si uptime comparable. Investigar consultas propias en desarrollo, no modificar heap ni pool global ahora. Slow_queries0 y long_query_time10 no prueban ausencia de consultas lentas, estado de slow_query_log no suministrado. log_bin OFF observado: revisar recuperación T14. Mantener durabilidad1.

## Cgroup v2 — alcance limitado

stat cgroup2fs, /proc/1/cgroup `0::/init.scope`. El script leyó ese grupo, no la raíz del contenedor. cpu.max `max 100000`, memory.max `max`, memory.current10399744, memory.peak30244864, memory.swap.max `max`; memory.events low/high/max/oom/oom_kill/oom_group_kill todos0. cpuset.cpus.effective no apareció.

| Campo | 18:37:01 UTC | 18:37:31 UTC |
|---|---:|---:|
| usage_usec |3913627883|3913630063|
| user_usec |2451886279|2451888042|
| system_usec |1461741603|1461742020|
| nr_periods |0|0|
| nr_throttled |0|0|
| throttled_usec |0|0|
| PSI cpu some total |2663290637|2663292994|
| PSI cpu full total |2613866656|2613869013|

PSI averages CPU0 en ambas; delta usage2180µs/30s =0.00727% de una CPU sólo para init.scope. No usar como carga del contenedor. max local no excluye límites en ancestros; OOM0 local no garantiza OOM global0. Dejar verificación de jerarquía, cuota efectiva y eventos del contenedor para T14; no solicitar más mediciones ahora (decisión usuario, alcance reducido). No pruebas artificiales de carga. No publicar información privada de infraestructura adicional; preservar sólo evidencias saneadas.
