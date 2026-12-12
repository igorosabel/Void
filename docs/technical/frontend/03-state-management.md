# T08.3 — Estado mediante Signals

**Aprobado · TDD v0.22.0.** [Índice](../frontend.md) · [Resync T07.8](../realtime/08-resynchronization.md).

## Estados candidatos (23)

| Estado | Responsabilidad |
|---|---|
| AuthState | Cuenta/sesión HTTP |
| ConnectionState | Transporte/sincronización |
| RuntimeState | Modo/reglas |
| PlayerState | Identidad/raza/avatar |
| PreferencesState | Preferencias de personaje |
| ReputationState | Diplomacia |
| UniverseState | Cartografía autorizada |
| NavigationState | Ubicación física/ruta |
| OperationState | Operación activa |
| ShipState | Naves y activa |
| InventoryState | Inventarios/capacidad |
| WalletState | Créditos/reservas |
| HangarState | Hangar |
| BaseState | Bases |
| TradeState | Intercambio directo |
| BazaarState | Publicaciones/pujas/recogidas |
| CombatState | Combate |
| NulState | Encuentro/temporizador |
| MissionState | Misiones |
| ProgressionState | Estadísticas/logros/colecciones/vestigios |
| SocialState | Amistades/relaciones |
| MessageState | Conversaciones/mensajes |
| NotificationState | Notificaciones/contadores |

No store por tabla ni carga de todos al inicio. Subdividir según necesidad; MarketState ejemplo candidato especializado, no un 24º estado cerrado. Un servicio propietario por representación, WritableSignal privado y Signal público asReadonly, computed para derivados. asReadonly no congela objetos: usar Readonly, referencias nuevas, no mutar Map/listas anidadas. Ejemplo conceptual `private readonly state: WritableSignal<WalletSummary | null> = signal<WalletSummary | null>(null); readonly wallet: Signal<WalletSummary | null> = this.state.asReadonly();`. Tipado explícito; `inject()` según convención Angular; comprobar decorator estable Angular22 en implementación. Estado UI local para cantidad, filtros, diálogo; servicios compartidos para cartera/nave/combate; preferencias de menú locales. No inferir saldo cero de dato no cargado.

Estados de carga idle/loading/ready/refreshing/stale/error; distinguir dato cargado null o [] de desconocido; conservar último dato autorizado durante actualización/desconexión con señal desactualizado. Revocación o salida de cuenta limpia datos, no sólo stale. Disponibilidad UI derivada (conexión lista, operación conocida libre, ubicación estacionaria, nave activa); servidor valida requisitos reales. Sin cálculos autoritativos ni concesiones optimistas; pending visual sí. Bootstrap, consulta, resultado confirmado REST y WS pasan por misma política de aplicación. Aplicar revisiones BigInt exactas por representación y sujeto, no comparar dominios; igualdad incompatible diagnosticar/reconsultar. Invalidaciones con contador local; dato sin revisión no inventar contador servidor. Transacción MariaDB no garantiza llegada simultánea de representaciones; bloquear nuevas confirmaciones que requieran datos incoherentes hasta recuperar. Compra ilustrativa 10000cr/20u, 20u a125, queda7500cr/40u, sin reservas ni equilibrio real; no sumar/restar por recepción duplicada, usar resultado completo o invalidar.

## Corrección de cartera aprobada

`WalletSummary` = balance, reservedCredits, availableCredits, revision (strings exactos). Usado bootstrap, cabecera y `wallet.changed`. `WalletDetail` extiende Summary con reservations[{type,amount,referenceId}] de GET /game/wallet. No perder reservas al aplicar resumen con misma revisión; mantener detalle identificado por revisión, invalidarlo cuando resumen más nuevo; consultar si necesario. No campos nuevos ni endpoint nuevo, sustituye nombre ambiguo WalletState en contratos (WalletState sigue servicio cliente). Equivalencia REST/WS comparar resumen con resumen, detalle con detalle.

## Carga y coordinación

Bootstrap sólo identidad/preferencias, cartera resumida, ubicación, nave activa, actividad, combate, encuentro Nul, estado servicio, resúmenes de comunicaciones y misión destacada conforme contrato T04. Bajo demanda mapa conocido, inventarios, hangar/base/mercados, misiones, amistades, colecciones y catálogos. Paginados movimientos, informes, conversaciones, actividad, avisos. No completar iniciación mediante bootstrap/precarga. Catálogos indexados por ID si aporta valor, ReadonlyMap y referencia nueva, no normalización universal. Invalidar por idioma/reglas; separar proyecciones públicas y locales y autorización. GoodsPurchaseService coordina GameApiService, WalletState, InventoryState y mercado; stores no se llaman cíclicamente. Sincronizador usa mismas políticas de aplicación. T07 dirty counters, dedup y revisiones. Desconexión marca stale, logout/cambio de cuenta borra datos privados y peticiones. Dos generaciones locales sesión y conexión (distintas de epochs servidor), comprobar ambas en respuestas y callbacks antes de aplicar. No implementación ni pruebas Angular.
