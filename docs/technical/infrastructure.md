# T14 — Infraestructura, despliegue y monitorización

**TDD v0.45.0 · 14/12/2026 · T14.1–3 aprobados (3/12, 25 %).** T01–T13 cerrados como diseño (13/15, 86,7 %); siguiente T14.4. [TDD](../technical-design.md) · [Continuidad](../continuity.md) · [T11](security.md) · [T12](performance.md) · [T13](testing.md).

Objetivo: operar Void Universe con seguridad, integridad, privacidad, recuperabilidad y consumo razonable, sin perjudicar las otras aplicaciones del servidor. Desarrollo local; servidor OVH/Plesk para landing y una única instalación jugable de pruebas privadas (objetivo 5–10 usuarios, capacidad no demostrada). Infraestructura y dominio público por decidir. Código y documentación públicos, juego restringido hasta lanzamiento. No implementación ni cambio de configuración del servidor en este bloque.

| Apartado | Contenido | Estado |
|---|---|---|
| T14.1 | [Arquitectura física y entornos](infrastructure/01-physical-environments.md) | Aprobado con rectificaciones del usuario |
| T14.2 | [Servidor, recursos efectivos, LXC y cgroups](infrastructure/02-server-resources.md) | Aprobado; diagnóstico pasivo |
| T14.3 | [Plesk, Nginx, PHP-FPM, dominios y HTTPS](infrastructure/03-web-services.md) | Aprobado |
| T14.4 | Procesos permanentes, systemd y tareas periódicas | Siguiente |
| T14.5 | Configuración, secretos, permisos y almacenamiento | Pendiente |
| T14.6 | Despliegues, migraciones y rollback | Pendiente |
| T14.7 | Monitorización, métricas y comprobaciones de salud | Pendiente |
| T14.8 | Logs, alertas y diagnóstico operativo | Pendiente |
| T14.9 | Copias de seguridad y conservación | Pendiente |
| T14.10 | Restauración, recuperación y reconciliación de seguridad | Pendiente |
| T14.11 | Seguridad operativa, privacidad y gestión de incidentes | Pendiente |
| T14.12 | Procedimientos operativos, validación conjunta y cierre | Pendiente |

Pausas previstas v0.45.0 (1–3), v0.46.0 (4–6), v0.47.0 (7–9), v0.48.0 (10–12); ajustables. [Registro INF-01–38](infrastructure/decision-registry.md) independiente de SEC, PERF y T13. [Baseline T12](performance/validation/server-baseline.md) y [diagnóstico ampliado T14](infrastructure/validation/server-baseline.md) son evidencias pasivas, no benchmarks.

## Checkpoint v0.45.0

GDD v0.33.4, funcional 15/15, R01 9/9, arte 388/388 (383 WebP +5 PNG), técnico 13/15, T13 12/12, T14 3/12. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 acontecimientos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). 288 escenarios T13, 105 PERF y 22 amenazas SEC independientes, sin ejecución de pruebas de las aplicaciones ni capacidad demostrada. 38 decisiones INF aprobadas como diseño (no son nuevos tests). R01 y fase C no se reabren. Sin cambios GDD, DDL, API, dependencias ni código de producción. T15 pendiente; no implementar hasta aprobarlo. Primer hito A0 landing, /terms y /privacy independientes de backend, registro y bibliotecas pendientes. Cinco puertas T11 antes de registro público, 0/5 verificadas; A2 privado requiere validación propia y restore probado.

**Aclaraciones del usuario:** desarrollo en local y subida de versiones preparadas al servidor; probadores acceden a la única instalación jugable allí. Sin sufijos `-private`, `apivoid-dev` ni `voidadmin-dev` necesarios. Juego privado `void-dev.osumi.es`, API `apivoid.osumi.es`, administración `voidadmin.osumi.es`, landing `void.osumi.es`, showcase `voidui.osumi.dev`. Usuario confirma creación de los subdominios tratados; no verificados DNS, certificados, configuración ni despliegue. Candidato de dominio público `voiduniversegame.com` indicado por el usuario, no adquirido ni elegido definitivamente. No asumir continuidad de las partidas privadas hacia v1.

**Pendientes operativos:** permisos y viabilidad systemd/cgroups, procesos WS con Outbox integrado y Game Worker, tareas, OConfig y secretos, persistencia, deploy/rollback, cambios de configuración Token Bucket y reloj, monitorización de OOM/recursos, integración con backups externos, restauración reconciliada de cierres/revocaciones/tokens consumidos, privacidad y legal. Mantener todos los pendientes previos de implementación y evidencia, sin sustituir sus fuentes.
