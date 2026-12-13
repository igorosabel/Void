# T11.1 — Arquitectura de seguridad y modelo de amenazas

**Aprobado · TDD v0.31.0.** [Índice](../security.md) · [Registro SEC](threat-register.md) · [Arquitectura](../architecture.md) · [HTTP](../http-pipeline.md).

## Objetivos y límites de confianza

Identidad (actor autenticado y autorizado), confidencialidad, integridad, disponibilidad, equidad y trazabilidad. El navegador, Void, VoidAdmin y clientes alternativos son no confiables aunque ejecuten código oficial. El cliente expresa intenciones, nunca determina precios, daños, recursos, tiempos, identidad o permisos. ApiVoid es autoridad PHP/OFW; REST, WS CLI, Game Worker y tareas comparten MariaDB, no autoridad implícita entre procesos. HTTPS/WSS y proxy delimitan la entrada; DB y claves restringidas. Administrador del juego no equivale a operador del servidor. Identidades, sesiones y datos privados de jugador/admin separados; no suplantación ni permisos dinámicos. Void UI genérica, Void Utils funciones públicas sin semillas privadas ni autoridad. Paquetes genéricos sin reglas de negocio.

Ejemplo sintético: compra de 20 unidades declara recurso y cantidad; precio o actor añadido no es input autorizado. Dos compras de 800 con saldo 1000, aunque ambas estén autenticadas, se serializan y solo una puede confirmarse (saldo final 200). No son contratos nuevos ni valores de balance. T06 define atomicidad, reservas, idempotencia, revisiones y locks. No transmitir datos no conocidos y ocultarlos solo en UI.

## Clasificación

| Clase | Ejemplos y acceso |
|---|---|
| PUBLIC | Landing, código, documentación, catálogos y contratos públicos |
| GAME | Cartografía, presencia, descubrimientos y entidades según reglas y conocimiento efectivo |
| PRIVATE | Correo, inventario, créditos, misiones, mensajes; propietario/participante o proyección autorizada |
| INTERNAL | Métricas técnicas, incidencias, auditoría, evidencias administrativas con acceso explícito auditado |
| SECRET | Contraseñas, hashes, tokens, claves HMAC y semillas privadas; nunca UI ni logs |

La categoría no sustituye permisos por operación. Evidencia protegida no equivale a explorador general de mensajes. No exponer cartografía desconocida, yacimientos ocultos, resultados futuros, credenciales ni datos de otros jugadores. Datos privados de jugador/admin no se comparten por librerías.

## Actores y método

Visitante anónimo, jugador legítimo (errores/repetición), jugador malintencionado, grupos en colusión, atacante externo, colaborador administrativo, cuenta admin comprometida, dependencia comprometida, proceso interno defectuoso y operador de infraestructura. Adaptación STRIDE: suplantación, manipulación, repudio, divulgación, denegación, escalada; GAME (abuso de mecánicas) y SUPPLY (cadena de suministro). Registro de amenazas estable SEC-001–022, prioridad inicial no cuantificada; identificado/diseñado/implementado/verificado, riesgo residual aceptado explícitamente con motivo y revisión. Diseño no equivale a mitigación verificada. Referencias metodológicas: [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling), [ASVS](https://owasp.org/projects/asvs/); seleccionar requisitos aplicables en T13, sin certificación.

## Defensa en profundidad

Perímetro/TLS y límites; transporte/formato/origen; autenticación; autorización; contrato; reglas de negocio; integridad transaccional. Esquema conceptual, no modifica orden de pipeline T04/T07. Auditoría y observabilidad transversales. Fail closed: si sesión, propiedad, firma, audiencia, saldo o autorización no verificables, denegar sin inventar resultados; distinguir denegación ordinaria de error técnico. Auditoría obligatoria de acción en su transacción; si falla, no confirmar. Fallo de respuesta o distribución posterior al commit no revierte negocio: recuperación T06/T07. No sustituir fallo criptográfico por alternativa débil.

## Desarrollo público y entornos

Código, algoritmos, fórmulas, esquemas, contratos y fixtures sintéticos publicables; no claves, credenciales, dumps, logs sensibles, semillas de producción ni partidas reales. Algoritmos visuales públicos en Void Utils, no RNG autoritativo. Contratos `/openapi/openapi-game.json`, `/openapi/openapi-admin.json`, `/websocket/asyncapi-game.json` públicos una vez implementados/verificados, no otorgar acceso por conocer ruta. Landing y showcase públicos, entorno jugable restringido al autor/colaboradores hasta v1 también en backend. Laboratorios sintéticos excluidos de producción. Claves, credenciales y datos separados por entorno; ejemplo de configuración sin secretos, revisión dependencias y detección de secretos, rotación/revocación ante exposición incluso si se borra commit posterior. Controles concretos T11.8/T11.9/T14.

## Alcance y validación

Seguridad incremental: autenticación, sesiones revocables, permisos servidor, límites, integridad, auditoría, monitorización, secretos y pruebas; no SSO/federación propia, permisos dinámicos, SIEM propio, IA antitrampas ni certificación inicial. MFA admin T11.5 no descartado. Aprobados los principios, clasificación, actores, registro inicial, defensa/fallo seguro, desarrollo público, separación de entornos y verificación posterior. Sin cambios de esquema ni código. Pendientes del índice T11 y T12–15 intactos.
