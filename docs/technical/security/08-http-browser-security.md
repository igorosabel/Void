# T11.8 — Seguridad HTTP, navegador y PWA

**Aprobado · TDD v0.33.0 · 13 de diciembre de 2026.** [Índice](../security.md) · [Contrato](../api-contract.md) · [PWA](../frontend/08-persistence-pwa.md) · [Sesiones](04-http-sessions.md). Diseño, no configuración desplegada.

## Perímetros y CORS/CSRF

Navegador Angular (XSS, CSP, storage), Nginx/Plesk (TLS, HSTS, límites), ApiVoid (CORS/CSRF, contratos, autenticación/autorización). API juego y flujos seguridad: origen exacto https://void.osumi.es; administración https://voidadmin.osumi.es; dev lista explícita. Sin wildcard hermanos. Credenciales solo ámbito privado, cookie host-only __Host- Secure HttpOnly SameSite Strict según T11.4. ACAO exacto tras comprobar lista, ACAC true cuando procede, Vary Origin, expose X-Request-ID/Retry-After; cabeceras necesarias X-Void-Client, X-Void-Client-Build, Content-Type, Idempotency-Key y proof/connection ID según contrato. OPTIONS preflight válido 204, sin auth ni efecto de negocio, método y cabeceras permitidos, caché inicial600s, Vary según respuesta. Un responsable efectivo de CORS (proxy o app según integración), no duplicados ni comodín OFW. Comprobar CORS también en errores pre-router 404/405; S10/S11, T13/T14 pendientes.

Petición real: Origin exacto, rechazar ausente/null y cross-realm, X-Void-Client game/admin obligatorio, formato y Content-Type conforme a contrato, autenticación donde corresponda. SameSite Strict no aísla orígenes hermanos. Cabecera personalizada fuerza preflight cross-origin; no secreto ni prueba de cliente oficial. Sin token CSRF adicional v1, incluso login/registro/reset/activación/refresh. La política no sustituye autorización ni protege XSS en origen autorizado. Clientes no navegador pueden fabricar Origin; siempre exigir credencial válida. Público realmente independiente de sesión, CORS * sin credenciales cuando necesario.

## XSS y CSP

Texto introducido por jugador/admin como dato, no HTML, WYSIWYG ni Markdown enriquecido de mensajes v1. Interpolación Angular y white-space: pre-wrap; evitar innerHTML, bypassSecurityTrust* requiere revisión específica. Referencias internas tipadas (S#X#Y) sin conceder conocimiento. Enlaces externos futuros con esquemas/política cerrada. No CDN JavaScript ni fuentes externas. CSP inicial candidata para Void (cabecera real en una línea):

```http
Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' https://apivoid.osumi.es blob: data:; font-src 'self'; connect-src 'self' https://apivoid.osumi.es wss://apivoid.osumi.es; worker-src 'self'; manifest-src 'self'; object-src 'none'; frame-src 'none'; frame-ancestors 'none'; base-uri 'self'; form-action 'self';
```

VoidAdmin sin WS ni SW/PWA: restringir connect-src y worker/manifest según necesidades reales. No unsafe-eval ni script inline arbitrario; estilos inline excepción inicial con riesgo residual, evaluar CSP_NONCE/ngCspNonce/hashes, no nonce fijo en shell cacheado. Trusted Types candidato `trusted-types angular angular#bundler; require-trusted-types-for 'script';` cuando compatible con builds y navegadores. Report-Only durante pruebas y enforcement antes de funcionalidades autenticadas; sin endpoint público de informes inicial. Validar Angular AOT, estilos, chunks, fuentes, QR, SW y recursos reales, no afirmar política definitiva hasta T13/T14.

## Cabeceras

HSTS max-age=31536000 por subdominio tras comprobar TLS, sin includeSubDomains/preload indiscriminado de osumi.es. HTTPS/WSS, nosniff, X-Frame-Options DENY, CSP frame-ancestors none, Referrer-Policy no-referrer, Permissions-Policy camera=(), microphone=(), geolocation=(), payment=(), usb=() inicialmente. QR se muestra, no requiere cámara propia. Cache-Control por clase; mantener headers en errores cuando corresponda. No cambiar configuración global de otros sitios.

Excepción operativa A0.8.C (19/12/2026): HSTS de seis meses (15768000 s) en void.osumi.es sin includeSubDomains/preload por limitaciones de Plesk; no altera el objetivo general del diseño. CSP específica de landing aplicada sin API externa y con allowlist local; validación del artefacto real desplegado pendiente. Ver [A0.8.C](../../implementation/milestones/a0.md).

## REST estricto y SQL

Validar tamaño/media type/UTF8/sintaxis, estructura original (duplicados incluso escapes, profundidad, fuentes, tipos, presencia), contrato cerrado, semántica, ODTO y dominio. Antes de coerción OUrl/ORequest/ODTO, preservar original, no confiar solo run(). JSON objetos/arrays según esquema, BIGINT/DECIMAL exactos como strings, no float/notación científica indebida, campos desconocidos/repetidos rechazados, distinguir null/ausente, no colisión path/query/body ni identidad cliente. Query duplicada solo cuando colección declarada; cabeceras de seguridad ambiguas rechazar. JSON malformado/ambiguo 400, tamaño413, media415, semántica422, rate429. No text/plain alternativo; sin cuerpo cuando no previsto. OFW-S10–13 pendientes de implementación efectiva, evaluar OFW9/10 y reutilizar analizador genérico sin dependencia de clases internas del plugin ni parche vendor; no regex de claves duplicadas. No prometer que middleware ordinario cubre errores previos.

Límites iniciales: seguridad8KiB, comandos64KiB, borrador admin1MiB, profundidad32; medir bytes recibidos, límites de elementos por contrato, archivos política específica. T12 medir, T11.10 frecuencia. ODB parametrización valores, columnas/operadores/familias desde registros cerrados. PHP8.6 nativo `SortDirection::Ascending` / `::Descending`, match explícito a ASC/DESC; no nuevo enum/polyfill ni cambio contrato REST; no SQL arbitrario. [PHP](https://www.php.net/manual/es/enum.sortdirection.php). Privilegios MariaDB por proceso/tarea T14.

## Navegador y Service Worker

Preferencias no sensibles `void:device-preferences` schemaVersion validado; no localStorage.clear, IndexedDB privada, persistencia de credenciales/proof/ticket/MFA/inventario/mapa/wallet/mensajes. Cookie HTTP solo navegador; ticket temporal/proof memoria, códigos recuperación temporal. Limpiar identidad, recursos blob, respuestas y suscripciones de generación anterior; comprobar foco/pageshow/bfcache/reanudación. Fallo red no equivale revocación. No-store para privado (incluidos errores sensibles, descargas y auth); público versionado public max-age=31536000 immutable solo URL cambia con contenido; HTML/contratos/manifiestos actualizables no-cache/revalidación. No cache pública de respuesta dependiente de cookie.

Angular SW oficial solo en builds PWA/producción Void; preview landing/dev sin SW, VoidAdmin no PWA. `dataGroups: []`, assetGroups estáticos explícitos; validar ngsw generado y Cache Storage real, no API privada, no Background Sync/replay/offline gameplay/presencia artificial. Arranque offline shell sin datos privados; caída durante juego memoria autorizada stale y acciones bloqueadas. Operaciones servidor siguen reglas. Actualizaciones T08 voluntarias según estado, obligatorias si incompatibilidad; no activateUpdate sin reload, no repetir mutación uncertain, no logout por actualizar.

Estado público existente ampliado: minimumGameClientBuild, recommendedGameClientBuild, minimumAdminClientBuild (enteros crecientes, distintos de TDD/rules/protocol); X-Void-Client-Build enviado por interceptor únicamente a destino/ámbito autorizado, añadir CORS. Control compatibilidad de cliente legítimo, no attestation ni seguridad autoritativa: número se puede falsificar. Actualización obligatoria bloquea nuevas acciones, conservar operaciones persistentes. Política exacta de transición/error/rollback y WS compatible T14/T13, no nuevos endpoints/tablas.

## Entornos, recursos y diagnóstico

Desarrollo local, integrado y producción separados. Candidatos void-dev.osumi.es, voidadmin-dev.osumi.es, apivoid-dev.osumi.es con HTTPS mismo sitio; no DNS confirmado. Claves/DB/usuarios/orígenes separados, registro deshabilitado y acceso jugable restringido; gating infraestructura VPN/red privada/lista de acceso T14. Landing pública independiente. Contratos JSON públicos en ApiVoid/public/openapi/openapi-game.json, openapi-admin.json y public/websocket/asyncapi-game.json; CORS * sin credenciales, no-cache, nosniff, ejemplos sintéticos, sin consola interactiva pública conectada a administración real inicialmente. No afirmar despliegue. Arte público versionado, datos personalizados/evidencias/exportaciones protegidos por endpoint autorizado (no URL difícil). Archivos si contrato los permite: tipo real, tamaño/dimensiones, nombre servidor, fuera de rutas ejecutables, no SVG arbitrario/JS de usuario. Sin nuevos endpoints de carga.

showLog(), showLog('warn'), clearLog() según T08: buffer200 en memoria solo builds desarrollo, allowlist antes de almacenar, sin cookies/tickets/proof/OTP/password/cuerpos/datos privados, no exponer inyector/stores. Sin persistencia/telemetría externa. Pruebas producción ausencia global.

## Validación prevista

HTTPSEC-01 CORS Void; 02 admin; 03 hermano; 04 preflight; 05 origen/cabecera inválidos; 06 CSRF login; 07 HTML mensajes; 08 nombres/traducciones; 09 CSP efectiva; 10 iframe; 11 duplicados; 12 fuentes; 13 tipos originales; 14 tamaño; 15 SQL sort; 16 no-store; 17 offline sin privado; 18 Cache Storage; 19 actualización obligatoria; 20 no replay; 21 entornos; 22 contratos sin secretos; 23 descarga; 24 logs/global; 25 errores pre-router; 26 bfcache. Safari iOS/PWA instalada y escritorio; pruebas builds reales T13, proxy/TLS/CSP/entornos T14. No pruebas ejecutadas. Sin nuevas tablas/columnas/endpoints/sugerencias OFW.

## Cierre T11.10–12
CORS permite X-Void-Expected-Session-Id en ámbito autorizado, no credencial; comparar en backend, limpiar estado previo al discrepar, no replay, bootstrap exento explícitamente. 429 + Retry-After, no-store. PWA sin estado privado tras cierre/cambio de identidad. Páginas públicas /terms y /privacy sin backend/WS, links y versionado; aceptación expresa términos por diseñar T15. [Privacidad](11-privacy-retention.md) · [Cierre](12-validation-closure.md).

## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](../infrastructure.md). Private: Origin juego exacto https://void-dev.osumi.es y admin https://voidadmin.osumi.es hacia API https://apivoid.osumi.es. Landing https://void.osumi.es y showcase sólo recursos públicos. Local orígenes propios, sin -private ni dev API/admin necesarios. Lista IP inicial condicionada por viabilidad, preflight tras barrera infraestructura, no Basic global API, CORS app sin duplicados y errores de perímetro coherentes. Cookie/CSRF/CSP/SW/cache T11 intactos, CSP por app, TLS1.2/1.3, HSTS por subdominio. Sin configuración efectiva.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.5](../infrastructure/05-configuration-secrets-storage.md). Angular local HTTPS candidato void-local.osumi.es:4200 y voidadmin-local.osumi.es:4201 con hosts y certificados locales confiables, contra apivoid.osumi.es remoto (único inicialmente, no apivoid-dev obligatorio). SameSite Strict/Secure sin rebaja; orígenes diferentes mismo sitio, CORS exacto y credenciales, WS Origin explícito, no wildcard ni autorizar origen development automáticamente en private/prod. Frontends CD GitHub Actions sin secretos en build, despliegue coherente y rollback compatible con mínimos crecientes según T14.6. Sin configuración ni pruebas navegador reales.
