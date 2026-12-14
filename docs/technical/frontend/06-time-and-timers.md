# T08.6 — Temporizadores, reloj y estado reactivo

**Aprobado · TDD v0.23.0.** [Índice](../frontend.md) · [Reloj autoritativo T06.1](../action-engine/01-clock.md) · [Resync](../realtime/08-resynchronization.md) · [Fórmulas](../calculation-rules.md).

## Referencia temporal

ApiVoid autoridad; UTC ISO 8601 con ms, tiempo efectivo distinto de resolución real. `ServerClockService`: capturar monotónico al enviar (t0) y recibir (t1) una respuesta correlacionada de origen/generación válidos. RTT=t1−t0; estimación al recibir = meta.serverTime+RTT/2; avanzar desde t1 por performance.now(), no Date.now(). Es aproximación, no NTP ni autorización: procesamiento, asimetría y retraso tras timestamp influyen. serverTime generado al preparar respuesta; effectiveAt de evento espontáneo no es muestra RTT. No usar reloj del cliente para validar plazos reales. No endpoint de hora nuevo.

Muestras candidatas: últimas 8, ventana 60s, preferir menor RTT reciente (preferente <=500ms, máximo ordinario 2000ms), marcar aproximada si sólo muestras de mala calidad; referencia stale tras 60s sin muestra útil. Bootstrap, REST y heartbeat WS correlacionado (15s según T07), rechazar antiguas generaciones y respuestas no válidas. No reemplazar muestra mejor por otra lenta sin razón; distinguir desconocido, aproximado, sincronizado y pendiente de verificar. Correcciones de referencia pueden aumentar contador, no forzar monotonicidad UTC estimada; suavizar sólo animación, no fechas ni comprobaciones. Deriva/corrección importante exige revalidación; umbral exacto pendiente de pruebas.

## Ticker y vigilancias

`TimeTickerService`: planificador visual común, Signals 1s ordinario, 100ms combate/progreso rápido visible, rAF sólo animaciones que lo necesitan. Consumidores según visibilidad/demanda; liberar al destruir, no 60FPS permanente ni intervalo por contador. Heartbeats y monitor de plazos independientes del ticker. No decrementar segundos acumulados. restante=max(0,fin−ahora), progreso=clamp((ahora−inicio)/(fin−inicio),0,1), si duración desconocida/ inválida progreso indeterminado. Al cero «Finalizando…», no resultado, ubicación, recursos, casco ni turno inventados. Cancelación y vencimiento los valida servidor. Tiempos visuales redondear segundos hacia arriba; combate puede mostrar décimas; días/horas localizados. Fechas locales sólo presentación; ciclo 03:00 UTC fijo, sin DST.

`DeadlineMonitorService`: vigilar entidad/tipo/revisión, sustituir o retirar al llegar confirmación, no consultar cada tick. Candidatos nextTurnAt+2s, fin operación+2s, alerta Nul+2s; misiones/publicaciones visibles +5s. Adaptar a perfil worker/outbox (dev 5s cada uno); backoff creciente acotado, una consulta en curso vía QueryCoordinator, sin busy loop ni polling normal de cada turno, respetar 429. Repetir controladamente si sigue pendiente; recuperar snapshot/historial autorizado y retirar al terminar o perder contexto. Cadencia repetida aprobada en T13.12 (ver checkpoint v0.44.0); T12 mide carga. Vistas no activas dirty; estados críticos globales vigilados. Nul/huida/rescate/combate y protección no disparan mutaciones por alcanzar cero. No congelar tiempo real en mantenimiento.

## Escudo

SHIP-04 sólo proyección fuera de combate y con referencia autorizada. Sref es valor consolidado a referenceAt, tasa efectiva r por minuto, Smax; S=min(Smax,Sref+Smax*r*max(0,(t−max(referenceAt,regenerationStartsAt))/60000)), t en ms. Ejemplo 150/500, 10%/min, espera60s: t=120s da200, t=480s da500. Si referencia ya contiene200 a120s, no volver a sumar desde60s. Sin regeneración durante combate, sin casco pasivo. Invalidar al impacto, cambio de reglas/equipo, inicio/fin combate o contexto; no proyectar con datos stale/incompletos o no autorizados como estado confirmado. DTO efectivo debe documentar referencia/tasa/elegibilidad sin duplicar regeneración, validar semántica y precisión durante implementación; no nuevas columnas ni cálculo de daño cliente.

## Suspensión y archivos

visibilitychange, pageshow (incl. bfcache), online/offline disparan verificación; monotónico puede no avanzar igual al suspender equipo. Diferencia entre delta Date.now y delta monotónico >1000ms candidata como detector, nunca autoridad; volver a primer plano marca reloj por verificar, validar vigencias y refrescar estado/tiempo antes de acciones. No keepalive artificial. Mantener fecha contractual, no extrapolar indefinidamente.

`core/time/{server-clock.service.ts,server-clock.models.ts,time-ticker.service.ts,time-source.ts,duration.utils.ts}` con specs; monitor de negocio candidato `game/synchronization/deadline-monitor.service.ts` o planificador genérico core/time + adaptador game, para respetar core sin imports game. TimeSource inyectable y reloj de pruebas. T13: RTT alto/antiguo, saltos, suspensión, fronteras 0, escudo consolidado, liberación, turno perdido y worker retrasado. Sin implementación real.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.10](../testing/10-frontend-ui-pwa.md). T13.10: 36 UIVAL previstos; Vitest/TestBed/Playwright y dispositivos físicos, 108 cabinas×8 viewports×2 movimientos=1728 combinaciones teóricas, cobertura estructural completa en cambios visuales relevantes y capturas selectivas, WCAG AA objetivo, pseudolocalización dev-only, pruebas paquetes consumidores, mapa BigInt/LOD, órbita determinista/reloj, dos builds PWA, labs excluidos. Admin sin SW, preview sin juego, dispositivos modernos. PRNG visual/perfiles/escala, tolerancias, watchdog repetido/umbral de corrección y versiones mínimas pendientes; no pruebas Angular ni dispositivos ejecutadas.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

[T13.12](../testing/12-joint-validation-closure.md). DeadlineMonitorService: primera consulta tras vencimiento +2s turno/operación/Nul, +5s misión/publicación visible, adaptar a perfil worker/outbox. Si pendiente, siguientes esperas 2/4/8/16/30s, luego30s mientras necesario; desde final de consulta, una equivalente en curso, respetar Retry-After, sustituir/retirar vigilancia por confirmación o pérdida de contexto. No polling permanente ni mutaciones al llegar a cero. Configurable, T12 mide; umbral de corrección reloj pendiente.
