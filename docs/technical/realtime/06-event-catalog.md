# T07.6 — Catálogo de acontecimientos WebSocket

**Aprobado · TDD v0.21.0.** [Índice](../realtime.md) · [Protocolo](02-message-protocol.md) · [Canales](05-channels.md) · [REST](../game-api.md).

58 códigos públicos, todos schemaVersion 1 inicialmente. P=canal privado, L=ubicación exacta, C=combate activo participante, G=sistema. E=estado completo equivalente a REST, I=invalidación, H=hecho histórico. Envelope T07.2, UUID público T07.7, subject con entidad/revisión real o null, UTC ms; campos de data listados aquí son contrato de diseño, DTO y tipos exactos se validarán contra REST/AsyncAPI durante implementación. IDs conforme tipo físico, cantidades exactas string, sin ORM bruto. Revisión sólo si cubre toda la representación; si no, invalidar. Nunca inferir cantidades de extracción reservadas. E aplica revisión superior únicamente entre representaciones equivalentes del mismo sujeto; I agrupa y recarga vista necesaria; H dedup y recupera historial. Notificación persistente separada. No evento por cada fila ni por cada heartbeat.

## Identidad, presencia y estado general (10)

| Código | Canal | Clase | data / reacción |
|---|---|---|---|
| system.status.changed | G | E | Estado público modo/mensaje/revisión, sin motivo interno; bloquear controles inmediatamente si incompatible |
| system.announcements.changed | G | I | Comunicados vigentes, recargar |
| system.rules.changed | G | I | Nueva versión, invalidar representaciones dependientes |
| player.identity.changed | P | E | Identidad propia REST, no proyección privada a amigos |
| player.preferences.changed | P | E | Preferencias completas propias |
| player.presence.changed | P | E | Propio: identidad/conectividad/generación; amigo: sólo ID público y conectado; sin epoch/revisión privada ni ubicación; si no hay revisión pública fiable consultar lista |
| player.reputation.changed | P | I | Reputaciones propias autorizadas, no puntuaciones internas |
| location.players.changed | L | I | {} ; refrescar lista propia actual, sin IDs de llegadas/salidas históricas |
| social.profile.changed | P | I | playerId de amigo autorizado; perfil público permitido |
| sanction.changed | P | I | Acceso propio; si ya no autorizado cerrar/revalidar sesión por REST |

## Navegación, exploración y operaciones (8)

| Código | Canal | Clase | data / reacción |
|---|---|---|---|
| operation.changed | P | I | operationId; consultar activo/detalle, cualquier transición relevante |
| navigation.location.changed | P | E | LocationState REST; actualizar ubicación y vistas dependientes |
| navigation.arrived | P | H | operationId,systemId,bodyId nullable; llegada confirmada |
| navigation.route.changed | P | I | {} ; ruta guardada |
| universe.knowledge.changed | P | I | {} ; mapa/conocimiento autorizado |
| universe.names.changed | P | I | tipo e ID de entidad previamente conocida y aún autorizada |
| exploration.completed | P | H | operationId,bodyId; resultado confirmado |
| extraction.completed | P | H | operationId,resourceId,quantity entregada string, nunca reserva antes de completar |

## Patrimonio (8)

| Código | Canal | Clase | data |
|---|---|---|---|
| ship.active.changed | P | I | {} |
| ship.changed | P | I | shipId |
| ship.equipment.changed | P | I | shipId |
| ship.fuel.changed | P | I | shipId |
| hangar.changed | P | I | {} |
| inventory.changed | P | I | inventoryId |
| wallet.changed | P | E | WalletSummary {balance,reservedCredits,availableCredits,revision}, todos string |
| base.changed | P | I | baseId |

Recuperar mediante rutas de naves/hangar/inventario/base; IDs de entidad cerrada sólo si referencia todavía autorizada, nunca datos de nuevo propietario. Escudo se representa a partir de referencia temporal autoritativa, no ticks WS de regeneración. Revisiones compuestas dependientes de reglas necesitan invalidación; no asumir que una revisión de fila cubre derivados.

## Comercio (4)

| Código | Canal | Clase | data |
|---|---|---|---|
| trade.changed | P | I | tradeId |
| bazaar.listing.changed | P | I | listingId |
| bazaar.bid.changed | P | I | listingId |
| bazaar.collection.changed | P | I | collectionId |

Ambas partes de trade, únicamente afectados del bazar, proyección por destinatario. No feed universal de pujas/ventas, mercados NPC se consultan por REST. Venta puede generar wallet.changed, listing.changed y notification.created por distintas finalidades.

## Combate, Nul y rescate (8)

| Código | Canal | Clase | data |
|---|---|---|---|
| combat.started | P | H | combatId,combatType pvp/nul; comprobar activo y suscribir antes de snapshot |
| combat.turn.resolved | C | H | sequence,turnNumber,roundNumber,attackerSlot,defenderSlot,shieldDamage,hullDamage,shieldAfter,hullAfter, indicador omitted/razón según proyección compartida |
| combat.flee.changed | C | H | sequence,slot,estado preparación/cancelación/finalización, únicamente dato compartido autorizado |
| combat.flee.own.changed | P | I | combatId, consultar coste/config propios |
| combat.finished | P | H | combatId,resultado propio; consultar informe y nuevo estado |
| combat.protection.changed | P | I | {} |
| nul.encounter.changed | P | E | NulEncounterState REST o null; null sin revisión fiable requiere reconsulta |
| rescue.started | P | H | operationId |

Ejemplo turn3 round2 A1 B2 shieldDamage="72.000000", hullDamage="40.500000", shieldAfter="0.000000", hullAfter="459.500000". Valores ilustrativos, no balance. Turno omitido tiene indicador y daños cero. Sin isSelf compartido, el snapshot identifica slot propio. No potencia interna, combustible, bodega, configuración automática, economía privada del rival. Inicio y final privados incluso sin suscripción; observadores sólo actividad local. Sequence cursor historial autorizado, turnNumber continuidad; los hechos privados pueden causar saltos de secuencia compartida. Recuperación 08.

## Misiones y ciclos (4)

| Código | Canal | Clase | data |
|---|---|---|---|
| mission.changed | P | I | missionId |
| mission.initiation.changed | P | I | {} |
| mission.special.changed | P | I | installationId |
| system.cycle.changed | G | I | cycleDate YYYY-MM-DD |

Mission.changed cubre aceptar/progreso/ready/entrega/abandono/expiry/fallo. Ciclo 03 UTC no certifica que reposiciones físicas terminaron; T06.8 prevalece. Recargar vistas diarias cuando corresponda.

## Progresión (6)

| Código | Canal | Clase | data |
|---|---|---|---|
| statistics.changed | P | I | {} |
| collection.changed | P | I | collectionType ships/resources |
| achievement.unlocked | P | H | achievementId |
| lore.fragment.discovered | P | H | fragmentId |
| leaderboards.changed | G | I | {} |
| activity.changed | P | I | {} |

Sólo vestigio descubierto, texto completo REST autorizado, no traducciones estáticas con spoilers. Rankings revalidan exclusiones. Registro de a bordo no historial WS alternativo.

## Social (10)

| Código | Canal | Clase | data |
|---|---|---|---|
| friendship.changed | P | I | {} |
| friendship.requests.changed | P | I | {} |
| conversation.changed | P | I | conversationId |
| message.created | P | H | conversationId,message{id,sequence,senderPlayerId,body,sentAt}, proyección REST de mensaje conservado |
| conversation.read.changed | P | I | conversationId, sólo lector |
| social.access.changed | P | I | {}, no revelar quién bloqueó |
| notification.created | P | H | PlayerNotification REST |
| notification.read.changed | P | I | {} |
| communications.summary.changed | P | I | {} |
| report.changed | P | I | reportId propio |

Mensaje ambos miembros, dedup id/secuencia con respuesta POST y REST; conservar acceso legítimo a historial pese a bloqueo. Revalidar caducidad/autoría, no HTML ejecutable. Lectura sólo propietario, no recibo al remitente. Contadores por GET resumen, nunca sumar por evento. Denuncias propias sin evidencia/medida ajena. No avisos persistentes por cada conexión/mensaje/turno.

## Notificaciones persistentes (32 tipos, catálogo distinto)

| Categoría | Códigos |
|---|---|
| Navegación (4) | navigation.arrived, rescue.completed, system.discovered, body.discovered |
| Exploración/recursos (3) | exploration.completed, extraction.completed, lore.fragment.discovered |
| Naves (1) | ship.repair.completed |
| Economía (6) | bazaar.bid.received, bazaar.listing.sold, bazaar.bid.accepted, bazaar.bid.released, bazaar.listing.expired, bazaar.collection.available |
| Combate (5) | combat.attacked, combat.victory, combat.defeat, combat.fled, combat.timeout |
| Bases (2) | base.construction.completed, base.upgrade.completed |
| Misiones (6) | mission.ready, mission.completed, mission.expired, mission.failed, mission.economic_assistance.completed, mission.reconciliation.completed |
| Progresión (1) | achievement.unlocked |
| Social (2) | friendship.request.received, friendship.accepted |
| Administración (2) | administration.notice, report.resolved |

Códigos/parámetros tipados, categoría, severidad, referencia autorizada, fechas/lectura/revisión REST. Traducción ngx-translate y catálogo autorizado; texto admin original. Ejemplo extracción resourceId12 quantity"38", reference operation1842. Agrupar avisos redundantes (puja ganada/recogida; extracción+vestigio), mantener hechos funcionales independientes. Alertas activas derivadas de estado, registro a bordo historial, notificación aviso leído/no leído, WS transporte. Retención funcional 90d ordinaria, administración pendiente. No inventar nueva mecánica por tipo de aviso; política exacta de agrupación/parametrización T09 y DTO implementación.

## Registro y reacción

EventRegistry / EventDefinition / EventCode / EventAudienceType / EventDeliveryType (nombres candidatos), EventProjectionService y EventAudienceService. Cada código fija versión, DTO, sujeto, clase, audiencia y política de proyección; no canal arbitrario elegido por componente. Proyecciones distintas crean eventos distintos. Readonly sólo contenido compatible con consulta autorizada; no L/C ni alertas que habiliten comandos; mantenimiento recupera status público. Dedupe de invalidación por entidad dentro de transacción. Ventana Angular 100ms ordinaria, críticas inmediatas, vistas no activas dirty; si invalidación durante GET mantener pendiente. Ejemplo extracción con vestigio/logro puede producir operation.changed, extraction.completed, inventory.changed, statistics.changed, collection.changed, lore.fragment.discovered, achievement.unlocked, activity.changed, notification.created, communications.summary.changed; sólo efectos reales, no diez GET obligatorios. Sin nuevas tablas/endpoints. 58 públicos, 32 notificaciones, cinco acciones WS. Esquemas ejecutables y equivalencia REST pendientes en implementación.

## Precisión T08.1–5 (v0.22.0)

[T08.3–4](../frontend.md): evento cartera sólo resumen; detalle REST incluye reservations y se invalida si revisión nueva. 58 códigos conservados; cobertura explícita de handlers tipados por dominio en Angular, sin duplicar receptores.
