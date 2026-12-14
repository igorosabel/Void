# T12.10 — Benchmarks, validación conjunta y cierre

**TDD v0.37.0 · 13/12/2026 · T12 aprobado 10/10.** [Índice T12](../performance.md) · [Registro](benchmark-registry.md) · [Baseline servidor](validation/server-baseline.md). Diseño no implementación; corrección, seguridad, privacidad e invariantes antes que velocidad. Diferenciar funcional, integridad/seguridad, rendimiento, capacidad, estabilidad/recuperación. T13 desarrolla integración y calidad.

## Cargas y método

0 reposo sin vencidos,1 diagnóstico,5 y10 privados: referencias iniciales necesarias. 25/100/250/500 exploratorios para eventual lanzamiento, no estrés en servidor compartido ni equivalencia conexiones/jugadores (límite256 WS inicial). Datos históricos sintéticos pueden ser amplios sin usuarios simultáneos. Perfiles explorador, minero, comerciante, combatiente, social y observador; mezclas y ráfagas; clientes respetan autenticación, permisos y conexión conjunta. Modalidades candidatas smoke1min, reposo5min, nominal20min, ráfagas5min, estabilidad60min, recuperación según escenario; calentamiento separado, fases reposo/conexión/sostenida/ráfaga/desconexión, caché fría/caliente explícita, duración efectiva, límites y muestras. No todos los perfiles requieren todas las modalidades. Medir carga ofrecida/admitida/completada, rechazos negocio y errores técnicos por separado; comprobar efectos exactos, no considerar respuestas rápidas de rechazo como mejora.

Herramientas: ApiVoid PHPUnit/PHP CLI/MariaDB/Python; Void y VoidAdmin Vitest/Playwright/DevTools; Void UI Vitest/showcase; Void Utils Vitest/TS; plugin benchmarks existentes; Linux/MariaDB. No JMeter/Locust/k6 obligatorios. `benchmarks/{scripts,scenarios,fixtures,results,README.md}` candidato en proyectos pertinentes; orquestación conjunta inicialmente ApiVoid, no sexto repo. Guardar JSON estructurado, CSV series, Markdown conclusiones. Identidad ejecución, SHA cada repo, dirty/locks, versiones, CPU/RAM/SO, cuotas y configuración, fixture/semilla sintética, warmup/duración real, distribución de carga y muestras, métricas e invariantes. Conservar referencias y fallos relevantes sin sobrescribir; sin contraseñas/tickets/semillas reales/dumps/PII. Árbol limpio y lockfiles para comparaciones oficiales. Separar CPU del generador/servidor, reloj monotónico para duraciones, UTC para hechos; P50/P95/P99/max/n, no promediar percentiles de subgrupos, documentar escasez muestras. Medir tiempos SQL y fases solapadas sin doble suma.

Comparaciones relevantes: al menos3 ejecuciones por versión alternando orden cuando viable, misma carga/entorno, variación absoluta/relativa y dispersión; regresión >10% señal inicial a investigar, no bloqueo automático ni garantía estadística. Invariantes y seguridad incumplidas invalidan benchmark. CI por commit/PR lint/build/tests necesarios/budgets, manual benchmarks específicos, hitos pruebas conjuntas/estabilidad/restauración; runner compartido no referencia latencias finas. T13 workflows concretos. Preflight aislamiento/recursos, límites de tiempo/clientes/peticiones y parada controlada, no correr intensivos simultáneos, sin correo real ni partidas privadas, no modificar globales para ganar cifra. Ante presión/impacto otras apps detener y registrar incompleto.

## Objetivos consolidados (no SLA)

| Indicador | Referencia |
|---|---|
| Estado público ligero P95 | 50ms |
| Consulta ligera autenticada P95 | 100ms |
| Lectura ordinaria P95 | 200ms |
| Comando negocio P95 | 300ms |
| Login excluyendo correo P95 | 500ms |
| Consulta admin compleja P95 | 1000ms |
| Combate efectiva→commit P95 | 500ms |
| Otra operación ordinaria efectiva→commit P95 | 2000ms |
| Outbox ready→distribución P95 | 500ms |
| WS ligera P95 | 100ms |
| Loop lag P95/P99 | 25/100ms |
| Mapas escritorio/móvil modesto | 60/30FPS |
| Terminal cargado sin API / selección mapa | 150/100ms |
| Build preview warning/error | 350/500KiB |
| Build Void/Admin warning/error | 500/750KiB |

Medir bajo carga nominal, no tiempos máximos ni motivo de cancelar efectos correctos. No garantizar 500ms por polling1s; distinguir nuevos vencimientos/ya conocidos. Mantener objetivos y ajustar tras evidencia. T12.2 margen30% capacidad sostenible, presupuestos RAM/disk flexibles. Trazabilidad de viaje ilustrativa efectiva0, claim32, commit58, selección Outbox214, aceptación222, cliente249, render265ms; relojes cliente/servidor con incertidumbre, no medición. Correlacionar de modo saneado, distinguir aceptación de recepción; no comparar clocks directamente sin estimación.

## Concurrencia Argon2id

Dos plazas candidatas en mismo host con dos archivos de bloqueo estables `flock(LOCK_EX|LOCK_NB)` en directorio privado de confianza, compartido por procesos autorizados del mismo entorno; no unlink/recrear archivos ni confiar en rutas cliente. Cubrir hash/verificación/dummy/rehash y CLI aplicables; liberar finally/cerrar descriptor, proceso terminado libera OS. No transacciones ni locks BD durante hash/espera. Si ambas ocupadas o infraestructura no disponible, fail closed 503 temporal con Retry-After apropiado independiente de existencia de cuenta, 429 distinto para cuotas. 2×64MiB nominales + overhead, no techo de RSS ni garantía de hijo FPM libre; medir una vs dos plazas, permisos, fallos/contención y revalidación T13/T14. No dependencia distribuida ni implementación.

## Puertas de primera implantación privada

Pendientes reales: integridad y movimientos; autenticación/autorización/privacidad; REST+WS; worker sin backlog sostenido; recuperación tras reinicio; memoria estable sin crecimiento injustificado; interfaz ordenador y móvil; copias/restauración probadas; datos de desarrollo separados; información de participación/privacidad (incluye posible reinicio). Escenarios superiores a10 no requisito. Antes de eventual público reevaluar infraestructura elegida, capacidad sostenible, registro/reconexiones, margen, restauración, puertas T11, revisión legal y continuidad del universo privado. No certificar lanzamiento por prueba privada.

## Evidencia y pendientes

Disponibles diagnóstico server (snapshot, init.scope no contenedor), PHP8.6 CLI/Argon2id/Sodium, benchmarks plugin2.1, referencias matemáticas/RNG; no benchmark ApiVoid, worker real, Angular ni capacidad conjunta. Backpressure WS por investigar, sin nuevo ID aprobado. T13 cerrar pruebas físicas/contratos/locks/FK/idempotencia/recuperación parcial, T14 cgroups/config efectiva/secretos/operación/migración/privacidad/restauración, T15 plan vertical y landing primero. Mantener todos los pendientes previos GDD/T05–T11. 213 tablas/2186 columnas/378 REST/119 IDs previos/5 acciones WS/58 eventos/3 controles/32 notificaciones, 17 OFW (S15–17 nuevas en T12), 5 mejoras plugin (4 publicadas,1 pendiente), 18 índices candidatos, 105 escenarios previstos. T12 cerrado, técnico12/15 (80%), funcional15/15 con advertencias de recuperación. Sin cambios esquema/API/dependencias ni implementación. Siguiente T13 — Tests y simulaciones.
## Escenarios previstos (sin ejecutar)

| ID | Comprobación |
|---|---|
| PERFINT-01 | Universo en reposo sin jugadores ni trabajo vencido |
| PERFINT-02 | Cinco jugadores con perfiles mixtos |
| PERFINT-03 | Diez jugadores con actividad sostenida |
| PERFINT-04 | Combates, comercio y extracciones simultáneos |
| PERFINT-05 | Reconexión conjunta y resincronización |
| PERFINT-06 | Recuperación de operaciones tras una parada |
| PERFINT-07 | Actividad jugable durante limpieza y estadísticas |
| PERFINT-08 | Estabilidad prolongada backend y frontend |

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

[T13.12](../testing/12-joint-validation-closure.md). T13.12: 28 E2E previstos; pila real y manifiesto por versión, contextos independientes, reloj test aislado, invariantes y autorización además de UI. A0 landing, A1 hito vertical, A2 privado5–10 (capacidad no probada), A3 lanzamiento v1 con cinco puertas T11 superadas (actualmente0/5), revisión legal, capacidad y margen medidos. Definición de terminado 8 condiciones aplicables, P0 bloqueante, P1 bloqueante para alcance, no concluir skip/flaky ni trasladar evidencia automáticamente. 105 PERF preservados, no SLA ni estrés servidor compartido; conservar referencias históricas. T14 infraestructura, operación, secretos, restore reconciliado y privacidad; T15 plan vertical, orden físico FK/locks, contratos y pendientes, aceptación términos versionada y landing primero.
