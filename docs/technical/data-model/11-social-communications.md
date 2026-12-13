# T03 — Parte 11/12 — Social y comunicaciones

**TDD v0.5.0 · 10 de diciembre de 2026 · Parte aprobada.** Diseño, no DDL ejecutable.

[Índice T03](../data-model.md) · [Reglas de cálculo](../calculation-rules.md) · [Social](../../social.md) · [Arquitectura](../architecture.md)

Campos no marcados NULL se interpretan NOT NULL, pendientes de validación física. PK independiente autoincremental; PK compartida no autoincremental. Todas las tablas tienen los dos timestamps UTC y comentarios SQL en castellano. FK, tipos y acciones referenciales se detallan en schema-integrity.md; validación física pendiente.

### `player_connections`

**Comentario SQL de tabla:** Conexiones individuales y vigencia conjunta REST y WebSocket.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de conexión |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje conectado |
| `account_session_id` | BIGINT, NOT NULL | — | Sesión autenticada asociada |
| `connection_uuid` | CHAR(36), NOT NULL | — | Identificador único de conexión |
| `server_instance_uuid` | CHAR(36), NOT NULL | — | Instancia del servidor WebSocket responsable |
| `ws_ticket_hash` | CHAR(64), NOT NULL | — | Hash de la credencial WebSocket admitida, nunca el ticket original |
| `rest_proof_hash` | CHAR(64), NOT NULL | — | Hash de la prueba de vinculación REST, nunca el secreto original |
| `ws_authenticated_at` | DATETIME(3), NULL | — | Autenticación WebSocket UTC |
| `ws_confirmed_at` | DATETIME(3), NULL | — | Última comprobación WebSocket satisfactoria |
| `ws_valid_until` | DATETIME(3), NULL | — | Vencimiento de conectividad WebSocket |
| `rest_confirmed_at` | DATETIME(3), NULL | — | Última comprobación REST satisfactoria |
| `rest_valid_until` | DATETIME(3), NULL | — | Vencimiento de conectividad REST |
| `closed_at` | DATETIME(3), NULL | — | Cierre de conexión UTC |
| `close_reason` | VARCHAR(40), NULL | — | Motivo técnico de cierre |
| `gameplay_epoch` | BIGINT, NOT NULL | — | Generación global de validez jugable de la entidad |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(connection_uuid); FK players/account_sessions/service_instances(instance_uuid). Validar propiedad de sesión y vínculo criptográfico a misma instancia; UUID no es credencial. Índices por jugador, sesión, instancia y vencimientos; expiración y revocación verificadas al actuar.

- T06 (v0.19.0): Generación global distinta de connection_epoch personal y revision; presencia jugable sólo en normal y generación vigente. Transiciones históricas auditadas; T07 concreta protocolo.

### `player_presence`

**Comentario SQL de tabla:** Proyección agregada de presencia y transiciones efectivas de conectividad.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje propietario de la proyección |
| `last_transition_state` | VARCHAR(16), NOT NULL | — | Última transición procesada de presencia |
| `connected_until` | DATETIME(3), NULL | — | Vencimiento agregado de conexiones válidas |
| `connected_at` | DATETIME(3), NULL | — | Inicio del periodo efectivo de conexión |
| `disconnected_at` | DATETIME(3), NULL | — | Última desconexión efectiva |
| `connection_epoch` | BIGINT, NOT NULL | — | Generación creciente de conectividad |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de presencia |
| `gameplay_epoch` | BIGINT, NOT NULL | — | Generación global de validez jugable de la entidad |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK/FK players; no autoincremental. Proyección transaccional, no sustituye sesión ni comprobación de cuenta/sanción/instancia. Reconciliar vencimiento previo incluso si reconexión llega antes del worker; transición única, no escanear jugadores inactivos.

- T06 (v0.19.0): Generación global distinta de connection_epoch personal y revision; presencia jugable sólo en normal y generación vigente. Transiciones históricas auditadas; T07 concreta protocolo.

### `player_friendships`

**Comentario SQL de tabla:** Relaciones bilaterales de amistad aceptadas mutuamente.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la amistad |
| `player_a_id` | INT UNSIGNED, NOT NULL | — | Identificador menor de la pareja |
| `player_b_id` | INT UNSIGNED, NOT NULL | — | Identificador mayor de la pareja |
| `source_request_id` | BIGINT, NOT NULL | — | Solicitud que originó amistad vigente |
| `accepted_at` | DATETIME(3), NOT NULL | — | Fecha UTC de aceptación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_a_id,player_b_id); CHECK a<b; FK players y player_friend_requests; validar pareja de solicitud. Índice inverso por b. Eliminar relación al terminar amistad; conservar solicitud mientras referenciada.

### `player_friend_requests`

**Comentario SQL de tabla:** Solicitudes de amistad y resoluciones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de solicitud |
| `sender_player_id` | INT UNSIGNED, NOT NULL | — | Remitente |
| `recipient_player_id` | INT UNSIGNED, NOT NULL | — | Destinatario |
| `status` | VARCHAR(20), NOT NULL | — | Estado de la solicitud |
| `requested_at` | DATETIME(3), NOT NULL | — | Fecha UTC de envío |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC de caducidad |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de resolución |
| `resolution_reason` | VARCHAR(40), NULL | — | Motivo de resolución |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players, sin autorrelación. pending/accepted/rejected/cancelled/expired; una pendiente por pareja canónica (unicidad condicional, véase integridad). Índices por remitente/destinatario/estado/vencimiento. Reconciliar caducidad antes de nueva solicitud. Aceptación cruzada si ambos tienen plaza, si no conservar original vigente.

### `private_conversations`

**Comentario SQL de tabla:** Conversaciones privadas bilaterales persistentes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de conversación |
| `player_a_id` | INT UNSIGNED, NOT NULL | — | Identificador menor de participantes |
| `player_b_id` | INT UNSIGNED, NOT NULL | — | Identificador mayor de participantes |
| `last_message_sequence` | BIGINT, NOT NULL | — | Última secuencia asignada, nunca reutilizada |
| `last_message_at` | DATETIME(3), NULL | — | Fecha UTC del último mensaje conservado |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(a,b), CHECK a<b, FK players; alta al primer mensaje válido, no al abrir interfaz. No duplicar al cambiar nombre/bloquear. Sin mensajes conservados, ocultar de bandeja, no reiniciar secuencia.

### `private_conversation_members`

**Comentario SQL de tabla:** Cursores privados de lectura de participantes de conversaciones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de estado individual |
| `conversation_id` | BIGINT, NOT NULL | — | Conversación asociada |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario |
| `last_read_sequence` | BIGINT, NOT NULL | — | Último número secuencial leído |
| `last_read_at` | DATETIME(3), NULL | — | Última actualización de lectura UTC |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(conversation_id,player_id); FK conversaciones y players; exactamente dos participantes de pareja, no terceros. Cursor monótono, no recibos de lectura al interlocutor.

### `private_messages`

**Comentario SQL de tabla:** Mensajes privados inmutables de texto plano.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de mensaje |
| `conversation_id` | BIGINT, NOT NULL | — | Conversación propietaria |
| `message_sequence` | BIGINT, NOT NULL | — | Secuencia en conversación |
| `sender_player_id` | INT UNSIGNED, NOT NULL | — | Personaje remitente |
| `body` | TEXT, NOT NULL | — | Texto original del mensaje |
| `sent_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de envío |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(conversation_id,message_sequence); FK conversaciones/players, remitente miembro. Índices sender_player_id,sent_at y sent_at. 1000 puntos de código Unicode (validar codificación y controles T11), 10 por ventana móvil 60 s, 500 por ciclo 03:00 UTC, solo éxitos. 30 iniciales, cursor por secuencia, 90 días. Inmutable sin HTML/adjuntos/reacciones/edición.

### `player_blocks`

**Comentario SQL de tabla:** Bloqueos sociales unilaterales activos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del bloqueo |
| `blocker_player_id` | INT UNSIGNED, NOT NULL | — | Personaje que bloquea |
| `blocked_player_id` | INT UNSIGNED, NOT NULL | — | Personaje bloqueado |
| `blocked_at` | DATETIME(3), NOT NULL | — | Fecha UTC de bloqueo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(blocker_player_id,blocked_player_id); FK players, sin autobloqueo. Restricción social simétrica si cualquiera bloquea, eliminar amistad y cancelar solicitudes y negociación no confirmada con reservas en una transacción. No protección PvP ni bloqueo bazar; historial mensajes accesible. Desbloqueo propio no elimina inverso.

### `player_reports`

**Comentario SQL de tabla:** Denuncias de perfiles o mensajes y resolución administrativa.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de denuncia |
| `reporter_player_id` | INT UNSIGNED, NOT NULL | — | Personaje denunciante |
| `reported_player_id` | INT UNSIGNED, NOT NULL | — | Personaje denunciado |
| `report_type` | VARCHAR(20), NOT NULL | — | Tipo perfil o mensaje privado |
| `reason_code` | VARCHAR(40), NOT NULL | — | Código de motivo |
| `additional_details` | TEXT, NULL | — | Explicación adicional del denunciante |
| `status` | VARCHAR(20), NOT NULL | — | Estado de revisión |
| `resolved_by_admin_id` | INT UNSIGNED, NULL | — | Cuenta administrativa que resuelve |
| `resolution_note` | TEXT, NULL | — | Justificación de resolución |
| `resolved_at` | DATETIME(3), NULL | — | Fecha UTC de resolución |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players/admin_accounts; pending/resolved/dismissed. Motivos harassment,inappropriate_name,spam,cheating,other. 5 por ciclo diario 03:00, explicación máximo1000 caracteres. No sancionar automáticamente. Índice por denunciante/created_at, estado y denunciado.

### `player_report_evidence`

**Comentario SQL de tabla:** Instantáneas inmutables de evidencias de denuncias.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de evidencia |
| `report_id` | BIGINT, NOT NULL | — | Denuncia asociada |
| `evidence_type` | VARCHAR(24), NOT NULL | — | Tipo de evidencia |
| `source_reference` | VARCHAR(128), NOT NULL | — | Referencia histórica al origen |
| `snapshot_data` | JSON, NOT NULL | — | Copia estructurada de la evidencia original |
| `captured_at` | DATETIME(3), NOT NULL | — | Fecha UTC de captura |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK player_reports, índice report_id; inicialmente una evidencia principal. Captura servidor de mensaje original y participantes/nombres/fecha o perfil público; denunciante debe ser participante. Sin FK obligatoria al mensaje depurable. Acceso administrativo auditado, no explorador general de mensajes. Retención T11.

### `player_notifications`

**Comentario SQL de tabla:** Notificaciones persistentes de acontecimientos relevantes para personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de notificación |
| `player_id` | INT UNSIGNED, NOT NULL | — | Destinatario |
| `event_key` | VARCHAR(128), NOT NULL | — | Identificador estable idempotente |
| `category_code` | VARCHAR(32), NOT NULL | — | Categoría funcional |
| `notification_type` | VARCHAR(64), NOT NULL | — | Código estable del tipo |
| `severity` | VARCHAR(16), NOT NULL | — | Importancia visual |
| `data` | JSON, NOT NULL | — | Parámetros autorizados de representación |
| `reference_type` | VARCHAR(32), NULL | — | Tipo de referencia relacionada |
| `reference_id` | BIGINT, NULL | — | Identificador del elemento relacionado |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva del acontecimiento |
| `read_at` | DATETIME(3), NULL | — | Fecha UTC de lectura |
| `expires_at` | DATETIME(3), NULL | — | Vencimiento opcional del aviso |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,event_key); FK players. Referencias de navegación no sustituyen FK de dominio. Índices destinatario/lectura/fecha/expiración. Códigos+parámetros localizados en cliente, texto admin original. Mensajes privados no generan duplicado; toast no elimina persistencia. Marcar todas hasta corte confirmado, sin marcar nuevas simultáneas; garantizar corte de orden de confirmación, detalle T04/T06.

### `outbox_events`

**Comentario SQL de tabla:** Acontecimientos técnicos persistidos atómicamente con estado del juego.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de evento |
| `event_key` | VARCHAR(128), NOT NULL | — | Identificador idempotente del acontecimiento |
| `public_uuid` | CHAR(36), NOT NULL | UNIQUE | Identificador público UUID v4 inmutable del acontecimiento |
| `event_type` | VARCHAR(80), NOT NULL | — | Código estable de evento |
| `schema_version` | INT UNSIGNED, NOT NULL | — | Versión del contrato de datos |
| `aggregate_type` | VARCHAR(40), NULL | — | Tipo de entidad principal afectada |
| `aggregate_id` | BIGINT, NULL | — | Identificador de entidad afectada |
| `aggregate_revision` | BIGINT, NULL | — | Revisión autoritativa de entidad |
| `correlation_key` | VARCHAR(128), NULL | — | Clave de correlación de acción |
| `payload` | JSON, NOT NULL | — | Datos técnicos autorizados del acontecimiento |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `expires_at` | DATETIME(3), NULL | — | Fecha UTC límite de utilidad |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(event_key); no Event Sourcing. Solo datos autorizados para TODOS los destinos; eventos separados si diferente visibilidad. Estado y evento en mismo commit; no credenciales ni datos innecesarios.

### `outbox_event_targets`

**Comentario SQL de tabla:** Destinatarios y estado de distribución de eventos técnicos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de destino |
| `outbox_event_id` | BIGINT, NOT NULL | — | Acontecimiento asociado |
| `audience_type` | VARCHAR(32), NOT NULL | — | Tipo de ámbito de distribución |
| `audience_key` | VARCHAR(128), NOT NULL | — | Clave canónica de destinatario o canal |
| `status` | VARCHAR(24), NOT NULL | — | Estado de distribución |
| `available_at` | DATETIME(3), NOT NULL | — | Fecha UTC desde la que puede procesarse |
| `attempt_count` | INT UNSIGNED, NOT NULL | — | Intentos de distribución |
| `claim_token` | CHAR(36), NULL | — | Identificador de reclamación vigente |
| `claimed_by` | VARCHAR(80), NULL | — | Instancia responsable |
| `claim_expires_at` | DATETIME(3), NULL | — | Vencimiento de reclamación |
| `dispatched_at` | DATETIME(3), NULL | — | Fecha UTC de entrega al transporte |
| `last_error_code` | VARCHAR(64), NULL | — | Código saneado de fallo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK outbox_events; UNIQUE(event,audience_type,audience_key); índices status,available_at,id y status,claim_expires_at. pending/processing/dispatched/expired/requires_review. dispatched no significa recibido. Reclamación caducable, cinco reintentos ante fallo técnico, no error si no hay destinatario conectado; revalidar autorización actual.

## Reglas e integración

### Presencia y perfiles

REST y WSS conjuntamente válidos para cada misma instancia; una conexión válida basta para presencia del personaje. Sesión válida sola no implica presencia. Cierre de una de varias no desconecta; al perder última se cancelan negociaciones directas pendientes, no combates iniciados. Reconexión efectiva en Nul reinicia alerta según GDD; no confundir reconexión de dispositivo con desconexión real de personaje. Revocación vence presencia y autorización aunque socket siga físico. T07/T11: heartbeat, tolerancias, vínculo, credenciales, latencia y recuperación. Presencia espacial derivada de ubicación y operaciones, no duplicar posiciones. Solo jugadores conectados físicamente en el mismo cuerpo o punto de entrada, no tránsito, ni recuentos en otros cuerpos. Perfil remoto básico nombre/avatar/raza/reconocimiento elegido; amigo remoto añade presencia, no ubicación. Local añade nave, actividad y protección PvP según autorización. Buscar por prefijo normalizado ≥3 caracteres, máximo20, incluye offline, alfabético/desempate ID. Nombre mínimo6 tras trim, sin emojis, espacios interiores permitidos; no excepción de nombres cortos. Sin listado global, búsquedas patrimoniales o radar.

### Amistades, mensajes, bloqueo y denuncia

Límites configurables: 100 amigos, 20 solicitudes salientes y 100 entrantes pendientes, caducidad 7 días, espera 24 h tras rechazo para mismo remitente/destinatario. Vencidas no cuentan. Bloquear personajes por ID creciente, revalidar ambos límites y bloqueos, cruzadas aceptan una relación; si límite lleno mantener solicitud original. Amistad sin consecuencias diplomáticas, económicas o PvP. Mensajería incluso desconocidos, gratuita, sin máximo de conversaciones, texto plano utf8mb4, sin recibos lectura, cursor privado monotónico y contadores de mensajes entrantes conservados. Paginación por secuencia, bandeja por último mensaje conservado y desempate estable, nombre/avatar actuales. Límites globales por remitente, concurrencia/idempotencia; no contadores materializados inicialmente. No HTML ejecutable. Retención90 días, conservar conversación y secuencia si vacía; recalcular última fecha al depurar.

**Precisión expresa del usuario (10 dic):** compartir ubicación inserta texto editable con nombre público y denominación original derivada de coordenadas S#{X}#{Y}, p.ej. «Estoy en el sistema Nueva Esperanza (S#37#84), planeta Aurora.»; natal «Sol (S#0#0)». No repetir si nombre actual ya coincide; indicar luna/punto de entrada según contexto. Deshabilitar inserción durante viaje/rescate, permitir escribir. Texto voluntario estático, sin seguimiento, navegación, transferencia cartográfica ni ubicación de terceros. No nueva columna, coordenadas inmutables de universe_nodes. Véase SOC-08.

Bloqueo unilateral impide mensajes, solicitudes y comercio directo en ambas direcciones; conserva historial, no afecta bazar/PvP. Cancelar negociación pendiente y liberar reservas, no revertir confirmada; coordinar Trade y bloqueo con orden T06. No aviso explícito al bloqueado. Denuncias 5/día, motivos definidos, captura servidor, revisión manual procedente/desestimada, una denuncia procedente no sanciona automáticamente. Evidencias separadas de mensaje que caduca, conservar según T11; auditar consultas. Suspensión revoca sesiones, invalida presencia, no destruye patrimonio ni cancela bazar legítimo; restricción social y cambio nombre según parte12.

### Notificaciones y Outbox

Historial de dominio fuente de verdad; registro de a bordo presentación; notificaciones persistentes avisos; Outbox distribución técnica. Categorías navegación, exploración, extracción, economía, combate, bases, misiones, progresión, social y administración; catálogo de tipos T04/T07. Lectura entre dispositivos, contador separado del de mensajes, toast configurable no elimina avisos. Ejemplo base.construction.completed con baseName, level y capacity; traducción ngx-translate, texto propio sin traducir. Retención ordinaria90 días configurable por categoría, avisos admin política específica pendiente. REST comandos/consultas, WS eventos/presencia. Eventos versionados id,type,version,timestamp,data; BIGINT y revisiones como string, no delta sin revisión intermedia. Revisiones absolutas aplican si recibida>local, delta exige continuidad, hueco resync REST, también respuestas HTTP retrasadas. Suscripción y distribución autorizadas, ámbitos global/sistema/ubicación/operación compartida/personaje/admin; no filtrar información de lugares desconocidos ni enviar a quien perdió acceso. Invalidation sin contenido sensible cuando proceda.

Consumidor inicialmente dentro de daemon WS, addEventSource() del plugin2.0.0, polling independiente 5s configurable, 100 destinos/lote, cinco reintentos automáticos, un consumidor. PDO síncrono: medir impacto del event loop, lotes y consultas breves; no tercer proceso ni Redis inicialmente. FPM/worker insertan eventos/destinos en misma transacción; no sendToUser directo a proceso distinto. Crash tras envío puede duplicar; resync REST tras reconexión, no replay garantizado ni esperar indefinidamente a offline. Eventos privados diferenciados por audiencia; `dispatched` no garantiza navegador recibió. Canales ejemplos game.global, system.48, location.48.216, combat.814, trade.192, player.37, admin.operations; contratos definitivos T07. Ejemplos tipos presence.changed, navigation.arrived, operation.completed, ship.active.changed, inventory.changed, wallet.changed, combat.turn.resolved, nul.encounter.changed, mission.progress.changed, achievement.unlocked, friendship.changed, message.created, notification.created, system.status.changed. RealtimePublisherInterface desacopla transporte. Depurar en lotes, conservar incidencias hasta resolución y separar retención de eventos de estado duradero.

### Pruebas necesarias

Pérdida REST con WS activo; cierres múltiples y revocación; reconexión después de vencimiento, cierre retrasado, Nul; solicitudes cruzadas, última plaza y caducidad; creación conversación concurrente, doble envío, rate limit multipestaña, cursor atrasado; bloqueo contra confirmación trade, denuncia antes de caducidad y evidencia conservada; suscripciones ajenas; rollback sin evento, crash tras envío, duplicados/desorden, offline varios días, separación admin/juego. Pruebas reales MariaDB/WS, no solo mocks.

## Inventario de tablas

**13 tablas, 139 columnas.** `player_connections`, `player_presence`, `player_friendships`, `player_friend_requests`, `private_conversations`, `private_conversation_members`, `private_messages`, `player_blocks`, `player_reports`, `player_report_evidence`, `player_notifications`, `outbox_events`, `outbox_event_targets`.

## Precisiones aprobadas T04.5.9

Ver [contratos sociales](../game-api/09-social-communications.md). Solicitud puede enviarse sin plaza de amistad, aceptación verifica ambas; no crear amistad duplicada. Bandeja cursor30/max100, conversación materializada al primer envío, consultas no marcan leído, beforeSequence/afterSequence excluyentes, orden ascendente de respuesta; cursor monotónico privado, contador mensajes entrantes conservados. Rate limit exitosos global por remitente, no replay; 429 Retry-After. Bloqueo propio visible pero no dirección inversa, error genérico, no revertir comercio confirmado. Denuncias propias consultables sin notas internas/sanciones ajenas; no autodenuncia ni mensaje propio/ajeno. Restricción social permite responder recibidas, leer, bloquear y denunciar. NOT-01 corte opaco vinculado a destinatario, serializar inserciones/asignación ID y obtención de corte por jugador; orden exacto y prueba contra commit fuera de orden T06. No nuevas columnas; no asumir que MAX(id) basta. Lecturas y contadores entre dispositivos propios, no recibos. Notificación ordinaria90d, expiración no altera estado de dominio; retención admin/evidencia T11. No tabla de contadores inicialmente. Proteger autorización de distribución vigente; resync REST.

## Integración v0.11.0

Denuncias finalizadas no reabiertas ordinariamente; resolución con sanción opcional atómica y notificación privada al denunciante. Acceso evidencia explícito auditado antes de devolver; no texto en auditoría, retención independiente pendiente. Rectificación excepcional vía corrección; no cambia medidas automáticamente. Aviso administrativo individual en player_notifications, no duplicar global ni chat; no editar entregado. Distribución Outbox no prueba recepción; diagnóstico no consume ni reenvía, autorización vigente. [Moderación](../admin-api/05-moderation.md) · [Sistema](../admin-api/08-maintenance-system-audit.md).

## Precisión técnica T07.1–5 (v0.20.0)

[T07](../realtime.md) prevalece sobre ejemplos iniciales de canales/envelope. Hashes privados, consumo de ticket único y proof por instancia; no resucitar vigencias. Normal presencia jugable; readonly conexión técnica. Min vigencia de conexión, max agregado, epoch por transición, autoridad antes de ataque. No tablas de canales. Canales internos game:system/player:<id>/location:<system>:<body|entry>/combat:<id>, automáticos salvo combate explícito. Outbox y audiencia específica T07.6–7, resync T07.8. No nuevo campo de eventId público aún; el ID opaco se concreta T07.7.

## Cierre T07 (v0.21.0)

[T07.7](../realtime/07-outbox-distribution.md): public_uuid único, estable en reintentos, no exponer ID/event_key. Dispatched y dispatched_at conclusión técnica incluso si audiencia vacía, no recepción. Seis intentos automáticos máximo, lease30s, expiración y retención técnica separadas. [Catálogo](../realtime/06-event-catalog.md) y [resync](../realtime/08-resynchronization.md) prevalecen sobre ejemplos anteriores; sin tablas nuevas.

## Cierre T11.10–11
Límites sociales existentes sin cambio; intentos técnicos distintos de envíos exitosos. Mensajes90d desde envío, invisibles al vencer antes de purga; mantener secuencias/cursores y recalcular última fecha. Avisos ordinarios90d, admin individuales180d, solicitudes terminales30d, evidencias independientes 90d tras descarte/1 año tras procedente, pendientes hasta resolución con revisión. Conexiones terminales7d, instancias30d si sin referencias, Outbox terminal7d sin purgar incertidumbre. Cierre personaje termina nuevas relaciones/interacciones y retira identidad en proyecciones; derechos de terceros/retención conforme T11.11. No cambios de columnas.
