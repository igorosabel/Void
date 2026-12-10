# T04.6 — Catálogo de endpoints de VoidAdmin

**TDD v0.10.0 · 10 de diciembre de 2026 · 4/8 partes aprobadas (93 endpoints).** [TDD](../technical-design.md) · [API juego](game-api.md) · [Contrato](api-contract.md) · [HTTP](http-pipeline.md) · [Diccionario](data-model.md). Diseño, no implementación.

| Parte | Documento | Endpoints | Estado |
|---|---|---:|---|
| T04.6.1 | [Autenticación, colaboradores y panel general](admin-api/01-auth-collaborators-dashboard.md) | 22 | Aprobada |
| T04.6.2 | [Cuentas, personajes y patrimonio](admin-api/02-accounts-players-assets.md) | 30 | Aprobada |
| T04.6.3 | [Universo, cartografía y generación procedural](admin-api/03-universe-generation.md) | 24 | Aprobada |
| T04.6.4 | [Catálogos, reglas y equilibrio](admin-api/04-catalogs-rules-balance.md) | 17 | Aprobada |
| T04.6.5 | Denuncias, sanciones y moderación | — | Siguiente |
| T04.6.6 | Operaciones, incidencias y correcciones | — | Pendiente |
| T04.6.7 | Estadísticas internas y análisis de equilibrio | — | Pendiente |
| T04.6.8 | Mantenimiento, comunicaciones, auditoría y supervisión | — | Pendiente |
| **Total aprobado** | | **93** | **50 % de partes** |

207 endpoints juego + 93 admin = 300. Prefijo `/api/v1` omitido en cada tabla. APUB autenticación administrativa pública, ADMIN sesión admin, AWRITE añade AdminMutationMiddleware, OWNER añade AdminOwnerMiddleware a ADMIN o AWRITE. No roles dinámicos: único Administrador y colaboradores con iguales permisos salvo gestión de colaboradores. VoidAdmin separado, REST suficiente aun si WS caído, accesible en los tres modos, mutaciones específicas sujetas a políticas. Sin suplantación ni CRUD arbitrario de patrimonio, universo o tablas. Consultas observacionales, no reconciliación de operaciones vencidas ni materialización, auditoría individual sensible y de evidencia; nunca explorador general de mensajes privados. Modificaciones de negocio justificadas y auditadas en transacción, revisión/idempotencia según contrato. DTO admin distintos de juego; campos exactos, status no fijados, OpenAPI T04.7. No pruebas físicas ejecutadas.

Checkpoint: 207 tablas/2112 columnas, 115 reglas (ECO-08 fuente tasa fijada), 14 sugerencias OFW independientes. Nuevas: admin_tokens.target_email, game_rule_drafts (13 columnas), bazaar_listings.commission_rate. Borradores persistentes sustituyen explícitamente decisión anterior cliente-only. Corrección nombre público mínimo6 en diccionario. Mantener decisiones de versiones/retirada/patrimonio, transiciones de casco/escudo/combustible pendientes T06, parámetros bloque16 pendientes de recuperación. Siguiente T04.6.5; pausa tras terminar 6.8 antes de T04.7. No código ni migraciones hasta diseño y planificación aprobados.
