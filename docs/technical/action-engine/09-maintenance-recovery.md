# T06.9 — Mantenimiento, recuperación e integración administrativa

**Aprobado · TDD v0.19.0.** [Índice](../action-engine.md) · [Causalidad](04-transactions-causality.md) · [Admin](../admin-api.md) · [Cierre](10-validation-closure.md).

## Barrera operativa

| Función | normal | readonly | maintenance |
|---|---|---|---|
| Consultas juego | Sí | Sí | No |
| Nuevas acciones y ataques PvP/Nul | Sí | No | No |
| Operaciones/combates ya contratados | Sí | Sí | Sí |
| Reset y vencimientos | Sí | Sí | Sí |
| VoidAdmin y estado público | Sí | Sí | Sí |

Excepciones de identidad aprobadas (logout, cambio obligatorio nombre). Sin reloj congelado. Parada técnica de procesos distinta de mantenimiento funcional. Mutaciones toman lock compartido system_runtime_state ID1; cambio modo/publicación lock exclusivo desde principio. Confirmar modo, auditoría, Outbox juntos; no esperar limpieza física para impedir nuevas admisiones. Cambios de modo incrementan gameplay_epoch; mensaje/reglas por sí solos no. Inicialización contador positivo, no reutilizar; preservar transiciones auditadas con generación anterior/nueva, modo y fecha efectiva mientras haya referencias. player_connections, player_presence y direct_trades guardan generación. No sustituir connection_epoch personal ni revision. Primera transición que invalida determina fecha efectiva, no última ni hora de limpieza; si vencimiento anterior, prevalece éste. Invalidación lógica inmediata; liberar compromisos de trades por lotes y reconciliar antes de usar sus bienes. Bazar y transacciones confirmadas no se revierten.

Sesiones válidas se conservan; presencia jugable requiere normal, generación actual y conectividad REST+WS. En readonly consultas pero no atacable. Invalidar alertas Nul no contratadas; al recuperar presencia jugable nueva alerta5min, si ya hay combate continuar. Reconexión no revive conexiones antiguas. T07 precisará orden presencia/transiciones y suscripciones; no afirmar cierre de esa integración.

## Reglas y transición

Borrador persistente desde versión activa, modificar, validar/simular, revalidar revisiones y modo bajo lock exclusivo, publicar catálogos/punteros/auditoría/Outbox atómicamente. Históricas inmutables disponibles para contratos; restauración mediante nueva versión, nunca retroceder puntero. Registro PHP fija política por parámetro, no selector arbitrario retroactivo.

| Parámetro | Política |
|---|---|
| Precios base | Nuevas transacciones |
| Extracción/viaje | Nuevas contrataciones |
| Estadísticas combate | Nuevos combates; snapshot anterior intacto |
| Comisión bazar/recompensas misión | Nuevas publicaciones/misiones según contrato |
| Stock base | Siguiente ciclo compatible |
| Pesos procedurales | Nuevos nodos reservados |
| Capacidad/límites patrimonio y social | Transición controlada, no destruir ni aumentar exceso |
| Regeneración escudo | Aplicar tasa histórica hasta frontera y nueva desde ella |
| Huecos estructurales | Requiere desarrollo |

Escudo: ejemplo100/500 a 10%/min durante4min→300; tasa15% desde ahí→375 tras minuto5. Consolidación diferida con versiones y fechas, sin recalcular retrospectivamente. Aumentar casco/depósito máximo no entrega reparación/combustible. Reducciones que afecten bienes o compromisos: bloquear publicación si transición no validada; no recortar combustible automáticamente. Reducción de inventario, bases, naves, amistades, bazar conserva bienes y compromisos, sólo admite cambios compatibles que no agraven exceso. Cambio hora diaria deshabilitado en VoidAdmin hasta estrategia probada: frontera futura versionada, mantener identidad ciclo actual, no reabrir anteriores, calendario común para todos los dominios. Inicial03 UTC.

## Recuperación administrativa

Retry operación requires_review por endpoint existente, autorización, revisión, motivo, idempotencia, mismo contrato/sorteos, único intento explícito; no reset de cinco. Cancelación ordinaria elegible conforme T06.2; no forzar estado. Aborto técnico específico sólo con estrategia segura e historial, aislamiento/mantenimiento y comprobación causal: candidatos extracción (liberar doble reserva), exploración, reparación y construcción sin efectos confirmados. No habilitar genérico viajes, combate o rescate. Terminal failed tras resolver compromisos, no fingir éxito. Corrección patrimonial por admin_corrections/effects y movimientos compensatorios, no editar libro original ni otorgar progreso ficticio. Preview no reserva; confirmación revalida efectos, evidencia y condiciones, si cambian nueva preview. Mantener topes de compensación y correlaciones permanentes.

## Acontecimientos fuera de operations

Nueva `event_resolution_runs`, diccionario 12, 17 campos finales tras T06.10. Registro técnico de vencimientos ya existentes (no cola de temporizadores futuros ni operación ficticia); crear al preparar trabajo vencido, proveedor detecta origen. Identidad exacta publicación/misión y expiración, trade y expiración vigente, personaje Nul y cycle_number; event_key UNIQUE. Estados pending/processing/completed/superseded/requires_review. Lease30s, renovación10s, cinco reintentos adicionales, backoff1/2/4/8/16s, dependencia no consume presupuesto; fencing y lock entidad bajo jerarquía, transacción de efectos y estado final juntas. Revalidar origen y generación; superseded si invalidación legítima, no alterar negocio de ciclo nuevo. next_run_at es disponibilidad técnica, effective_at no se desplaza. attempt_mode persistente automatic/administrative; retry admin único, fallido/abandonado vuelve a review, aplazamiento causal admin vuelve a review sin nuevo presupuesto. Mantener intentos y error saneado; no exponer tokens. Endpoint nuevo POST /api/v1/admin/incidents/:incidentId/retry-work: ejecución asociada exacta, contador esperado, motivo, I/R, no ejecución arbitraria; ficha incidente proyecta información. Consultas no resuelven. Separar registro de ejecución de system_incidents.

Incidencia deduplication_key: única abierta/reconocida por identidad lógica, ocurrencias incrementan, tras cierre nueva recurrencia. Exclusión nominal breve por hash fuera de transacciones de negocio bloqueadas, revalidar anomalía, liberar explícitamente; no contador de intentos. Reconocer no resolver trabajo. Estrategia física y concurrencia por probar. Retry task existente 202 registra solicitud de recuperación de misma identidad, pending y result_data tipado (origen admin y referencia auditada); un intento manual, sin reinicio de historial, verificar lease y ciclo por lote. No sobrescribir ciclos más recientes.

## Infraestructura y reloj

MariaDB caída: suspender acciones/resoluciones dependientes, no estado alternativo en memoria; reconexión1,2,4,8,16,30s (tope30), jitter técnico, no agotar presupuesto individual por caída general. Recuperar resultado incierto antes de repetir. Expiración durante indisponibilidad no consume retry sólo si evidencia suficiente de infraestructura; si incierta, recuperación conservadora ordinaria y diagnóstico. No renovar lease expirado.

Reloj: procesos permanentes comparan UTC/monotónico cada5s; divergencia alerta500ms, discontinuidad grave2s, estabilidad mínima60s previa a autorizar recuperación; umbrales iniciales no medidos en servidor. resolution_suspended bandera independiente en system_runtime_state, bloquea nuevos efectos temporales sensibles y su admisión; procedimiento técnico autorizado y auditado inicialmente CLI. Si no puede comunicar anomalía, proceso suspende localmente. No detener tiempo, no ajustar contratos. No garantizar detección instantánea entre procesos; verificar salud antes de admitir y en T13/T14.

Supervisión: service_instances heartbeat, progreso real, atraso, revisiones, incidencias, compatibilidad desplegada, MariaDB/REST/WS/worker/Outbox; heartbeat no prueba de salud ni lease. VoidAdmin sin shell, despliegue, credenciales ni reinicio arbitrario; Plesk/systemd/CLI. Reapertura: verificar infraestructura/reloj/esquema/código, versiones históricas, arrancar ejecutores, reconciliar reclamaciones y efectos inciertos, transiciones globales y ciclos, autorizar modo normal, clientes revalidan REST+WS. Incidencia aislada no bloquea todo; fallo global de integridad, reloj activo o incompatibilidad impide reapertura.

## Pruebas y alcance

Pruebas futuras: barrera modo concurrente, conexiones viejas, trades invalidados, combate continúa, publicación concurrente y restauración, regeneración histórica, depósito inseguro bloqueado, corrección doble, aborto no soportado, evento duplicado/restart/backoff/admin, dedup concurrente, caída BD, salto reloj, reapertura incompatible. No implementación ni pruebas MariaDB. T07 presencia, T11 secretos, T12 índices, T13 integración, T14 operaciones y transición física. Ver [ampliaciones finales](10-validation-closure.md).


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../../consolidation/06-engine-consistency.md) fija seis políticas (inmediata/nuevas operaciones/ciclo/reserva procedural/transición/estructural), conservar snapshot y compromisos; escudo integrado por versión/fecha; transiciones depósito/casco requieren diseño específico. [Registro](../../consolidation/07-engine-registry.md) claves event_key; identidad exacta presencia y framing fuera de operaciones pendientes. No ruta nueva admin Outbox. [R01.4](../../consolidation/04-economy-extraction.md) y R01.6 recuperación local/remote no veto, crédito/depósito atómicos.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

[T13.7 aprobado](../testing/07-concurrency-recovery.md). T13.7: 24 CONC +14 REC aprobados/previstos; MariaDB real, conexiones/procesos independientes, barreras de prueba y fallos controlados, ambos órdenes, estado final e invariantes. Conservar 14 niveles/LockPlan, fechas efectivas, reservas, fencing, commit incierto, reintentos por paso y caída infra diferenciada, recuperaciones administrativas existentes. Matriz física por tabla/ordinal/FK/índice e identidades de efecto pendientes T15 antes de implementar cada dominio. No pruebas reales ejecutadas. No confundir recuperación administrativa de operaciones/eventos/tasks con CLI Outbox T13.6.

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

[T14.10](../infrastructure/10-restore-recovery.md): restore datos distinto de reinicio/rollback código, barrera independiente de copia, reconciliar seguridad antes de recuperar/reabrir, CLI excepcional candidato recoverAfterRestore, no replay ni invención de acciones perdidas; respetar versiones, reservas y fechas. Reloj T06.9 intacto, conversión cuota conservadora pendiente. Sin nueva regla funcional, procedimiento físico y pruebas pendientes.
