# T15.11 — A3: Preparación del lanzamiento público

**Aprobado como plan condicionado · TDD v0.52.0 · 14/12/2026.** [T15](../implementation-plan.md) · [A2](10-a2-private-testing.md) · [T11.12](../security/12-validation-closure.md) · [T14.12](../infrastructure/12-operational-validation-closure.md). No lanzamiento acordado ni ejecutado.

## Decisión y alcance

Sólo tras A2 y decisión expresa del usuario según experiencia, equilibrio, recursos, mantenimiento y potencial. Puede prolongarse privado o no lanzarse. v1 completo aprobado, VoidAdmin operativo, no monetización/publicidad/suscripciones/apps nativas ni ampliaciones nuevas por lanzamiento; bloque 09 refinado/fabricación sigue fuera. Dominio candidato voiduniversegame.com, api. y admin. como posibilidades; no disponibilidad comprobada, compra, proveedor, fecha ni capacidad comprometidos. Valorar servidor dedicado separado de otros sitios según mediciones CPU/RAM/DB/disco/red/recuperación/coste/protección. Stack compatible mantenido y verificado, no perseguir última versión ni reescribir por OFW10. Monolito modular REST+WS, dos procesos permanentes y scheduler, MariaDB autoritativa, frontends estáticos; no microservicios/Redis/broker/Kubernetes/HA obligatorios. Void UI puede permanecer en voidui.osumi.dev; mismos repositorios.

## Capacidad

Separar registrados, activos, concurrentes, sesiones/sockets y trabajo persistente offline. Capacidad sostenible conjunta medida con mezcla representativa; referencia nominal floor(0.7*C), ~30% margen, no SLA ni algoritmo automático de admisión. Revalidar entorno destino, carga y pruebas representativas, límites/recuperación e impacto; no extrapolar carga A2. Escala posterior sólo por necesidad demostrada. Apertura y difusión graduales, no lista de espera ni cola nueva sin necesidad.

## Continuidad del universo y preferencia expresa del usuario

Alternativas: conservar A2 si integridad/equilibrio y condiciones de participación lo permiten, o inicializar universo nuevo con reglas consolidadas. No recompensas exclusivas ni ventajas para probadores sin nuevo acuerdo. **Preferencia expresada al aprobar T15.11:** si se alcanza v1 pública con dominio propio y servidor dedicado, probablemente empezar con un universo público nuevo y conservar el entorno actual de Osumi para desarrollo y pruebas privadas continuadas de futuras funcionalidades, ideas, equilibrio y sugerencias del grupo privado original. No es decisión irreversible, autorización de borrar datos, compra ni cambio actual de dominio. Determinar en ese momento distribución de void.osumi.es/void-dev.osumi.es y demás subdominios. Separar DB, identidades, claves, credenciales, configuración, sesiones, estado y datos personales, no trasladar patrimonio ni datos experimentales entre universos. Promover código y reglas validados mediante procedimientos de versiones, no partidas. Si nuevo universo, definir expresamente tratamiento de cuentas/datos anteriores, comunicación, conservación y cierre según privacidad; no reset automático ni botón destructivo. Mantener opción de traslado si el usuario decide otra cosa tras A2.

## Traslado si se conserva A2

[T12.9](../performance/09-growth-scalability.md), [T14.6](../infrastructure/06-deployment-migrations-rollback.md), [T14.10](../infrastructure/10-restore-recovery.md). Trasladar datos consistentes con IDs/FK, semilla maestra y semillas comprometidas, reglas/catálogos históricos, operaciones/reservas, identidades permanentes, evidencia independiente de seguridad/privacidad y arte/versiones. Claves por traslado seguro o rotación controlada, no regenerar todas. Cerrar admisión con barrera técnica; drenar, detener escritores REST/WS/worker/tasks, snapshot consistente, verificar destino/esquema/reloj/compatibilidad/claims/Outbox/privacidad, autorizar reapertura y mantener origen no escritor. Nunca split brain; si destino confirmó efectos, no rollback a copia anterior sin reconciliar. Ensayar antes; no restaurar partidas activas para probar. Si universo nuevo, migraciones/seeds y claves propias, verificar separación, no copiar datos por defecto. Ambas opciones requieren procedimiento de recuperación probado.

Cambio de dominio: DNS/TLS/CORS/CSP, URLs REST/WSS/contratos/correo y legales, cookies __Host- no migrables por JS, autenticación y tickets nuevos, revisar invalidación de origen y PWA, informar cambio de instalación. No relajar controles para conservar sesiones. Mantener VoidAdmin restringido. Correo producción elegido por usuario: ejemplos noreply/contact/privacy@voiduniversegame.com no direcciones confirmadas ni obligatorias; Gmail dedicado hasta entonces. Verificar proveedor, cuotas, SPF/DKIM/DMARC, entrega y recuperación, plugin SMTP validado. No publicar ejemplo como contacto real.

## Puertas obligatorias y publicación

Cinco puertas T11.12 acumulativas: (1) identidad/acceso/recuperación/MFA/sanciones; (2) integridad economía/concurrencia/RNG/operaciones/WS; (3) contratos estrictos/CSP/cookies/caché/PWA/ausencia secretos; (4) capacidad/infraestructura/monitorización/rotación/restore; (5) privacidad/revisión legal/términos versionados/aceptación/derechos/retención/incidentes. 0/5 verificadas al cierre diseño. No compensables; evidencias A2 sólo si aplicables a código, reglas, configuración, dependencias e infraestructura destino. P0/P1 aplicables bloquean. Revisar responsable, edad, proveedores, bases/finalidades y retención, derechos/cierre, licencias y derechos de arte/código, términos y condiciones reales; revisión jurídica pendiente, no certificación. Contacto confirmado y ediciones inmutables conforme T15.4.

Release v1.0.0 del videojuego con versiones independientes de apps/librerías, manifiesto exacto T13.11 (commits, lockfiles, versiones, hashes OpenAPI/AsyncAPI, migraciones, reglas/catálogos, configuración no sensible, evidencia), sin datos de jugadores/secretos/semillas. Landing A0 reutilizada, sustituir Próximamente por acceso real sólo tras autorización; mantener identidad y escaparate/repositorios. Producción desplegada restringida, validar candidato y puertas; autorización expresa separada de CI, habilitar registro general y retirar restricción privada de altas únicamente en producción; admin sigue restringido. Observar estabilidad, moderar difusión. Ante saturación restringir admisión; errores frontend rollback artefacto compatible; incompatibilidad mantenimiento y rollback compatible; corrupción contener/reconciliar; seguridad revocar/investigar; pérdida restore T14.10. No borrar datos o detener compromisos arbitrariamente. v1.0.x correcciones, v1.x.0 ampliaciones compatibles, v2 evolución significativa orientativas; no diseñar expansiones ahora.

## Tareas

| ID | Trabajo |
|---|---|
| A3.1 | Evaluar A2 y decidir lanzamiento |
| A3.2 | Elegir dominio e infraestructura |
| A3.3 | Decidir continuidad del universo privado |
| A3.4 | Preparar entorno producción |
| A3.5 | Correo, contacto y documentos legales |
| A3.6 | Validar capacidad y margen |
| A3.7 | Ensayar traslado cuando proceda y recuperación |
| A3.8 | Auditoría funcional y seguridad |
| A3.9 | Release y manifiesto |
| A3.10 | Desplegar y validar candidato |
| A3.11 | Autorizar y abrir público |
| A3.12 | Validar estabilidad y cierre |

## Aceptación

- [ ] A2 completo, evaluación y decisión expresa.
- [ ] v1 funcional completo y VoidAdmin validado.
- [ ] Dominio/infraestructura/capacidad/margen demostrados.
- [ ] Universo inicializado o trasladado y separado correctamente.
- [ ] Correo y legal revisados/versionados.
- [ ] Cinco puertas verificadas, recuperación probada, sin P0/P1.
- [ ] Release y manifiesto publicados sin secretos.
- [ ] Registro público autorizado expresamente, estabilidad posterior comprobada.

No fecha, compra, DDL, cambio de reglas, nuevas dependencias, inventario ni pruebas de producción en esta planificación.
