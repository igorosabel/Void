# T14.12 — Procedimientos operativos, validación conjunta y cierre

**Aprobado · TDD v0.48.0 · 14/12/2026. T14 cerrado 12/12 (T14.9 delegado); T01–14 cerrados 14/15 (93,3 %).** [T14](../infrastructure.md) · [INF](decision-registry.md) · [T13.12](../testing/12-joint-validation-closure.md) · [TDD](../../technical-design.md) · [Continuidad](../../continuity.md). Diseño cerrado, no aceptación de producto.

## Arquitectura definitiva para primera implantación

| Elemento | Decisión |
|---|---|
| Frontend | Angular local VSCode, ng serve, Node26.15.0, GitHub Actions para publicación |
| Backend | Una instalación inicialmente, PHP/OFW editado Atom/SFTP, usuario osumi, Git en `/var/www/vhosts/osumi.es/apivoid.osumi.es` |
| Dominios | void.osumi.es landing, void-dev.osumi.es private, apivoid.osumi.es REST/WSS, voidadmin.osumi.es admin, voidui.osumi.dev showcase |
| Servidor | OVH Debian/Plesk/Nginx, MariaDB existente, FPM8.6 candidato |
| Runtime | Dos procesos CLI permanentes (WS+Outbox y Game Worker), scheduler oneshot/timer |
| Unidades propias | Seis candidatas: void.slice, void-runtime.target, void-websocket.service, void-game-worker.service, void-scheduler.service, void-scheduler.timer |
| Monitorización | Plesk servidor; VoidAdmin únicamente juego; OLog y systemd/journald |
| Backups | Proveedor diarios/semanales, sin gestión propia ni garantía verificada |
| Correo | Una cuenta Gmail para SMTP y contacto (privacidad incluida) hasta producción; dirección por confirmar |

No segunda instalación ni apivoid-dev obligatorio, no releases/current PHP obligatorios ni nuevos usuarios obligatorios durante desarrollo; aislamiento efectivo y riesgo UID compartido por verificar antes de private. Mantener cinco perfiles, barreras destructivas, separación estado/secretos, acceso privado doble capa, docroot public, CORS/cookies exactos. Local HTTPS candidato T14.5, no bajar seguridad. No microservicios/Kubernetes/Docker obligatorio/Redis/broker/Node permanente/monitor Python/Prometheus/Grafana/gestor backup/cola correo/telemetría/shell admin/escalado automático. Añadir infraestructura sólo con necesidad demostrada. Dominio y alojamiento de producción por decidir, no fecha ni capacidad prometida.

## Procedimientos y evidencia

Desarrollo backend Atom/SFTP/Git/Composer; publicación frontend GitHub Actions tras validación; CLI propios systemd, migraciones OFW/SQL, diagnóstico servidor Plesk, juego VoidAdmin, restauración técnica proveedor y recuperación CLI ApiVoid, incidentes según T14.11. Documentar comandos reales conforme se implementen, no scripts operativos ficticios.

Evidencia pasiva T11/T12/T14: Debian13.8/Plesk18.0.83 declarados, LXC, dos CPU lógicas accesibles (no exclusivas ni cuota garantizada), RAM visible4096MiB, disco30G redondeado, PHP CLI8.6.0, Argon2id/Sodium CLI, PCNTL/POSIX/PDO MySQL, systemd257.13 PID1 running, MariaDB activo, dominios creados y backups diarios/semanales confirmados por usuario. No inferir FPM, DNS/TLS, permisos, capacidad, restore ni configuración activa del juego. Presupuesto incremental512–768MiB (256 FPM/OPcache,96 WS/Outbox,96 Worker,128 DB,64 tareas,128 margen=768),2GiB disco, candidatos no límites ni reservas. Diagnósticos pasivos preservados, no monitor redundante. No más diagnóstico general previo a implementación.

## Checklist operativo por hito

| Hito T13.12 | Validaciones pertinentes pendientes |
|---|---|
| A0 landing | GitHub Actions/publicación, HTTPS, rutas directas /terms y /privacy, assets, sin API/DB/WS/SW jugable, contacto real e información legal aplicable |
| A1 vertical | Docroot, PHP-FPM/extensiones, OConfig estricto, MariaDB permisos/migraciones/fixtures, WS proxy/Origin/puerto, cookies/CORS/MFA, arranque/parada/recuperación, scheduler, contratos, integridad y compatibilidad. [T15.7](../implementation/07-a1-first-playable.md): cuentas sintéticas, sin SMTP real; correo real y ciclo completo antes de usuarios reales/A2. |
| A2 private5–10 | Controles de seguridad/privacidad efectivos, registro restringido, evidencia independiente de decisiones irreversibles antes de cuentas reales, recuperación aislada, rollback, correo real controlado, capacidad y margen medidos sin perjudicar otros sitios |
| A3 lanzamiento | Decisión expresa, alojamiento/dominio/proveedor SMTP definitivos, revisión legal, cinco puertas T11 superadas, capacidad real y margen; restauración/seguridad operativa y estabilidad verificadas |

Las comprobaciones son referencias a T11/T12/T13/T14, no nuevos escenarios ni pruebas ejecutadas. Plesk y proveedor se conservan; no convertir revisión de recuperación en nuevo sistema de backups. A0 no depende de bibliotecas auxiliares ni del backend, no iniciar antes de T15 aprobado. No aprobar gate por compilación, fixture, CLI o diagnóstico pasivo.

## Transferencia a T15

Plan incremental de proyectos y dependencias, orden FK/DDL/índices/locks/identidades de efecto, primera vertical y pruebas, aceptación versionada términos, gramáticas AAD/RNG, liquidación física de compromisos cierre, soporte/identidad/consistencia registro independiente T14.10 antes de cuentas reales, conversión exacta cuotas/reloj, integración SMTP (cinco sugerencias en documento separado), prueba rotación OLog, permisos/OPcache/CI/systemd/TLS/CORS y privacidad. Conservar pendientes GDD/R01 y T05–T13, no declararlos resueltos por cierre documental. OFW9→10 sin reescritura anticipada, migraciones OFW separadas de SQL del juego. No añadir infraestructura sin justificación.

130 INF, 18 OFW, 5 WS (4 publicadas,1 aplazada),5 SMTP pendientes, comprobación OLog no nueva sugerencia formal. 213 tablas/2186 columnas/378 REST (210 juego,168 admin),119 cálculos,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC, cinco puertas0/5. GDD0.33.4, R01 9/9, fase C388/388, TDD0.48.0. No cambio de esquema, API, reglas, dependencias instaladas ni servidor. INF-123–130 aprobadas. Siguiente T15; único bloque técnico pendiente. Usuario aplica documentación y commits.

## Checkpoint v0.51.0 — T15.7–9 (14/12/2026)

[T15.9](../implementation/09-administration-operations.md) asigna operación y diagnóstico desde A1, dos procesos permanentes y scheduler oneshot/timer, OLog concurrencia antes de uso simultáneo, Plesk servidor y VoidAdmin juego. No nuevo backup, monitor, daemon ni cola. Gmail pendiente, SMTP-S01–05 antes del flujo real. Recuperación independiente y barreras T14.10 verificadas antes de usuarios reales, no reapertura automática. 214 tablas/2195 columnas/379 REST globales tras T15.4; 130 INF intactas. A2/A3 pendientes T15.10–11, no pruebas reales ejecutadas.

## Cierre T15 v0.52.0

[A2](../implementation/10-a2-private-testing.md) y [A3](../implementation/11-a3-public-launch.md) aprobados como plan, no implantados. A2 1–2/5/10 participantes, barreras dobles, lista privada de correos, SMTP real, restore seguro y evidencia independiente antes de cuentas reales, capacidad/margen medidos. A3 decisión futura, preferencia nuevo universo público y Osumi privado continuo, separación efectiva y sin reset automático, cinco puertas verificadas antes de abrir. 130 INF intactas; proveedor backups existente, sin nuevo sistema. [Registro de pendientes](../../implementation/pending.md) y [cierre](../implementation/12-final-audit-roadmap.md), siguiente A0.1. No evidencia física nueva.
