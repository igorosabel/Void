# T10.8 — Moderación

**Estado:** aprobado; TDD v0.29.0. [T10](../administration.md) · [10 endpoints T04.6.5](../admin-api/05-moderation.md) · [Jugadores T10.4](04-players.md). Diseño de interfaz. No roles ni restricciones nuevos.

## 1. Centro de moderación

Denuncias, medidas disciplinarias e historial; indicadores derivados de consultas y totales disponibles, no consultas o estados nuevos por maqueta. Ambos roles autorizados, sin tercer rol ni asignación exclusiva. No sanción automática por volumen de denuncias/antecedentes, puntos disciplinarios, pérdida de reputación, confiscación, retirada de créditos ni destrucción de naves. Separar alegación, evidencia, decisión, sanción y corrección patrimonial.

Listado por defecto pending más antiguas primero, filtros de contrato (id, estado, motivo, tipo, denunciado/denunciante, responsable, fechas), paginación remota. No mostrar identidad del denunciante, detalles adicionales o evidencia en listado; búsqueda por denunciante auditada. Ficha individual auditada con identidades, motivo, alegación como tal, evidencia disponible, revisión, resolución/medidas relacionadas; enlaces a fichas protegidas e históricos. No precargar evidencia ni interpretarla como hecho probado.

## 2. Evidencia protegida

POST /admin/reports/:reportId/evidence/access `{reason}` exige acción explícita y motivo; sólo devolver tras registrar auditoría de acceso, fallo = rechazo. Visor de snapshot capturado por servidor (mensaje concreto con identidades/nombres históricos y fecha, o perfil público capturado), no reconstrucción desde perfil actual, no mensajes vecinos ni buscador global, sin edición. Contexto insuficiente puede motivar descarte. Memoria sólo mientras vista autorizada, limpiar al cerrar/cambiar caso/sesión/revocación; no persistencia, URL, caché genérica idempotente, logs, Outbox ni texto privado en auditoría. Texto plano seguro. Mensaje ordinario 90d según contrato, evidencia independiente; retención definitiva, privacidad/legal T11/T14. No nueva herramienta de exportación/evidencia general.

## 3. Resolución de denuncias

Tres estados pending/resolved/dismissed; sin intermedios ni asignación exclusiva. `Resolve` formulario conjunto: decisión, nota interna obligatoria, medida opcional sólo resolved, tipo y parámetros, motivo interno y playerMessage separados, consecuencias y confirmación. Descartada sin medida, resuelta sin medida válida. Destinatario derivado de denuncia; revisión y clave idempotente; resolución y sanción en misma transacción, doble resolución conflictiva, replay no duplica. No reabrir/editar decisión ordinariamente; rectificación excepcional T10.9. Posible medida directa sin denuncia o vinculada al mismo personaje conforme contrato; denuncia pendiente por resolución conjunta. No inventar aprobación doble.

## 4. Medidas y consecuencias

| Tipo | Efectos |
|---|---|
| warning | Informativa, no restringe juego ni exige confirmar lectura. |
| social_restriction | Temporal: impedir envío de mensajes privados y creación de nuevas solicitudes de amistad; permitir lectura/recepción, respuesta a entrantes, retirada propias, eliminar amistad, bloquear, denunciar, comerciar/jugar según demás restricciones. Solicitudes previas conservan ciclo; no eludir prohibición mediante cruzadas. No desconecta ni cancela operación principal. |
| temporary_suspension | Temporal: impedir acceso jugable, revocar sesiones, invalidar presencia/conexiones y cancelar negociación directa/liberar reservas según motor. |
| permanent_suspension | Indefinida, mismos efectos de suspensión; cuenta no eliminada. |
| rename_required | Hasta cumplir o levantar: invalidar conexión/presencia y cancelar trade, sesión normal para flujo correctivo, suspensión prevalece. |

Temporales duración en segundos entero positivo, UI puede convertir horas/días con precisión validada; demás sin fin; inicio en commit, no programar. Formulario muestra efectos y restricciones concurrentes, motivo interno y mensaje visible separado. `expectedActiveSanctionIds` y revisión/condiciones de contrato, idempotencia. Confirmar medidas sensibles; servidor revalida en transacción. No asumir permiso por control habilitado.

Suspensión conserva patrimonio legítimo, viajes/extracción/exploración/reparación/base/rescate/misiones/bazar/pujas y vencimientos; combate iniciado sigue motor/huida automática sin órdenes manuales; jugador desconectado no atacable en nuevo PvP; Nul reglas ordinarias offline. Cierre socket tras commit, sin proyecciones protegidas tras revocación. No utilizar suspensión para cancelar obligaciones. Sesión `sanctions_only` tras nuevo login válido suspendido, sólo GET /auth/session, GET /auth/sanctions y POST /auth/logout (rutas públicas independientes); no WS ni juego. Mostrar mensaje propio, fecha de fin si temporal, historial propio y logout; no revelar denunciante, admin, notas, evidencia ni reportId. Nuevo login normal tras vencimiento/levantamiento, no elevar sesión restringida.

Cambio obligatorio de nombre mediante PUT /game/player/name, sesión normal correctiva sin conexión jugable, revisión, 6–32 caracteres tras trim, sin emojis, espacios interiores admitidos, único global y distinto normalizado (mayúsculas solas no bastan); cumplimiento automático junto a cambio e historial/auditoría, sin segunda aprobación. Identidad, autoría y patrimonio intactos. Normal/readonly conforme excepción, mantenimiento según disponibilidad, suspensión prevalece.

## 5. Historial y restricciones combinadas

Listado/ficha por personaje/tipo/vigencia/admin/denuncia/fechas; vigencia derivada de fechas, no booleano ni dependencia de tarea periódica. Mostrar inicio, fin, levantamiento, cumplimiento, revisión y motivo. Varias medidas simultáneas incluso mismo tipo previa revisión, unión de restricciones ADM-01/02; retirar una no elimina otras. Vista de restricciones efectivas procede de servidor; no deducir elegibilidad global del juego sólo de sanciones. Warning informativa. Levantar con revisión y motivo, conserva inicio/fin/historial, no revive sesiones, trades ni conexiones. Vencida/cumplida no levantable ordinariamente; warning retirada con rectificación. No borrar antecedentes.

Rankings: warning/social sin efecto, suspensión y rename_required excluyen inmediatamente; conservar contadores/preferencias y autoría, no renumerar snapshot ni recuperar entrada antigua; volver próximo ciclo 03:00 UTC si elegible. No etiqueta pública ni divulgación de causa. Comunicaciones privadas persistentes: denunciante recibe resultado sin sanción ajena/admin/notas, afectado recibe explicación propia sin denunciante/evidencia/notas; no conversación administrativa privada general. Vencimientos notificables mediante tarea/effect key estable, sin alterar vigencia.

## 6. Revocación de sesiones y auditoría

Desde ficha cuenta incluso sin personaje: revocar sesiones existentes con motivo/idempotencia, invalidar conexión/presencia y trade pendiente, sin sanción ni cambio de contraseña, permite nuevo login si elegible. Diferente de revocar sesiones de colaborador. Trazabilidad desde denuncia, acceso, resolución, sanción y actuaciones posteriores vía registros y correlación; no nuevo histórico duplicado, no copiar texto evidencia. Rectificación mediante procedimiento T10.9; no borrar actuación original.

## 7. Organización y validación

Candidatos `features/moderation/pages/{moderation-overview,report-list,report-detail,sanction-list,sanction-detail,player-sanction-history}`, `components/{report-status,report-filters,report-evidence-access,report-evidence-viewer,report-resolution-form,sanction-type-selector,sanction-effects,sanction-duration,sanction-form,sanction-lift-dialog,effective-restrictions,account-session-revocation}`, `services/{admin-moderation-query,report-evidence,report-resolution,sanction-management}`. Formularios tipados discriminados y DTO generado. Evidencia y datos privados no se comparten con Void; servidor autoridad.

Pruebas previstas: no sanción automática; listado sin evidencia; motivo obligatorio y fallo auditoría; snapshot histórico tras cambios/depuración; resolución concurrente/idempotente/atómica; descartar sin sanción; restricción social exacta; suspensión con trade/combate/extracción/bazar activos; sesión limitada sin elevación; vigencia sin cron; medidas combinadas/levantamiento; rename cumplido y rankings; revocar sin sanción y cuenta sin personaje; privacidad propio historial; limpieza al salir/revocar. No pruebas ejecutadas. T11/T14 retención/seguridad y T13 concurrencia. Maquetas sintéticas. Sin nuevos endpoints/tablas/columnas.
