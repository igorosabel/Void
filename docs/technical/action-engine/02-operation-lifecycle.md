# T06.2 — Ciclo de vida de las operaciones

**Aprobado · TDD v0.17.0.** [Índice T06](../action-engine.md) · [Modelo T03.7](../data-model/07-operations.md) · [Admin](../admin-api/06-operations-incidents-corrections.md)

## Estados y transiciones

Estado conexión/presencia, ocupación principal, procesamiento y resultado jugable son dimensiones separadas. `player_active_operations` PK player_id es autoridad de ocupación; no is_busy duplicado. Un combate puede ocupar ambos participantes con una operación. Sin fila activa no implica elegibilidad automática. No cola voluntaria.

| Estado | Reclamación | next_run_at | Ocupación principal |
|---|---|---|---|
| pending | No | Informado | Conservada |
| processing | Sí (puede estar caducada hasta recuperar) | Fecha del paso reclamado/disponibilidad | Conservada |
| requires_review | No | NULL | Conservada |
| completed | No | NULL | Liberada o sustituida atómicamente |
| cancelled | No | NULL | Liberada o sustituida atómicamente |
| failed | No | NULL | Liberada o sustituida atómicamente |

Transiciones: nuevo→pending; pending→processing; processing→pending (paso correcto, reintento o aplazamiento); processing→completed; pending→cancelled (legítima); processing→requires_review (incidencia); requires_review→processing (intento administrativo); requires_review→failed (aborto específico seguro). Recuperación de lease caducado processing→pending o requires_review. Interrupción concurrente no invalida reclamación arbitrariamente; resolver protocolo causal y transaccional. Terminales completed/cancelled/failed no reabribles; correcciones posteriores auditadas y compensatorias. requires_review no terminal, mantiene compromisos y bloquea acción principal y ataques incompatibles; no inmunidad activable. failed no es derrota ni agotamiento automático de reintentos.

`completed_at` solo completed, `cancelled_at` y `cancellation_reason` solo cancelled, `resolved_at` terminal real, limpiar los tres campos de claim al salir de processing; revisión creciente para mutaciones relevantes; rules_version inmutable. Diferenciar revisión técnica de vista pública, protocolo final T07. `next_run_at` no es fuente causal para retry.

## Contratación y finalización

Reconciliar antecedentes (pueden confirmar en otra transacción); validar requisitos bajo plan de locks; fijar contrato, versión, tiempos, sorteos/compromisos; reservar o consumir según dominio; crear operations, tablas específicas, participantes y ocupación; eventos Outbox; commit único. Rechazo de negocio no crea failed. No duplicar contratos en un JSON genérico. Ejemplo viaje: nave, origen/destino, pasos, distancia, motor/velocidad, combustible cobrado al inicio, duración y versión fijados; editar ruta/equipamiento o reglas posteriores no altera contrato.

Operación de un paso espera pending; multipaso conserva ID, ocupación, participantes; después de paso correcto vuelve pending con próxima ejecución. Combate no crea operación por turno. Finalizar en una transacción: resultados, movimientos, reservas consumidas/liberadas, estadísticas, misiones, vestigio cuando proceda, estado, ocupación, Outbox. Entrega automática offline, no botón reclamar. Ejemplo 32 hierro: yacimiento restante 10000→9968, reservado32→0, carga20→52, capacidad reservada32→0; sólo al finalizar. Derrota/huida/empate son completed con resultado del dominio; rescate por derrota (60 min) reemplaza ocupación en la misma transacción de resultado, pérdidas y premios. No cola voluntaria.

## Catálogo de actividades

| Acción temporal | Cancelable | Continúa offline |
|---|---|---|
| Viaje interestelar / interno | No | Sí |
| Exploración / extracción mineral o gaseosa | Sí | Sí |
| Reparación de casco / recarga solar | Sí | Sí |
| Construcción / ampliación base | Sí | Sí |
| Asistencia ordinaria / económica / reconciliación | Sí | Sí |
| Combate PvP / Nul | No | Sí |
| Rescate por derrota | No | Sí |
| Rescate ordinario | Pendiente | Sí |

Huida es preparación dentro del combate, no segunda principal. Escáner, comercio, equipar y repostar instantáneos, rutas/aceptar misión/chat según restricciones del dominio, regeneración escudo pasiva; subasta y caducidad misión vencimientos de su tabla. No crear operations artificiales. Desconectar no cancela acción ordinaria; reglas de presencia, trades y Nul conservadas.

## Cancelación e interrupciones

Sin resultado parcial. Antes del límite efectivo y elegible: cancelar exploración sin conocimiento/recompensa; extracción libera natural/carga; reparación libera créditos sin modificar casco; construcción libera materiales/créditos/plaza; ampliación libera materiales/créditos; recarga no combustible; asistencia ordinaria conserva encargo, pierde progreso; reconciliación libera uso de ciclo; asistencia económica sin créditos, libera compromisos. Compromisos y ocupación se resuelven atómicamente. Códigos `player_requested`, `pvp_interruption`, `nul_interruption`, `admin_requested`; no disconnected ni technical_error. Texto admin detallado en auditoría. Cancelación administrativa ordinaria misma elegibilidad temporal, sin requisito de presencia. Ataque autorizado interrumpe acción elegible y ocupa combate en la misma transacción; si no se crea combate no se cancela actividad. Antecedentes vencidos prevalecen, empate finalización ordinaria (T06.4); detalles T06.7.

## Fallos, revisión y administración

Fallo recuperable conserva contrato, reservas, sorteo, fecha efectiva; retry_count y política [T06.5](05-claims-idempotency.md). Agotamiento o inconsistencia no reparable → requires_review. No siguiente ejecución automática; bloquear acciones incompatibles y priorizar incidencia. Consultas autorizadas y funciones compatibles permanecen. POST /api/v1/admin/operations/:operationId/retry: un intento explícito con revisión/razón y lease, mismo resolutor; no reiniciar presupuesto del paso ni historial. Si falla vuelve a revisión. Si paso intermedio correcto, nuevo paso normal. `operation_technical_abort` sólo estrategia de dominio segura y auditada: no simple cambio de status, resolver todos los efectos/compromisos (viaje ya cobrado, ubicación, descubrimiento, Nul). No abortos genéricos.

## Servicios y cliente

`OperationService`, `OperationResolverService`, `OperationResolverInterface`, resolutores bajo Service/Operation/Resolver (nombres orientativos). Registro cerrado tipo→resolutor, no clase arbitraria desde BD. DTO jugador: curso/finalizando/revisión como vistas derivadas, no estados nuevos; no token, actor técnico, trazas ni cantidad oculta. Admin sólo información autorizada y saneada. Revisiones detectan obsolescencia, no sustituyen locks. Pruebas previstas: dos dispositivos, desconexión, límite temporal, cancelación 99%, combate y rollback, derrota→rescate, retry sin sorteo nuevo, revisión/aborto, cambio reglas, terminal repetido. No código implementado.


## Consolidación R01.1–3 y T13 — v0.38.0

Rescate ordinario aprobado [R01.3](../../consolidation/03-navigation-recovery.md): no cancelable, gratis, 60 min, offline, tránsito protegido tras contratación válida, reconciliar ataque efectivo anterior/simultáneo elegible. No repara/reposta ni pierde bienes por rescate, conserva carga especial según vencimientos. No habilitar abortos técnicos genéricos. Precisión locks y elegibilidad R01.6; no ejecución integrada.
