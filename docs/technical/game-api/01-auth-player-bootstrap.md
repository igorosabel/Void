# T04.5.1 — Autenticación, personaje e inicialización

**TDD v0.11.0 · Aprobada · 34 endpoints (incluye ampliaciones T04.6.5, T11.4/11 y T15.4).** [Catálogo](../game-api.md) · [Identidad](../data-model/02-identity.md) · [Social](../data-model/11-social-communications.md) · [HTTP](../http-pipeline.md) · [Interfaz](../../interface-ux.md)

## 1. Catálogo de contratos

Prefijo /api/v1, acceso e idempotencia según índice. DTO específicos derivados del nombre de la acción (excepto consultas sin parámetros); parámetros públicos indicados a continuación. Login y sesión comparten representación de cuenta/sesión; credencial y duración pendientes T11. En toda mutación comprobar autorización vigente.

| # | Método y ruta | Componente | Servicio | Acceso / protección | Entrada pública | HTTP / data |
|---:|---|---|---|---|---|---|
| 1 | GET `/public/status` | GetPublicStatusComponent | SystemService | PUB/N | — | 200 GameServiceState público |
| 2 | GET `/public/languages` | GetLanguagesComponent | LanguageService | PUB/N | — | 200 LanguageSummary[] |
| 3 | POST `/auth/register` | RegisterComponent | AccountService | PUB/N | email, password, termsAccepted, termsVersion, termsLanguage, termsContentHash | 202 status accepted |
| 4 | POST `/auth/email/verify` | VerifyEmailComponent | AccountTokenService | PUB/N | token, password | 200 emailVerified |
| 5 | POST `/auth/email/resend-verification` | ResendVerificationComponent | AccountTokenService | PUB/N | email | 202 accepted |
| 6 | POST `/auth/login` | LoginComponent | AuthenticationService | PUB/N | email, password | 200 SessionState |
| 7 | GET `/auth/session` | GetSessionComponent | AccountSessionService | AUTH/N | — | 200 SessionState |
| 32 | POST `/auth/session/refresh` | RefreshSessionComponent | AccountSessionService | AUTH/N normal | — | 200 SessionState + Set-Cookie |
| 33 | POST `/auth/account/close` | CloseAccountComponent | AccountClosureService | AUTH/N normal | — | 204 |
| 8 | POST `/auth/logout` | LogoutComponent | AccountSessionService | AUTH/N | — | 204 |
| 9 | POST `/auth/password/reset-request` | RequestPasswordResetComponent | AccountTokenService | PUB/N | email | 202 accepted |
| 10 | POST `/auth/password/reset` | ResetPasswordComponent | AccountService | PUB/N | token, newPassword | 204 |
| 11 | POST `/auth/password/change` | ChangePasswordComponent | AccountService | AUTH/N | currentPassword, newPassword | 204 |
| 12 | POST `/auth/email/change-request` | RequestEmailChangeComponent | AccountTokenService | AUTH/N | newEmail, currentPassword | 202 accepted |
| 13 | POST `/auth/email/change` | ChangeEmailComponent | AccountService | AUTH/N | token | 200 AccountSummary actualizado |
| 14 | GET `/auth/sessions` | GetSessionsComponent | AccountSessionService | AUTH/N | — | 200 SessionSummary[] |
| 15 | DELETE `/auth/sessions/:sessionId` | RevokeSessionComponent | AccountSessionService | AUTH/N | sessionId BIGINT path | 204 |
| 16 | GET `/game/onboarding/races` | GetPlayableRacesComponent | RaceService | AUTH verificada/N | — | 200 PlayableRaceSummary[] |
| 17 | GET `/game/onboarding/races/:raceId` | GetPlayableRaceComponent | RaceService | AUTH verificada/N | raceId INT path | 200 PlayableRaceDetail |
| 18 | GET `/game/onboarding/name-availability` | CheckPlayerNameComponent | PlayerService | AUTH verificada/N | name query | 200 name, available |
| 19 | POST `/game/player` | CreatePlayerComponent | PlayerCreationService | AUTH verificada + normal/I | raceId, avatarId INT, name | 201 player, nextStep |
| 20 | GET `/game/player` | GetOwnPlayerComponent | PlayerService | GAME/N | — | 200 PlayerIdentity |
| 21 | PUT `/game/player/name` | ChangePlayerNameComponent | PlayerService | WRITE/I/R; excepción correctiva | name, expectedRevision | 200 id, name, revision |
| 22 | PUT `/game/player/avatar` | ChangePlayerAvatarComponent | PlayerService | WRITE/R | avatarId, expectedRevision | 200 identidad actualizada |
| 23 | GET `/game/player/preferences` | GetPlayerPreferencesComponent | PlayerPreferenceService | GAME/N | — | 200 PlayerPreferences |
| 24 | PUT `/game/player/preferences` | UpdatePlayerPreferencesComponent | PlayerPreferenceService | WRITE/R | preferencias completas, expectedRevision | 200 PlayerPreferences |
| 25 | GET `/game/player/reputations` | GetPlayerReputationsComponent | ReputationService | GAME/N | — | 200 PlayerReputation[] |
| 26 | POST `/game/connections/prepare` | PrepareConnectionComponent | PresenceService | ACCESS/N | sin cuerpo; sesión válida | 200 ConnectionPreparation (ticket, UUID, URL, expiresAt, protocolVersion) |
| 27 | POST `/game/connections/:connectionId/confirm` | ConfirmConnectionComponent | PresenceService | ACCESS/N | connectionId UUID path; connectionProof | 200 connectionId, connected, gameplayConnected, connectionEpoch |
| 28 | DELETE `/game/connections/:connectionId` | CloseConnectionComponent | PresenceService | AUTH propietaria/N | connectionId UUID path | 204 |
| 29 | GET `/game/bootstrap` | GetGameBootstrapComponent | GameBootstrapService | GAME/N | — | 200 GameBootstrapResponse |
| 30 | GET `/game/announcements` | GetGameAnnouncementsComponent | AnnouncementService | GAME/N | — | 200 GameAnnouncement[] vigentes |
| 31 | GET `/auth/sanctions` | GetOwnSanctionsComponent | SanctionService | AUTH normal o sanctions_only/N | cursor,limit | 200 OwnSanctionSummary[] + paginación |
| 34 | POST `/auth/terms/accept` | AcceptTermsComponent | AccountTermsService | AUTH normal/N | termsAccepted, termsVersion, termsLanguage, termsContentHash | 200 SessionState |

## 2. Estado público, identidad y sesiones

`GameServiceState` público: mode, message nullable, gameVersion, apiVersion, registrationEnabled (configurable; no nueva tabla, registro de parámetros). No indicadores internos, jugadores, sistemas ni incidencias. Idiomas activos id, code, name, nativeName, isDefault; castellano inicialmente. La página puede mostrar mantenimiento sin sesión. Registro deshabilitable antes de v1; no obstaculiza consulta pública ni procedimientos técnicos permitidos.

Registro con correo/contraseña, cuenta pendiente de verificación, token de un solo uso, correo después de commit. Respuesta genérica 202 para evitar enumeración; no cambiar cuenta ni contraseña existente. Reenvío y reset-request genéricos, límites T11. Token verificación no abre sesión ni crea personaje. Finalidad, vigencia, uso único y revocación verificadas atómicamente. No persistir respuestas de idempotencia ordinaria para estos endpoints; correo único y tokens/límites específicos. Reset o cambio de contraseña revoca todas las sesiones, exige login nuevo (aprobado, detalle T11). Cambio de correo conserva anterior hasta confirmar, exige contraseña actual al solicitar, token ligado a cuenta y correo de destino, revalidar unicidad al confirmar. Añadir `account_tokens.target_email` VARCHAR(254) NULL, obligatorio para email_change_verification, no aceptarlo libremente al consumir. Política de normalización, retención y revocación de otros tokens T11. No devolver hashes o secretos.

Login verifica credenciales, cuenta, verificación y sanciones; revelar EMAIL_VERIFICATION_REQUIRED solo tras comprobación segura. No juego ordinario si suspendido. SessionState: account{id,email,emailVerified}, session{id string,expiresAt,scope}, player identidad resumida o null, nextStep `create_character`, `rename_required`, `connect_game`, `suspended`. Tras verificar credenciales válidas con suspensión, login 200 y scope sanctions_only, no sesión jugable. Scope limitado solo GET /auth/session, GET /auth/sanctions y POST /auth/logout; rutas públicas independientes. No elevación automática al vencer/levantar: nuevo login. PLAYER_SUSPENDED 403 en acceso ordinario, SESSION_SCOPE_INSUFFICIENT 403. No WS ni acceso general. Proyección limitada a lo imprescindible, detalle T04.7/T11. Identificador sesión no es credencial. Entrega de credencial, caducidades, refresh si procede, contraseña y recuperación de suspensiones antes de personaje pendientes T11; no inventar JWT/cookie. GET session recupera sin crear sesión. Logout solo revoca sesión actual y sus conexiones, no otras; 401 en reintento de logout tras revocar equivale a ausencia de sesión. GET sessions lista id, deviceDescription orientativa por agente, createdAt,lastUsedAt,expiresAt,isCurrent; DELETE solo propia. No tabla de dispositivos. Revocar invalida conexiones y presencia según agregado, negociación directa/Nul conforme reglas; no cancela viajes, extracción, construcción o combate iniciado. Borrado/anonimización de cuenta pendiente T11.

## 3. Creación de personaje y dotación

Flujo: registro → verificar → login → elegir raza/nombre/avatar si no existe → crear → conectar → bootstrap. Cuenta autenticada no es presencia. Seis razas activas jugables, Nul excluida. PlayableRaceSummary: id,code,name,shortDescription,emblemUrl,coverUrl,primaryColor,secondaryColor,revision. Detail: historia pública sin spoilers, ventajas/desventajas administrables, sistema/planeta natal, diplomacia y avatares de la raza (seis iniciales), dotación. No revelar coordenadas/cartografía de otros sistemas ni vestigios. Nombre válido pero ocupado devuelve 200 available false; formato inválido 422. Consulta no reserva nombre; unicidad de name_normalized decide bajo concurrencia. Nombre mínimo6 tras trim exterior, máximo32 según modelo, sin emojis, permite espacios interiores; unicidad case insensitive. Aplicar también a cambio voluntario/correctivo. Validación Unicode definitiva T11 (regex de maqueta no normativa). Crear solo en normal, cuenta verificada, sin personaje, raza activa y avatar compatible. Elección irreversible tras commit.

Una transacción PlayerCreationService: identidad, preferencias (es, toasts y ranking activos), seis reputaciones personales a cero, 5000 cr emisión inicial mediante WalletService, nave multipropósito propia raza con diez piezas I universales y depósitos llenos, hangar I 1 plaza/200 almacén, bodega y almacén vacíos, ubicación natal/conocimiento inicial, estadísticas, colecciones y misiones iniciación según reglas. No contar dotación como compra/ingreso comercial. Rollback completo si cualquier paso falla. UNIQUE account_id y nombre normalizado, clave I: nunca duplicar dotación. Respuesta player{id,name,raceId,avatarId,revision}, nextStep connect_game; no devolver bootstrap aún.

## 4. Perfil, preferencias y reputación

PlayerIdentity propia: id,name,race{id,code,name},avatar{id,imageUrl},createdAt,featuredAchievement nullable,revision. Nombre editable gratis, historial de nombres y Outbox atómicos; cambio obligatorio permitido por flujo correctivo sin conexión previa solo si existe sanción rename_required y no suspensión impeditiva; no habilita otras acciones. Avatar únicamente de su raza; no aceptar raceId en modificación. Eventos identidad solo a autorizados. Preferencias PUT sustituye representación completa: languageId, reducedMotion, largeText, showToasts, rankingEnabled, featuredAchievementId nullable, featuredMissionId nullable, expectedRevision. Defaults false,false,true,true, logro y misión null; añadir revision BIGINT NOT NULL inicial 1 a player_preferences. Logro propio concedido vigente y misión propia activa/ready incl iniciación; limpiar referencias al revocar/terminar, incrementar revisión. Exclusión rankings inmediata; reentrada siguiente ciclo. Menú, zoom y disposición locales a dispositivo. Revisión evita sobrescrituras; R implica recuperar estado ante pérdida de respuesta.

Reputación: seis relaciones, raceId, raceCode, diplomaticRelation, reputationLevel, revision según proyección; no valores personales ni afinidad/puntuación numérica. Inicial personal 0; afinidad propia/aliada +20, enemiga −20, neutral 0, todas inicialmente neutral por intervalo efectivo −20..20. Distinción relación estructural vs reputación efectiva.

## 5. Conexión y bootstrap

Prepare emite ticket firmado HMAC de admisión30s, UUID, URL WSS, expiresAt y protocolVersion; no fila hasta autenticar socket. Confirm exige misma sesión y proof privado entregado por WS, vigencias, modo/generación; también renueva REST. DELETE cierre propietario204 sin revocar sesión. No REST-only. [T07.3](../realtime/03-authentication.md) · [T07.4](../realtime/04-presence.md).

Bootstrap: GameBootstrapService reconcilia actividades vencidas mediante resolutor compartido, lectura breve consistente posterior (aislamiento T06), no transacción abierta durante envío. Buffer WS antes de pedir bootstrap, aplicar snapshot y acontecimientos no reflejados, revisiones y resincronización T07; habilitar interacción después. No ruta Angular devuelta. UI decide terminal Sistema, tránsito, combate, rescate, bienvenida o hangar si sin activa.

| Bloque data | Contenido |
|---|---|
| player | identidad propia |
| preferences | PlayerPreferences |
| activeShip | resumen nave, casco, combustible, prestaciones; null tras venta activa |
| wallet | WalletSummary: balance,reservedCredits,availableCredits,revision |
| location | systemId,systemName,systemCode,bodyId/bodyName nullable, isInTransit, revision |
| activeOperation | OperationSummary o null |
| combat, nulEncounter | estado autorizado o null |
| reputations | seis relaciones |
| unread | privateMessages,notifications string, friendRequests number |
| service | modo, mensaje, revision y comunicados vigentes |

Incluir revisiones e instante de referencia de magnitudes variables (escudo). No cantidad reservada de extracción ni cifras que la permitan deducir. Bajo demanda: mapa conocido, sistema completo, catálogos, historial económico/operaciones, conversaciones y avisos, turnos completos, logros y vestigios. Comunicados `id,type,severity,title,body,startsAt,expiresAt,revision`, vigentes; no duplicarlos en player_notifications ni contarlos como no leídos. Durante mantenimiento, status público informa indisponibilidad.

## 6. Errores candidatos y pruebas

401 INVALID_CREDENTIALS, SESSION_EXPIRED, SESSION_REVOKED; 400 INVALID_OR_EXPIRED_TOKEN; 403 EMAIL_VERIFICATION_REQUIRED, REGISTRATION_DISABLED, PLAYER_REQUIRED, PLAYER_RENAME_REQUIRED, PLAYER_SUSPENDED; 409 PLAYER_ALREADY_EXISTS, PLAYER_NAME_UNAVAILABLE, GAME_CONNECTION_REQUIRED, REVISION_CONFLICT, SERVICE_READ_ONLY; 422 PLAYER_NAME_INVALID, RACE_NOT_PLAYABLE, AVATAR_NOT_AVAILABLE, ACHIEVEMENT_NOT_AVAILABLE; 503 SERVICE_MAINTENANCE. Errores genéricos públicos sin ACCOUNT_NOT_FOUND. Aplicar 404/no revelación a sesiones ajenas. Comunes T04.4.

Pruebas: registro correo simultáneo, token dos usos, correo sin verificar, token admin rechazado, doble alta y nombre simultáneo, avatar ajeno, rollback dotación al fallar inventario, replay sin doble emisión, raceId adicional inválido, preferencias concurrentes, revocación remota y presencia agregado, recuperación sesión sin WS, bootstrap combate/reconciliación vencida/sin activa, suspensión socket abierto. MariaDB real para concurrencia/atomicidad. Política correo, transporte, nombre Unicode y seguridad pendiente T11.

## 7. Organización

Routes/Public.php, Auth.php, GamePlayer.php, GameConnection.php; servicios Auth, Player, Race, Catalog, Realtime, System, inyección acordada. Esquemas candidatos AccountSummary, SessionSummary, PlayerIdentity, PlayerPreferences, PlayableRaceSummary/Detail, RaceAvatarSummary, PlayerReputation, GameServiceState, GameAnnouncement, GameBootstrapResponse. No cambios de repo ni implementación.

## Complementos T04.5.7–9

Bootstrap no completa consultas de iniciación por sí solo; incluir resumen de misión destacada y featuredMissionId, reconocimiento destacado y contadores unread (misma lógica /game/communications/summary). GET/PUT preferencias completas y endpoints especializados comparten revisión y validación. Pruebas nombre: «Sir Lancelot», trim externo, cinco caracteres inválidos, emoji inválido, variantes case no duplican. Ejemplos previos con nombres cortos son ilustrativos, no nombres válidos en alta.

## Precisiones T04.6.5 y T04.6.8

GET /auth/sanctions historial propio paginado cursor30/max100, {id,type,status,message,startsAt,expiresAt,liftedAt,fulfilledAt}, sin reportId, denunciante, admin, notas ni evidencia. No necesita personaje conectado ni cabina; si no existe personaje, representación vacía (forma final T04.7). `account_sessions.scope` normal|sanctions_only, determinado por servidor. Suspensión revoca sesiones previas, no estado físico cuenta. Cambio requerido conserva sesión normal, invalida presencia/conexiones; PUT name sin conexión para medida vigente, sin suspensión, nombre distinto normalizado, revisión; cumple todas correctivas vigentes atómicamente con historial/Outbox/auditoría, normal y readonly como excepción; mantenimiento según disponibilidad. Tras mantenimiento no se reutiliza conexión confirmada anterior, nuevo REST+WS y bootstrap; sesiones válidas conservadas. Ver [moderación](../admin-api/05-moderation.md) y [sistema](../admin-api/08-maintenance-system-audit.md).

## Precisión técnica T07.1–5 (v0.20.0)

Contratos de conexión concretados arriba, sin aumentar 31 endpoints de la parte. Headers X-Game-Connection-Id/Proof para GAME/WRITE; verify con sesión y conexión vigente. No exigirlos en prepare/confirm inicial ni recuperación técnica. WS connection.authenticate, presence.heartbeat, subscription.sync/add/remove según T07.3–5. Bootstrap y recuperación T07.8; no habilitar controles antes de sincronizar. Sesión HTTP y criptografía exacta T11.

## Consolidación T07 (v0.21.0)

[Resync T07.8](../realtime/08-resynchronization.md) prevalece: confirm inicial30s desde auth WS; buffer antes de altas, bootstrap consistente después, generaciones locales, reconciliar revisiones/dirty/historial. Heartbeat enriquecido con revisiones existentes y referencias activo o null; 60s revalidación candidata. No nuevo endpoint ni presencia previa a confirm.

## Precisión T08.1–5 (v0.22.0)

[T08](../frontend.md): estados por dominio, bootstrap sin completar iniciación, rutas frontend y guards no sustituyen autorización; cartera Summary (detalle reservas mediante GET wallet). Entrada inicial contextual, alertas durante partida no fuerzan terminal, reconexión conserva vista compatible. Sin nuevas rutas REST.

## Precisión aprobada T11.3 (v0.31.0)

Verificación inicial POST `/auth/email/verify` requiere token y password elegida durante registro; no consumir/activar ante contraseña incorrecta, revalidar bajo lock. Mantener 200 emailVerified, no login automático. Registro existente no sobrescribe; reset pendiente conserva estado y emite verificación nueva. Cambio/reset contraseña revoca todas sesiones y tokens aplicables; cambio correo conserva únicamente sesión confirmante válida, revoca demás y reset antiguos. [Política completa y plazos](../security/03-account-lifecycle.md), [normalización](../security/02-identity-passwords.md). No nuevos endpoints ni cambios de scope sanctions_only. Transporte sesión pendiente T11.4.

## T11.4 — Ampliación de sesiones (v0.32.0)

32 endpoints. [Política](../security/04-http-sessions.md) prevalece sobre pendientes anteriores. Login emite cookie opaca __Host-void-session, no token en JSON. Normal expiresAt efectivo deslizante7d, cookie30d renovable; sanctions_only solo session/sanctions/logout, absoluto1h/inactividad15min. POST /auth/session/refresh AUTH/N normal exclusivamente, sin cuerpo, sin conexión jugable, 200 SessionState y Set-Cookie misma credencial, no renovar actividad ni rotar token, no idempotencia genérica. 401 inválida/caducada/revocada; 403 scope insuficiente. No aviso ni absoluto jugador normal. Origen/cabecera T11.4, no-store. T11.6 confirma mismo protocolo prepare/auth/confirm, sin rutas ni acciones nuevas.

## Cierre de cuenta T11.11–12 (v0.34.0)
33 endpoints. POST /auth/account/close recibe `{currentPassword,confirmClosure:true}`, verifica contraseña, cuota, Origin/cabeceras y sesión esperada, sin conexión ni personaje requeridos, permitido readonly/mantenimiento si identidad disponible. No guardar contraseña ni respuesta en idempotencia genérica. Revalidar bajo locks; cerrar cuenta y personaje, retirar credenciales y revocar todas las sesiones/tokens/conexiones atómicamente; 204 sin cuerpo, borrar cookie propia. Respuesta perdida: revalidar sesión, no repetir con otra identidad. No reapertura. Compromisos, patrimonio, minimización y canal de derechos según [T11.11](../security/11-privacy-retention.md). Scope sanctions_only sin excepción nueva; canal independiente. [T11.12](../security/12-validation-closure.md) añade protección de sesión esperada. Aceptación/versionado de términos pendiente T15; no campos nuevos de registro todavía.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](../implementation/04-legal-terms.md) prevalece sobre contratos anteriores de registro y SessionState. RegisterDTO y AcceptTermsDTO cuatro campos: termsAccepted true booleano nativo, termsVersion/termsLanguage/termsContentHash strings; validar versión y manifiesto, transacción cuenta/aceptación/token, 202 existente sin mutación. POST accept AUTH normal/N sin personaje/WS, 200 SessionState actual, unicidad sin alterar fecha, revalidación bajo locks. Public status requiredTerms (versión/idiomas/hash/URL; null sólo sintético); SessionState.terms requiredVersion/acceptedVersion/acceptedAt/acceptanceRequired, nextStep suspended→rename_required→accept_terms→create_character/connect_game. Acceso pendiente permite gestión cuenta y cierre, no juego/creación/conexión. sanctions_only tres rutas intactas. 403 TERMS_ACCEPTANCE_REQUIRED,409 TERMS_VERSION_CHANGED,422 TERMS_DOCUMENT_INVALID; 503 técnico. Reset provisional/actor CLI/evidencia pendientes, no contrato ejecutable. 34 endpoints aquí; 211 juego/379 total.
