# T04.3 — Componentes HTTP, rutas y middleware

**TDD 0.6.0 · 2026-12-10 · Aprobado.** Diseño no implementación. [Arquitectura](backend-architecture.md) · [Servicios](backend-services.md) · [Contrato](api-contract.md). Revisado código OFW 9.12.1, no pruebas de ejecución.

## Recorrido HTTP y OFW

Void/VoidAdmin → HTTPS Nginx/PHP-FPM → router OFW → middleware generales/específicos → componente → servicios y transacción → serialización HTTP. Aprovechar ORoute y OMiddleware, no router alternativo. PHASE_BEFORE para controles previos; PHASE_AFTER_RENDER para tratamiento de respuesta; PHASE_AFTER_RESPONSE para cabeceras finales, normalización y diagnóstico. **AFTER_RESPONSE se ejecuta antes de emitir la respuesta**, no es ejecución asíncrona posterior a la petición. Confirmar negocio antes de fases posteriores. La respuesta perdida no implica rollback. Diagnóstico posterior no debe falsear el resultado de negocio.

`src/Middleware/Middlewares.php` como configuración general; subdirectorios Common, Auth, Game, Admin, clases resueltas por autoload y referencias explícitas. Catorce clases candidatas:

| Grupo | Clase | Responsabilidad |
|---|---|---|
| Common | RequestContextMiddleware | Identidad técnica, correlación, instante UTC y cronómetro monotónico |
| Common | RequestFormatMiddleware | Content-Type, tamaño, JSON válido, origen de parámetros |
| Common | RateLimitMiddleware | Límites técnicos de uso, no reglas funcionales |
| Common | ResponseHeadersMiddleware | Content-Type, Cache-Control, X-Request-ID, nosniff, CORS, Retry-After cuando corresponda |
| Common | ApiResponseMiddleware | Normalización de respuestas no stream y rechazos del framework donde sea viable |
| Common | RequestLoggingMiddleware | Diagnóstico saneado: método, ruta, código, duración, actor interno/error cuando procede |
| Auth | PlayerAuthenticationMiddleware | Sesión de cuenta jugador, estado y ámbito |
| Auth | AdminAuthenticationMiddleware | Sesión administrativa independiente |
| Game | PlayerRequiredMiddleware | Personaje existente y contexto |
| Game | GameAccessMiddleware | Suspensiones y acceso por modo operativo |
| Game | GameMutationMiddleware | Nuevas modificaciones de juego permitidas |
| Game | GameConnectionMiddleware | Conectividad REST+WS de la instancia solicitante |
| Admin | AdminOwnerMiddleware | Solo Administrador para gestión colaboradores |
| Admin | AdminRecentAuthenticationMiddleware | Autenticación administrativa reciente de cinco minutos en rutas explícitas |
| Admin | AdminMutationMiddleware | Requisitos generales de modificación administrativa y auditoría |

Nombres/orden exacto en código a verificar. Prueba automática del registro de rutas para impedir rutas privadas sin controles. CORS/preflight y errores antes de router necesitan tratamiento específico, no confiar únicamente en middleware ordinarios.

## Contexto técnico y logging

Request ID generado por servidor para cada petición (`X-Request-ID`); correlation ID une efectos de negocio; idempotency key identifica intención reintentable. Ejemplo petición A, clave X, compra correlación Y (movimiento, nave, stats, Outbox), reintento B misma X recupera resultado Y. RequestContext incluye request_id, correlation_id, received_at UTC, started_at_monotonic, método y ruta. No usar reloj del cliente. No guardar en servicios de larga vida.

Logs OFW, no tabla por petición. Registrar identificador/método/ruta (preferentemente patrón, no URL con secretos), código, duración, actor interno/error si autorizado. No registrar contraseñas, tokens, cabeceras de autorización, mensajes privados ni cuerpo completo. Auditoría/incidencias de T03 tienen otra responsabilidad. Fallos de diagnóstico posteriores no revierten negocio ya confirmado. Si falla emisión/serialización de compra confirmada, recuperar por idempotencia.

## Formatos, límites, cabeceras

JSON para cuerpos ordinarios; parámetros URL para identificadores/filtros; multipart para carga administrativa de archivos permitidos; binario para descargas protegidas. No formularios HTML tradicionales. Distinguir cuerpo ausente de JSON inválido (OUrl v9.12.1 ignora JsonException al intentar interpretar contenido que puede no ser JSON); validar tipos originales y fuentes antes de conversiones ODTO. Rechazar colisiones path/query/body, identidad reservada. Contrato en api-contract.md. Límites tamaño y frecuencias técnicas T11/T12, Nginx y/o ApiVoid, no Redis por defecto. Ejemplos funcionales independientes: 10 mensajes/min, 100 amigos, 5 misiones ordinarias activas, 10 participaciones bazar. Rechazo de negocio no equivale a pérdida de conectividad.

Respuestas privadas no-store; catálogos públicos política específica. Content-Type explícito, X-Content-Type-Options nosniff, X-Request-ID, Retry-After cuando aplicable, CORS. Orígenes `https://void.osumi.es`, `https://voidadmin.osumi.es`, API `https://apivoid.osumi.es`; lista explícita por entorno y política compatible con autenticación T11. Evitar comodín general OFW `Access-Control-Allow-Origin: *` para API privada; no interpretar CORS como autorización. Permitir preflight legítimo y cabeceras necesarias (p.ej. Idempotency-Key), detalle T11. 

## Identidad y acceso

PlayerAuthentication usa accounts/account_sessions, AdminAuthentication usa admin_accounts/admin_sessions; credenciales no intercambiables, aunque mismo correo. Comprobar sesión, revocación, expiración, estado y ámbito. Cuenta autenticada puede aún no tener personaje; PlayerRequired lo exige para funcionalidades de juego. Contextos internos tipados AccountContext, PlayerContext, AdminContext, RequestContext (no ORM). OFW middleware publica `context`; `ODTOField(middleware: 'PlayerAuthentication', middlewareProperty: 'account_id')` obtiene identidad sin fallback a input. Contexto de personaje desde PlayerRequired. Servicio recibe contexto explícito, no propiedad persistente. Nunca aceptar que cliente elija actor mediante body/query.

GameAccess permite consultas en solo lectura y bloquea acceso ordinario en mantenimiento; sanciones según tipo, restricción social no suspensión completa. GameMutation controla acciones según modo, no únicamente verbo HTTP; cerrar sesión y consultar estado técnico son excepciones explícitas. Reconciliación interna y actividades anteriores mantienen reglas T03. Crear personaje transaccional e idempotente, solo modo normal. AdminOwner: Administrador y Colaborador comparten permisos salvo gestión colaboradores, no permisos dinámicos; garantizar único Administrador en servicio. AdminMutation exige identidad y contexto auditado, validación de justificación y condiciones en servicios; administración no sujeta automáticamente a restricciones de jugador. VoidAdmin puede seguir utilizando REST si WS no disponible, no depende de presencia espacial.

Conectividad: personaje online si alguna instancia válida, pero solicitante de acción/consulta ordinaria debe tener su **propia** conexión conjunta REST y WS válida. Teléfono sin WS no puede usar la del ordenador. Inicio técnico sin exigir conectividad preexistente: autenticar REST → identificar instancia → autenticar WS y vincular misma sesión/instancia → confirmar ambos transportes → bootstrap autoritativo y eventos → habilitar juego. No modo degradado. T07/T11 detallan credenciales, vinculación, heartbeat, intervalos y resync. Evitar bucle de requisitos para reconectar, cerrar sesión y consulta técnica. No revelar presencia fuera de ámbitos permitidos.

| Categoría | Identidad | Personaje | Conexión conjunta | Modo |
|---|---|---|---|---|
| Público / login | No | No | No | Según endpoint, estado técnico accesible |
| Gestión cuenta | Cuenta jugador | No obligatorio | No | Según acción, cierre sesión permitido |
| Crear personaje | Cuenta jugador | Sin personaje | No | Normal |
| Inicializar conexión | Cuenta jugador | Según fase | No previa | Según acceso |
| Consulta ordinaria | Cuenta jugador | Sí | Sí | Normal/solo lectura |
| Acción ordinaria | Cuenta jugador | Sí | Sí | Normal |
| Admin | Cuenta admin | No | No exigencia de juego | Según acción |

## Rutas y composición

ORoute::prefix admite middleware del grupo, acumulados al anidar. Rutas planas por archivo, no subcarpetas hasta validar S08. Cinco prefijos `/api/v1/public`, `/api/v1/auth`, `/api/v1/game`, `/api/v1/admin/auth`, `/api/v1/admin`. Bajo game autenticación; grupos inicialización con excepciones explícitas; ordinarios PlayerRequired+GameAccess+GameConnection; acciones añaden GameMutation. Admin auth separado; administración AdminAuthentication, mutaciones AdminMutation, gestión colaboradores AdminOwner. Grupo conceptual no requiere segmento URL adicional. Clase auxiliar de conjuntos middleware si evita repetición, no router nuevo. Ejemplo ilustrativo:

```php
ORoute::prefix('/api/v1/game/navigation', static function (): void {
    ORoute::get('/location', GetLocationComponent::class);
    ORoute::post('/internal-travels', StartInternalTravelComponent::class, [
        OMiddleware::PHASE_BEFORE => [GameMutationMiddleware::class]
    ]);
}, [OMiddleware::PHASE_BEFORE => [
    PlayerAuthenticationMiddleware::class,
    PlayerRequiredMiddleware::class,
    GameAccessMiddleware::class,
    GameConnectionMiddleware::class
]]);
```

Sintaxis orientativa contrastada estáticamente con v9.12.1; prueba real pendiente. GET consultas, POST creaciones/inicios/comandos, PUT actualizaciones de configuración/representación, DELETE relaciones/recursos permitidos. No forzar CRUD artificial (huida/cancelación son acciones). Rutas candidatas con prefijo /api/v1: GET /game/ships/active; POST /game/ships/purchases, /game/extractions, /game/operations/:id/cancel, /game/combats/:id/flee, /game/missions/:id/accept; DELETE /game/friendships/:id. No contrato definitivo hasta T04.5/6. GET puede reconciliar efectos ya comprometidos y vencidos de forma idempotente, nunca iniciar compras/viajes nuevos; misma resolución que worker.

## Componentes y servicios

Un componente por acción, inyección privada nullable null/inject en constructor, inicializar OComponent conforme a OFW. Recibir DTO, verificar estructura, recuperar contexto autenticado, llamar servicio, mapear proyección y respuesta. `run()` admite como máximo un parámetro ORequest o subclase ODTO en v9.12.1, o ninguno cuando proceda; no firma run(dto, context). Contexto desde middleware/adapter. Para acción con parámetros, DTO preferente; ORequest si no se necesita estructura. `OStreamResponse` inicialmente para JSON (ver contrato), no servicio de negocio retornando HTTP. No cálculos, SQL complejo o transacciones de negocio en componente.

Middleware decide si petición puede continuar; DTO valida estructura; servicio revalida autorización/estado sensible dentro de transacción al adquirir locks (T06). Otro dispositivo puede modificar saldo, hangar, actividad o stock, puede aplicarse suspensión/mantenimiento. Las validaciones de dinero, capacidad, mercancía, combustible, distancia, equipo, PvP, misión y construcción pertenecen a sus dominios, no middleware particulares. Servicios utilizables desde CLI/worker sin depender de contexto HTTP. Idempotency-Key validación sintáctica en capa HTTP; verificación/resultados atómicos en coordinador, nunca marcar como completada antes de negocio. Obligatoria propuesta aprobada para comprar nave/bienes, iniciar viaje/extracción, entregar misión, mensaje, bazar, corrección; catálogo final marcará acciones aplicables. GET no registra idempotencia ordinaria.

## Errores y recursos

400 JSON inválido; 401 sesión inválida; 403 no autorizado; 404 recurso no disponible; 405 método; 409 conflicto negocio/estado; 413 tamaño; 415 media type; 422 datos; 429 rate; 500 interno; 503 no disponible. Códigos funcionales y detalles autorizados en api-contract.md. 404/405 de OFW se producen antes de middleware ordinarios; OStreamResponse no permite reemplazar cuerpo en middleware; sin plantilla el tipo esperado puede ser HTML. Normalización completa pendiente de prueba, no parchear vendor ni router alternativo. Angular tolera fallos de infraestructura no JSON. 

Imágenes públicas de catálogo Nginx estático URL versionada, caché apropiada; recursos protegidos endpoint autorizado (stream) y gráficos de interfaz en frontend. URL difícil no es seguridad. No publicar lore no descubierto ni datos privados en archivos estáticos. 

## Pruebas y cuestiones pendientes

Sin sesión; token cruzado entre ámbitos; cuenta sin personaje; suspensión; pérdida WS con otro dispositivo conectado; readonly consulta sí/compra no; colaborador no crea colaborador; identidad y path manipulados; JSON malformado; 404/405; replay tras respuesta perdida; descarga protegida; registro de rutas y cobertura middleware, preflight y errores previos. Confirmar nombres públicos de middleware, composición y orden real. Fuentes revisadas: [OMiddleware](https://github.com/osumionline/framework/blob/v9.12.1/src/Core/OMiddleware.php), ORoute, OCore, ORequest, ODTO, OUrl, OComponent y ApiKromoak. S10/S11/S12 documentan mejoras generales OFW, no dependencia asumida. T11 seguridad, T07 conectividad, T06 locks, T12 límites. Sin tablas nuevas, código o pruebas reales.

## Integración T04.6.1–4

[API administrativa](admin-api.md): APUB, ADMIN, AWRITE y OWNER abreviaturas de acceso, sin nuevos middleware. VoidAdmin sigue accesible por REST, incluso mantenimiento y WS no disponible. Consultas observacionales sin resolver operaciones; auditoría sensible puede escribir registro pero no alterar juego. Publicación de borradores con política específica de modo/transición y revalidación; no asumir que mantenimiento detiene workers. Autenticación administrativa no persiste credenciales en replay de idempotencia. Sin cambios en los 14 middleware candidatos.

## Integración T04.6.5–8

AUTH aplica scope normal por defecto; sanctions_only solo GET /auth/session, GET /auth/sanctions, POST /auth/logout (rutas públicas independientes); sin conexiones jugables ni elevación. Correctivo nombre excepción readonly, sin suspensión. SanctionAccessPolicy común, fechas efectivas, revalidación transaccional T06. Admin evidencia explícita auditada antes de devolver, sin replay genérico. Readonly/maintenance barrera efectiva contra nuevas mutaciones y cancelar trades; mantenimiento invalida conexiones jugables, conserva sesiones válidas; no cambiar contratos temporales. Retorno exige disponibilidad global. Admin REST independiente. Sin nuevo middleware; 14 candidatos, detalles T06/T07/T11.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.3–4](realtime/03-authentication.md): prepare emite ticket temporal, confirm usa proof y renueva REST, DELETE cierre de conexión propia; GAME/WRITE requieren sesión + X-Game-Connection-Id y X-Game-Connection-Proof de misma instancia vigente. Excepciones técnicas no requieren conexión previa. CORS/no-cache/secretos T11. Middleware no renueva automáticamente cada llamada. Readonly conexión técnica sin presencia jugable; normal revalidar bajo locks.

## Precisión T11.1–3 (v0.31.0)

[Seguridad](security.md) añade política de fallo seguro y clasificación; no altera pipeline ni middleware aprobados. Verificación inicial jugador requiere token/password; POST explícito, no GET con efectos, no-store, errores genéricos y logs sin credenciales. Política HTTP sesión T11.4 y CORS/CSRF/canonicalización/DTO T11.8 pendientes. Plugin 2.1.0 resuelve capacidad estricta WS, no REST.

## T11.4–6 — Autenticación HTTP (v0.32.0)

[Sesiones](security/04-http-sessions.md): cookies opacas __Host-void-session y __Host-void-admin-session, HttpOnly Secure Strict host-only; verificar ámbito de ruta, Origin exacto y X-Void-Client game/admin incluso login y seguridad pública, preflight y JSON; no confundir CORS con auth. Normal deslizante7d, refresh cookie30d sin actividad, admin absoluto8h/30min; sanctions_only1h/15min. [MFA](security/05-administrative-authentication.md): login admin ambos factores, reauth reciente5min según acción, no sesión parcial; clasificación/middleware definitivo T11.7. Contextos existentes, locks y proyecciones conservados. T11.8 cierre CSRF/CSP; no código.

## Precisión T11.7–9 (v0.33.0)

15 middlewares candidatos de aplicación (no sugerencias OFW). Añadir `AdminRecentAuthenticationMiddleware` tras autenticación administrativa y antes del componente sensible; revalidar la ventana bajo locks. Registro cerrado por método/ruta; denegación por defecto, no tabla de permisos. [Matriz 28 rutas](security/07-authorization.md). CORS por origen exacto/ámbito, X-Void-Client, preflight 600s, credenciales solo privadas, no token CSRF adicional; rechazar origen ausente/null y cabeceras ambiguas. X-Void-Client-Build candidato aprobado para compatibilidad (no prueba del cliente oficial). Límites iniciales 8KiB seguridad, 64KiB comandos, 1MiB borradores, profundidad32; máximo real de entrada, límites de contrato, 400/413/415/422/429. Validación antes de coerción OFW; S10–13 siguen pendientes de integración, no parchear vendor. No-store privado, políticas de CSP y headers por perímetro. [T11.8](security/08-http-browser-security.md).


## Cierre T11.10–12 (v0.34.0)
`RateLimitMiddleware` ya figura en T04; no se añade otro. Total 15 middlewares distintos (la propuesta oral 16 duplicaba éste). Política por método/ruta, cuotas técnicas antes de trabajo costoso y según identidad, consumo atómico independiente de negocio; 429 + Retry-After/no-store, fallo de infraestructura distinto; [T11.10](security/10-abuse-prevention.md). `X-Void-Expected-Session-Id` en privadas autenticadas con sesión conocida, comparación exacta antes de efectos/entrega; bootstrap y flujos sin identidad excepción explícita, sin bypass de mutación ni replay automático. CORS permite cabecera en ámbito correcto. Cierre cuenta AUTH normal no exige GAME, mantiene scope sanctions_only. [T11.12](security/12-validation-closure.md).


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.6](../consolidation/06-engine-consistency.md): tamaño/media/UTF8/profundidad, parsear preservando duplicidades/tipos, validar fuentes/campos, normalizar DTO, huella y servicio. Duplicados escapados/anidados se rechazan antes de ODTO; no regex ni vendor patch. S12/S13 ampliadas, parser real por probar. Conservar T11 seguridad y límites.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](implementation/04-legal-terms.md) amplía política de acceso existente para términos vigentes sin nuevo middleware obligatorio, validar registro/accept contrato cerrado, revalidar bajo lock, exceptions gestión cuenta/correctivo/sanciones. 15 candidatos T11.7 conservados. FT-03 parser y frontera errores pendientes, no nuevo router.
