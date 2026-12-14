# T04.6 — Catálogo de endpoints de VoidAdmin

**TDD v0.11.0 · 11 de diciembre de 2026 · 8/8 partes aprobadas (168 endpoints tras T11.5).** [TDD](../technical-design.md) · [API juego](game-api.md) · [Contrato](api-contract.md) · [HTTP](http-pipeline.md) · [Diccionario](data-model.md). Diseño, no implementación.

| Parte | Documento | Endpoints | Estado |
|---|---|---:|---|
| T04.6.1 | [Autenticación, colaboradores y panel general](admin-api/01-auth-collaborators-dashboard.md) | 27 | Aprobada |
| T04.6.2 | [Cuentas, personajes y patrimonio](admin-api/02-accounts-players-assets.md) | 30 | Aprobada |
| T04.6.3 | [Universo, cartografía y generación procedural](admin-api/03-universe-generation.md) | 24 | Aprobada |
| T04.6.4 | [Catálogos, reglas y equilibrio](admin-api/04-catalogs-rules-balance.md) | 17 | Aprobada |
| T04.6.5 | [Denuncias, sanciones y moderación](admin-api/05-moderation.md) | 10 | Aprobada |
| T04.6.6 | [Operaciones, incidencias y correcciones](admin-api/06-operations-incidents-corrections.md) | 25 | Aprobada; ampliación T06 |
| T04.6.7 | [Estadísticas internas y análisis de equilibrio](admin-api/07-statistics-balance-analysis.md) | 14 | Aprobada |
| T04.6.8 | [Mantenimiento, comunicaciones, auditoría y supervisión](admin-api/08-maintenance-system-audit.md) | 21 | Aprobada |
| **Total aprobado** | | **168** | **100 % de partes** |

208 endpoints juego + 163 admin = 371. Prefijo `/api/v1` omitido en cada tabla. APUB autenticación administrativa pública, ADMIN sesión admin, AWRITE añade AdminMutationMiddleware, OWNER añade AdminOwnerMiddleware a ADMIN o AWRITE. No roles dinámicos: único Administrador y colaboradores con iguales permisos salvo gestión de colaboradores. VoidAdmin separado, REST suficiente aun si WS caído, accesible en los tres modos, mutaciones específicas sujetas a políticas. Sin suplantación ni CRUD arbitrario de patrimonio, universo o tablas. Consultas observacionales, no reconciliación de operaciones vencidas ni materialización, auditoría individual sensible y de evidencia; nunca explorador general de mensajes privados. Modificaciones de negocio justificadas y auditadas en transacción, revisión/idempotencia según contrato. DTO admin distintos de juego; campos y status concretar durante implementación conforme a [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md). No pruebas físicas ejecutadas.

Checkpoint v0.11.0: 207 tablas/2114 columnas, 119 reglas, 14 sugerencias OFW independientes. Desde v0.10.0 +2 columnas (account_sessions.scope, player_sanctions.revision), +4 cálculos ADM-09–12 y GET /auth/sanctions. Mantener borradores persistentes, tasa bazar fijada, transiciones casco/escudo/combustible pendientes. Moderación manual, consulta protegida y ámbito restringido; recuperación y corrección tipada; métricas sin ceros ficticios; barrera de modo y recuperación de tareas pendientes T06/T07, instrumentación T12/T14, retención T11/T14. T04.6 cerrado; T04.7 aprobado, siguiente T05. No código ni migraciones hasta diseño y planificación aprobados.

## Cierre T04.7 (v0.12.0)

162 endpoints sin cambios. Contrato Admin OpenAPI 3.0.3 en ApiVoid/public/openapi/openapi-admin.json, generación con swagger-to-angular 1.4.0 --name admin-api --preserve-http-errors. Sin copia JSON en VoidAdmin. Exposición pública del contrato administrativo pendiente de confirmar. [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md).

## Cierre T06 (v0.19.0)

+1 endpoint POST /admin/incidents/:incidentId/retry-work en T04.6.6, total 163 admin / 371 REST. [T06](action-engine.md). Historial T04.7 anterior conservado.

## Ampliación T11.5 — v0.32.0

168 admin (6.1:27) +209 juego =377 REST. MFA obligatoria antes de sesión, cinco nuevos endpoints y cambios login/activate. [T11.5](security/05-administrative-authentication.md), [T04.6.1 actualizado](admin-api/01-auth-collaborators-dashboard.md). Step-up de 5min en operaciones sensibles; clasificación exhaustiva T11.7. Recuentos anteriores históricos.

## Autorización reforzada T11.7 (v0.33.0)

168 endpoints sin cambios. 28 rutas por método y path requieren autenticación reciente adicional (5min) conservando ADMIN/AWRITE/OWNER y condiciones de dominio. Ver [matriz completa](security/07-authorization.md); las filas afectadas en los catálogos incluyen `reauth reciente`. Los flujos de autenticación directa de T11.5 y las consultas protegidas conservan requisitos específicos; no reauth para consultas ordinarias, edición de borrador, estadísticas ni inspección auditada de correo/inventario. Evidencias privadas: motivo, reauth y auditoría previa. No nuevos permisos dinámicos.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

T15.4 amplía detalle de cuenta existente, sin nuevo REST admin (168); 211 juego/379 total. [Términos](implementation/04-legal-terms.md).
