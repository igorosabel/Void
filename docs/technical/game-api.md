# T04.5 — Catálogo de endpoints del juego

**TDD v0.7.0 · 10 de diciembre de 2026 · Partes 5.1–5.3 aprobadas (3/9).** Diseño de contrato, no implementación ni OpenAPI ejecutable.

[Volver al TDD](../technical-design.md) · [Contrato común](api-contract.md) · [HTTP](http-pipeline.md) · [Servicios](backend-services.md) · [Modelo](data-model.md) · [Fórmulas](calculation-rules.md)

| Parte | Documento | Endpoints | Estado |
|---|---|---:|---|
| 5.1 | [Autenticación, personaje e inicialización](game-api/01-auth-player-bootstrap.md) | 30 | Aprobada |
| 5.2 | [Universo, cartografía, exploración y navegación](game-api/02-universe-navigation.md) | 25 | Aprobada |
| 5.3 | [Naves, equipamiento, hangares e inventarios](game-api/03-ships-inventory.md) | 29 | Aprobada |
| 5.4 | Recursos, extracción, economía y comercio | — | Siguiente |
| 5.5 | Instalaciones, bases y construcción | — | Pendiente |
| 5.6 | Combate PvP y Nul | — | Pendiente |
| 5.7 | NPC y misiones | — | Pendiente |
| 5.8 | Progresión, estadísticas, logros y vestigios | — | Pendiente |
| 5.9 | Interacción social, mensajes y notificaciones | — | Pendiente |
| **Total aprobado** | | **84** | 33,3 % de partes |

## Convenciones

Todas las rutas de las tablas tienen prefijo `/api/v1`. Los nombres de componentes y servicios son candidatos, no clases existentes. DTO de entrada de OFW, convención `NombreAccionDTO`, exceptuando consultas sin parámetros que pueden usar ORequest; parámetros de actor proceden del contexto, nunca del cuerpo. Los campos indicados en las tablas son de contrato público; path, query, cuerpo y cabecera no se mezclan. Respuesta JSON camelCase `data/meta`, error `error/meta`, sin duplicar status HTTP; ejemplos omiten meta cuando se indica. IDs INT UNSIGNED number; BIGINT, créditos, cantidades y revisiones string exacto, DECIMAL string; DOUBLE aproximado number; UTC ISO8601 ms. Ver contrato común para validación, paginación y errores. Los códigos de error por dominio complementan los generales, no son una lista exhaustiva ni reemplazan autorización.

| Acceso | Significado |
|---|---|
| PUB | Público, sin sesión |
| AUTH | Cuenta de jugador autenticada; verificación de correo según endpoint |
| PLAYER | AUTH + personaje |
| ACCESS | PLAYER + acceso al universo permitido; no exige conectividad conjunta previa |
| GAME | ACCESS + instancia REST/WS vinculada y vigente; consultas permitidas en solo lectura |
| WRITE | GAME + modo normal; reglas adicionales de presencia, disponibilidad y dominio |

Las rutas de acceso correctivo, conexión y alta tienen excepciones explícitas. Idempotencia `I` = UUID v4 obligatorio, huella canónica y resultado persistido, retención inicial siete días; `R` = revisión esperada y recuperación REST si se pierde respuesta; `N` = no requiere clave ordinaria (consultas o mecanismo de seguridad propio); `I/R` = ambas. Las previsualizaciones POST son lecturas, no ocupan acción ni reservan bienes; devuelven elegibilidad y motivos sin revelar datos secretos. Confirmar condiciones relevantes bajo bloqueo; los nombres de campos que faltan concretar no son contrato ejecutable. Respuestas 201 para operaciones creadas, no 202 por el mero hecho de durar; 204 sin cuerpo. Mutaciones instantáneas 200 salvo creación. Revisiones por entidad, selecciones e inventarios; para estado derivado incluir hora de referencia y versión de reglas y no confiar solo en revisión de una fila. No se envían modelos ORM completos.

## Integración y verificación

- 206 tablas conservadas; 2 columnas nuevas aprobadas (`account_tokens.target_email`, `player_preferences.revision`), sin tabla nueva. 113 reglas de cálculo: 111 anteriores, INV-04 completada y dos derivadas INV-07/08. NAV-02 incluye máximos confirmados. No DDL ni tests de ejecución.
- Rutas de operación comunes son reutilizadas por extracción, reparación, construcción, rescate y combate; no añadir endpoints de finalización voluntaria. No duplicar compra/venta con gestión patrimonial; comercio en 5.4. Bases reutilizan inventarios en 5.5.
- No revelar recursos desconocidos, cantidades reservadas de extracción ni secretos de generación; evitar inferencias por errores, filtros, disponibilidad, totales, previews y WebSocket. La representación de catálogo no equivale a conocimiento de oferta comercial.
- Próxima parte: 5.4; consultar economy-trade.md, resources.md, installations.md, diccionarios 05/06/07 y fórmulas. Continuar con pausas documentales. No iniciar código hasta plan T15. T06 resuelve concurrencia/orden causal, T07 transporte y sincronización, T11 autenticación/seguridad, T12 rendimiento, T04.7 OpenAPI/clientes. Mantener pendientes de bloque 16, no inferir estadísticas desde ejemplos.

## Aclaraciones de consolidación

Las maquetas y ejemplos de la conversación son ilustrativos, no seeds. Se conservan los contratos aprobados y se explicitan incompatibilidades a verificar: revisión de conocimiento vs nombre global, revisión de selección activa vs nave, capacidad derivada de reglas vs revisión de inventario, paginación y cierre de inventarios históricos, vinculación de tokens y política de correo, y la discrepancia funcional previa sobre intervalo de extracción visible. Ninguna de ellas autoriza cambios de mecánicas por suposición. Las reglas explícitas de 5.1–5.3 completan el GDD en los puntos aprobados; los detalles no cerrados siguen pendientes.
