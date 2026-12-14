# T12.9 — Crecimiento y escalabilidad

**TDD v0.37.0 · aprobado como diseño.** [Servidor](02-server-resources.md) · [Materialización](../universe-generation/07-materialization.md) · [Retención](../security/11-privacy-retention.md) · [Migraciones](../database-migrations.md) · [Recuperación](../action-engine/09-maintenance-recovery.md).

Etapas: desarrollo e integración en actual OVH/Plesk; pruebas privadas5–10 usuarios; evaluar experiencia/potencial; sólo si se decide, servidor mejor y dominio propio para apertura pública. Sin fecha, proveedor, capacidad ni contratación comprometida. Priorizar funcionalidad, medir antes de ampliar. Distinguir registrados/activos/concurrentes, actividad y trabajo persistente.

## Datos y espacio

Universo bajo demanda: nodo reservado vs sistema materializado vs conocimiento personal. Inicial153 nodos,6 materializados,147 reservados,92 cuerpos natales; no generar todo ni desmaterializar por inactividad, preservar descubrimientos/identidades/semillas/versiones y estado, descargar sólo memoria. Crecimiento distinto por dominio: cartografía por jugador, patrimonio, economía, operaciones/turnos, progresión, social y temporales. Modelo bruto R=P×A×F×D (activos diarios, actividades/día, filas/actividad, días), ejemplo10×30×5×90=135000 filas hipotéticas, no tamaño ni previsión. Medir neto tras retención, no extrapolar diez a cientos. Captura diaria candidata de `information_schema.TABLES` por esquema/ENGINE InnoDB: TABLE_ROWS estimadas, DATA_LENGTH, INDEX_LENGTH y suma en MiB, ordenar por suma; no COUNT(*) periódico de todas las tablas. Contrastar espacio físico/logs/temporales/backups y disco completo. Presupuesto2GiB Void incluye más que BD, reserva20% host, no asignación exclusiva. Proyección lineal días=(presupuesto−actual)/crecimiento neto positivo; no pronóstico si crecimiento no estable.

## Retención y archivo

T11.11 prevalece: tokens/conexiones/idempotencia completada/Outbox terminal7d; sesiones jugador/logs ordinarios30d; mensajes desde envío/notificaciones ordinarias/intentos técnicos90d según dependencias; auditoría2 años ordinario; demás plazos, excepciones jurídicas, estados inciertos, privacidad y bloqueo legal íntegros. Ejemplo1000 registros terminales/día con 7d y limpieza efectiva estabiliza7000 (sin excepciones); borrar filas no implica devolver espacio al FS, espacio reutilizable. No OPTIMIZE TABLE indiscriminado ni partición automática.

CleanupTechnicalData y CleanupPersonalData: hasta100 registros/lote y presupuesto cooperativo5s/ejecución candidato, transacción corta, continuar según planificación sin esperar necesariamente otro día, sin monopolizar recursos; elegibilidad, dependencias/compromisos y excepción conservación antes de eliminar/minimizar, confirmar y diagnóstico agregado. No FOREIGN_KEY_CHECKS=0. Matriz FK exacta T13, permisos/procedimientos T14. No purgar por alarma de disco. Históricos económicos/inventario/combustible, resultados, descubrimientos, versiones y correlaciones conservar mientras finalidad/integridad requiera, no PII innecesaria; cuenta retirada conserva referencias mínimas. Activos e históricos consultables inicialmente misma BD; archivo separado sólo con necesidad, preservar FK/consultas/compromisos/dedupe, no sustituye backups. Agregados derivados reconstruibles.

## Escalado

1 optimizar consultas/índices/cachés/configuración; 2 vertical (misma arquitectura en servidor mayor, primera opción futura); 3 separar aplicación y BD sólo si justificado, nueva latencia/fallos; 4 horizontal si necesidad real, varios REST/worker/WS y transporte compartido por diseñar. No basta segundo WS: claim destino no implica audiencia conectada a esa instancia. No fijar número arbitrario de usuarios como frontera. Localizar cuello: REST SQL/FPM/locks, worker resolutores/backlog, WS event loop/SQL/salida, Outbox autorización/lotes, DB índices/buffer, disco retención, móvil DOM/SVG/imágenes. Aplazar Redis/broker, Kubernetes/microservicios, réplicas, partición, CDN/S3, balanceo y monitorización distribuida. MariaDB autoridad económica. Reutilizar supervisión VoidAdmin y agregados existentes, tamaño/actividad/limpieza, contrastar campos contratos T13, sin nuevos endpoints ni métricas con PII.

## Traslado de universo y dominio

Trasladar copia consistente con IDs/FK/semilla maestra/semillas operación, versiones históricas, arte/referencias, código/lockfiles y claves por traslado seguro o rotación controlada; adaptar config, preservar registro independiente de privacidad/revocaciones y reconciliar antes de reapertura. Dominio/IP no cambia identidad universo. Preparar destino, ensayo aislado de restauración, mantenimiento funcional (barrera, consecuencias T06), detener escritores REST/worker/WS/tasks y completar/revertir, snapshot final, verificar integridad/reloj/compatibilidad/claims/Outbox/privacidad, autorizar reapertura y reautenticar. Un único escritor autoritativo, impedir split brain. Antes de reabrir destino, rollback a origen sólo tras comprobaciones y exclusión; si destino ya confirmó efectos no regresar copia obsoleta sin reconciliación. T14 define runbook, RPO/RTO y backups; sin migración real. No inicializar universo automáticamente.

URLs centralizadas, adaptar DNS/TLS/CORS/CSP, REST/WSS, contratos públicos, correo y enlaces, remitente/legal/contacto; cookies __Host- no migrables por JS, autenticación nueva, tickets nuevos, revisar invalidación de origen y builds; PWA origen anterior no se convierte automáticamente. Separar desarrollo, tests, pruebas privadas y público por BD/config/secretos/sesiones; fixtures sintéticos nunca en partidas reales ni dumps reales GitHub. Antes de pruebas informar que progreso podría no conservarse. Elegir después entre mantener universo probado o nuevo limpio si compensaciones/fixtures desequilibran; no decisión actual, no reinicio periódico ni función admin destructiva. Privacidad y seguridad también privadas. Sin cambios infraestructura/API/esquema.
## Escenarios previstos (sin ejecutar)

| ID | Comprobación |
|---|---|
| SCALE-01 | Crecimiento por materialización procedural |
| SCALE-02 | Crecimiento del conocimiento individual |
| SCALE-03 | Medición de tamaño tablas e índices |
| SCALE-04 | Estabilización de tablas temporales |
| SCALE-05 | Limpieza por lotes y presupuesto |
| SCALE-06 | Conservación de históricos e invariantes |
| SCALE-07 | Convivencia limpieza y operaciones activas |
| SCALE-08 | Identificación del componente saturado |
| SCALE-09 | Migración íntegra del universo |
| SCALE-10 | Conservación de semillas y versiones |
| SCALE-11 | Cambio de dominio, cookies y PWA |
| SCALE-12 | Prevención de escritores simultáneos durante migración |

## Cierre T15 v0.52.0 — preferencia de continuidad

[A2](../implementation/10-a2-private-testing.md): private limpio, 1–2/5/10 autorizados condicionados, carga/concurrencia distintas, sin estrés host compartido; margen floor(0.7*C) con C demostrado. [A3](../implementation/11-a3-public-launch.md): preferencia por universo nuevo en dominio propio/servidor dedicado y Osumi para pruebas privadas continuadas. No decisión irreversible, sin transferencia de patrimonio ni datos experimentales; si se elige traslado conservar garantías anteriores. No dimensionamiento ni compra, no capacidad demostrada. [Cierre T15](../implementation/12-final-audit-roadmap.md).
