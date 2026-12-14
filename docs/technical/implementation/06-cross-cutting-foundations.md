# T15.6 — Fundamentos técnicos y servicios transversales

**Aprobado · TDD v0.50.0 · 14/12/2026.** Plan incremental, sin código. [Plan](../implementation-plan.md) · [Metodología](01-methodology.md) · [T04.1](../backend-architecture.md) · [T04.2](../backend-services.md) · [T06](../action-engine.md) · [T08](../frontend.md) · [T11](../security.md) · [T13](../testing.md) · [T14](../infrastructure.md).

Diez agrupaciones FT-01–10 para la hoja de ruta, no módulos/bibliotecas ni fases rígidas adicionales. Mecanismos específicos de Void sobre OFW/MariaDB, sin segundo framework, microservicios, Redis/broker, CQRS/event sourcing o nuevos daemons. Crear capacidades al necesitar consumidor y validar alcance real, no clases vacías. Nombres de clases candidatos salvo convenciones ya aprobadas.

| ID | Fundamento | Momento inicial |
|---|---|---|
| FT-01 | Configuración, inicialización y entornos | Inicializar ApiVoid |
| FT-02 | Persistencia, transacciones y bloqueos | Inicializar ApiVoid/primeras mutaciones |
| FT-03 | Contratos HTTP, validación y errores | Primer endpoint |
| FT-04 | Identidad, autorización y criptografía | Identidad y administración |
| FT-05 | Reloj, precisión numérica y RNG | Reloj desde base técnica, tipos al primer uso, RNG por dominio |
| FT-06 | Idempotencia y efectos persistentes | Primer efecto que lo necesite |
| FT-07 | Motor de operaciones y tareas periódicas | Primera operación temporal |
| FT-08 | WebSocket, presencia y Outbox | Antes de completar A1 |
| FT-09 | Fundamentos Angular | A0 mínimo, después juego y administración |
| FT-10 | Diagnóstico, auditoría y recuperación | Desde ApiVoid, ampliar por fase |

## FT-01 — Configuración

OConfig sin env vars aplicación, perfil autorizado explícito, configuración privada completa, validar secretos/valores y tuple efectivo MariaDB, permisos, esquema compatible, inicializar sólo capacidades necesarias por proceso. Excepción bootstrap migrador bajo procedimiento T15.5. No fallback a desarrollo/selección desde HTTP; OConfig infra/secretos/polling/límites técnicos, MariaDB modo y reglas/catálogos/versiones, Angular URL públicas sin secretos. T14.5 y cinco barreras test/bench, S18 pendiente. No exigir WS para migrar ni cargar todo HTTP en worker. No modificar regla publicada al desplegar.

## FT-02 — Persistencia y bloqueos

ODB::getInstance, ORM y PDO misma conexión demostrada en MariaDB real. TransactionManager única frontera commit/rollback; TransactionContext PDO/instante/correlación, no persistir ni compartir entre ejecuciones. Colaboradores no commit anidado, motores puros no DB, no red dentro de transacción; Outbox junto a efecto. Read committed ordinario, snapshot explícito cuando necesario. LockPlan/LockTarget/LockManager/TransactionRetryPolicy, jerarquía 14 niveles R01.6 (barrera, instancias, cuentas/jugadores, dominios); padres estables, índices, orden, revalidación; replan completo al descubrir nuevos locks, no invertir orden ni reutilizar ORM tras rollback. Lock global compartido/exclusivo y topología según T06; no upgrade tardío. Matriz física de cada dominio antes de implementar, pruebas dos conexiones, deadlock/retry permitido, commit incierto comprobar persistencia, no asumir rollback. Proyecciones SQL especializadas justificadas, no repositorio genérico obligatorio. FT-02 y T15.5 banco ORM previo.

## FT-03 — HTTP

Router/middleware nativos OFW, componentes delgados, DTO y servicios, motores puros. Respetar T04.3/T11 orden efectivo y 15 middleware candidatos, autorización definitiva bajo locks; no suponer AFTER_RESPONSE asíncrono ni normalización pre-router resuelta. Formato/transporte/origen/fuentes JSON cerradas, tipos nativos previos a coerción ORequest/ODTO, semántica y negocio separados, duplicados/colisiones/propiedades adicionales rechazados. Precisar canonicalización antes de contrato afectado. OpenAPI3.0.3 únicos ApiVoid/public, swagger-to-angular1.4.0, clientes generados versionados. data/meta y error/meta, códigos/params seguros, ngx-translate cliente, correlación y logs saneados, distinguir transporte/error negocio/sesión; no stack/SQL/PII. S10/S12–14 y demás según necesidades, no asumir publicados. CORS/origen/cookies/CSP/TLS reales T11/T14, pruebas de errores y 404/405 pre-router.

## FT-04 — Identidad, autorización, criptografía

Argon2id y cuotas previas, tokens opacos32B, cookies host-only HttpOnly, jugador/admin separados, verificación/recuperación, TOTP/recuperación/admin step-up, T15.4 términos, sanciones, scopes y acceso por ruta/relación, sin JWT ni autoridad guard frontend. Revalidación definitiva bajo locks; fail closed ante fallo técnico. HMAC/Sodium/CSPRNG primitivos estándar y separación de claves, custodia fuera Git/public, AAD exacto y vectores antes de MFA. Cuotas técnicas compartidas MariaDB Token Bucket entero transacción independiente, no confundir ventanas de juego/heartbeats; gramática sujeto HMAC, overflow, transición config/reloj conservadora, límites y concurrencia antes de autenticación real; no sanción por indisponibilidad. SMTP tras commit, sin persistir secretos; cinco mejoras plugin en conversación independiente antes del flujo real que lo necesite. No ampliar scopes ni sesiones. Resolver T15.4 reset provisional y evidencia CLI antes de cuentas reales; controles de recuperación T14.

## FT-05 — Tiempo, números y RNG

ClockInterface/SystemClock UTC DateTimeImmutable ms, TestClock aislado suite; tiempo efectivo de contrato separado de procesamiento y monotónico técnico. Ejemplo fin12:05:00 procesado12:05:03, no desplazar calendario por retraso; revalidar tras locks y seguir causalidad, no usar hora cliente. T06.9 cada5s, alerta500ms, discontinuidad2s, estabilidad60s para recuperación autorizada; resolution_suspended y suspensión local si no comunicar, no congelar universo. Exactitud BIGINT/DECIMAL, redondeo por regla, float sólo tolerancia de dominio. Cuatro ámbitos separados: procedural T05 (maestro/semillas privadas/versionadas), juego T06 (compromisos persistidos, no resorteo), visual T09/Utils (no autoridad), criptográfico CSPRNG. Reutilizar vectores aprobados, cerrar gramáticas/ámbitos/encuadres exactos antes del algoritmo afectado; no modificar referencias ni inventar RNG. Pendiente incompatibilidad event_key UTC T/Z con framing minúscula F(s), definir representación separada y vectores antes de uso, no alterar claves evento ni normalizar silenciosamente. Mantener semillas privadas fuera logs/cliente/Git.

## FT-06 — Idempotencia y efectos

Tres garantías complementarias: intención HTTP por actor/acción/clave UUID, huella canónica estricta y 7d desde commit; lease/fencing/paso vigente para resoluciones; identidad persistente única por efecto/beneficiario/línea con discriminador estable. No confundir retención HTTP con unicidad negocio ni prometer idempotencia ilimitada. Revalidar autorización/retención en replay, no reejecutar efectos ni reevaluar precondición consumida. R01.6 registro existente de locks, causalidad/event_key/correlación, límites ASCII y m1:hash donde definido. Completar matriz exacta de efectos antes de implementarlos, no INSERT IGNORE indiscriminado ni inventar identificadores, commit incierto resolver consultando evidencia. Outbox y libro/recompensa en transacción.

## FT-07 — Operaciones y tasks

Worker secuencial, WorkProvider/WorkItem/WorkResolverRegistry, polling adaptativo y 5s configurable desarrollo; tipos explícitos→resolutor, no clase ejecutable de DB, no lógica duplicada REST/worker/admin. Admisión, reserva, claim técnica breve, lock/revalidación/fencing, resolución y causalidad, recuperación y observabilidad; primer resolutor real antes de otros, no clases vacías. Contratos pendientes siguen reglas offline/mantenimiento, no nuevo worker por dominio. Scheduler oneshot+timer systemd, limpiezas/estadísticas/reposiciones por calendario, vencimientos de negocio frecuentes en worker; comparten motores, T06.8 identidad ciclo/ejecución, no confundir tareas con operaciones. Sin cuarta cola/daemon; medir ajustes de rendimiento/turnos posteriores. 

## FT-08 — Tiempo real

plugin-websocket2.1.0 publicado, bibliotecas websocket-client y asyncapi-to-angular según L01–10; no cliente provisional definitivo ni WS-S05 obligatoria. Ticket admisión y proof REST separados, conexión misma instancia con ambos transportes, sesión/instancia/generación/cuenta elegibles, scopes, suscripciones, autorización y cuotas. Outbox en misma transacción negocio, consumidor integrado proceso WS, entrega sólo destinatarios autorizados con comprobación actual, no confirmar recepción cliente por envío. REST autoritativo para recuperación, buffer/revisiones/resync; distinguir login, socket y presencia global. Incorporar acciones/eventos por vertical; 5 acciones/58 públicos/3 controles diseño no implementados. A0 no WS; VoidAdmin REST inicialmente, no ampliar ámbito/orígenes por inferencia.

## FT-09 — Angular

T08.2 `src/app/{core,shared,services,layouts,game,features}`. core no importa game/features, services exclusivamente generados; game propietario de estado de sesión, coordinadores no ciclos; layouts/features consumen servicios/estado, shared reutilización específica; genéricos Void UI y algoritmos TS puros Void Utils. Angular22 standalone, Node26.15.0, TS explícito, SCSS ESLint, ngx-translate; Signals y RxJS, sin NgRx. Convención DI acordada, rutas lazy donde proceda, preview A0 excluye código jugable/WS/SW, español inicial. Gestión sesión y generación local, descartar respuestas antiguas, cookie navegador, proof/ticket sólo memoria, no persistir privados, no auto replay mutaciones, reconexión/resync, reloj/ticker, actualización PWA y límites navegador. `showLog()`, `showLog('warn')`, `clearLog()` desarrollo, saneado, sin secretos. Pruebas Vitest/Playwright y dispositivos T13, no resultados. A0 mínimo y componentes según necesidades.

## FT-10 — Diagnóstico y recuperación

OLog técnico saneado, correlación request/operación/efecto/Outbox, auditoría admin atómica, salud/progreso real de juego en VoidAdmin, servidor Plesk/systemd. No visor general logs, Prometheus/Grafana/monitor propio ni shell desde admin; no secretos/cuerpos completos, retención T11/T14. OLog concurrencia rotación pendiente prueba, no fallo demostrado ni nueva sugerencia. Heartbeat no prueba salud/lease. Incidencias, recuperación autorizada, cierre de cuenta/retirada/liquidación, evidencia independiente restauración, barrera fuera restaurado y reapertura explícita; proveedor gestiona backups, no añadir sistema. Implementar control necesario antes de real, no confundir reinicio/rollback código/restore.

## Estructura PHP y estilo

T04.1 prevalece: `src/{Component,Config,Domain,DTO,Exception,Infrastructure,Middleware,Model,Routes,Service,Task,Utils}` (Service/Task **singular**, corregir esquemas posteriores en plural). Infrastructure/{Cache,Clock,Database,Http,Logging,Mail,Random,Realtime,Storage,Worker}, subcarpetas por dominio cuando útiles. Domain puro y DTO separado, Utils genérico no cajón de reglas. Routes plano mientras OFW sin recursión validada. Atributo privado nullable tipado inicial null e inject(Servicio::class) en constructor para dependencias directas, nombres inequívocos por limitación DI, no ciclos. Código inglés, PHP estricto, tipos/parámetros/retornos y PHPDoc T04. No introducir estructura diferente de skeleton sin prueba.

## Dependencias de cierre y evidencia

Resolver antes de consumidor: FT-01 perfiles/entorno, FT-02 mapeo/timestamps/precisión y FK/índices/locks, FT-03 parser original/canonicalización y contratos, FT-04 AAD/MFA, cuotas/transición/reloj, aceptación provisional/reset/CLI actor/evidencia (T15.4), FT-05 gramáticas RNG/PRNG/tolerancias y reloj, FT-06 identidades exactas y reintentos, FT-07 reclamación/reconciliación/fencing, FT-08 autorización/recuperación, FT-09 navegadores/PWA, FT-10 OLog concurrencia, liquidación de compromisos, cierre/restore y evidencia independiente antes de usuarios reales. No asumir garantías por tests plugin ni diagnóstico CLI; pruebas aplicables T13/T14, manifiestos por commit/entorno y consumidor real o integración representativa. A0 FT-09 básico; inicialización ApiVoid FT-01/02/03/10; identidad FT-04/05/06/09; A1 FT-07/08/09 y dependencias; todos amplían por vertical. No terminar toda infraestructura antes de empezar. T15.12 auditoría conserva TODOS pendientes previos de T05–T14/R01, no resuelve por omisión. 214 tablas/2195 columnas/379 REST, sin cambios adicionales, 288 T13/105 PERF/22 SEC/130 INF, puertas 0/5, 18 OFW/5 WS/5 SMTP y OLog pendiente. No código ni pruebas nuevas.
