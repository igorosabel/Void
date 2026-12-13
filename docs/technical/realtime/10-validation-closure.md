# T07.10 — Validación conjunta y cierre

**Aprobado · TDD v0.21.0 · 12 de diciembre de 2026.** [Índice](../realtime.md) · [Referencia](validation/README.md).

T07.1–10 cerrado como diseño, T01–T07 7/15 (46,7 % por bloques); siguiente T08 arquitectura frontend. REST autoridad comandos/consultas; WSS eventos, presencia, suscripciones. Monolito modular, procesos FPM/WS+Outbox/worker/tasks, BD autoridad. No Redis/broker inicialmente. Reglas de T06, presencia Nul, reserva oculta, no nuevos ataques a desconectado y continuidad de contratos preservadas.

Precisiones finales aprobadas: confirm inicial REST máximo30s desde autenticación WS (independiente de expiry admisión; también exige WS/sesión/instancia/generación vigentes, frontera exclusiva); UUID público persistente; seis claims automáticos máximo, abandonado consume salvo evidencia infra (tratamiento exacto T13); cursor REST no avanza por último WS; amigo sólo ID/estado sin epoch/revisión privada; readonly canal sistema y contenido privado autorizado para consulta, sin L/C; pérdida silenciosa mitigada por heartbeat enriquecido/vigilancia/reconciliación. No garantía de entrega ni detección instantánea.

Referencia Python3.10+ sin dependencias: 33 checks nombrados, 16384 combinaciones de presencia (4^6×4), 120 permutaciones snapshots, 6 órdenes correlación, seis claims y fencing, cursor filtrado, privacidad amigo. Ejecutar `python3 docs/technical/realtime/validation/validate-realtime.py` desde raíz, compara bytes con results.json. Modelo reducido, no SQL, navegador, PHP/plugin real, Angular, AsyncAPI/Ajv, carga ni seguridad criptográfica. Conservar T05/T06 referencias sin cambios. Casos pendientes: pérdida silenciosa y buffer real, concurrencia, revocación, expiración y backoff infra, autorización contextual, generaciones, compatibilidad protocolo, control y prioridad, regeneración y precisión. No declarar integración certificada.

## Estado y dependencias

209 tablas/2149 columnas (T07 +3: ws_ticket_hash,rest_proof_hash,public_uuid), 371 REST (208 juego,163 admin),119 cálculos,5 acciones WS,58 eventos públicos,3 controles internos,32 tipos de notificaciones,14 sugerencias OFW10,5 plugin. Sin DDL ni código de producción. [Plan de las dos librerías](../asyncapi-to-angular-development-plan.md) para conversación separada. Usuario confirma abordar mejoras genéricas: evitar workarounds permanentes; no inventar releases ya publicados. S01–04 previstas antes de integración definitiva, S05 automatización posterior no bloqueante. Versiones definitivas y secuencia T15. T08 estado/rutas/DI, T09 UI/alertas/avisos, T10 supervisión y recuperación administrativa concreta, T11 sesión/criptografía/JSON estricto/retención, T12 SQL/loop/carga, T13 pruebas integración, T14 despliegue, T15 plan dependencias. Mantener pendientes previos T05/T06, rescate ordinario y GDD cierre parcial. No empezar producción hasta T15.

## Actualización v0.31.0

[Plugin 2.1.0](../websocket-v2.1.0.md) cumple WS-S01–04; WS-S05 no bloqueante. No certificar pruebas de integración de Void por suite del plugin. T11.6/T11.7 seguridad, T12 rendimiento, T13 integración y recuperación Outbox; referencias y recuentos T07 conservados.
