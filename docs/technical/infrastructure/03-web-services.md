# T14.3 — Plesk, Nginx, PHP-FPM, dominios y HTTPS

**Aprobado · TDD v0.45.0 · 14/12/2026.** [T14](../infrastructure.md) · [T14.1](01-physical-environments.md) · [T11.8](../security/08-http-browser-security.md) · [T11.6](../security/06-websocket-security.md) · [T12.4](../performance/04-rest-performance.md) · [T07](../realtime.md) · [INF](decision-registry.md). Diseño no configuración aplicada ni verificada. Usuario confirma creación de los subdominios tratados.

## Dominios y perímetros

| Origen/destino | Función y acceso inicial |
|---|---|
| https://void.osumi.es | Landing pública, /terms y /privacy, sin API/WS jugable |
| https://void-dev.osumi.es | Void privado, perfil private, lista acceso |
| https://apivoid.osumi.es | REST y WSS privados; contratos y recursos públicos selectivos |
| https://voidadmin.osumi.es | Admin restringido, lista propia, autorización y MFA |
| https://voidui.osumi.dev | Showcase público independiente |

Sin instalaciones jugables duplicadas, no `-private`, `apivoid-dev`, `voidadmin-dev` necesarios. Local independiente. Dominio lanzamiento futuro candidato voiduniversegame.com según usuario, con api/admin como posibilidades, sin compra/decisión ni capacidad pública demostrada. No asumir DNS/TLS operativo ni verificar disponibilidad de dominio por esta aprobación.

## Plesk y frontends

Nginx sin proxy Apache para sitios Void Universe, no desactivar Apache global ni modificar otros vhosts. Frontends estáticos, PHP deshabilitado, document root sólo artefactos compilados, sin node_modules/src/.git/tests ni docs internos. Sin SSR/Node permanente/caché proxy de aplicación. HTTPS, no autoindex. Fallback Angular para navegación a `/terms`, `/privacy` y demás rutas; archivos estáticos/chunks/manifest/control SW inexistentes deben devolver 404 real, no index.html. Ejemplo conceptual `try_files $uri $uri/ /index.html;` sólo en ubicación de navegación, no copiar sin revisar precedencia y conflictos Plesk. Comprobar MIME y rutas directas. No editar archivos generados, usar configuración soportada por Plesk, validar antes de recargar y no afectar sitios ajenos. [Plesk: Apache y nginx](https://docs.plesk.com/en-US/obsidian/administrator-guide/web-servers/apache-and-nginx-web-servers-linux.72163/).

ApiVoid document root exclusivamente `public/`; src, vendor, database, composer, configuración OConfig y secretos fuera. Limitar PHP a entradas necesarias, no ejecutar uploads. REST `/api/v1/*` al front controller OFW; `/ws` a proxy exacto; `/openapi/openapi-game.json`, `/openapi/openapi-admin.json`, `/websocket/asyncapi-game.json` públicos al publicar; arte público autorizado servido Nginx, privado por endpoint con autorización; no rutas desconocidas o acceso directo a fuentes. Contratos sin credenciales ni datos reales; no consola admin pública conectada al backend.

## PHP-FPM candidato

| Parámetro | Valor |
|---|---|
| Versión y handler | PHP8.6 FPM served by nginx |
| pm / pm.max_children | ondemand / 3 |
| pm.process_idle_timeout / pm.max_requests | 30s / 500 |
| memory_limit / max_execution_time | 128M / 30s |
| display_errors / log_errors / expose_php | Off / On / Off |
| opcache.enable | On |
| date.timezone | UTC |

Pool propio, comprobar configuración efectiva Plesk/FPM. No cambiar pools ajenos. Tres procesos simultáneos no equivalen a tres jugadores; modelo ideal RPS=n*1000/duración_ms, 3*1000/100=30RPS, referencia70%=21RPS sólo ilustrativa. Medir colas, arranque, CPU y SQL; no inferir capacidad. Tiempo max_execution_time no equivale necesariamente a tiempo de pared en Unix; validar timeouts y recuperación, no cortar tareas largas por HTTP. Verificar PDO/pdo_mysql, OPcache, Argon2id, Sodium, OpenSSL, mbstring, Intl, Fileinfo, GD WebP, cURL, BCMath cuando proceda, PCNTL/POSIX CLI según necesidad, sin phpinfo público. CLI y FPM distintos, T11/T12. No garantizar capacidades por diagnóstico CLI.

## WebSocket

Conservar plugin 2.1.0, un proceso WS CLI con consumidor Outbox integrado (temporizador propio; T07/T12.7), Game Worker independiente y tasks. No cuarto daemon Outbox obligatorio. WSS público `wss://apivoid.osumi.es/ws`, upstream loopback `127.0.0.1:8080` candidato (comprobar puerto libre/no expuesto; Plesk puede usarlo). TLS termina Nginx, no certificados en proceso PHP. Origin exacto `https://void-dev.osumi.es` durante private, allow_missing_origin false, admin/landing no autorizados. Mantener ticket/proof separados y seguridad/heartbeat T11.6. Ejemplo conceptual de proxy, requiere restricciones acceso y revisión de configuración generada; no instalar literalmente:

```nginx
location = /ws {
    proxy_pass http://127.0.0.1:8080;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_set_header Origin $http_origin;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $remote_addr;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header Cookie "";
    proxy_set_header Authorization "";
    proxy_connect_timeout 5s;
    proxy_read_timeout 120s;
    proxy_send_timeout 120s;
    proxy_buffering off;
    proxy_cache off;
}
```

No confiar en IP/forwarded proporcionados por cliente; cualquier futuro proxy confiable requerirá configuración explícita. Eliminar cookies/Authorization sólo hacia WS, conservar REST. Heartbeat funcional REST/WS15s/45s, ping30s/pong60s, timeout Nginx120s entre operaciones de lectura/escritura, no duración total; no sustituir presencia ni reglas T06/T07. Límites plugin T11.6 intactos, no afirmar capacidad. [Nginx WebSocket proxy](https://nginx.org/en/docs/http/websocket.html).

## Acceso privado y TLS

Lista IP autorizadas en Nginx como primera opción para 5–10 usuarios, condicionada a IP dinámicas/móvil y viabilidad. Lista administrativa independiente. Aplicar a frontends, REST pertinente y handshake WS, proteger errores y rutas alternativas; excepciones públicas exactas para contratos/recursos autorizados, no abrir directorio completo. Si inviable, evaluar VPN/proxy autenticado compatible con LXC y REST/CORS/WSS/PWA antes de pruebas, no asumir permisos. No HTTP Basic global API por dificultades preflight/WS; no confiar sólo en login ni oscuridad URL. Mantener autenticación real, permisos, MFA y registro general deshabilitado, incorporación controlada de probadores; no nuevo contrato de alta en este bloque.

Let's Encrypt mediante Plesk, renovación automática y monitorizada, HTTP→HTTPS, TLS1.2/1.3, WSS, HSTS max-age31536000 por subdominio tras validar TLS, sin includeSubDomains/preload indiscriminado ni cambios globales osumi.es. Permitir mecanismo de validación certificado sin abrir resto. DNS/certificados y renovación pendientes de comprobación efectiva.

Implementación A0.8.C (19/12/2026): en void.osumi.es Plesk genera HSTS de 15768000 segundos (6 meses), sin includeSubDomains/preload, por opciones de interfaz (1 minuto, 6 meses, 2 años). Excepción operativa al objetivo de 1 año, no cambio global ni de política para otros orígenes. TLS y certificado verificados; renovación efectiva futura por comprobar. Ver [A0.8.C](../../implementation/milestones/a0.md).

## CORS, cookies y cabeceras

Private: juego `https://void-dev.osumi.es`, admin `https://voidadmin.osumi.es`, landing/showcase sólo recursos públicos. Local orígenes exactos propios; sin wildcard de hermanos ni credenciales de otro ámbito. Mantener T11.8/T11.9, X-Void-Expected-Session-Id y demás cabeceras aprobadas. Nginx TLS/red/tamaño; ApiVoid CORS, Origin, auth, permisos, CSRF, validación contrato; plugin Origin WS. Un responsable efectivo de CORS ordinario, sin duplicados OFW/proxy; preflight válido 204 sin auth/efecto tras barrera infraestructura, no abrir rutas privadas por preflight. Errores pre-router y generados por Nginx (413/502 etc.) con política coherente para orígenes autorizados, nunca reflejar arbitrariamente Origin ni duplicar cabeceras, integración pendiente. CORS público * sólo recursos independientes de identidad, sin credenciales. Cookie `__Host-` Secure HttpOnly SameSite Strict Path=/ sin Domain, juego/admin independientes; orígenes hermanos mismo sitio no elimina CSRF, controles de origen/ámbito. No autoridad por X-Void-Client o build.

nosniff, X-Frame-Options DENY, CSP frame-ancestors none, Referrer-Policy no-referrer, Permissions-Policy capacidades innecesarias denegadas, HSTS según TLS. CSP específica: landing sin API/WS/SW, Void REST/WSS y SW sólo build PWA aplicable, Admin REST sin WS/SW, showcase independiente. Imágenes/fuentes locales, sin JS CDN, mantener T11.8 excepciones de estilos y candidatos nonce/Trusted Types; Report-Only durante pruebas y enforcement antes de funcionalidades autenticadas, validar en navegadores reales. Sin SW jugable en landing ni desarrollo ordinario, prueba build PWA en entorno autorizado conforme T13.10. No publicar informes CSP con datos sensibles.

## Caché y compresión

| Clase | Política |
|---|---|
| HTML/contratos/manifest/control SW | no-cache, revalidación; no index fallback a recurso ausente |
| JS/CSS/arte público versionado por contenido | public, max-age=31536000, immutable |
| Estático protegido por perímetro | No caché pública compartida automática; aplicar política acorde al acceso |
| REST privado/auth/exportaciones/errores sensibles | no-store |

Conservar assets anteriores temporalmente para navegadores abiertos según T14.6, no eliminar recursos de golpe ni reusar URL inmutable con contenido cambiado. No API privada en SW/cache compartida. Gzip selectivo HTML/CSS/JS/JSON público/SVG; no recomprimir WebP/PNG/WOFF2 ni respuestas con secretos inicialmente, evitar riesgos por mezcla de contenido controlado y secreto. Brotli sólo si disponible y útil, sin módulos nuevos de inicio. Sin proxy cache de API ni WS.

## Tamaños, timeouts, errores

T11 límites de aplicación seguridad8KiB, comandos64KiB, borrador admin1MiB, profundidad32; WS64KiB y demás límites plugin intactos. Perímetro REST candidato2MiB, no sustituir validación bytes reales/contrato; uploads específicos futuros sólo según contrato. Timeouts candidatos: cabecera HTTP15s, cuerpo30s, conexión FPM5s, lectura FPM40s, conexión WS5s, lectura/envío WS120s. No SLA ni límite funcional; ajustar coherencia PHP/FPM/infra, trabajos largos en tasks/CLI, no peticiones minutos. Errores de proxy400/403/404/413/429/500/502/503/504 sin trazas/config/secretos, distinguir de errores de negocio según T04/T08. 502 backend caído activa recuperación de conectividad; no desconectar por rechazo ordinario ni repetir mutación incierta automáticamente. Política CORS y de error efectiva a verificar, no inventar nuevo endpoint.

## Desarrollo local y validación prevista

Direcciones candidatas: Void localhost:4200, Admin4201, ApiVoid8000, WS8080, UI4202. Desarrollo ordinario HTTP/WS para rapidez, modalidad integración HTTPS/WSS con certificados locales/proxy o equivalente para cookies/CORS/PWA/CSP reales. Adaptaciones locales explícitas sin posibilidad de activarlas en private/prod; no quitar permanentemente Secure. T13 barreras destructivas. No configuración efectiva aplicada en T14.

Checklist (14 comprobaciones previstas, no nuevos IDs T13/PERF): document root y privado inaccesible; TLS/renovación; landing/legal rutas directas; Angular fallback y 404 recursos; FPM8.6/extensiones; pool/limites efectivos; WSS y puerto interno; Origin/CORS/cookies; contratos públicos; barreras juego/admin; CSP/headers; cache/compresión; errores sin secretos; validación Nginx y sin impacto otros sitios. Comprobar HTTP/WS desde permitido/denegado, móvil y PWA real. Aplicar configuración por mecanismos Plesk soportados al implementar, no ahora. INF-23–38 aprobadas. Sin nuevas tablas, API ni dependencias. Pendientes: TLS/DNS/handler/extensiones efectivos, puerto, viabilidad lista IP, directivas generadas y permisos, validaciones reales. No sugerencia nueva OFW/plugin.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.5](05-configuration-secrets-storage.md) · [T14.6](06-deployment-migrations-rollback.md). Usuario edita PHP por SFTP directamente en carpeta destino de apivoid.osumi.es, repo Git allí y usuario Plesk osumi; document root sólo public. Angular local contra API remota. Sustituye propuesta de backend local obligatorio: candidatos hosts locales void-local.osumi.es:4200 y voidadmin-local.osumi.es:4201 HTTPS con certificado local confiable, sin DNS/Plesk adicionales; CORS exacto/credenciales y SameSite Strict/Secure, WS Origin explícito. Backend apivoid.osumi.es perfil development hasta private; segundo apivoid-dev sólo opción, no obligatorio. No autorizar automáticamente orígenes locales en private/prod. Frontends GitHub Actions tras validación y activación ordenada; evitar PHP CLI desactualizado y comprobar OPcache. No afirmar configuración efectiva, separar riesgo de mismo UID. No cambio de CSP/contratos/seguridad.
