# T15.9 — Administración, operación e integración transversal

**Aprobado · TDD v0.51.0 · 14/12/2026.** [Plan](../implementation-plan.md) · [A1](07-a1-first-playable.md) · [Verticales](08-development-verticals.md) · [FT-01–10](06-cross-cutting-foundations.md) · [T10](../administration.md) · [168 REST admin](../admin-api.md) · [T14](../infrastructure.md). Plan incremental, no código ni pruebas efectivas.

## Principio y capacidades

Void y VoidAdmin evolucionan conjuntamente sobre ApiVoid y una autoridad MariaDB, contratos/clientes REST separados y autenticación independiente. No crear acción administrativa equivalente a toda acción del jugador, no suplantación ni CRUD arbitrario de patrimonio/tablas. Tres niveles de capacidad, no roles: 1 inspección desde dominio inicial; 2 operación/recuperación sólo con procedimiento seguro; 3 configuración/corrección sólo con invariantes y dependencias validadas. Administrador único y colaboradores con permisos aprobados T10/T11, gestión colaboradores OWNER, reauth5min según matriz T11.7, no nuevos roles. Consultas observacionales sin resolver vencimientos, auditoría de consultas sensibles, evidencia protegida. No duplicar estado, usar correlaciones y referencias existentes.

| Etapa | Capacidades admin incrementales |
|---|---|
| A0 | No requiere VoidAdmin. |
| A1 | Autenticación/MFA, dashboard, cuentas/términos/sesiones, personajes, dotación/patrimonio, ubicación, viajes, natales, operación básica, incidencias/Outbox/salud/auditoría y restricciones de acceso. |
| V01 | Sistemas/cuerpos, conocimiento, exploraciones. |
| V02 | Yacimientos, inventarios, reservas/extracciones. |
| V03 | Comerciantes, abastecimiento, créditos, recuperación, publicación de reglas/borradores. |
| V04 | Naves/componentes/equipo/hangares/reparación, ampliar editores. |
| V05 | Cartografía universal, reserva/topología/generación/versiones, Generation Lab, moderación nombres. |
| V06 | Instalaciones/bases/construcción/reservas. |
| V07 | NPC, plantillas/ofertas/misiones/recompensas. |
| V08 | Combates, resultados/pérdidas/protecciones/reputación y sanciones. |
| V09 | Encuentros Nul, dificultad/recompensas PvE. |
| V10 | Comercio directo/bazar/custodia/reservas monetarias/investigación. |
| V11 | Estadísticas, Balance Lab, logros/vestigios/rankings. |
| V12 | Moderación completa, ciclo cuenta, auditoría e integración. |

No aplazar seguridad, registro estadístico, notificación, recuperación, auditoría o control necesario de dominio hasta la última vertical. Mantener orden flexible y dependencias T15.8. No habilitar edición/recuperación si no segura, documentar alcance. Si capacidad imprescindible pendiente, P0/P1 bloquea vertical. 168 endpoints admin sin aumento, no afirmar implementados.

## A1 interfaz y acceso administrativo

Angular22 standalone, Node26.15, SCSS, tipado explícito, ngx-translate, clientes generados REST, Void UI según necesidades, tema oscuro exclusivo, logotipo SVG oficial T10, navegación lateral y componentes genéricos de librería. Módulos no disponibles ocultos; no estadísticas ficticias. Primer administrador CLI autorizado T11.5, Argon2id, TOTP obligatorio, códigos recuperación, sesiones separadas, reautenticación de acciones sensibles según T11, cuotas y AAD/custodia exactos antes del uso; sin bypass MFA development. Colaboradores y flujos completos antes de colaboradores reales. No exigir SMTP real A1 (cuentas sintéticas; ver T15.7), no simular seguridad. Ficha progresiva: cuenta/sesiones/términos, ubicación/actividad, nave/equipo/inventarios, economía/movimientos, misiones/progresión, bases, combate/reputación, moderación/historia. Enlaces jugador→operación→reservas/movimientos→incidencia/corrección/auditoría, no nuevo registro duplicado; consultas protegidas autorizadas y auditadas, no secretos/RNG/claim tokens. No permitir aceptar términos por jugador.

## Universo, catálogos y laboratorios

A1 natales, V01–02 conocimiento/yacimientos, V05 cartografía universal/nodos reservados/materialización/topología/versiones. Void Utils visual/orbital común con Void, autoridad en ApiVoid. Generation Lab V05: simular sin reservar coordenadas ni materializar universo real, sin conceder descubrimientos, datos sintéticos aislados; herramientas/ejecutores de laboratorio excluidos de producción T10/T14. Diferenciar inspección persistente, simulación y publicación.

Seeds oficiales inicialmente; desde V03 implementar borrador persistente, edición tipada, validación de candidato completo, simulación, diff, advertencias, rebase y publicación atómica con versión y auditoría según T10.6. No edición directa de valores activos, no parámetros ficticios ni publicación por seed; preservar snapshots y contratos anteriores, políticas de ciclo/nueva operación/nueva reserva, no retrocobros/resorteo. Cambios casco/escudo/depósitos/capacidad sólo con transición física segura y pruebas; maintenance no legitima cambio inseguro. Restaurar reglas históricas como nuevo borrador/nueva publicación, no cambiar puntero antiguo o revertir patrimonio. Ampliar editores a dominio cuando corresponda.

Estadísticas desde origen, paneles e instrumentación incremental. V03 emisión/retirada/transferencias, V04 patrimonio, V05 universo, V07 misiones, V08–09 combate, V10 economía multijugador, V11 presentación integrada. Cuatro familias de gráficos genéricos a Void UI cuando consumidas, no requisitos nuevos v0.1.0. Balance Lab aislado con motores reales y escenarios T13.8, no escritura universo real, no publicación automática, no bots. Datos ausentes no cero, cifras de maquetas no objetivos. No nueva plataforma de telemetría ni almacenamiento por petición.

## Operaciones, incidencias y correcciones

Monitor A1, ampliar cada tipo con filtros/estado/contrato/fechas efectiva y real, intentos y claims sin secretos, reservas y movimientos, resultado/incidencias. Consulta admin no reconcilia ni crea trabajo. Diferenciar futuro, vencido, bloqueado causalmente, processing, requires_review. Retry autorizado sólo procedimiento T10.9/T06 con mismo resolutor/fencing/identidades, conservar fechas, contrato, sorteo, historial y presupuestos; no marcar completed manualmente ni reset intentos. Reintento de trabajo/evento/tarea según su identidad y contrato, no ejecución arbitraria. Incidencias deduplicadas, revisión/motivo, reconocer no resuelve, cerrar sólo bajo condiciones; distinguir observación, recuperación legítima, compensación y reparación estructural.

Fixtures para escenarios artificiales, migración/procedimiento controlado para reparación estructural, resolutor original para efecto pendiente, corrección tipada para efecto incorrecto confirmado. No modificar saldo a mano ni reescribir ledger histórico; conservar movimiento original y añadir compensación con motivo/actor/referencias. Once correcciones T10.9 se implementan incrementalmente según dominio y garantías, preview, confirmación, autorización, step-up cuando aplicable, revisión/idempotencia y auditoría atómicas. No liberar reservas ambiguas ni alterar datos por inferencia. Si falta capacidad segura, bloquear acción y documentar, no presentar como terminada.

## Moderación y privacidad

A1 cuenta/identidad/acceso; V05 nombres universo; V08 protecciones/sanciones/abuso; V10 irregularidades económicas; V12 denuncias/evidencias/mensajería y ciclo completo. Adelantar bloqueos bilaterales y cancelaciones comercio antes de V10, no ampliar privilegios ni alterar PvP por bloqueo social. No sanción automática por IP/frecuencia/patrimonio; señal para investigar, no prueba de culpabilidad. Sin explorador general de mensajes privados; consulta evidencia con finalidad, motivo, reauth/auditoría según T11, retención y derechos. Cumplir requisitos del dominio desde que exista. Cierre cuenta/liquidación, aceptación contractual, recuperación e identidad y revisión legal antes de reales.

## Supervisión: juego frente a servidor

[T14.7](../infrastructure/07-game-monitoring.md): VoidAdmin monitoriza juego (presencia, operaciones, retrasos, incidencias, Outbox, integridad/economía, versiones y reglas); Plesk/systemd/journald y herramientas servidor monitorizan CPU/RAM/disco/Nginx/PHP-FPM/procesos/certificados. No shell, reinicios/despliegues desde admin, monitor Python, Prometheus/Grafana, visor general logs, alertas externas/push, telemetría remota ni daemon nuevo. Si API/DB inaccesible, diagnóstico juego no disponible, no inferir caída de todos servicios. `service_instances` desde A1, distinguir alive/ready/healthy y progreso, heartbeat no lease ni prueba de salud. Sin trabajo vencido no implica fallo; medir retraso efectivo/commit donde instrumentado, distinguir información ausente/caducada/desconocida/0. Outbox evento vs destino, dispatched no ACK. Objetivos T12 medidos bajo evidencia y cobertura, no SLA ni percentiles continuos obligatorios; no agregar casos a T13/PERF. Estado sintético de boceto no diagnóstico.

## Runtime, mantenimiento y despliegue

Dos procesos CLI permanentes: WS+Outbox y Game Worker, scheduler oneshot+timer systemd; seis unidades candidatas void.slice, void-runtime.target, void-websocket.service, void-game-worker.service, void-scheduler.service, void-scheduler.timer. Validar nombres/rutas/permisos/configuración real en A1, arranque/parada/recuperación, polling5s configurable desarrollo; incorporar tareas según dominio, limpieza técnica/reposición/mercados/calendario/estadísticas/retención, vencimientos frecuentes y causalidad por worker. No nuevo proceso permanente por dominio. Scheduler sólo tareas necesarias al alcance, no inventar ejecuciones. Modo normal/readonly/maintenance y suspensión resolución independientes; mantenimiento no congela tiempo ni equivale a detener procesos. A1 barrera y transiciones, invalidación conexiones y nueva admisión, drenaje y parada para cambios incompatibles, migración/manifest/validación/reapertura autorizada T14.6. Código compatible y rollback distinto de restore. No habilitar mutaciones ordinarias por excepción administrativa. Comprobar CI, docroot public, HTTPS/TLS, CORS/origin/cookies, secretos, permisos, OPcache, PHP-FPM, systemd y procedimientos reales según consumidor. Plesk no asumir verificado por diagnóstico pasivo.

## SMTP y OLog

A1 sintético sin correo real. Antes de registro/verificación/reset/invitaciones reales: conversación separada plugin-email-smtp, conservar 5 sugerencias SMTP-S01 timeouts, S02 errores/logs saneados, S03 HTML/texto, S04 duplicación idioma, S05 remitente. Integrar versión validada con Composer/lockfile y pruebas TLS/auth/timeouts/errores/enlaces/privacidad, envío tras commit y sin cola/daemon nuevo, test/CI sin correo real. Una cuenta Gmail dedicada contacto/privacidad/envío hasta producción, dirección por confirmar, no ejemplo publicado; revisión aplicable a A0 y reales; proveedor/cuentas producción decisión futura. No confundir aceptación SMTP con entrega. [T14.8](../infrastructure/08-logging-mail-alerts.md).

Antes de escritura simultánea REST/WS/worker/scheduler verificar rotación OLog bajo concurrencia. Riesgo identificado, no fallo demostrado ni nueva sugerencia; si se confirma, corregir OFW en repositorio/conversación independiente, no logger nuevo. OLog logs técnicos saneados (correlación, código, instancia, mínima referencia), no contraseñas/tokens/semillas privadas/mensajes personales/cuerpos completos; no cada heartbeat/polling; aplicar retención y permisos T11/T14. Auditoría admin persistente separada y atómica. No duplicar con journald.

## Recuperación y condiciones previas a usuarios reales

Backups diarios/semanales proveedor confirmados por usuario, sin nuevo sistema. No inferir restauración garantizada. Distinguir caída proceso (reinicio/recuperación), fallo operación (reconciliar/retry seguro), versión código (rollback compatible/corrección), restauración DB (procedimiento excepcional T14.10). Antes de reales, barrera independiente del estado restaurado, evidencia independiente de decisiones irreversibles/revocaciones/cierre/supresión/activación contractual, identidad y consistencia verificadas; no reapertura automática, revocar sesiones/tickets/tokens y reconciliar cuentas/credenciales/privacidad conforme T14/T15.4, no inventar evidencia o fecha aceptación. Resolver detalles físicos pendientes y probar restauración aislada, bloquear si incierto. Proveedor gestiona backups, operador gestiona recuperación del juego. No nuevo backup, segundo backend, cola, servicios de monitorización ni infra sin necesidad.

## Cierre incremental

A0 CI/deploy público; inicio A1 config/migraciones/logs; A1 admin/MFA/runtime/recuperación; V01–02 inspección recursos; V03–04 economía y publicación; V05–06 generación/bases/autonomía; V07–09 misiones/combate/moderación; V10–12 comercio/estadísticas/administración; antes A2 correo real, ciclo cuenta, recuperación, seguridad y privacidad efectivas. OFW/WS/SMTP/Utils/UI mejoras en repos separados según dependencia. DoD T15.1/T13.12 incluye capacidades admin necesarias de cada dominio, observación y recuperación representativa, P0/P1 bloqueantes, no aplazar capacidad imprescindible. Evidencias por commit/entorno, pruebas físicas pendientes. No nuevos permisos/roles/tablas/columnas/endpoints/INF/PERF/T13/SEC. 214 tablas,2195 columnas,379 REST (211 juego/168 admin),119 cálculos,5 WS/58 públicos/3 controles/32 notificaciones,288 T13 0 ejecutados en apps,105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW/5 WS (4 publicadas,1 aplazada)/5 SMTP y OLog pendiente. Siguiente T15.10 A2; no código hasta T15 completo.
