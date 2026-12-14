# T07 — Comunicación en tiempo real

**Checkpoint histórico de cierre:** TDD v0.21.0 · 12 de diciembre de 2026.
**Estado:** T01–T07 cerrados como diseño (7/15, 46,7 %); T07.1–10 aprobados (10/10); siguiente T08 — Arquitectura del frontend.

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. T07 cerrado; plugin 2.1.0 publicado, integración efectiva pendiente.
**Alcance:** diseño; sin implementación, DDL, contratos ejecutables ni pruebas de integración.

[Volver al TDD](../technical-design.md) · [Continuidad](../continuity.md) · [T06](action-engine.md) · [Plugin 2.1.0](websocket-v2.1.0.md) ([histórico 2.0.0](websocket-v2.0.0.md)) · [Sugerencias plugin](plugin-websocket-suggestions.md) · [API](api-contract.md)

| Apartado | Estado |
|---|---|
| [T07.1 Arquitectura e integración OFW](realtime/01-architecture.md) | Aprobado |
| [T07.2 Protocolo de mensajes y contratos tipados](realtime/02-message-protocol.md) | Aprobado |
| [T07.3 Autenticación y vinculación REST/WS](realtime/03-authentication.md) | Aprobado |
| [T07.4 Presencia efectiva y conexiones múltiples](realtime/04-presence.md) | Aprobado |
| [T07.5 Canales, suscripciones y autorización](realtime/05-channels.md) | Aprobado |
| [T07.6 Catálogo de acontecimientos](realtime/06-event-catalog.md) | Aprobado |
| [T07.7 Outbox y distribución](realtime/07-outbox-distribution.md) | Aprobado |
| [T07.8 Reconexión, revisiones y resincronización](realtime/08-resynchronization.md) | Aprobado |
| [T07.9 Generación cliente WebSocket Angular](realtime/09-angular-client-generation.md) | Aprobado |
| [T07.10 Validación conjunta y cierre](realtime/10-validation-closure.md) | Aprobado |

## Decisiones transversales

REST comandos y consultas de negocio; WSS autenticación de conexión, presencia, suscripciones y acontecimientos. Mismo monolito modular ApiVoid, procesos FPM, WS CLI (consumidor Outbox integrado inicialmente), Game Worker y tasks separados. MariaDB autoritativa; canales efímeros. Plugin OFW 2.1.0 como referencia vigente; WS-S01–04 publicadas, integración definitiva pendiente, S05 posterior. VoidAdmin REST independiente. Estado y Outbox atómicos; no red en transacciones de negocio. No exactamente una vez ni acuse de recepción del navegador por retorno de transporte.

Conexión por instancia: sesión HTTP, ticket WS temporal de admisión, prueba REST privada; UUID no es credencial. En normal presencia jugable si existe alguna conexión conjunta vigente. En readonly conexión técnica para consulta, sin presencia jugable. Generación global invalida conexiones y negociaciones anteriores; presencia personal controla transición Nul y trade. No reactivar conexiones/instancias vencidas. Ataques comparten bloqueo de personaje y comprueban vigencia real.

Protocolo v1 sobre action/data del plugin, UUID correlación dentro de data; respuestas response y acontecimientos event versionados. BIGINT/DECIMAL exactos como string, UTC ms, revisiones por representación, evento opaco. Canales sistema, personaje, ubicación física, combate activo; autorizaciones al alta y envío, no radar ni permisos implícitos. Reconstruir suscripciones y estado por REST, no replay garantizado. Ver apartados para detalles y limitaciones.

## Modelo y siguientes pasos

209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. +1 public_uuid en outbox_events. Sin DDL. [Plan de las dos librerías](asyncapi-to-angular-development-plan.md) · [Referencia reproducible](realtime/validation/README.md).

Sin implementación ni DDL. Pendientes: T08 estado frontend, T09 UI, T10 administración/recuperación Outbox, T11 sesión/criptografía/JSON estricto, T12 rendimiento, T13 integración concurrente, T14 despliegue, T15 dependencias y plan. Preservar pendientes T05/T06, rescate ordinario y GDD v0.33.0 parcial. Referencia T07 reducida, no certificación de producción.

## Actualización de dependencia v0.31.0

[Plugin 2.1.0](websocket-v2.1.0.md), WS-S01–04 disponibles. Sustituye workarounds 2.0.0 de T07; no altera las cinco acciones, 58 eventos, tres controles, tickets, presencia ni contratos aprobados. Correlación `meta.requestId` de errores nativos si válido; mantener errores sin correlación. JSON estricto y validación propia; envíos detallados con autorización contextual. S05 pendiente; T11.6–7, T12 y T13 integración/Outbox pendientes. T07 histórico permanece aprobado.

## Seguridad integrada en diseño T11.6 (v0.32.0)

[Documento](security/06-websocket-security.md): plugin ^2.1, WSS y Origin exacto, ticket/proof separados, cookie excluida del proxy WS, modo estricto JSON, correlación, autorización contextual y resultados detallados. WS-S01–04 publicadas, WS-S05 aplazada. T07 cerrado, cifras antiguas históricas; integración real pendiente T13 y capacidad T12. No cambio de 5 acciones/58 acontecimientos/3 controles. No implementación.

## Precisión T11.7–9 (v0.33.0)

Audiencia contextual actual, fallo cerrado, relación/propiedad/proyección coherentes; no ampliar canales/acciones. Ticket HMAC versionado, máximo2048/1024, clave específica, rotación90d objetivo y margen120s tras cese confirmado de emisiones antiguas, revocación inmediata ante compromiso; sesión deslizante sin corte WS. [Autorización](security/07-authorization.md) · [Criptografía](security/09-cryptography-secrets.md).


## Precisión T12.7 — v0.37.0

[WebSocket, presencia y Outbox](performance/07-websocket-performance.md): conservar plugin 2.1.0, un proceso WS y consumidor integrado mediante temporizador propio, dev5s/privado250ms/experimental100ms candidatos, 100 candidatos/25ms cooperativos y claim individual. No confundir aceptación transporte con recepción. Reutilizar resultado detallado/autorización contextual, sin caché de permisos ni reenvío ciego parcial. Prioridades 40/40/20, rueda y reintentos T07.7 intactos. Objetivos lag loop P95 25ms/P99 100ms, acción ligera P95 100ms, Outbox P95 500ms; no SLA. Backpressure de salida es investigación, no protección ya publicada. T13 política exacta de recuperación parcial, pruebas SQL y privacidad; T14 configuración. Sin cambios API.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.6 aprobado](testing/06-websocket-integration.md): 30 WSINT previstos, contratos, presencia, Outbox, generación reproducible y recuperación. T13.6: resultados detallados plugin2.1.0, vacío/denegación legítima concluye, fallo técnico transitorio sin accepted reintento vigente/presupuesto, parcial ordinario con accepted concluye con incertidumbre observable y resync, no reenviar a todo canal. Aborto/configuración/error permanente clasificar todos contadores/motivo, requires_review si no se puede concluir, expiry si pierde utilidad. accepted no es ACK, transportFailures no garantiza cero bytes. Controles internos convergentes al estado actual, no expiry ordinario. Caída BD suspende nuevas reclamaciones, backoff de infraestructura; no incrementar por selección/aplazamiento, conservar intento reclamado confirmado salvo evidencia inequívoca de no confirmación, no decrementar por suposición. CLI interna auditada limitada a destino requires_review, revalidar vigencia, motivo, identidad, audiencia y fencing, un intento manual sin reset ni cambio UUID, fallo vuelve a review; vencidos resolver sin envío, no reabrir terminales. Sin ruta nueva ni reusar retry-work. Permisos/interfaz/auditoría detallados T14/T15. Sin integración ejecutada, sin nueva sugerencia WS.

## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](infrastructure.md). Confirmar T07/T12.7: un proceso WS CLI con consumidor Outbox integrado por temporizador propio, Game Worker independiente y tareas, no daemon Outbox adicional inicialmente. WSS apivoid.osumi.es/ws, loopback puerto candidato8080, Origin private void-dev.osumi.es, sin admin/landing; Nginx elimina Cookie/Authorization sólo hacia WS, proxy120s. No cambio de contratos, temporizadores funcionales ni reglas de recuperación.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.4](infrastructure/04-runtime-processes.md): void-websocket.service supervisado systemd, Outbox integrado y no daemon adicional. UUID por ejecución, perfil validado y stop() disponible plugin2.1.0; coordinar señales/parada, no nuevos claims y no vaciar Outbox entero, resync y políticas T13.6 intactas. PHP remoto y un backend apivoid.osumi.es inicialmente; HTTPS local candidato con origen exacto sólo development, private void-dev.osumi.es; no segundo dominio obligatorio. Reiniciar CLI ante código compartido/config/deps; en cambios incompatibles barrera y parada técnica. Sin nuevo contrato ni validación real.
