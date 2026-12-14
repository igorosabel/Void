# Void Universe — Bloque 16: Administración y equilibrio

**Fecha de aprobación:** 8 de diciembre de 2026. **Revisión documental:** 0.33.0 parcial.

> **Vigencia v0.48.1:** la revisión v0.33.0 parcial se conserva como evidencia histórica. [R01 9/9](design-consolidation.md) consolidó los acuerdos recuperados y reconstruidos; ver [auditoría final](consolidation/12-final-audit.md) y las precisiones R01 al final. No buscar de nuevo el chat ni inventar parámetros; mantienen vigencia los pendientes físicos y de equilibrio/validación.

[Índice](README.md) · [GDD](void-universe-gdd.md) · [Continuidad](continuity.md)

## Estado y alcance

El usuario ha aprobado las seis partes del bloque 16 y ha dado por cerrada la definición funcional de v1. Esta recuperación documental es parcial: la base publicada es v0.32.1. Las tablas exactas y el texto íntegro de las partes 1–5 no se han recuperado. Las referencias siguientes identifican acuerdos conocidos, no sustituyen los originales ni autorizan inferir parámetros. No se modifica ninguna regla previa de los bloques 01–15. El bloque 09 permanece fuera de v1.

## Partes 1–5: acuerdos recuperados y límites

| Parte | Alcance aprobado recuperado | Consolidación |
|---|---|---|
| 1 | Administración general: panel, indicadores, configuración, correcciones, auditoría y comunicaciones. | Texto detallado pendiente de recuperar. |
| 2 | Gestión administrativa y de colaboradores. | Roles confirmados; resto del texto pendiente de recuperar. |
| 3 | Mapa universal, gestión de universo y catálogos, generación procedural, unicidad, retirada, publicación y modificación de elementos. | Reglas precisas pendientes de recuperar. |
| 4 | Equilibrio de seis clases, 36 modelos jugables y 93 componentes; modificadores raciales, navegación, autonomía y combate. | Tablas numéricas aprobadas pendientes de recuperar. |
| 5 | Economía, combustible, recompensas, órbitas, distribución de recursos, hangares y rescate. | Tablas numéricas y precisiones aprobadas pendientes de recuperar. |

### Roles administrativos

Existe un único Administrador con todos los permisos. Los Colaboradores tienen los mismos permisos salvo crear y gestionar usuarios colaboradores, responsabilidad exclusiva del Administrador. Esta decisión expresa anterior prevalece sobre la propuesta posterior de cuatro niveles de permisos, que no se incorpora como nuevos roles. Las acciones de ambos quedan auditadas. No se confunden las cuentas administrativas con los personajes jugables.

### Referencias a reglas existentes

- Universo: [universe.md](universe.md), [celestial-bodies.md](celestial-bodies.md).
- Naves y componentes: [ships-equipment.md](ships-equipment.md), [ship-catalog.md](ship-catalog.md), [combat.md](combat.md), [combat-components.md](combat-components.md).
- Economía y navegación: [economy-trade.md](economy-trade.md), [time-actions-navigation.md](time-actions-navigation.md), [resources.md](resources.md), [inventory-storage.md](inventory-storage.md), [installations.md](installations.md), [npcs-missions.md](npcs-missions.md).

Estos documentos conservan los valores anteriores publicados. No se presentan como sustitutos de las tablas finales del bloque 16.

## Parte 6 — Auditoría, mantenimiento y seguridad (aprobada)

### 6.1 Autoridad del servidor

El servidor es la única fuente de verdad: posición de naves, finalización de viajes, combustible, extracción, resultados de combate, transacciones y recompensas. El cliente representa el estado, animaciones, interacción y cuentas atrás; no decide resultados definitivos. Manipular JavaScript, peticiones o reloj local no modifica el estado real.

### 6.2 Tiempo

Fechas del servidor en UTC. Las operaciones temporales registran inicio y finalización prevista; se resuelven comparando fechas, sin un temporizador en memoria por jugador. Se preservan las reglas de conexión/desconexión de cada actividad, incluidos los temporizadores Nul.

### 6.3 Tareas periódicas

Se aprueba el uso de tareas independientes. Nombres provisionales, frecuencias iniciales aprobadas:

| Tarea | Frecuencia |
|---|---|
| `processPendingOperations` | Cada minuto |
| `expireMarketOrders` | Cada minuto |
| `processPendingRewards` | Cada minuto |
| `recoverFailedOperations` | Cada 5 minutos |
| `checkDataIntegrity` | Cada hora |
| `generateGameStatistics` | Cada hora |
| `cleanupExpiredSessions` | Cada hora |
| `cleanupTemporaryData` | Diaria |

Las tareas sirven para procesamiento y recuperación; las peticiones correspondientes podrán resolver las operaciones vencidas inmediatamente, sin esperar al siguiente ciclo. Impedir ejecuciones simultáneas de la misma tarea cuando exista riesgo de duplicación. Estas frecuencias no cambian los horarios de reposición o actualización de mecánicas ya acordadas.

### 6.4 Atomicidad e idempotencia

Las operaciones económicas son transaccionales: validar saldo y disponibilidad, descontar créditos, transferir mercancías y registrar movimientos en una operación atómica. Ante fallo, revertir todo. No permitir dobles recompensas, cobros sin entrega ni mercancías sin pago. Identificadores de idempotencia en operaciones críticas, incluidos reintentos por pérdidas de conexión móvil.

### 6.5 Recuperación de operaciones

Estados internos cuando corresponda:

| Estado | Significado |
|---|---|
| `pending` | Pendiente |
| `processing` | En procesamiento |
| `completed` | Completada |
| `failed` | Fallo definitivo resuelto; no equivale al agotamiento de reintentos (precisión de T04.6.6, semántica exacta T06) |
| `cancelled` | Cancelada |
| `requires_review` | Revisión administrativa |

Tras reinicio se distingue una operación completada de una pendiente de recuperación. Máximo cinco reintentos automáticos ante errores recuperables; después, revisión administrativa. Nunca borrar o declarar completada silenciosamente una operación fallida.

### 6.6 Registro económico

Registro histórico de movimientos: identificador de operación, fecha/hora, personajes origen y destino, tipo, créditos, recursos/cantidades/naves/componentes, motivo, actividad originaria y saldo anterior/posterior cuando proceda. Permite detectar duplicaciones, investigar incidencias, comprobar balance y conocer origen de créditos y recursos. No editable desde administración. Las correcciones son movimientos compensatorios que conservan el original.

### 6.7 Auditoría administrativa

Registrar cualquier modificación administrativa: catálogos, entrega de recursos, corrección de operaciones, bloqueo de cuentas, mantenimiento y demás cambios. Incluir responsable, fecha, entidad, valores anteriores y posteriores y motivo. Aplicar los dos roles descritos arriba; no crear cuatro perfiles nuevos sin acuerdo específico.

### 6.8 Mantenimiento

- **Operativo:** funcionamiento normal.
- **Solo lectura:** consultas permitidas, sin nuevas operaciones ni modificaciones del estado del universo por jugadores.
- **Mantenimiento:** acceso al juego deshabilitado temporalmente, con aviso informativo.

Los viajes y actividades pasivas ya iniciadas conservan sus fechas de finalización. No iniciar nuevos combates; los jugadores no pueden sufrir ataques por no poder conectarse. Temporizadores Nul según reglas de desconexión aprobadas. Reconciliar operaciones pendientes al recuperar servicio. No detener el tiempo global en mantenimiento ordinario. La implementación debe distinguir reconciliación interna y acciones de usuario.

### 6.9 Seguridad y abusos

Validación en backend, transacciones e idempotencia, restricciones contra saldos negativos ilegítimos, control de concurrencia, límites de frecuencia configurables por endpoint u operación, comprobación de propiedad y permisos, reloj del servidor, detección de patrones, seguridad de sesiones y auditoría administrativa. No bloquear automáticamente por actividad elevada: distinguir alerta sospechosa de infracción demostrada. No cambiar mecánicas legítimas aprobadas para prevenir hipotéticos abusos sin estudiar y acordar consecuencias.

### 6.10 Estadísticas internas

| Área | Indicadores |
|---|---|
| Población | Activos y personajes por raza |
| Economía | Créditos existentes, generados y eliminados |
| Comercio | Volumen, precios medios, recursos vendidos |
| Exploración | Sistemas, planetas y lunas descubiertos |
| Extracción | Recursos generados y consumidos |
| Naves | Distribución por clases y modelos |
| Combate | Victorias, derrotas y daños |
| Nul | Encuentros, victorias y recompensas |
| Infraestructura | Errores, latencias y operaciones pendientes |

La recopilación sirve para detectar desequilibrios reales, no modifica parámetros automáticamente. Los cambios serán deliberados, versionados y sujetos a reglas de publicación de catálogos. No confundir estadísticas internas con clasificaciones públicas.

### 6.11 Entornos

Desarrollo local, pruebas y producción, con bases de datos independientes. El entorno de pruebas permite generar personajes, recursos, créditos, sistemas y situaciones para simulaciones reproducibles de viajes, extracción, comercio y combate sin afectar al universo real. Código y esquema pueden compartirse. Topología, despliegue y versiones concretas se decidirán en la etapa técnica.

## Cierre y transición

Diseño funcional aprobado por el usuario: 15/15 bloques dentro de v1. Consolidación documental incompleta hasta recuperar las partes 1–5 íntegras. No se inicia código ni se da por aprobado un diseño técnico. La revisión editorial de vestigios y la fase gráfica C de equipo no bélico conservan su estado previo hasta contrastar catálogo y entregables. Los 330 recursos publicados (325 WebP y 5 PNG) son el último recuento documental, no una nueva auditoría gráfica.

Siguiente etapa: arquitectura técnica, aplicaciones y repositorios, persistencia, API, operaciones temporales, seguridad, estrategia de pruebas, despliegue y planificación de hitos. Las tablas aprobadas de equilibrio deberán recuperarse antes de implementar esas mecánicas o generar sus datos iniciales.

## Precisiones aprobadas en T04.6.1–4 (TDD v0.10.0)

[Catálogo administrativo](technical/admin-api.md). Se mantienen dos roles y la consolidación funcional parcial de partes 1–5; no sustituir tablas numéricas no recuperadas con ejemplos. Administración separada, sin registro público ni suplantación; cuenta inicial mediante tarea OFW, colaboradores invitados y deshabilitados sin perder autoría. VoidAdmin funciona por REST aun si WS caído. Panel con datos observados y agregados, desconocido no cero, refresco 30 s visible. Consultas de cuentas/personajes/patrimonio auditadas cuando sensibles; sin explorador general de mensajes. Inspección no ejecuta operaciones vencidas ni genera universo. Renombrado administrativo justificado de sistemas/cuerpos procedurales, identidad/autoría intactas, natales protegidos. Laboratorio de simulación aislada, motores compartidos, pruebas masivas no productivas.

Catálogos mediante adaptadores cerrados, parámetros tipados; borradores persistentes compartidos, revisión y ambas bases, validación conjunta, simulación acotada, advertencias aceptadas, rebase explícito, publicación atómica con versión histórica inmutable, auditoría y Outbox. Restaurar configuración compatible mediante nuevo borrador, nunca cambiar directamente puntero a versión histórica. Retirada no borra patrimonio/historia ni rompe requisitos. Nuevas reservas procedurales reciben versión activa; anteriores conservan la asignada, materializados no se regeneran. Operaciones contratadas conservan condiciones; reducción de capacidades/límites mantiene bienes y compromisos. Comisión bazar fijada al publicar lote, inicial2%. Stocks/productos y ofertas misión del ciclo conservados; cambios base para ciclos futuros, precios para nuevas cotizaciones. Cambios de escudo sin transición retroactiva; casco/combustible pendientes, bloquear publicación si transición necesaria no implementada. Modos específicos por política; mantenimiento no detiene automáticamente worker/reloj. No código, DDL ni simulaciones reales ejecutadas. T06/T07/T11/T12/T13/T14 completarán garantías y pruebas.

## Precisiones aprobadas en T04.6.5–8 (TDD v0.11.0)

[Catálogo administrativo completo](technical/admin-api.md), 162 endpoints admin y 208 juego. Moderación manual, acceso explícito auditado a evidencia concreta, resolución y medida opcional atómicas; sanción no confisca ni modifica reputación. Sesión restringida al historial propio, levantamiento sin reactivar tokens, restricciones combinadas por fechas. [Moderación](technical/admin-api/05-moderation.md).

Inspección no altera el universo; recuperación reutiliza resolutores y efectos únicos, un intento manual explícito tras requires_review, no reset del contador; conservar compromisos. Cancelación ordinaria respeta elegibilidad. Error recuperable no equivale a failed definitivo: reintentos automáticos hasta cinco, después requires_review; T06 precisa semántica causal y recuperación. Incidencias agrupadas y reaparición nueva. Correcciones tipadas preview/confirmación, movimientos compensatorios sin borrar original, sin deuda, respetar reservas/capacidad, no progreso ficticio. Reconstrucción solo con evidencia; abortos técnicos y órbitas solo estrategia segura, rectificación denuncia independiente de sanción. [Operaciones y correcciones](technical/admin-api/06-operations-incidents-corrections.md).

Métricas horarias y diarias ciclo03 UTC, no ausente=0, fuentes y muestras, precio ponderado, concentración, rendimiento hora actividad, versión contractual; ninguna publicación automática. Instrumentación adicional pendiente T06/T07/T12/T14. [Estadísticas](technical/admin-api/07-statistics-balance-analysis.md).

Modo manual auditado con previsualización, readonly cancela comercio directo pendiente, mantenimiento invalida conexiones jugables pero conserva sesiones válidas; contratos y reloj continúan, sin nuevos ataques. Retorno con nueva conexión conjunta y condiciones globales seguras. Anuncios programables no cambian modo; una fila global, no contador personal. Avisos individuales oficiales por notificaciones, no chat masivo. Supervisión proceso vivo/listo/funcionamiento, reintento tarea misma ejecución lógica sin repetir efectos, Outbox observacional. Auditoría inmutable y correlación; no shell, despliegues ni configuración de infraestructura desde UI. [Sistema](technical/admin-api/08-maintenance-system-audit.md). Concurrencia, aislamiento, recuperación y umbrales pendientes T06/T07/T14; seguridad y retención T11/T14. Sin código ni DDL ejecutado; los textos faltantes del bloque16 no se sustituyen por ejemplos.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01](design-consolidation.md) recupera y reconstruye los datos aprobados: [36 perfiles jugables + 5 Nul y 16 modificadores](consolidation/01-ships-races.md), [93 componentes](consolidation/02-components.md), [navegación, rescate y abastecimiento](consolidation/03-navigation-recovery.md). Precios de referencia recuperados, equipo básico 22.000 cr; estructura inicial = equipada menos ese valor, política histórica de cambios R01.4. No se altera modelo de publicación ni administración/colaboradores. Los doce códigos raciales son cerrados; precios/estadísticas persistidos, clase/fabricante no se aplican dos veces. Las referencias globales de combate 0,20 UA/s, 1,50 u/UA, 120 u se versionan por separado de catálogo comercial. Mantener validaciones/transiciones T06.9; rangos exactos de edición y balance R01.4/6, no edición de códigos arbitrarios. Aún no cierre íntegro bloque16.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.4](consolidation/04-economy-extraction.md) precisa extracción, valor estructural/versiones, métricas emisión/retirada y progresión; [R01.5](consolidation/05-procedural-generation.md) planificación/versionado procedural; [R01.6](consolidation/06-engine-consistency.md) seis políticas de publicación, auditoría, transiciones controladas, no recorte silencioso ni retroactividad. Conserva precios natales, reglas y modelo. 18 sugerencias OFW; balance poblado y transiciones específicas por probar.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[Cierre R01](consolidation/12-final-audit.md): catálogos, economía, transiciones y reglas consolidadas; conservar acuerdos históricos. Capacidad natural menor a reservas o reducción de depósito/casco incompatible bloquea publicación hasta transición validada; no cambio hora ciclo sin estrategia probada. [Registro vigente](technical/calculation-rules-current.md). No garantía de balance ni implementación.
