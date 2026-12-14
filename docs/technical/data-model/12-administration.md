# T03 — Parte 12/12 — Administración e integración final

**TDD v0.5.0 · 10 de diciembre de 2026 · Parte aprobada.** Diseño, no DDL ejecutable.

[Índice T03](../data-model.md) · [Reglas de cálculo](../calculation-rules.md) · [Administración funcional](../../administration-balance.md) · [Integridad](../schema-integrity.md) · [Migraciones](../database-migrations.md)

Campos no marcados NULL se interpretan NOT NULL, pendientes de validación física. PK independiente autoincremental; PK compartida no autoincremental. Todas las tablas tienen los dos timestamps UTC y comentarios SQL en castellano. FK, tipos y acciones referenciales se detallan en schema-integrity.md; validación física pendiente.

### `admin_accounts`

**Comentario SQL de tabla:** Cuentas independientes de acceso a VoidAdmin.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de cuenta administrativa |
| `email` | VARCHAR(254), NULL | — | Correo electrónico de acceso; NULL tras retirada definitiva |
| `email_normalized` | VARCHAR(254), NULL | — | Correo normalizado para identificación; NULL tras retirada definitiva |
| `password_hash` | VARCHAR(255), NULL | — | Hash seguro de contraseña; NULL tras retirada definitiva |
| `display_name` | VARCHAR(100), NOT NULL | — | Nombre identificativo del responsable |
| `role` | VARCHAR(24), NOT NULL | — | Administrador o colaborador |
| `status` | VARCHAR(24), NOT NULL | — | Estado administrativo pending_activation, active, disabled o retired |
| `created_by_admin_id` | INT UNSIGNED, NULL | — | Administrador creador de cuenta |
| `email_verified_at` | DATETIME(3), NULL | — | Verificación de correo UTC |
| `last_login_at` | DATETIME(3), NULL | — | Último acceso UTC |
| `disabled_at` | DATETIME(3), NULL | — | Deshabilitación UTC |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(email_normalized); FK autor a misma tabla; máximo un administrator mediante unicidad condicional. Instalación garantiza existencia, interfaz no puede eliminar/promover/crear otro. Colaboradores mismos permisos salvo gestión de colaboradores. Conservar deshabilitados para autoría.

### `admin_sessions`

**Comentario SQL de tabla:** Sesiones autenticadas independientes de cuentas administrativas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de sesión |
| `admin_account_id` | INT UNSIGNED, NOT NULL | — | Cuenta administrativa propietaria |
| `token_hash` | CHAR(64), NOT NULL | — | Hash de token de sesión |
| `user_agent` | VARCHAR(512), NULL | — | Información del navegador |
| `last_used_at` | DATETIME(3), NOT NULL | — | Última utilización UTC |
| `reauthenticated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de la última verificación completa de credenciales administrativas |
| `expires_at` | DATETIME(3), NOT NULL | — | Caducidad absoluta UTC |
| `revoked_at` | DATETIME(3), NULL | — | Revocación UTC |
| `revocation_reason` | VARCHAR(50), NULL | — | Motivo de invalidación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_accounts; UNIQUE(token_hash); índices cuenta y expiración. Sesión jugador nunca admin aunque mismo correo. T11.4–5: absoluto8h e inactividad30min; reauthenticated_at inicializa al login completo y se actualiza al verificar ambos factores, ventana5min, sin ampliar absoluto. Cookie admin HttpOnly. MFA obligatoria; no sesiones parciales.

### `admin_tokens`

**Comentario SQL de tabla:** Tokens temporales de seguridad de cuentas administrativas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de token |
| `admin_account_id` | INT UNSIGNED, NOT NULL | — | Cuenta destinataria |
| `token_type` | VARCHAR(32), NOT NULL | — | Finalidad del token |
| `token_hash` | CHAR(64), NOT NULL | — | Hash seguro del token |
| `target_email` | VARCHAR(254), NULL | — | Correo electrónico de destino asociado al token de cambio de dirección |
| `expires_at` | DATETIME(3), NOT NULL | — | Vencimiento UTC |
| `used_at` | DATETIME(3), NULL | — | Fecha UTC de utilización |
| `revoked_at` | DATETIME(3), NULL | — | Fecha UTC de invalidación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_accounts; UNIQUE(token_hash) propuesto como convención de seguridad; activación de colaborador, verificación, recuperación y confirmación de cambio de correo. target_email obligatorio solo para cambio de correo; NULL en los demás. Invitación inicial48h configurable; revocación al reenviar/deshabilitar. Un solo uso; T11 autentificación reforzada.

### `player_sanctions`

**Comentario SQL de tabla:** Advertencias restricciones y sanciones administrativas sobre personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de sanción |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje afectado |
| `report_id` | BIGINT, NULL | — | Denuncia de origen |
| `issued_by_admin_id` | INT UNSIGNED, NOT NULL | — | Responsable que aplica |
| `sanction_type` | VARCHAR(32), NOT NULL | — | Tipo de medida |
| `reason` | TEXT, NOT NULL | — | Justificación de medida |
| `player_message` | TEXT, NOT NULL | — | Explicación destinada al jugador |
| `starts_at` | DATETIME(3), NOT NULL | — | Inicio UTC |
| `expires_at` | DATETIME(3), NULL | — | Vencimiento UTC |
| `lifted_at` | DATETIME(3), NULL | — | Levantamiento anticipado UTC |
| `lifted_by_admin_id` | INT UNSIGNED, NULL | — | Responsable del levantamiento |
| `lift_reason` | TEXT, NULL | — | Motivo de levantamiento |
| `fulfilled_at` | DATETIME(3), NULL | — | Cumplimiento de medida correctiva UTC |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado persistente de la medida administrativa |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players/player_reports/admin_accounts; warning,social_restriction,temporary_suspension,permanent_suspension,rename_required. Vigencia por fechas, no booleano desactualizado. Combinar restricciones, advertencia informativa; levantamiento auditado no reactiva tokens. Temporal exige fin, permanente no. Sanción puede ser independiente de denuncia. Revisión inicial1, incrementar al levantar/cumplir, no por vencer; warning retirada conserva antecedente; vencida/cumplida no levantable ordinariamente. Inicio inmediato, sin programación. Motivo interno y player_message separados; combinar medidas vigentes. Véase T04.6.5.

### `admin_audit_events`

**Comentario SQL de tabla:** Registro inmutable de acciones administrativas y accesos protegidos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de acontecimiento |
| `admin_account_id` | INT UNSIGNED, NULL | — | Responsable administrativo si existe |
| `actor_type` | VARCHAR(20), NOT NULL | — | Origen administrativo o proceso interno autorizado |
| `action_code` | VARCHAR(80), NOT NULL | — | Código estable de acción |
| `entity_type` | VARCHAR(40), NOT NULL | — | Tipo principal de entidad |
| `entity_reference` | VARCHAR(128), NULL | — | Referencia histórica a entidad |
| `reason` | TEXT, NULL | — | Motivo documentado |
| `correlation_key` | VARCHAR(128), NOT NULL | — | Identificador común de operación |
| `context_data` | JSON, NULL | — | Contexto administrativo autorizado |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_accounts; índices actor,acción,entidad,fecha. Actor interno explícito excepcional, no peticiones anónimas. Motivo obligatorio en modificaciones relevantes/sanciones/correcciones/versiones/modos; auditar consultas de evidencia. No secretos, tokens ni hashes; proyecciones permitidas. Inmutable y commit junto con acción.

### `admin_audit_changes`

**Comentario SQL de tabla:** Detalle inmutable de cambios anteriores y posteriores de acciones administrativas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del cambio |
| `audit_event_id` | BIGINT, NOT NULL | — | Evento administrativo asociado |
| `entity_type` | VARCHAR(40), NOT NULL | — | Tipo de entidad modificada |
| `entity_reference` | VARCHAR(128), NOT NULL | — | Referencia histórica de entidad |
| `change_type` | VARCHAR(20), NOT NULL | — | Creación modificación retirada u otro cambio |
| `before_data` | JSON, NULL | — | Valores relevantes anteriores |
| `after_data` | JSON, NULL | — | Valores relevantes posteriores |
| `change_order` | INT UNSIGNED, NOT NULL | — | Orden del cambio dentro de la acción |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_audit_events, UNIQUE(audit_event_id,change_order); nunca guardar todos los campos automáticamente. No modificación o eliminación ordinaria desde UI; corrección posterior separada.

### `admin_corrections`

**Comentario SQL de tabla:** Correcciones controladas confirmadas del estado persistente del juego.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de corrección |
| `admin_account_id` | INT UNSIGNED, NOT NULL | — | Responsable que autoriza |
| `player_id` | INT UNSIGNED, NULL | — | Personaje principal afectado |
| `operation_id` | BIGINT, NULL | — | Operación relacionada |
| `incident_id` | BIGINT, NULL | — | Incidencia técnica asociada |
| `correction_type` | VARCHAR(40), NOT NULL | — | Tipo de corrección admitida |
| `reason` | TEXT, NOT NULL | — | Justificación de intervención |
| `correlation_key` | VARCHAR(128), NOT NULL | — | Clave única de corrección |
| `requested_data` | JSON, NOT NULL | — | Parámetros autorizados |
| `audit_event_id` | BIGINT, NOT NULL | — | Acontecimiento administrativo correspondiente |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_accounts/players/operations/system_incidents/admin_audit_events. UNIQUE(correlation_key), UNIQUE(audit_event_id). Solo correcciones confirmadas, intentos fallidos en diagnóstico/incidencia.

### `admin_correction_effects`

**Comentario SQL de tabla:** Efectos de negocio realmente confirmados por correcciones administrativas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de efecto |
| `correction_id` | BIGINT, NOT NULL | — | Corrección asociada |
| `effect_order` | INT UNSIGNED, NOT NULL | — | Orden dentro de corrección |
| `effect_type` | VARCHAR(40), NOT NULL | — | Tipo de efecto |
| `credit_movement_id` | BIGINT, NULL | — | Movimiento económico compensatorio |
| `inventory_movement_id` | BIGINT, NULL | — | Movimiento de mercancías compensatorio |
| `fuel_movement_id` | BIGINT, NULL | — | Movimiento de combustible |
| `reputation_history_id` | BIGINT, NULL | — | Movimiento diplomático |
| `affected_operation_id` | BIGINT, NULL | — | Operación recuperada o corregida |
| `result_data` | JSON, NULL | — | Resultado de otros ajustes autorizados |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_corrections y movimientos de dominio/operations; UNIQUE(correction_id,effect_order). Tipo de efecto determina referencia obligatoria, no JSON como sustituto de libro. No modificar movimientos originales ni reservas activas ilegítimamente.

### `game_rule_versions`

**Comentario SQL de tabla:** Versiones publicadas e inmutables de reglas globales y equilibrio.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de versión |
| `version_number` | BIGINT, NOT NULL | — | Número creciente de versión publicada |
| `previous_version_id` | BIGINT, NULL | — | Versión anterior |
| `published_by_admin_id` | INT UNSIGNED, NULL | — | Responsable de publicación NULL en inicialización |
| `description` | TEXT, NOT NULL | — | Descripción y justificación de cambios |
| `configuration_digest` | CHAR(64), NOT NULL | — | Huella canónica de configuración |
| `catalog_snapshot` | JSON, NOT NULL | — | Instantánea histórica de parámetros de catálogo |
| `published_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva de publicación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(version_number); FK propia/admin_accounts. Inmutable, no confundir con revisión de catálogo ni versión software. Catálogos actuales fuente de verdad, snapshot para reproducibilidad y trazabilidad, digest solo no reproduce algoritmo.

### `game_rule_values`

**Comentario SQL de tabla:** Valores de reglas globales por versión publicada.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de valor |
| `rules_version_id` | BIGINT, NOT NULL | — | Versión propietaria |
| `parameter_code` | VARCHAR(100), NOT NULL | — | Código estable de parámetro |
| `value_type` | VARCHAR(20), NOT NULL | — | Tipo de dato admitido |
| `parameter_value` | JSON, NOT NULL | — | Valor exacto dentro de versión |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK game_rule_versions; UNIQUE(rules_version_id,parameter_code); registro tipado PHP de código, unidad, validación, dependencias, valor inicial, política de aplicación y descripción. JSON validado, decimales/cantidades exactas como string cuando proceda. No duplicar catálogos ni configuración técnica/secrets.

### `universe_generation_versions`

**Comentario SQL de tabla:** Versiones inmutables de algoritmos y parámetros procedurales.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de versión de generación |
| `rules_version_id` | BIGINT, NOT NULL | — | Versión de equilibrio de referencia |
| `algorithm_code` | VARCHAR(48), NOT NULL | — | Identificador de algoritmo compatible |
| `algorithm_version` | VARCHAR(32), NOT NULL | — | Versión de implementación |
| `configuration_snapshot` | JSON, NOT NULL | — | Parámetros completos de generación |
| `configuration_digest` | CHAR(64), NOT NULL | — | Huella de parámetros |
| `published_by_admin_id` | INT UNSIGNED, NULL | — | Responsable de publicación |
| `published_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK game_rule_versions/admin_accounts. Independiente de cambios ajenos al generador. Nodos reservados conservan versión asignada; materializados no se regeneran. Mantener algoritmos antiguos compatibles o transición explícita; división reserva/materialización T05.

### `game_rule_drafts`

**Comentario SQL de tabla:** Borradores persistentes de cambios administrativos en catálogos y reglas de equilibrio.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del borrador |
| `base_rules_version_id` | BIGINT, NOT NULL | — | Versión de reglas utilizada como base |
| `base_generation_version_id` | INT UNSIGNED, NOT NULL | — | Versión procedural utilizada como base |
| `created_by_admin_id` | INT UNSIGNED, NOT NULL | — | Responsable de creación del borrador |
| `updated_by_admin_id` | INT UNSIGNED, NOT NULL | — | Responsable de la última modificación del borrador |
| `title` | VARCHAR(150), NOT NULL | — | Título identificativo del conjunto de cambios |
| `status` | VARCHAR(20), NOT NULL | — | Estado del ciclo de vida del borrador |
| `changes` | JSON, NOT NULL | — | Conjunto tipado de modificaciones propuestas |
| `published_rules_version_id` | BIGINT, NULL | — | Versión de reglas resultante de la publicación |
| `published_generation_version_id` | INT UNSIGNED, NULL | — | Versión procedural efectiva tras la publicación |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del borrador |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |

**Restricciones y ciclo de vida:**

- FK base/published rules a game_rule_versions, base/published generation a universe_generation_versions, created/updated_by a admin_accounts. Estados draft/published/discarded, ambas referencias publicadas NOT NULL exclusivamente published y NULL en otros estados, revisión inicial1. Finalizados inmutables, cambios JSON tipados cerrados, múltiples borradores compartidos. Validar/rebase/publish según revisión y versiones activas; nueva versión y cierre atómicos, auditoría de creación/edición/rebase/descarte/publicación. No estado validated persistido. No borrar referencias históricas. [T04.6.4](../admin-api/04-catalogs-rules-balance.md).

### `system_runtime_state`

**Comentario SQL de tabla:** Estado operativo general y versiones activas del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | TINYINT UNSIGNED, NOT NULL | PK | Identificador único del estado global igual a uno |
| `service_mode` | VARCHAR(24), NOT NULL | — | Modo operativo solo lectura o mantenimiento |
| `active_rules_version_id` | BIGINT, NOT NULL | — | Versión activa de reglas |
| `active_generation_version_id` | INT UNSIGNED, NOT NULL | — | Versión activa de generación |
| `mode_changed_by_admin_id` | INT UNSIGNED, NULL | — | Responsable de último cambio de modo |
| `mode_changed_at` | DATETIME(3), NOT NULL | — | Último cambio de modo UTC |
| `mode_reason` | TEXT, NULL | — | Motivo interno |
| `public_message` | TEXT, NULL | — | Mensaje informativo para jugadores |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `gameplay_epoch` | BIGINT, NOT NULL | — | Generación global de validez jugable de la entidad |
| `required_terms_version` | VARCHAR(32), NULL | — | Versión de los términos y condiciones cuya aceptación se exige para acceder al videojuego |
| `resolution_suspended` | TINYINT(1), NOT NULL | — | Suspensión técnica independiente de resolución y admisión sensibles |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- PK fija no autoincremental CHECK id=1; FK versiones/admin_accounts. normal/readonly/maintenance; fila única instalada; cambios auditados. No detener tiempo global, proteger frente a nuevos ataques cuando no puedan conectarse, reconciliar al recuperar.

- T06 (v0.19.0): gameplay_epoch positivo creciente sólo transición modo; auditoría histórica; resolution_suspended inicial false, CLI autorizado y auditado. Bloqueos compartidos/exclusivos T06.

### `admin_announcements`

**Comentario SQL de tabla:** Comunicaciones oficiales generales publicadas para jugadores.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de comunicado |
| `admin_account_id` | INT UNSIGNED, NOT NULL | — | Responsable de publicación |
| `announcement_type` | VARCHAR(24), NOT NULL | — | Categoría informativa mantenimiento o incidencia |
| `severity` | VARCHAR(16), NOT NULL | — | Importancia visual |
| `title` | VARCHAR(150), NOT NULL | — | Título |
| `body` | TEXT, NOT NULL | — | Contenido de texto plano |
| `starts_at` | DATETIME(3), NOT NULL | — | Inicio UTC de publicación |
| `expires_at` | DATETIME(3), NULL | — | Final UTC de publicación |
| `withdrawn_at` | DATETIME(3), NULL | — | Retirada anticipada UTC |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK admin_accounts; vigencia por fechas y retirada; una fila global, no copia por jugador. Bootstrap y evento actualización; advertencias personales en player_notifications. Cambios auditados.

### `service_instances`

**Comentario SQL de tabla:** Instancias de procesos persistentes y señales de actividad.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de instancia |
| `instance_uuid` | CHAR(36), NOT NULL | — | Identificador único de ejecución |
| `service_type` | VARCHAR(32), NOT NULL | — | Tipo de servicio supervisado |
| `host_name` | VARCHAR(100), NOT NULL | — | Servidor de ejecución |
| `process_id` | INT UNSIGNED, NULL | — | Identificador del proceso en sistema operativo |
| `application_version` | VARCHAR(32), NOT NULL | — | Versión de ApiVoid |
| `started_at` | DATETIME(3), NOT NULL | — | Inicio UTC |
| `last_heartbeat_at` | DATETIME(3), NOT NULL | — | Última señal confirmada |
| `heartbeat_expires_at` | DATETIME(3), NOT NULL | — | Vencimiento de señal |
| `stopped_at` | DATETIME(3), NULL | — | Parada confirmada UTC |
| `status_data` | JSON, NULL | — | Indicadores técnicos recientes |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(instance_uuid); vigencia por heartbeat y parada. Worker y WS permanentes; consumidor Outbox dentro de WS. No fila por petición FPM; health checks T14. FK de player_connections por UUID, conservar instancia mientras referenciada.

### `scheduled_task_runs`

**Comentario SQL de tabla:** Ejecuciones lógicas de tareas periódicas y reclamaciones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de ejecución |
| `task_code` | VARCHAR(80), NOT NULL | — | Código estable de tarea |
| `run_key` | VARCHAR(128), NOT NULL | — | Identificador idempotente de ejecución lógica |
| `scheduled_at` | DATETIME(3), NOT NULL | — | Fecha UTC prevista |
| `started_at` | DATETIME(3), NULL | — | Inicio efectivo UTC |
| `finished_at` | DATETIME(3), NULL | — | Finalización UTC |
| `status` | VARCHAR(24), NOT NULL | — | Estado de procesamiento |
| `service_instance_id` | BIGINT, NULL | — | Instancia ejecutora si corresponde |
| `claim_token` | CHAR(64), NULL | — | Identificador de reclamación vigente |
| `claim_expires_at` | DATETIME(3), NULL | — | Vencimiento de reclamación |
| `attempt_count` | INT UNSIGNED, NOT NULL | — | Intentos realizados |
| `processed_count` | BIGINT, NOT NULL | — | Registros procesados |
| `result_data` | JSON, NULL | — | Resumen técnico |
| `last_error_code` | VARCHAR(64), NULL | — | Código saneado de último error |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(task_code,run_key); FK service_instances. Evitar ejecuciones incompatibles de misma tarea aunque distinto ciclo; lease y reintentos seguros. No fila por polling ordinario de worker. Reposición y rankings 03:00, recuperar 5min, integridad/estadísticas/sesiones cada hora, limpieza diaria.

### `system_incidents`

**Comentario SQL de tabla:** Incidencias técnicas anomalías de integridad y alertas administrativas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de incidencia |
| `incident_code` | VARCHAR(64), NOT NULL | — | Código del tipo de anomalía |
| `deduplication_key` | VARCHAR(128), NOT NULL | — | Identificador de agrupación |
| `severity` | VARCHAR(16), NOT NULL | — | Gravedad técnica |
| `status` | VARCHAR(24), NOT NULL | — | Estado de revisión |
| `source_code` | VARCHAR(40), NOT NULL | — | Servicio o tarea detectora |
| `entity_type` | VARCHAR(40), NULL | — | Tipo de entidad afectada |
| `entity_reference` | VARCHAR(128), NULL | — | Referencia histórica |
| `operation_id` | BIGINT, NULL | — | Operación relacionada |
| `player_id` | INT UNSIGNED, NULL | — | Personaje afectado |
| `first_detected_at` | DATETIME(3), NOT NULL | — | Primera detección UTC |
| `last_detected_at` | DATETIME(3), NOT NULL | — | Última detección UTC |
| `occurrence_count` | BIGINT, NOT NULL | — | Número de detecciones agrupadas |
| `diagnostic_data` | JSON, NULL | — | Diagnóstico técnico saneado |
| `resolved_by_admin_id` | INT UNSIGNED, NULL | — | Responsable de resolución |
| `resolved_at` | DATETIME(3), NULL | — | Resolución UTC |
| `resolution_note` | TEXT, NULL | — | Explicación de resolución |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK operations/players/admin_accounts. open/acknowledged/resolved/dismissed. Agrupar equivalentes abiertas de manera concurrente segura, nueva fila si reaparece tras resolución. No sanción automática, no reparación patrimonial automática. Mantener hasta resolución segura.

### `game_metric_snapshots`

**Comentario SQL de tabla:** Ejecuciones de recopilación de estadísticas internas del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de instantánea |
| `snapshot_type` | VARCHAR(32), NOT NULL | — | Tipo de recopilación |
| `period_start_at` | DATETIME(3), NOT NULL | — | Inicio UTC de intervalo |
| `period_end_at` | DATETIME(3), NOT NULL | — | Final UTC de intervalo |
| `observed_at` | DATETIME(3), NOT NULL | — | Fecha UTC real de observación |
| `rules_version_id` | BIGINT, NOT NULL | — | Versión de reglas durante observación |
| `task_run_id` | BIGINT, NULL | — | Ejecución de tarea asociada |
| `status` | VARCHAR(20), NOT NULL | — | Estado de generación y publicación |
| `completed_at` | DATETIME(3), NULL | — | Finalización UTC |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(snapshot_type,period_start_at,period_end_at) periódicas; FK game_rule_versions/scheduled_task_runs; distinguir observación real y periodo analizado. Publicar solo instantánea completa; no inventar observaciones durante caída.

### `game_metric_values`

**Comentario SQL de tabla:** Indicadores agregados de actividad equilibrio e infraestructura.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de medición |
| `snapshot_id` | BIGINT, NOT NULL | — | Instantánea propietaria |
| `metric_code` | VARCHAR(80), NOT NULL | — | Código estable de indicador |
| `dimension_key` | VARCHAR(160), NOT NULL | — | Identificador canónico de dimensión |
| `dimension_data` | JSON, NULL | — | Dimensiones específicas de medición |
| `metric_value` | DECIMAL(38,9), NOT NULL | — | Valor numérico agregado |
| `unit_code` | VARCHAR(24), NOT NULL | — | Unidad de medida |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK game_metric_snapshots; UNIQUE(snapshot_id,metric_code,dimension_key); catálogo tipado PHP, no SQL arbitrario desde admin. No promediar percentiles para obtener percentil global; muestras suficientes. Cantidades exactas y unidades.

### `event_resolution_runs`

**Comentario SQL de tabla:** Control persistente de resolución de vencimientos y acontecimientos ajenos a operations.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador permanente del registro |
| `event_key` | VARCHAR(128), NOT NULL | UNIQUE | Identidad lógica única del acontecimiento |
| `rng_seed` | CHAR(64), NULL | — | Semilla privada inmutable para la resolución aleatoria del acontecimiento, cuando proceda |
| `work_type` | VARCHAR(40), NOT NULL | — | Código cerrado del tipo de trabajo |
| `entity_reference` | VARCHAR(128), NOT NULL | — | Referencia lógica tipada de la entidad origen |
| `effective_at` | DATETIME(3), NOT NULL | — | Fecha UTC efectiva del acontecimiento |
| `status` | VARCHAR(24), NOT NULL | — | Estado técnico de resolución |
| `next_run_at` | DATETIME(3), NULL | — | Próxima disponibilidad técnica UTC |
| `retry_count` | INT UNSIGNED, NOT NULL | — | Reintentos automáticos del acontecimiento |
| `attempt_count` | INT UNSIGNED, NOT NULL | — | Reclamaciones acumuladas del acontecimiento |
| `attempt_mode` | VARCHAR(16), NOT NULL | — | Modo automático o administrativo del intento |
| `claim_token` | CHAR(64), NULL | — | Token privado de reclamación vigente |
| `claimed_by` | VARCHAR(100), NULL | — | Instancia ejecutora de la reclamación |
| `claim_expires_at` | DATETIME(3), NULL | — | Vencimiento UTC de la reclamación |
| `last_error_code` | VARCHAR(64), NULL | — | Código saneado del último error |
| `incident_id` | BIGINT, NULL | FK | Incidencia administrativa asociada |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |

**Restricciones y ciclo de vida:**

- FK incident_id → system_incidents.id; referencia lógica validada por registro cerrado, no nombre arbitrario de tabla. UNIQUE(event_key); identidad exacta y collation/longitud por validar. Estados pending/processing/completed/superseded/requires_review, attempt_mode automatic/administrative. Lease y fencing T06.5; índices candidatos (status,next_run_at,id), (status,claim_expires_at), incident_id. Limpiar claim al salir de processing; next_run_at NULL en terminal/review. No temporizadores futuros ni duplicación de datos de negocio. Crear al preparar vencimiento, revalidar origen; efectos y resultado técnico atómicos. Cinco reintentos adicionales, admin único, dependencia no consume presupuesto; no exponer token. [T06.9](../action-engine/09-maintenance-recovery.md) y [T06.10](../action-engine/10-validation-closure.md).

### `schema_migrations`

**Comentario SQL de tabla:** Control de migraciones SQL de aplicación ejecutadas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de migración |
| `migration_code` | VARCHAR(100), NOT NULL | — | Código único de archivo SQL |
| `file_checksum` | CHAR(64), NOT NULL | — | Huella SHA-256 del archivo |
| `status` | VARCHAR(20), NOT NULL | — | Estado de ejecución |
| `started_at` | DATETIME(3), NOT NULL | — | Inicio UTC |
| `applied_at` | DATETIME(3), NULL | — | Aplicación satisfactoria UTC |
| `application_version` | VARCHAR(32), NOT NULL | — | Versión ApiVoid asociada |
| `execution_duration_ms` | BIGINT, NULL | — | Duración total en milisegundos |
| `error_code` | VARCHAR(64), NULL | — | Código de fallo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(migration_code); bootstrap controlado; DDL puede confirmar implícitamente, no repetir a ciegas si interrumpida. Independiente de actualización OFW; archivos aplicados inmutables, nueva migración para corregir. Véase database-migrations.md.

## Reglas e integración

### Administración, moderación y correcciones

Administrador único y colaboradores con iguales permisos salvo gestión de colaboradores exclusiva del Administrador. Sin roles/permisos genéricos, sin registro público. Sesiones/tokens separados, utilidades comunes, autentificación T11. Sanciones warning, social_restriction (mensajes/solicitudes), temporary_suspension, permanent_suspension, rename_required. Vigencia derivada de inicio/fin/levantamiento/cumplimiento, restricciones combinadas; no revivir sesiones revocadas al expirar. Cambio nombre permite procedimiento limitado si corresponde, nunca evita suspensión. accounts.status solo ciclo pending_verification/active/closed; suspensión derivada de sanción (considerar restricciones de cuenta antes de acceso a personaje en T11). Aplicación atómica: sanción, revocación, presencia, cancelar negociación directa y reservas, eventos; socket cierre posterior pero autorización ya revocada. No destruir propiedad, no cancelar bazar válido, combate iniciado sigue. No sancionar por número de denuncias.

Auditoría actor/fecha/acción/entidad/motivo/antes/después, acceso evidencias auditado; sin contraseñas/hashes/tokens, sin edición/eliminación ordinaria, acción y auditoría en transacción. Correcciones compensatorias por servicios originales, conservar libro, efecto y correlación; no saldo negativo ni retirar bienes reservados; si no posible incidencia. Ejemplo 12000-1500-1500+1500=10500, no borrar cobro duplicado. Diferenciar ingresos/gastos admin de progreso legítimo; corregir estadísticas/logros explícita y auditadamente. No marcar operación completada cambiando status; reintentar motor o cancelar si seguro, investigar reservas y efectos, no duplicar.

### Versionado de equilibrio y estado operativo

Configuración técnica OFW por entorno; catálogos especializados actuales; reglas globales tipadas versionadas en DB. No duplicar precios ni secretos. Borradores persistentes compartidos en game_rule_drafts (T04.6.4 sustituye decisión cliente-only): comprobar ambas versiones base y revisión, validar conjunto y advertencias, rebase con resolución explícita de conflictos, aplicar catálogo, crear versión y valores/snapshot inmutables, crear versión procedural si cambia, activar punteros, cerrar borrador y auditoría/Outbox en misma transacción; segundo publicador concurrente debe revisar. Restaurar mediante nuevo borrador, no retroceder puntero. Transiciones no implementadas bloquean publicación; contexto coherente y protocolo T06. Catálogo snapshot histórico no reemplaza tablas especializadas. Versionado de algoritmo/semillas para simulación; digest no suficiente. Ejemplos códigos (verificar valores contra GDD/equilibrio antes de seeds): social.friends.max=100, social.requests.outgoing.max=20, social.messages.minute.max=10, social.messages.daily.max=500, combat.turn.duration_ms=3000, combat.max_rounds=20, combat.pvp.protection_s=120, combat.nul.alert_s=300, combat.nul.repair_s=1800, bazaar.commission_pct=2, bases.max_per_player=1, lore.discovery_probability_pct=1. Cambios ejemplo 100→120 amigos y 1→1,5% vestigio son ilustrativos, NO nuevos parámetros. Revisiones de catálogo distintas de versión global y procedural. Conservar costes/duraciones/recompensas/ataque ya contratados; capacidad reducida no destruye mercancías/compromisos; reducir límites no elimina propiedad/amistades; nuevas extracciones según política fijada; generar con versión reservada. T05 concreta semántica y transición de versiones antiguas.

Modo normal, readonly (lectura, sin modificaciones por jugadores, reconciliación interna permitida) y maintenance (acceso ordinario bloqueado con mensaje); VoidAdmin independiente. No nuevos combates, no vulnerar protección desconectados; actividades iniciadas conservan fechas y se reconcilian. Comunicados generales una fila activa en intervalo, no duplicación masiva. Avisos individuales por notificaciones.

### Supervisión, tareas y métricas

Dos procesos permanentes: Game Worker y WS (Outbox integrado); FPM salud vía health checks. Heartbeat y expiración por instancia, no por petición; UUID único, cierre/caída afecta solo sus conexiones. Supervisar conexiones, pendientes, retrasos, errores, lotes, incidencias. Tareas OFW: reposición comercio/recursos y rankings 03:00; recuperación 5min; integridad/estadísticas/expiración sesiones cada hora; limpieza diaria. Identidad lógica idempotente, no registro por ciclo polling; worker resuelve actividades/vencimientos sensibles, conciliación REST, evitar duplicación. Incidencias agrupadas y revisión manual, no sanción por anomalía. Integridad registra, no modifica patrimonio automáticamente.

Métricas horarias iniciales MariaDB, no plataforma externa: población total/activa/por raza (definir activo diario T10/T12), créditos existentes/emitidos/retirados, comercio volumen y precios medios, recursos extraídos/generados/consumidos, sistemas/cuerpos, naves por modelo/clase, Nul por modelo, combates y daños, retrasos de operaciones y errores. Separar stocks observados de flujos del periodo; no inventar datos durante caída, no promediar percentiles. Indicadores por código y dimensión; snapshots completos, no exponer datos privados ni confundir ranking público. Conservación monetaria: inicial+emisión−retirada, transferencias/reservas no crean ni destruyen moneda. Datos de maquetas no reales. Ajustar tras mediciones, sin anticipar infraestructura.

### Integración y alcance

Ver schema-integrity.md para cambios de campos previos, unicidad condicional, invariantes, referencias y retención; database-migrations.md para creación/seed/fixtures. Todas PK, timestamps y comentarios. T03 aprobado como diseño; no migraciones ni modelos ejecutados. GDD bloque16 partes1–5 siguen parcialmente documentadas, no inferir tablas exactas. No incorporar planes de infraestructura ajenos a acuerdos del usuario. Mantener fórmulas identificadas y distinguir derivadas/ejemplos/pendientes.

## Inventario de tablas

**21 tablas, 259 columnas.** `admin_accounts`, `admin_sessions`, `admin_tokens`, `player_sanctions`, `admin_audit_events`, `admin_audit_changes`, `admin_corrections`, `admin_correction_effects`, `game_rule_versions`, `game_rule_values`, `universe_generation_versions`, `game_rule_drafts`, `system_runtime_state`, `admin_announcements`, `service_instances`, `scheduled_task_runs`, `system_incidents`, `game_metric_snapshots`, `game_metric_values`, `schema_migrations`, `event_resolution_runs`.

## Integración T04.6.1–4

[93 endpoints administrativos](../admin-api.md). Estados de cuentas admin pending_activation/active/disabled; gestión exclusiva colaborador, inicialización controlada y autoría conservada. Auditoría sensible de consulta individual y evidencia, no secretos ni explorador general de mensajes. VoidAdmin solo REST suficiente; observación no reconcilia ni materializa. Borradores persistentes sustituyen el diseño anterior. Panel 30s visible, instantáneas y observedAt, desconocido no cero. Transiciones casco/escudo/combustible y locks de publicación pendientes T06; credenciales T11. No DDL ejecutado.

## Integración T04.6.5–8 (v0.11.0)

[Catálogo completo 162 endpoints](../admin-api.md). Moderación manual y evidencia explícita protegida, no explorador de conversaciones; resolución+sanción opcional atómicas, suspensión revoca sesiones, scope restringido en identidad, exclusión ranking; revision de sanción. Reintento operación requires_review único intento con lease/efecto idempotente, no reset contador; cancelación ordinaria elegible; correcciones tipadas preview/confirmación en admin_corrections/effects, libros inmutables, no progreso ficticio. Incidencia agrupada abierta/reconocida, nueva tras cierre, garantía concurrente T06. Métricas horarias/diarias03 UTC, registry, dimensiones/cobertura, numeradores/denominadores, no dato ausente=0, observar versión efectiva y contractual; ADM-09–12. Runtime preview/PUT modo, barrera lógica y limpieza segura, readonly cancela trades; mantenimiento invalida conexiones, no revoca sesiones válidas, sin reloj detenido; retorno exige disponibilidad global. Anuncios programables una fila, vigencia derivada, aviso individual notification, auditoría correlacionada; sin programación automática modo ni shell. Retry tarea 202 misma ejecución lógica, persistencia de solicitud/lease/efectos T06/T14. Sin nuevas tablas; posibles ampliaciones se propondrán tras diseñar garantías. No DDL ni tests ejecutados.

## Precisión T05.3 (v0.13.0, recuperación)

`universe_generation_versions`: snapshot canónico completo e inmutable, digest SHA-256, versión fijada al reservar y algoritmos/catálogos históricos conservados. No nuevos campos en esta tabla. Véase [T05](../universe-generation.md).

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05](../universe-generation.md) amplía snapshot canónico inmutable con perfiles físicos/orbitales, afiliación, recursos, instalaciones/NPC/catálogos y matrices atmosféricas. Mantener históricos necesarios para reproducir nodos reservados. No nuevos campos ni cambios retroactivos.

## Precisión técnica T06.1–5 (v0.17.0)

[T06.3](../action-engine/03-game-worker.md): heartbeat15s/caducidad60s, UUID por instancia; atraso no prueba caída ni lease. [T06.5](../action-engine/05-claims-idempotency.md): identidad de task por código/ciclo, fencing por lote, recuperación por entidad/ciclo sin repetir efectos; protocolos particulares T06.8–9. Reintento administrativo no reinicia presupuesto del paso. [T06.4](../action-engine/04-transactions-causality.md): barrera compartida/exclusiva system_runtime_state ID1; mantenimiento concreto pendiente.

## Precisión técnica T06.8–10 (v0.19.0)

[T06](../action-engine.md): scheduled_task_runs pending/processing/completed/requires_review/skipped, retry manual persistido en result_data tipado, fencing por lote, ciclos cubiertos no ficticios; incident dedup bajo exclusión breve; conservar historial de transiciones de gameplay_epoch mientras existan referencias. 21 tablas y 259 columnas en esta parte.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.4](../realtime/04-presence.md): heartbeat de instancia15s/60s, distinto REST/WS de jugador15s/45s y ping/pong transporte30s/60s. Instancia vencida no recupera antiguas conexiones, nueva identidad. Invalida por instancia y revalida antes de ataque. service_instances relevantes en jerarquía antes de cuentas/jugadores. VoidAdmin REST independiente; sin cambio columnas en esta parte.

## Precisión T11.2–3 (v0.31.0)

[Identidad](../security/02-identity-passwords.md) y [ciclo de cuentas](../security/03-account-lifecycle.md): Argon2id común, ámbitos separados; display_name 1–100 sin unicidad, NFC; tokens 32 bytes y SHA-256, UNIQUE por tabla y único vigente por finalidad bajo lock. Invitación 48h, reset 15min, cambio correo 30min, verificación 24h si procede. Activación incluye verificación; no nuevas rutas/tablas/columnas. MFA y recuperación excepcional T11.5; retención T11.11.

## Ampliación T11.5 — MFA administrativa (v0.32.0)

[Política de autenticación](../security/05-administrative-authentication.md). TOTP obligatorio, cuenta activa exige una credencial confirmada. +3 tablas y 28 columnas totales contando reauthenticated_at en admin_sessions; tipos de diseño, sin DDL. Todas las FK tienen ámbito de identidad administrativo y titularidad validada por servicio.

### `admin_mfa_credentials`

**Comentario SQL de tabla:** Credenciales de autenticación multifactor de las cuentas administrativas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de la credencial multifactor |
| `admin_account_id` | INT UNSIGNED, NOT NULL | FK, UNIQUE | Cuenta administrativa propietaria |
| `secret_ciphertext` | VARBINARY(256), NOT NULL | — | Secreto TOTP cifrado autenticado |
| `key_id` | VARCHAR(32), NOT NULL | — | Identificador de clave de cifrado |
| `last_accepted_step` | BIGINT UNSIGNED, NULL | — | Último intervalo TOTP aceptado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |

7 columnas. FK admin_accounts. Un autenticador confirmado por cuenta, actualizar paso bajo lock y exigir estrictamente posterior. Inicializar con paso de confirmación, no permitir reuso. Cifrado/key_id T11.9. No incluir secreto en auditoría, ni cifrado. Reemplazo/eliminación solo por flujos autorizados; no FK destructivas sobre historial de autoría.

### `admin_mfa_recovery_codes`

**Comentario SQL de tabla:** Códigos de recuperación de autenticación multifactor de un solo uso.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del código |
| `admin_account_id` | INT UNSIGNED, NOT NULL | FK | Cuenta administrativa propietaria |
| `code_hash` | CHAR(64), NOT NULL | — | SHA-256 de los bytes aleatorios originales |
| `used_at` | DATETIME(3), NULL | — | Fecha UTC de consumo |
| `revoked_at` | DATETIME(3), NULL | — | Fecha UTC de revocación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |

7 columnas. FK admin_accounts; índice cuenta/estado, unicidad de hash por cuenta como restricción de diseño a validar físicamente. Diez códigos nuevos de 128 bits, un uso, sin vencimiento periódico, consumo/revocación coherentes, conservar usados/revocados hasta T11.11. Nunca recuperar original. Confirmación de recuperación consume bajo bloqueo.

### `admin_mfa_enrollments`

**Comentario SQL de tabla:** Procesos temporales de configuración y sustitución de autenticadores administrativos.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador de configuración provisional |
| `admin_account_id` | INT UNSIGNED, NOT NULL | FK, UNIQUE | Cuenta administrativa destinataria |
| `purpose` | VARCHAR(24), NOT NULL | — | Finalidad de configuración o recuperación |
| `token_hash` | CHAR(64), NOT NULL | UNIQUE | Hash de la credencial provisional |
| `secret_ciphertext` | VARBINARY(256), NOT NULL | — | Secreto TOTP provisional cifrado autenticado |
| `key_id` | VARCHAR(32), NOT NULL | — | Identificador de clave de cifrado |
| `admin_token_id` | BIGINT, NULL | FK | Invitación autorizante para activación |
| `admin_session_id` | BIGINT, NULL | FK | Sesión autorizante para sustitución |
| `recovery_code_id` | BIGINT, NULL | FK | Código autorizante para recuperación |
| `account_revision` | BIGINT, NOT NULL | — | Revisión de cuenta vinculada al inicio |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC de caducidad provisional |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |

13 columnas. FK admin_accounts/admin_tokens/admin_sessions/admin_mfa_recovery_codes. Solo una referencia de origen no nula según purpose cerrado activation/replacement/recovery, titularidad misma cuenta, revisión y origen vigentes al completar. Índice expires_at; máximo uno por cuenta. 10min, nuevo proceso autorizado invalida anterior, eliminar tras completar/cancelar/caducar. Nunca autenticar ruta ordinaria con token provisional. Limpiar configuraciones dependientes antes de purgar registros referenciados; políticas FK y retención definitivas T11.11/T13. No invalidar factor anterior hasta confirmar reemplazo. No original token/secret sin cifrar. Sin migraciones.

## Ampliación T11.9 — RNG de acontecimientos (v0.33.0)

`event_resolution_runs` pasa de 17 a 18 columnas; `rng_seed` NULL exclusivamente si no requiere RNG, 32 bytes en hex minúscula si lo requiere, asignado bajo identidad lógica y persistido antes del primer intento. No rotar ni reescribir en reintentos, ni proyectar a API, WS, logs o auditoría. Identidades canónicas por tipo de evento y condiciones de asignación pendientes del registro T06/T13. La columna no cambia el ciclo de estados, lease o fencing. Diccionario 12: 24 tablas, 288 columnas (21/259 históricos tras T06, +3/+28 T11.5, +1 T11.9). [Criptografía](../security/09-cryptography-secrets.md).


## Ampliación T11.10–11 (v0.34.0)
### `security_rate_limits`

**Comentario SQL de tabla:** Estado temporal de las cuotas técnicas de seguridad y limitación de peticiones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador único del contador |
| `policy_code` | VARCHAR(64), NOT NULL | — | Código cerrado de política técnica |
| `subject_hash` | CHAR(64), NOT NULL | — | HMAC del sujeto canónico y su ámbito |
| `available_units` | BIGINT UNSIGNED, NOT NULL | — | Unidades enteras disponibles de cuota |
| `refilled_at` | DATETIME(3), NOT NULL | — | Instante UTC de referencia de recuperación |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC a partir de la que puede purgarse si está recuperado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |

UNIQUE(policy_code,subject_hash); índice expires_at. 8 columnas. Sin correo/IP original, sin FK polimórfica; seudónimos HMAC con clave dedicada, normalización por ámbito. Consumo atómico independiente de negocio, recuperación entera sin pérdida de fracciones, política de redondeo/overflow/cambio de configuración y limpieza concurrente a validar T12/T13. No eliminar agotados o activos por límite de cardinalidad.

admin_accounts: retired terminal solo colaborador, por procedimiento excepcional autorizado/auditado, no endpoint; email/email_normalized/password_hash NULL exclusivamente retired; demás estados no nulos. Deshabilitado no es retirado y puede reactivarse según T11.5; retired nunca. Revocar/eliminar credenciales MFA, enrollment, tokens y códigos conforme privacidad; preservar autoría mínima, display_name reservado. No retirar OWNER ordinariamente. Auditoría inmutable en operación normal, conservación y bloqueo legal T11.11; no borrar correlaciones críticas. Diccionario 12: 25 tablas, 296 columnas. [Abuso](../security/10-abuse-prevention.md) · [Privacidad](../security/11-privacy-retention.md).

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.9](../testing/09-security-privacy-abuse.md). Token Bucket MariaDB 1 petición cada T ms enteros: coste T unidades, capacidad B*T, 1 unidad/ms, incremento min(max(0,delta),capacidad-unidades), saturar, referencia no retrocede; aritmética exacta y validar overflow/productos, transacción independiente de negocio. No nueva columna; no aplicar a proxy/ventanas funcionales; transición de configuración/reloj T14 sin reinterpretar antiguos ni reset. SECVAL-23/24. Sin DDL ni modificación del diccionario.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

25 tablas, 297 columnas tras añadir required_terms_version. NULL sólo preparación técnica/sintética autorizada; no acceso real sin versión. Activación exclusiva maintenance y evidencia administrativa/independiente; pendiente atribución actor CLI y protocolo físico, no inventar fila ni campo. [T15.4](../implementation/04-legal-terms.md). schema_migrations 11 columnas sin cambio, tasks y manifest [T15.5](../implementation/05-physical-schema.md).
