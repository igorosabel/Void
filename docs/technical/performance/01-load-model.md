# T12.1 — Modelo de carga y objetivos de rendimiento

**Aprobado · TDD v0.35.0.** [Índice T12](../performance.md) · [T06](../action-engine.md) · [T07](../realtime.md) · [T11](../security.md).

## Dimensiones y escenarios

Medir latencia, capacidad, puntualidad, consumo, estabilidad y recuperación. Integridad y seguridad prevalecen sobre rendimiento. Distinguir cuentas registradas, jugadores simultáneos, conexiones jugables por cuenta, operaciones persistentes aunque desconectadas, y trabajo realmente vencido. No simulación por jugador/segundo. Escenarios sintéticos: 0 (reposo sin trabajo pendiente), 5 (desarrollo), 25 (comunidad pequeña), 100 (moderada), 250 (estrés), 500 (explorar límites). Tras aclaración T12.2, añadir 10 como extremo del grupo privado previsto; 25–500 no son requisitos de primera implantación ni capacidad demostrada. Validación pública posterior condicionada a infraestructura futura.

Perfiles funcionales: observador, explorador, minero, comerciante, combatiente, social. Mezclar consultas y mutaciones, no sólo repetir un endpoint. Carga sostenida, ráfagas, bootstrap, conexiones simultáneas, reconexiones y recuperación tras interrupción. Los perfiles sintéticos siguientes son hipótesis, no límites ni estadísticas reales:

| Intensidad | Consultas/min/jugador | Mutaciones/min/jugador |
|---|---:|---:|
| Ligera | 3 | 0,5 |
| Habitual | 12 | 2 |
| Intensa | 30 | 6 |

## Modelo de conectividad y REST

C = P × c, P jugadores, c conexiones jugables medias por jugador. Heartbeat REST y WS cada15s por conexión; vigencia45s, actualización persistente limitada a una cada10s por conexión/transporte. Cada transporte H=C/15 por segundo y C×5760 por día si todas las conexiones se mantienen 24h. Total heartbeats/min ambos =8C. No equivale a inserciones ni a número real de SQL; se excluye ping/pong, respuestas, reconexiones, eventos, jitter y retrasos. Límite inicial plugin256 conexiones autenticadas, 4 por sesión/8 cuenta T11; un escenario mayor exige ajustar y validar, no saltarse controles.

| C | Heartbeats/s por transporte | Heartbeats/día por transporte |
|---:|---:|---:|
| 5 | 0,3333 | 28800 |
| 10 | 0,6667 | 57600 |
| 25 | 1,6667 | 144000 |
| 100 | 6,6667 | 576000 |
| 250 | 16,6667 | 1440000 |
| 500 | 33,3333 | 2880000 |

REST medio = C/15 + P×(q+m)/60, q consultas y m mutaciones por minuto. Supone perfiles por jugador; si se modela actividad independiente por pestaña, declararlo. P=100,c=1, habitual: 6,667+20+3,333=30 RPS. P=5–10 habitual:1,5–3 RPS. Excluye login, bootstrap, administración, archivos estáticos y reconexiones. No inferir escrituras SQL ni capacidad. Ráfagas no uniformes; registrar distribución/semilla y distinguir carga ofrecida/admitida/completada.

## Worker, puntualidad y saturación

B combates activos con cadencia3s => B/3 turnos/s en media. Ocupación nominal secuencial = (B/3)×coste_ms/1000; no incluye otras tareas, selección, locks ni ráfagas. Ejemplo20 combates,15ms hipotéticos =>6,667 turnos/s y 10% de tiempo de worker. No es CPU ni benchmark. Buscar vencidos mediante índices, no recorrer personajes. Lag de resolución = instante de confirmación real − instante efectivo, separar retraso hasta inicio y duración de procesamiento; fechas efectivas no se cambian para ocultar atraso. Medir backlog vencido, edad del más antiguo, reintentos y recuperación. Flujo constante desde vacío: acumulación/min =60×max(0,entrada−capacidad). Ejemplo15/s vs12/s =>180/min; a igualdad no hay margen, variabilidad real no modelada. Objetivo aproximado de margen30% frente a capacidad sostenible medida, ajustable; no esperar CPU100% si locks o cola ya saturados.

## Objetivos candidatos (no SLA)

P50/P95/P99 y máximo, muestra y periodo; no promediar percentiles de subgrupos sin distribución. Distinguir tiempo servidor (incluye BD, especificar frontera de medida) de latencia de red y render cliente. No son timeouts ni motivo de revertir una operación válida.

| Métrica | P95 objetivo inicial bajo carga nominal |
|---|---:|
| Estado público | 50ms |
| Consulta ligera autenticada | 100ms |
| Consulta ordinaria | 200ms |
| Comando negocio | 300ms |
| Login sin correo | 500ms |
| Consulta admin compleja | 1000ms |
| Retraso de turno combate | 500ms |
| Retraso otras operaciones ordinarias | 2000ms |
| Outbox desde disponible | 500ms |
| Acción WS ligera | 100ms |

SMTP y simulaciones admin costosas presupuestos separados. Poll fijo5s no satisface lag500ms; mantener dev/reposo y ajustar planificación adaptativa T12.6/7 sin modificar T06/T07 por inferencia. Objetivos contrastar en T13/14; no garantía comercial. Reposo mínimo: FPM ondemand candidato, WS event loop, worker adaptativo, consultas Outbox acotadas sin escrituras vacías, Angular sin bucles ocultos, estados derivados por fecha. Sin simulación continua del universo.

## Métricas y metodología

REST RPS, percentiles, errores negocio vs técnicos, SQL por petición. PHP CPU, RSS/PSS cuando disponible, memoria máxima, concurrencia. MariaDB sentencias/s, filas examinadas, locks/deadlocks, disco temporal. Worker resoluciones/s y lag/backlog. Outbox destinos/s, antigüedad, reintentos. WS conexiones, mensajes, event loop/latencia, memoria. Angular carga inicial/render/memoria/tráfico. Infra CPU, RAM, swap, disco, red. Sin PII/secretos/identificadores de alta cardinalidad en etiquetas. JSON resultados, CSV series, Markdown conclusiones; versions/commit, entorno, parámetros, semilla, datos sintéticos, calentamiento/duración y condiciones reproducibles. Directorio candidato benchmarks/{scripts,scenarios,fixtures,results,README.md} por proyecto; ApiVoid backend, Angular/lib propios. No publicar datos privados ni estrés en servidor compartido. Referencias existentes: Argon2id CLI ~67ms verify, plugin2.1 benchmarks propios no equivalentes a ApiVoid, vectores RNG T05/T06; motor, schema físico y frontend todavía sin benchmark. No pruebas nuevas ni código.
