# T08.5 — Rutas, guards y carga diferida

**Aprobado · TDD v0.22.0.** [Índice](../frontend.md) · [GDD interfaz](../../interface-ux.md). URLs frontend candidatas estables en inglés, sin hash ni prefijo idioma; textos traducidos. No nuevas operaciones API ni mutaciones al navegar.

## Ámbitos y rutas

| Ruta pública | Pantalla |
|---|---|
| / | Landing siempre accesible |
| /login | Login |
| /register | Alta |
| /verify-email | Verificación |
| /forgot-password | Recuperación |
| /reset-password | Nueva contraseña |
| /maintenance | Estado servicio |
| /terms | Condiciones |
| /privacy | Privacidad |
| /help | Ayuda |

`/account` información, `/account/security`, `/account/email`, `/account/sessions`, `/account/sanctions`, `/account/rename`. Layout neutral si no puede entrar; sin WS previo, sanctions_only sólo sesión/sanciones/logout según servidor. `/onboarding/race`, `/onboarding/identity`, `/onboarding/confirmation`: tres pasos reversibles hasta commit; OnboardingState efímero, seis razas, nombre/avatar, resumen dotación, idempotencia al confirmar, no personaje parcial; acceso directo vuelve a primer paso pendiente, personaje existente no repite asistente. Landing preview sin código jugable/registro operativo/servicios de conexión; producción completa al lanzamiento, botón continuar si sesión válida. Configuración de compilación preview vs production, entrada y grafo de imports separados si necesario; comprobar artefacto, no confiar en ocultar rutas o lazy chunks como seguridad. [Política pública](../public-development.md).

### Rutas relativas a /game (GameLayout persistente)

| Ruta | Pantalla |
|---|---|
| / | Entrada contextual |
| /universe | Mapa conocido |
| /universe/systems/:systemId | Sistema conocido |
| /universe/route | Ruta planificada |
| /system | Sistema ubicación real |
| /system/bodies/:bodyId | Cuerpo |
| /system/transit | Viaje |
| /system/players | Presencia local |
| /ship | Nave activa |
| /ship/equipment | Equipo |
| /ship/performance | Prestaciones |
| /ship/fuel | Combustibles |
| /ship/combat-settings | Protocolo |
| /inventory | Bodega |
| /inventory/:inventoryId | Inventario autorizado |
| /installations | Locales |
| /installations/known | Conocidas |
| /installations/hangar | Hangar |
| /installations/base | Base avanzada |
| /installations/bazaar | Mercado |
| /installations/bazaar/listings | Propias |
| /installations/bazaar/bids | Pujas |
| /installations/bazaar/collections | Recogidas |
| /installations/bazaar/listing/:listingId | Detalle |
| /installations/:installationId | Ficha |
| /installations/:installationId/market | Centro comercial |
| /installations/:installationId/workshop | Taller |
| /installations/:installationId/shipyard | Astillero |
| /trade/:tradeId | Negociación |
| /missions | Activas |
| /missions/initiation | Iniciación |
| /missions/available | Ofertas |
| /missions/history | Historial |
| /missions/:missionId | Detalle |
| /character | Perfil |
| /character/reputation | Diplomacia |
| /character/statistics | Estadísticas |
| /character/achievements | Logros |
| /character/collections | Colecciones |
| /character/lore | Vestigios |
| /character/leaderboards | Rankings |
| /character/activity | Registro de a bordo |
| /social/friends | Amigos |
| /social/requests | Solicitudes |
| /social/players | Buscador |
| /social/players/:playerId | Perfil autorizado |
| /social/messages | Bandeja |
| /social/messages/:conversationId | Conversación |
| /notifications | Avisos |
| /settings | Preferencias |
| /settings/privacy | Privacidad/bloqueos |
| /settings/account | Gestión cuenta |
| /combat | Monitor activo |
| /combat/history | Historial |
| /combat/reports/:combatId | Informe |
| /rescue | Rescate activo |

Rutas estáticas antes de parámetros que podrían capturarlas; /social entrada a amigos candidata, wildcard seguro. No confundir selección con ubicación física ni consulta remota con operación presencial. IDs según contrato, no Number para BIGINT. GameNavigationService traduce referencias tipadas de notificación a rutas (extracción→actividad, venta→propias, recogida→recogidas, victoria→informe, logro→logros, solicitud→solicitudes), no URL arbitraria servidor; fallback si referencia no accesible. URL path identifica entidad, query filtros no sensibles, destino de retorno validado como interno y permitido; tokens excepcionales de correo/reset según T11, retirar tras procesar, evitar fugas. No credenciales, mensajes ni saldos en URL. Back/forward sólo navega, no muta ni revierte compras.

## Guards y ciclo de entrada

Ocho candidatos GuestGuard, AuthGuard, AccountAccessGuard, OnboardingGuard, OnboardingStepGuard, GameAccessGuard, GameReadyGuard, UnsavedChangesGuard. Funcionales CanActivateFn/CanActivateChildFn/CanDeactivateFn, devolver UrlTree/RedirectCommand, no navigate+false. No dependencia de orden de finalización asíncrona; sesión y bootstrap single-flight desde servicios. Prioridad acceso juego: sesión válida → suspensión/scope → modo servicio → rename obligatorio → personaje → conectar/resync → cabina. Excepciones cuenta/corrección/logout/readonly según T04/T07, no usar guard como autorización. Entrada inicial o recarga: estado autoritativo y ruta compatible; combate activo/rescate/viaje tienen prioridad de entrada (en readonly respetar consulta compatible y no suscribir combate activo); natal/bienvenida si nuevo, hangar si sin activa según bootstrap; en caso ordinario conservar deep link autorizado. Durante partida ataque muestra alerta sin forzar navegación; reconexión breve conserva vista compatible. No bootstrap repetido en cada child. Revalidación de acceso activa aunque ruta no cambie; revocación cancela datos y obliga salida. CanDeactivate para formularios pendientes, no para operaciones temporales/combates ni filtros; nunca bloquear salida obligatoria. Seguimiento comando en servicio de dominio no desaparece con pantalla.

## Lazy y despliegue

Cada dominio archivo de rutas propio, loadChildren/loadComponent, raíz game con GameLayout y router-outlet; entrada contextual, guard inicial y de children sin duplicar conexión. Precarga selectiva: cabina+terminal inicial, código preferente combate/sistema/nave tras sincronizar; demás a demanda. Metadato preload:'preferred' candidato. No consultas ni inicialización de estado de pantalla al precargar; no completar iniciación. Evitar segundo plano/ahorro datos cuando detectable; medir bundles T12. Nginx/Plesk history fallback a index.html para navegación SPA, no devolver HTML a estáticos ausentes, 404 real, API en otro origen; T14. Pruebas T13: preview no código juego, acceso sin sesión, creación directa, sanción, recarga combate, ataque sin redirección activa, cabina persistente, ID ajeno, precarga no completa misión, historial no repite compra, revocación con formulario. Sin compilación ni nuevas rutas backend.
