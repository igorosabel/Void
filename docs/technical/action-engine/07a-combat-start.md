# T06.7A — Inicio del combate, participantes e interrupciones

**Aprobado · TDD v0.18.0.** [Combate funcional](../../combat.md) · [Modelo](../data-model/08-combat.md) · [API](../game-api/06-combat.md) · [T06](../action-engine.md).

## Admisión

Motor matemático común PvP/PvE, sin pilotaje, terceros ni disparos manuales. PvP requiere ambos conectados efectivamente REST+WS (al menos una instancia completa por jugador), casco positivo, nave activa, misma ubicación exacta (sistema y cuerpo, NULL cuerpo en entrada), fuera de tránsito, rescate, otro combate o revisión incompatible. Atacante sin acción principal; defensor puede tener acción cancelable. Natal y santuario protegidos para todos; PvP en ordinario/Nul, Nul sólo en sistema Nul. Defensor sin protección PvP vigente, pareja sin cooldown. Amistad/bloqueo social no cambian reglas. Consulta previa sin reserva ni efectos, confirma intención y cambios diplomáticos en dirección; revalidar todo al confirmar. Si cambian datos visibles relevantes pedir nueva confirmación; no revelar cambios privados de equipamiento.

Presencia y admisión comparten lock del personaje: desconexión confirmada anterior impide ataque, posterior a contratación no cancela combate; otra instancia conectada conserva presencia. Latencia detección/protocolo T07 pendiente. No periodo artificial de ataque offline. Nul pendiente elegible prioritario en cualquiera de participantes antes de nueva agresión PvP.

## Contratación atómica

Reconciliar antecedentes, planificar locks (incluidos terceros negociadores), adquirir y revalidar, fijar instante efectivo; interrumpir acciones cancelables y negociaciones directas pendientes de ambos; liberar sus reservas; consolidar casco/escudo; crear operación/combate/participantes/snapshots; determinar iniciativa, evaluar automatismos iniciales; aplicar diplomacia y revocar protecciones propias revocables; ocupar acción principal de participantes reales, historial/Outbox y commit único. Ante fallo no interrumpir ni aplicar diplomacia. Antecedentes ya confirmados no se deshacen. Extracción/exploración/reparación/recarga/construcción/ampliación cancelables según dominio; sin progreso parcial. Finalización ordinaria gana empate temporal con ataque; revisión incompatible bloquea ataque, no inmunidad elegible voluntariamente. Negociación con tercero cancelada y reservas liberadas en la misma transacción, no incorpora tercero al combate; bazar y compraventas confirmadas no se revierten.

Ataques simultáneos contra mismo objetivo o recíprocos: primera contratación válida confirmada gana, segunda revalida y rechaza; no ordenar por ID/antigüedad/velocidad. No equivale al desempate de descubrimientos previamente contratados. Agresor diplomático independiente de iniciativa. Un combate por jugador.

## Participantes y snapshot

Slot 1 agresor, slot 2 defensor PvP; PvE slot 1 jugador, slot 2 Nul, sólo un personaje real ocupado; Nul sin cuenta/nave propiedad ficticia. `operations`, `combats`, `combat_participants`, `operation_participants`, `player_active_operations`, `combat_equipment_snapshots`, `combat_parameters`. Fijar modelo, diez componentes instalados del jugador, ataque, máximos, blindaje, velocidad efectiva, factores arma, valor base de nave nueva equipada, reglas/versión y protocolo automático, parámetros de coste/duración de huida. Nul estadísticas del sistema, casco/escudo completos, nunca huye. Casco y escudo actuales evolucionan; consolidar regeneración a inicio efectivo, suspender durante combate. No modificar snapshot al publicar catálogo.

Iniciativa: velocidad efectiva pulso=velocidad motor×modelo×raza; cuantizar DECIMAL(18,9) más próximo empate hacia arriba; mayor inicia, empate sorteo uniforme 50/50 una vez, persistir `initiative_slot`. No resorteo. Turnos k=1..40 a t0+3000*k ms; ronda 6s, límite 120s; `scheduled_end_at` máximo, `next_run_at` primer acontecimiento técnico (puede ser huida antes del turno). T06.7B detalla fechas. Protocolo automático evaluado al inicio y tras eventos, nunca Nul.

## Diplomacia y protección

PvP al confirmar inicio: agresor −10 raza atacada, −5 aliada, +5 enemiga, 0 neutrales, clamp reputación personal; defensor sin cambio; resultado no importa. Ganancia positiva máximo una concesión autorizada por pareja dirigida atacante→defensor/24h y 10 puntos autorizados por civilización/24h, ventana móvil (t−24h,t], excluye concesión de hace exactamente 24h e incluye las previas confirmadas al mismo ms (consultar bajo lock del agresor). `requested_delta`, `allowed_delta`, `applied_delta`: límite computa autorizado, incluso si saturación +100 reduce aplicado. Ejemplo +98, autorizado5, aplicado2, margen consumido5. Sólo autorización positiva activa límite de pareja; registrar evaluaciones rechazadas, pérdidas sin límite PvP. Ataque voluntario confirmado revoca protecciones PvP/Nul propias revocables, nunca cooldown pareja; intento rechazado no revoca. Tras cualquier PvP ambos 120s protección PvP, pareja bidireccional (min ID,max ID) 30min. T06.7C resultados específicos.

## Privacidad y servicios

Antes: nombre/raza/modelo y nombre de nave/actividad general; durante: casco/escudo actual/máximo, daños y preparación de huida visible. No equipo privado, combustible, saldo, mercancía, protocolo automático ni probabilidades de victoria. Terceros sólo actividad general; informes privados. CombatService coordina Eligibility/Snapshot/Protection/PvpReputation/NulEncounter/Query; CombatEngine, InitiativeCalculator, DamageCalculator, FleeCalculator puros. Nombres orientativos.

Pruebas pendientes MariaDB: natal, offline, distinta ubicación, interrupción/extracción vencida, rollback de contratación, doble agresión/recíproca, negociación tercero, empate iniciativa, equipo inmutable, protección/cooldown, concesiones concurrentes, Nul prioritario. Sin cambios de esquema; presencia T07 y causalidad de Nul T06.7C/T07.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.4](../realtime/04-presence.md): vigencia por instancia min REST/WS/sesión/servidor, agregado max válido, frontera exclusiva, normal y generación vigente. Ataque revalida autoridad bajo lock jugador; caducidad anterior impide ataque aunque worker atrasado. Cierre de pestaña con otra válida no desconecta. Combate contratado continúa.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](../../consolidation/03-navigation-recovery.md): velocidad de pulso de referencia fija versionada 0,20 UA/s, iniciativa en unidad común y precisión9, empate persistido. Nul relativa preservada. Snapshot de consumo/velocidad y referencia no cambia durante combate.
