# Void Universe — T08.10: referencia de arquitectura frontend

Fecha: 2026-12-12. Cierre T08 aprobado; TDD v0.23.0. Base documental TDD v0.22.0 (commit 87171b05b7eda14dff12689c68641ddd1a6a80cf).

Modelo reducido Python 3 sin dependencias externas ni reloj real, con datos ficticios. No es implementación del frontend, no prueba Angular, RxJS, navegador, red, Service Worker, MariaDB, APIs ni seguridad de producción. Las políticas son propuestas de diseño, no garantías de integración. El modelo comprueba ramas de políticas y propiedades de representaciones, no una simulación completa de la aplicación. En especial, el filtro de logs usa un catálogo mínimo de códigos y no acredita saneamiento del código real; la política de actualización no instala versiones; la comprobación de generaciones no cancela peticiones reales.

## Reproducir

```bash
python3 frontend_reference.py > /tmp/void-frontend-results.json
cmp results.json /tmp/void-frontend-results.json
```

La salida JSON debe coincidir byte a byte; los fallos generan una excepción y código de salida no cero.

## Casos

- 384 combinaciones de disponibilidad local de comandos (permiso del servidor independiente).
- 120 permutaciones de cinco representaciones de cartera, incluyendo revisiones mayores que 2^53 y detalle de reservas.
- Invalidación concurrente con consulta, fallo y single-flight; generaciones de sesión/conexión/idioma y ámbito de visibilidad.
- RTT, selección de muestras, expiración, reloj monotónico, detección de suspensión y vencimientos sin confirmación ficticia.
- Escudo fuera de combate con aritmética racional, consolidación en fecha de referencia y saturación; no regeneración en combate. Base a referenceAt, sumar sólo desde max(referenceAt, regenerationStartsAt).
- Fusión de preferencias de tres vías (base, borrador, estado remoto), sin envío automático de cambios.
- 192 combinaciones de política de actualización, incluidos incompatibilidad, actividad, comando pendiente/incierto y formulario sucio; verificar estado de nuevo antes de recargar.
- Registro circular 200 entradas, filtro por severidad, copia segura, descarte de campos arbitrarios y limpieza. showLog()/clearLog() se integrarán sólo en builds de desarrollo, no se implementan aquí.

Los valores de latencia, intervalos y cantidades de ejemplos no son mediciones. La protección real, interceptores, validación de contratos, lifecycle, caché PWA, rendimiento y recuperación ante fallos requieren pruebas Vitest/Playwright y de integración T13/T14. T11 definirá credenciales y revocación; no se persisten comandos pendientes en v1 por ahora.
