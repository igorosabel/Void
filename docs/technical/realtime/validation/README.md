# Void Universe — Referencia T07.10

Modelo reducido reproducible de reglas de diseño, sin dependencias externas. Python 3.10+; no es implementación de ApiVoid ni de los paquetes Angular. UUID y tokens de fixtures no son secretos ni ejemplos de generación segura.

```bash
python3 realtime_reference.py > /tmp/void-realtime-results.json
cmp results.json /tmp/void-realtime-results.json
```

Comprueba presencia conjunta por instancia, límites exclusivos, no resurrección, correlación por generación/acción/ID, revisiones exactas superiores a 2^53, invalidación durante una consulta, recuperación y fencing de destino, seis reclamaciones como máximo en presupuesto automático normal, separación cursor REST/número de turno y proyección mínima de amigo. Las combinaciones de presencia son 4^6 × 4 instantes; las 120 permutaciones de snapshots incluyen una repetición. Se comprueba un modelo en memoria, no la integración con SQL, sockets, navegador, PHP, AsyncAPI/Ajv o Angular. No mide carga ni garantiza entrega. Los casos de infraestructura, revocación concurrente, pérdida silenciosa, buffer, autorización contextual y generación se mantienen para T11–T14 y desarrollo de librerías. El contador de intentos incluye una reclamación abandonada salvo recuperación por evidencia de fallo de infraestructura según la política que se cierre para producción.
