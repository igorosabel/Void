# T07.7 — Outbox y distribución

**Aprobado · TDD v0.21.0.** [Índice](../realtime.md) · [Catálogo](06-event-catalog.md) · [Modelo](../data-model/11-social-communications.md) · [Plugin](https://github.com/osumionline/plugin-websocket/blob/v2.0.0/docs/external-events.md).

Estado, historial, notificación y evento/destinos se insertan en la misma transacción de negocio. Rollback no deja aviso huérfano; commit con WS detenido conserva efecto. Sin envío de red en transacción. outbox_events contiene proyección apta para TODOS sus destinos, outbox_event_targets unidad de reclamación; proyecciones privadas distintas nunca en payload común. Reutilizar servicios y TransactionManager T06. No Event Sourcing ni garantía de recepción, replay completo o exactamente una vez; REST e historiales autoritativos.

## Identidad

id BIGINT interno; event_key UNIQUE lógica estable (ej. combat:1050:turn:3:resolved; incluir variante de proyección/audiencia cuando diferente, hash de campos canónicos si >128), no INSERT IGNORE ante contenido incompatible; verificar equivalencia y destino. Nueva columna outbox_events.public_uuid CHAR(36) NOT NULL UNIQUE, UUID v4 al insertar primero, eventId público estable incluso en reintento; sin revelar id/correlation_key/event_key. No dependencia de derivación criptográfica adicional. Dedupe tras purga no reemplaza unicidad duradera de efectos de negocio. Orden global por ID no equivale a commit; no cursor global público.

## Reclamación y estados

pending→processing→dispatched / expired / pending / requires_review. Unidad destino; seleccionar hasta100 candidatos, reclamar sólo inmediatamente antes de usar, no cien leases por lote. Transacción corta valida estado, available_at, expires_at, lease; claim_token UUIDv4, claimed_by instancia, claim_expires_at +30s, attempt_count incrementado al reclamar. Fuera de transacción verificar contrato, vigencia y audiencia; comprobar fencing/vigencia antes de enviar en la medida posible; no lock durante red. Confirmación corta condicionada a token/estado/lease vigentes. Limpiar campos claim al salir processing. Dispatched y dispatched_at significan conclusión técnica de distribución, incluso sin destinatarios, no entrega confirmada. Expired al perder utilidad, requires_review persistente si no recuperable o agota presupuesto. No reabrir terminal para replay. Caída antes/después de enviar recupera lease con mismo eventId, posible duplicado, stale token no confirma. Fencing no revoca bytes encolados. Seis intentos automáticos máximo (inicial+5), backoff1,2,4,8,16s; reclamación abandonada consume intento salvo evidencia de fallo de infraestructura (política exacta T13, no inventar compensación de contador). No contabilizar selección o aplazamiento sin claim. Revisar expiración antes de cada retry. Incidente/diagnóstico saneado; recuperación administrativa no arbitraria ni ruta nueva, mecanismo concreto autorizado/auditado pendiente T10/T13; no reutilizar retry-work de event_resolution_runs sin contrato explícito.

## Vigencia

Desde created_at efectivo de registro (no effective_at histórico): turnos/huidas mientras activo y máximo2min; presencia/ubicación1min; estados/invalidaciones ordinarios5min; mensajes/notificaciones avisos5min; inicio/resultado operación5min. Frontera exclusiva. Controles internos hasta reconciliar autoridad, no expiry ordinario; revisar estado aunque aviso sea viejo. Mensaje/notificación original conserva 90d ordinario, historial combate independiente; expiry WS no borra información funcional. Si combate ya terminó, omitir eventos de canal activo; resultado privado e historial REST. Retención destino dispatched/expired7d desde terminal, pending/processing hasta resolver/expiry, requires_review hasta resolución; padre sólo tras todos terminales y plazos, preservar referencias/incidencias/efectos inciertos. CleanupTechnicalData por lotes; T11 retención sensible, T13 pruebas.

## Autorización contextual

Validar conexión conjunta, canal y evento específico, payload proyección autorizada. EventAudienceService revalida relación de amistad/ubicación/historial/entidad actual; no basta ser dueño de player:<id>. Si pierde amistad antes de envío no presencia, si cambia ubicación no anterior, mensaje conservado sigue accesible según dominio. No enviar secretos ni datos ajenos ni mostrar ubicación remota. Fallo técnico distinguible de denegación. Plugin v2.0.0 revalida canales/credenciales, no conoce evento; adaptador con contexto síncrono acotado y finally, no recursión, solución provisional; WS-S04 contexto explícito y WS-S03 resultado detallado previstos antes de integración definitiva. No SQL lock en red, carrera autorización/envío inevitable, minimizar con invalidaciones y revisión cercana, bytes enviados no revocables. sendToChannels unión no intersección, dedup sólo llamada; uso sólo para proyección apropiada a todos, estados por destino deben seguir independientes. No asumir count como recepción.

## Controles internos (3)

| Código | Destino | Responsabilidad |
|---|---|---|
| internal.connection.reconcile | service:websocket | revalidar y cerrar conexiones revocadas |
| internal.player.subscriptions.reconcile | service:websocket | reconstruir suscripciones según estado actual |
| internal.runtime.reconcile | service:websocket | aplicar modo/generación actuales |

Manejadores registrados, referencias mínimas sin token/código/nombre arbitrario de función. No mensajes públicos ni AsyncAPI. Idempotentes y convergentes: no aplicar ubicación/modo antiguo, consultar autoridad actual. Comprobaciones periódicas complementarias, no depender de aviso de revocación. En readonly/mantenimiento/invalidez no permitir envíos ordinarios; controles prioritarios se procesan aunque no haya jugadores.

## Consumidor

Un proceso WS inicial, temporizador propio OWebsocket::addPeriodicTimer(interval, callback) sobre loop existente en lugar de addEventSource (límite temporal cooperativo y manejo individual); no broker. Selección hasta100 por consulta, presupuesto25ms monotónico por tick, comprobar entre destinos, sin sleep ni SQL prolongado; no interrumpe PDO ya bloqueado. Dev5s, producción candidata250ms, perfiles T07.1. Si coste medio hipotético2ms: 12 destinos/tick, 48/s a250ms, no benchmark ni SLA. Fanout variable. Prioridades desde EventRegistry, sin nueva columna: 10 controles/críticas, 20 interacción inmediata (turnos, trade, mensajes, operaciones), 30 ordinarias. Rueda [10,20,10,20,30,10,20,10,20,30], cursor entre ticks, vacíos se aprovechan; dentro nivel available_at,id; evitar starvation también en selección SQL (cuotas/consultas por nivel, índices/EXPLAIN T12). No orden global causal. Reconciliación REST y secuencias propias. BD indisponible: backoff infraestructura T06, no agotar masivamente destinos; no envío privado sin autoridad. Medir loop, SQL, presión de lotes, memoria, errores y retraso; escalar sólo con evidencia.

## Resultado de envío

v2.0.0 sendToChannel(s) int ambiguo (vacío/denegado/fallo/parada), aceptación transporte no recepción. Política provisional: fallo técnico observado reintenta; ausencia legítima terminal sin error; count ambiguo o parcial no reintentar indiscriminadamente, cerrar intento con incertidumbre observable, resync REST. Detectar excepciones de callbacks propios, no confundir error BD con permiso denegado. WS-S03 resultado detallado candidato candidates/authorized/accepted/denied/transportFailures/authorizationFailures/aborted, preservar firmas; distinguir fallo técnico recuperable de ausencia, parcialidad y revocación; no acuses ni reintentos negocio en plugin. Definitivo tras mejora publicada y pruebas; no declarar entrega. WS-S04 simplifica contexto. 

## Supervisión y pruebas

GET /admin/system/outbox ya existe, agregados por estado/tipo, pendientes y antigüedad, P95 procesamiento, throughput destinos, leases caducados, incertidumbre y error saneado, lag loop; nunca tokens ni payloads privados, no efectos al consultar. T10/T12. T13 rollback/commit offline, crash antes/después, fencing, expiry, audiencia cambiada, control atrasado, prioridades saturadas, cleanup referencias, fallo BD/callback, resultado parcial, event loop lento. Referencia T07.10 no sustituye pruebas reales. +1 columna, sin tablas/endpoints; 58 públicos y tres controles internos.

## Cierre T11.11–12
Retención destino terminal7d confirmada, padre tras todos terminales y dependencias, requires_review no purgar sin resolución. No replay de datos personales vencidos, revalidar audiencia/privacidad al enviar. Cierre de cuenta revoca primero, control interno después; no secretos ni borrado de compromiso. CleanupTechnicalData acotado y matriz FK T13. SECINT-04/07/09.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../../consolidation/06-engine-consistency.md): plugin2.1.0 política inicial detallada, ausencia/denegación legítima concluye, fallo técnico sin aceptados retry vigente, parcial con aceptados registrar incertidumbre/no reenvío ciego, expiry/permanente según contrato. Controles internos reconciliar autoridad, no descartarlos como avisos. Revalidar audiencia, eventId estable, resync REST, sin garantía entrega. Presupuesto exacto infraestructura y recuperación admin destinos revisión T13.6/T14.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.6 aprobado](../testing/06-websocket-integration.md). T13.6: resultados detallados plugin2.1.0, vacío/denegación legítima concluye, fallo técnico transitorio sin accepted reintento vigente/presupuesto, parcial ordinario con accepted concluye con incertidumbre observable y resync, no reenviar a todo canal. Aborto/configuración/error permanente clasificar todos contadores/motivo, requires_review si no se puede concluir, expiry si pierde utilidad. accepted no es ACK, transportFailures no garantiza cero bytes. Controles internos convergentes al estado actual, no expiry ordinario. Caída BD suspende nuevas reclamaciones, backoff de infraestructura; no incrementar por selección/aplazamiento, conservar intento reclamado confirmado salvo evidencia inequívoca de no confirmación, no decrementar por suposición. CLI interna auditada limitada a destino requires_review, revalidar vigencia, motivo, identidad, audiencia y fencing, un intento manual sin reset ni cambio UUID, fallo vuelve a review; vencidos resolver sin envío, no reabrir terminales. Sin ruta nueva ni reusar retry-work. Permisos/interfaz/auditoría detallados T14/T15. Conservar unidad destino, lease30s, seis intentos automáticos, expiraciones/retención, 4/4/2 y25ms. No prueba real ejecutada.
