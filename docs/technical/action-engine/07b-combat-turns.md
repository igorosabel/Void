# T06.7B — Turnos, daños y preparación de huidas

**Aprobado · TDD v0.18.0.** [Fórmulas](../calculation-rules.md) · [T06.7A](07a-combat-start.md) · [Referencia reproducible](validation/combat-turns/README.md).

## Calendario y daño

Turno k a t0+3000*k ms, k=1..40; alternancia fija de iniciativa, 20 rondas, máximo 120s. Turno omitido por huida cuenta y se persiste con potencia/daños cero, estado sin cambio. No desplazar calendario por retrasos/reintentos. Ataque A, escudo S, casco H, blindaje B como fracción cap .75, arma factores fS/fC: equilibrada 1/1, rápida 1.2/.9, pesada .9/1.2. Absorción exacta s=min(S,A*fS), potencia restante r=max(0,A−s/fS); daño bruto de casco r*fC*(1−B); si r>0 aplicar mínimo 1 punto, limitado por H; si r=0 daño cero. Cuantizar sólo daños finales a 6 decimales (más próximo mitad hacia arriba), limitar a estado existente, restar daños cuantizados para persistir. No calcular r desde absorción redondeada ni usar float autoritativo. Ataque/casco/escudo DECIMAL(18,6), velocidad efectiva 9 decimales; racionales/micropuntos o decimal exacto, comprobar overflow en PHP. Ejemplo A120, S72, H500, B25%, rápida: daño escudo72, casco40.5. Casco cero termina sin contraataque. Sin RNG ofensivo aparte de iniciativa.

Escudo no regenera en combate ni durante huida. Fuera: espera 60s, tasas equilibrado 10%, reforzado 7%, rápido 15% de máximo por minuto. Calcular desde referencia persistente, sin actualizar por consulta ni acumular redondeo por polling; consolidar cuando mutación lo exige.

## Huida

Duración `ceil(clamp(20/v,10,40)*1000)` ms, velocidad relativa pulso positiva. Coste `ceil(0.05*capacidad básica I*factor consumo efectivo*10^6)` microunidades Veltrio; no depósito instalado. Parámetros efectivos fijados al inicio, catálogo definitivo pendiente. Reservar coste al empezar, consumir sólo al completar con éxito. Sin combustible, no crear intento ni omitir ataques. Mientras prepara no ataca, sí recibe daño. Sin probabilidad adicional, si sobrevive hasta vencimiento escapa; permanece ubicación. Cancelación manual estrictamente anterior al vencimiento libera reserva y progreso, no recupera ataques pasados; inhibe automatismos resto del combate, permite otra manual. Derivar inhibición del historial, no campo nuevo. Intentos secuenciales, una preparación activa por participante; nuevas reservas distintas. Protocolos never, immediate, shield_empty, hull_threshold; evaluar al inicio y después de eventos no terminales, exacto 100*H≤umbral*Hmax; siguen offline, Nul nunca huye.

Estados preparing→completed (flee_success, mutual_flee), cancelled (player_requested, combat_timeout), interrupted (combat_defeat, opponent_defeat, opponent_fled); terminales no reactivables. Motivos orientativos de catálogo. Liberar reservas salvo éxito.

## Orden exacto de acontecimientos

Para un instante efectivo, una única transacción: (1) turno programado, incluido omitido; (2) derrota si casco cero; (3) huidas vencidas de supervivientes; (4) límite 120s si sigue activo; (5) automatismos si sigue activo; (6) nuevas intenciones manuales sólo tras reconciliar todos los programados vencidos, revalidando bajo locks. Impacto letal gana a huida; no letal recibe daño y escapa; turno propio coincidente omitido; ambas huidas vencidas con ambos vivos mutual_flee y ambos consumen; si una vence antes, otra se interrumpe; huida justo 120s precede timeout; incompleta libera al timeout. Cancelar al vencer huida no evita éxito, cancelar al vencer turno no recupera ataque. No botín ni vencedor por huida mutua/simple o timeout.

Próximo efectivo=min(próximo turno, huidas activas, límite); `next_run_at` disponibilidad técnica (backoff), no alterar calendario. Agrupar todos los programados del mismo ms en una transacción, no insertar manuales entre impacto y huida. Recuperar turnos atrasados en orden, reevaluar resultado tras cada paso, no ejecutar posteriores a fin ni inventar decisiones manuales durante caída. Automatismos sí se aplican. Política de mantenimiento T06.9. Comprobar fencing, guardar turno/daño/estado/reservas/eventos y próximo paso o fin juntos; si terminal añadir efectos T06.7C. Historial previo confirmado se conserva.

## Validación

Referencia Python 3.10+ sin dependencias: 30 comprobaciones específicas y 1680 combinaciones numéricas, reproducidas. Iniciativa proporcionada como dato; combustible sintético, no valores definitivos, no persistencia/concurrencia, presencia, economía ni equilibrio 36 modelos. Ver [resultados](validation/combat-turns/results.json). Casos límite: absorción exacta, daño mínimo/cap, precisión, empate huida/impacto letal/no letal, omisión, mutual_flee, límite, combustible insuficiente, automatismos, cancelación y recuperación atrasada. Producción PHP debe reproducir referencia y pasar integración MariaDB; no DDL ni código de producción.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.3](../../consolidation/03-navigation-recovery.md) fija referencias versionadas pulso0,20 UA/s, consumo1,50, capacidad120; relativa=v/0,20, coste huida ceil(6*c/1,50*1e6) micro, duración previa intacta. No depender de depósito instalado ni cambios comerciales de Impulse I. [Siete escenarios Specter](../../consolidation/validation/README.md) exactos, no alteran referencia histórica T06.
