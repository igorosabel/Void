# T04.5 — Catálogo de endpoints del juego

**TDD v0.11.0 · 11 de diciembre de 2026 · Partes 5.1–5.9 aprobadas (9/9), ampliación de moderación.** Diseño de contrato, no implementación ni OpenAPI ejecutable.

[Volver al TDD](../technical-design.md) · [Contrato común](api-contract.md) · [HTTP](http-pipeline.md) · [Servicios](backend-services.md) · [Modelo](data-model.md) · [Fórmulas](calculation-rules.md)

| Parte | Documento | Endpoints | Estado |
|---|---|---:|---|
| 5.1 | [Autenticación, personaje e inicialización](game-api/01-auth-player-bootstrap.md) | 34 | Aprobada; ampliación T15.4 |
| 5.2 | [Universo, cartografía, exploración y navegación](game-api/02-universe-navigation.md) | 25 | Aprobada |
| 5.3 | [Naves, equipamiento, hangares e inventarios](game-api/03-ships-inventory.md) | 29 | Aprobada |
| 5.4 | [Recursos, extracción, economía y comercio](game-api/04-resources-economy-trade.md) | 43 | Aprobada |
| 5.5 | [Instalaciones, bases y construcción](game-api/05-installations-bases.md) | 14 | Aprobada |
| 5.6 | [Combate PvP y Nul](game-api/06-combat.md) | 12 | Aprobada |
| 5.7 | [NPC y misiones](game-api/07-npcs-missions.md) | 20 | Aprobada |
| 5.8 | [Progresión, estadísticas, logros y vestigios](game-api/08-progression.md) | 11 | Aprobada |
| 5.9 | [Interacción social, mensajes y notificaciones](game-api/09-social-communications.md) | 23 | Aprobada |
| **Total aprobado** | | **211** | 100 % de partes |

## Convenciones

Todas las rutas de las tablas tienen prefijo `/api/v1`. Los nombres de componentes y servicios son candidatos, no clases existentes. DTO de entrada de OFW, convención `NombreAccionDTO`, exceptuando consultas sin parámetros que pueden usar ORequest; parámetros de actor proceden del contexto, nunca del cuerpo. Los campos indicados en las tablas son de contrato público; path, query, cuerpo y cabecera no se mezclan. Respuesta JSON camelCase `data/meta`, error `error/meta`, sin duplicar status HTTP; ejemplos omiten meta cuando se indica. IDs INT UNSIGNED number; BIGINT, créditos, cantidades y revisiones string exacto, DECIMAL string; DOUBLE aproximado number; UTC ISO8601 ms. Ver contrato común para validación, paginación y errores. Los códigos de error por dominio complementan los generales, no son una lista exhaustiva ni reemplazan autorización.

| Acceso | Significado |
|---|---|
| PUB | Público, sin sesión |
| AUTH | Cuenta de jugador autenticada; verificación de correo según endpoint; scope normal salvo excepciones explícitas |
| PLAYER | AUTH + personaje |
| ACCESS | PLAYER + acceso al universo permitido; no exige conectividad conjunta previa |
| GAME | ACCESS + instancia REST/WS vinculada y vigente; consultas permitidas en solo lectura |
| WRITE | GAME + modo normal; reglas adicionales de presencia, disponibilidad y dominio |

Las rutas de acceso correctivo, conexión y alta tienen excepciones explícitas. Idempotencia `I` = UUID v4 obligatorio, huella canónica y resultado persistido, retención inicial siete días; `R` = revisión esperada y recuperación REST si se pierde respuesta; `N` = no requiere clave ordinaria (consultas o mecanismo de seguridad propio); `I/R` = ambas. Las previsualizaciones POST son lecturas, no ocupan acción ni reservan bienes; devuelven elegibilidad y motivos sin revelar datos secretos. Confirmar condiciones relevantes bajo bloqueo; los nombres de campos que faltan concretar no son contrato ejecutable. Respuestas 201 para operaciones creadas, no 202 por el mero hecho de durar; 204 sin cuerpo. Mutaciones instantáneas 200 salvo creación. Revisiones por entidad, selecciones e inventarios; para estado derivado incluir hora de referencia y versión de reglas y no confiar solo en revisión de una fila. No se envían modelos ORM completos.

## Integración y verificación

- 206 tablas conservadas; 2097 columnas (nuevas en T04.5: `account_tokens.target_email`, `player_preferences.revision`, `direct_trades.state_revision`, `player_preferences.featured_mission_id`, `player_statistics.interstellar_travels`). 115 reglas de cálculo: conservar IDs existentes; completar MIS-05/07/08, PRO, MSG y NOT-01 sin duplicar fórmulas. NAV-02 incluye máximos confirmados. No DDL ni tests de ejecución.
- Rutas de operación comunes son reutilizadas por extracción, reparación, construcción, rescate y combate; no añadir endpoints de finalización voluntaria. No duplicar compra/venta con gestión patrimonial; comercio en 5.4. Bases reutilizan inventarios en 5.5.
- No revelar recursos desconocidos, cantidades reservadas de extracción ni secretos de generación; evitar inferencias por errores, filtros, disponibilidad, totales, previews y WebSocket. La representación de catálogo no equivale a conocimiento de oferta comercial.
- Catálogo administrativo separado: [T04.6 completo](admin-api.md); [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md) cerrado. Consultar administration-balance.md, block-16-continuity.md y diccionario 12; administración no es CRUD indiscriminado de tablas. Continuar con pausas documentales. No iniciar código hasta plan T15. T06 resuelve concurrencia/orden causal, T07 transporte y sincronización, T11 autenticación/seguridad, T12 rendimiento, OpenAPI ejecutable durante implementación conforme a T04.7. Mantener pendientes de bloque 16, no inferir estadísticas desde ejemplos.

## Aclaraciones de consolidación

Las maquetas y ejemplos de la conversación son ilustrativos, no seeds. Se conservan los contratos aprobados y se explicitan incompatibilidades a verificar: revisión de conocimiento vs nombre global, revisión de selección activa vs nave, capacidad derivada de reglas vs revisión de inventario, paginación y cierre de inventarios históricos, vinculación de tokens y política de correo, y la sincronización del estado de comercio y representaciones derivadas. El intervalo de extracción visible queda cerrado en 5.4: no comunicarlo. Ninguna de ellas autoriza cambios de mecánicas por suposición. Las reglas explícitas de 5.1–5.9 completan el GDD en los puntos aprobados; los detalles no cerrados siguen pendientes.

T04.5.5 aclara que estrenar o cambiar nave conserva carga especial en la portadora; venta portadora prohibida. El listado de yacimientos incluye bodyResourceId y resourceId. GET /game/location/players se reutiliza en 5.9, no duplicar. Los ejemplos no fijan balance. Revisar política de huida ante modo operativo, sincronización de revisiones compuestas, límites PvP y cronología T06/T07; códigos HTTP y DTO no ejemplificados son candidatos de consolidación por convención, verificar T04.7.

## Cierre T04.5 (v0.9.0)

207 endpoints, 9/9 grupos aprobados. Nombre público mínimo 6 tras trim exterior, espacios interiores permitidos, sin emojis, máximo físico existente 32, unicidad normalizada sin distinción de mayúsculas; T11 concretará repertorio y normalización. Buscador conserva mínimo3, sin excepción nombres cortos. Las 54 nuevas rutas completan NPC/misiones, progresión y social; se incorporan dos columnas, sin tablas nuevas. GET excepcionales de catálogo diario diferido e iniciación son acotados, no voluntarias nuevas en modo solo lectura; semántica exacta de ese modo pendiente. Los códigos de respuesta y protección no discutidos individualmente son candidatos de consolidación, revisar T04.7 (rutas literales, métodos, precedencia, esquemas, tipos). Retención, orden de bloqueos, sincronización de vistas derivadas y seguridad pendientes; corte read-all no garantiza orden de commit sin serialización probada. Ningún código de producción ni migración.

## Integración administrativa v0.10.0

Los 207 endpoints de juego no cambian de número. T04.6.4 fija comisión bazar al crear lote (inicial2%, ECO-08), nueva columna y precisión de preview/confirmación en 04-resources-economy-trade.md. Total de diseño vigente 207 tablas/2112 columnas. Los recuentos del cierre v0.9.0 anterior son históricos.

## Integración administrativa v0.11.0

208 endpoints: + GET /auth/sanctions (T04.6.5), permitido con ámbito normal o sanctions_only; este último solo session/sanctions/logout, no WS/juego y no elevación automática. Exclusión de rankings por suspensión o rename_required; retorno siguiente ciclo. Correcciones no generan progreso artificial. Readonly cancela negociación directa pendiente, permite consulta y excepción correctiva identidad; mantenimiento conserva sesión válida pero invalida conexiones, no nuevos ataques, contratos continúan. Ver [moderación](admin-api/05-moderation.md) y [mantenimiento](admin-api/08-maintenance-system-audit.md). Total vigente 207 tablas/2114 columnas/119 fórmulas; recuentos anteriores históricos. Detalles T06/T07/T11 y contratos T04.7.

## Cierre T04.7 (v0.12.0)

208 endpoints sin cambios. Contrato Game OpenAPI 3.0.3 en ApiVoid/public/openapi/openapi-game.json, generación con swagger-to-angular 1.4.0 --name game-api --preserve-http-errors. Sin copia JSON en Void. [T04.7 — OpenAPI y clientes Angular](openapi-angular-clients.md). T05 siguiente.

## Ampliación T11.4 — v0.32.0

209 REST juego (5.1:32); 168 admin; total377. Nuevo POST /auth/session/refresh, sin cuerpo, AUTH normal, sin conexión WS, 200 SessionState + Set-Cookie; no actividad por refresh. [Sesiones](security/04-http-sessions.md). Recuentos previos históricos.

## Precisión T11.7–8 (v0.33.0)

209 endpoints sin cambios. Política explícita PUB/AUTH/PLAYER/ACCESS/GAME/WRITE; excepciones de conexión/sanciones cerradas, AUTH normal para refresh. Ownership, conocimiento, proyecciones, filtros y relaciones antes de devolver datos; revalidación de mutaciones bajo locks. No acceso a resultados idempotentes tras pérdida de permisos. Estado público amplía representación con minimumGameClientBuild, recommendedGameClientBuild, minimumAdminClientBuild; build no autentica cliente. [Autorización](security/07-authorization.md) · [HTTP](security/08-http-browser-security.md).


## Cierre T11.10–12 (v0.34.0)
210 endpoints juego, 168 admin, 378 total. +1 POST /auth/account/close AUTH normal sin conexión jugable, también mantenimiento/readonly, contraseña y confirmación; 204. Scope sanctions_only conserva exactamente sus tres rutas. No nuevos endpoints por cuotas ni derechos legales. X-Void-Expected-Session-Id en privadas autenticadas que ya conocen la sesión; bootstrap/login y recuperación pública no exigen sesión esperada, no permitir replay automático tras discrepancia. Cuotas técnicas y privacidad prevalecen sobre respuestas idempotentes almacenadas. [Cierre](security/12-validation-closure.md).

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

211 REST juego (34 autenticación), 168 admin, 379 total. T15.4 nuevo POST /auth/terms/accept y ampliación registro/status/SessionState; [contrato](game-api/01-auth-player-bootstrap.md) · [T15.4](implementation/04-legal-terms.md). Recuentos anteriores históricos. No OpenAPI ejecutable ni prueba.
