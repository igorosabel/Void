# T15.2 — Proyectos, bibliotecas y dependencias

**Aprobado por el usuario · TDD v0.49.0 · 14/12/2026.** [Plan T15](../implementation-plan.md) · [Tecnologías](../technologies.md) · [Arquitectura](../architecture.md). Sin instalación, publicación ni nueva prueba de compatibilidad.

## Estado revisado en GitHub

| Proyecto | Estado de partida |
|---|---|
| igorosabel/Void | Docs, gráficos y scripts; sin workspace Angular. |
| igorosabel/ApiVoid | Código OFW del proyecto anterior, no cuenta como implementación nueva. Limpieza controlada al inicializar, preservar historial y cambios, no reutilizar reglas obsoletas sin revisión. No reset de BD implícito. |
| igorosabel/VoidAdmin | Repo creado vacío. |
| osumionline/void-ui | LICENSE y docs/void-ui-development-plan.md; sin biblioteca compilada. |
| osumionline/void-utils | Previsto; consulta por nombre 404, comprobar disponibilidad al crear. |

OFW composer.json 9.12.1, plugin-websocket 2.1.0 (requiere OFW ^9.12.1), swagger-to-angular package.json 1.4.0, plugin-email-smtp composer.json 3.1.0 (PHP>=8.2, PHPMailer ^6.9.1). Publicaciones WS 2.1.0 y swagger 1.4.0 confirmadas previamente por usuario; no nueva consulta npm/Packagist. Nombres candidatos osumionline/asyncapi-to-angular y osumionline/websocket-client no accesibles (404); no confirmar disponibilidad/propiedad por ello. L01 decidir repos/workspace, licencia y versiones. No se han creado proyectos.

Actualización de implementación 16/12/2026: [plugin-email-smtp v4.0.0](https://github.com/osumionline/plugin-email-smtp/releases/tag/v4.0.0), tag verificado `686ce26ad3d4d49b578aecb0bcefd99cb47ff552`. SMTP-S01–05 publicados: timeouts por operación (no deadline global), resultados/logs saneados y códigos estables, HTML/texto y alternativa, traducción/fallback, remitente explícito/configurado/general. PHP >=8.5, PHPMailer ^7.5, OFW ^9.12.1 en require-dev; compatibilidad PHP 8.5/8.6 declarada y OFW10 pendiente. Usuario confirma publicación en Packagist y smoke test correctos; 109 pruebas del plugin (95 unitarias, 14 integración) según registro de desarrollo independiente. No son pruebas de Void. Versión candidata ^4.0 para ApiVoid al integrar correo; revisar guía de migración, Composer/lock, configuración privada y entrega SMTP real autorizada antes de flujos reales. No instalada ni validada en ApiVoid; contacto Gmail pendiente, sin correo real en CI ni envío en A0.

## Dependencias y límites

Void/VoidAdmin independientes Angular 22.x, Node 26.15.0, TS 6.0.x, SCSS, ngx-translate, signals/RxJS, ESLint/tipado explícito, Vitest/Playwright. Verificar parches/peer deps al iniciar. Void UI genérica, no depende de Void Utils, ngx-translate ni reglas/DTO de juego; Void Utils TS puro sin Angular/DOM/transporte ni autoridad. ApiVoid PHP 8.6, OFW ^9.12.1 inicial, MariaDB12.3.3, Composer2.x, PHPUnit ^13.4 dev, WS ^2.1 cuando corresponda, SMTP versión validada. REST autoridad, WS comunicación conjunta; VoidAdmin REST inicialmente, WS sólo si necesidad futura aprobada. No acoplar frontends entre sí. No esperar OFW10 ni crear capa por posible reescritura: objetivo retrocompatibilidad, migrador OFW distinto de SQL juego, validar compatibilidad real y regresión; no forzar Composer.

| Dependencia | Antes de |
|---|---|
| Angular/toolchain | A0 |
| Contacto Gmail confirmado | Publicación A0 (no desarrollo) |
| OFW9/MariaDB | Primeras operaciones persistentes |
| swagger-to-angular 1.4.0 | Integración REST Angular |
| Void UI | Primeras interfaces funcionales compartidas |
| plugin-websocket 2.1.0 | Integración WS servidor |
| websocket-client y asyncapi-to-angular | Integración WS definitiva cliente y cierre de vertical que necesita REST+WS |
| Void Utils | Primera visualización que utilice sus algoritmos |
| SMTP validado | Flujos reales de correo |
| OFW10, WS-S05, Void UI/Utils 1.0.0 | No bloqueantes |

Orden orientativo: cierre T15 → A0 (Void solo) → fundamentos ApiVoid/REST → Void UI y VoidAdmin → bibliotecas WS → Void Utils (puede adelantarse/paralelizarse) → A1 integrada → verticales. No secuencia rígida: dependencias reales mandan, tareas independientes en conversaciones separadas. [A1 aprobado](07-a1-first-playable.md): navegación intrasistema, cuentas sintéticas sin SMTP real; correo antes de flujos reales, sin posponer controles de cuentas reales. No cliente WS provisional destinado a desecharse. No introducir módulos vacíos o dependencias no usadas.

## Bibliotecas propias

- **Void UI:** [plan VUI-00–06](https://github.com/osumionline/void-ui/blob/main/docs/void-ui-development-plan.md), paquete @osumi/void-ui 0.1.0 candidata, MIT, prefijo vui-, showcase voidui.osumi.dev. Fundamentos/tokens/temas y Button/IconButton/Panel/Card según R01.7; campos/indicadores/carga/errores bajo demanda posterior, no ampliar automáticamente release inicial. Probar showcase y consumidor de tarball, publicar y actualizar lock. No esperar catálogo completo ni 1.0.0.
- **Void Utils:** [diseño](../void-utils.md), @osumi/void-utils 0.1.0 candidata, MIT, ESM y exports explícitos, tree shaking comprobado en consumidor. Módulos candidatos celestial/orbital/geometry/cartography/random/numbers/time. Prioridad visual/orbital según primer uso; no todos en 0.1.0. PRNG visual y versiones persistidas, vectores PHP/TS donde corresponda, sin semilla privada ni autoridad de juego.
- **REST:** @osumi/swagger-to-angular 1.4.0 fijado inicialmente, Angular21/22. OpenAPI3.0.3 único ApiVoid/public/openapi/openapi-game.json y openapi-admin.json; clientes y manifiesto versionados, no copiar JSON ni editar generados. Manual inicialmente, automatización OFW posterior si validada.
- **WS:** [L01–L10](../asyncapi-to-angular-development-plan.md), @osumi/websocket-client runtime (conexión/correlación/eventos/cancelación/errores), @osumi/asyncapi-to-angular CLI (modelos/validadores/servicios), AsyncAPI3.1.0 manual canónico en ApiVoid/public/websocket/asyncapi-game.json, WS-S05 aplazada. S01–04 publicadas en plugin2.1.0. No incorporar reglas Void en paquetes; no afirmar entrega exacta ni publicar contratos como operativos sin verificar. Mantener plan L01–10 y alcance de versiones por acordar.
- **SMTP:** [SMTP-S01–05](../infrastructure/smtp-plugin-suggestions.md), timeout, saneamiento, HTML/texto, traducción, remitente. Publicadas en 4.0.0; validar integración ApiVoid y transporte real antes de flujos reales. Una cuenta Gmail dedicada contacto/privacidad/envío, dirección pendiente; sin correo real en CI ni cola/daemon nuevo. Producción proveedor a decidir.

## OFW y validación de dependencias

18 [sugerencias](../ofw-suggestions.md) intactas. Evaluar S01–02 al migrar/modelar, S04 primeras mutaciones, S10 endpoints, S12–14 contratos de entrada, S15 consistencia, S07 procesos permanentes, S16–17 rendimiento, S18 configuración. Resto mantiene prioridades originales. No esperar todas para iniciar, resolver garantías necesarias antes de completar funcionalidad, mejoras genéricas independientes. [WS-S01–05](../plugin-websocket-suggestions.md) y SMTP separadas. OLog concurrencia: riesgo a comprobar, no fallo demostrado ni nueva sugerencia.

Versionar package-lock.json/composer.lock, npm ci/composer install desde lock, actualizar deliberadamente y probar regresiones; no force/legacy-peer-deps como solución habitual. Comprobar empaquetado/instalación real, versiones/commits y hashes en manifiestos. No declarar compatibilidad por manifiesto estático. Mantener versiones independientes; usuario publica. Preparar prompts de continuidad cuando corresponda, fuentes enlazadas; no trabajo en background. A0 sin dependencias propias pendientes, API ni BD. No cambiar recuentos ni reglas.
