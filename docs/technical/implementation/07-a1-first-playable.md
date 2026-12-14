# T15.7 — A1: Primera vertical jugable

**Aprobado · TDD v0.51.0 · 14/12/2026.** Plan, no implementación. [Índice T15](../implementation-plan.md) · [Metodología](01-methodology.md) · [Dependencias](02-projects-dependencies.md) · [A0](03-a0-landing.md) · [Términos](04-legal-terms.md) · [Modelo físico](05-physical-schema.md) · [Fundamentos](06-cross-cutting-foundations.md) · [T13.12](../testing/12-joint-validation-closure.md).

## Objetivo y límites

Primera mecánica completa: navegación intrasistema NAV-02. Crear personaje, dotación inicial, conectar REST+WS, contemplar sistema natal/órbitas y ubicación, seleccionar destino, preview/confirmación de viaje, cerrar navegador, continuar offline, volver y recuperar llegada, consumo y recompensa aplicable. Cinco proyectos integrados Void, ApiVoid, VoidAdmin, Void UI y Void Utils; clientes REST generados y dos bibliotecas auxiliares WS/AsyncAPI según L01–10. No registro público ni usuarios reales; entorno development/test con cuentas sintéticas, no A2. A0 público sigue independiente, sin backend o código jugable.

## Identidad y seguridad

Fixtures autorizados preparan cuentas sintéticas verificadas con credenciales válidas del mismo modelo; login real Argon2id, cuotas, sesiones persistentes, cookies HttpOnly, recuperación de sesión, logout/revocación, términos versionados T15.4 (ediciones sintéticas en entorno autorizado). No login de bypass, contraseña universal, impersonación ni endpoint especial de fixture. Implementar validación de aceptación pendiente antes de jugar, sin debilitar scopes/sanciones. Registro real, verificación y recuperación por correo, ciclo completo de cuenta y cierre/liquidación posteriores, obligatorios antes de usuarios reales. No SMTP real en A1; simulación/captura local sólo si prueba aplicable. Gmail y SMTP-S01–05 siguen pendientes. Admin inicial CLI según T11.5, MFA TOTP real, recovery, step-up según acción, sesiones separadas; sin bypass de desarrollo. Preservar barreras test/bench, separar datos/secretos, no fixtures públicos.

## Personaje, patrimonio y universo natal

[Contratos T04.5.1](../game-api/01-auth-player-bootstrap.md) y T15.4 prevalecen. Seis razas jugables, Nul excluida, raza irreversible tras commit, avatar compatible, nombre único min6/max32 tras trim según reglas Unicode aprobadas. Una cuenta/un personaje. Creación real y atómica: identidad, preferencias, seis reputaciones personales a cero, 5000 CR emisión mediante libro económico (no compra/ingreso comercial), nave multipropósito propia raza, diez componentes I universales, depósitos llenos, hangar I 1 plaza/200 almacén, bodega/almacén vacíos, ubicación natal/conocimiento inicial, estadísticas, colecciones y ocho misiones iniciación según reglas. No omitir registros porque una función aún no tenga interfaz; resolver grafo FK, locks, catálogo y bootstrap completos antes de implementar. Rollback íntegro, unicidad e idempotencia, sin doble dotación. Probar seis razas, nombres/altas concurrentes, avatares incompatibles, fallo intermedio y reintentos. No fingir datos de dominios pendientes en DTO.

Seis sistemas natales oficiales, 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC como datos de diseño T05, no filas verificadas. 153 nodos iniciales comprometidos (6 materializados previstos y 147 reservados). Importar los conjuntos requeridos y validar relaciones, materialización de contenido no equivale a interacción disponible. Catálogos por código/hash, sin cifras ficticias ni semillas privadas en cliente. Sin escáner, saltos interestelares ni nueva generación de sistemas en A1. No revelar recursos/instalaciones sin conocimiento autorizado; natal conocido según GDD, exploración personal inicial y estadísticas según contrato, no premios de descubrimiento por dotación.

## Cabina, monitor orbital y primeras pantallas

Reutilizar [T09.7](../interface/07-orbital-monitor.md), T08 y R01.7. Cabina definitiva incremental: conexión, créditos, nave, actividad, terminales disponibles, escritorio/móvil, tema y recursos oficiales. Terminal Sistema (fichas, ubicación, viajes); Nave (ilustración, equipo, prestaciones, casco/combustible); Misiones (ocho inicializadas, progreso real); Personaje (identidad, reputaciones); Ajustes/cuenta (preferencias aplicables, términos/sesión). Consulta de instalaciones natales conocidas para iniciación, sin comercio. Hangar/inventarios persistidos, operaciones avanzadas posteriores. Ocultar funciones aún no implementadas, no datos ficticios. Void UI sólo componentes requeridos y publicados; Void Utils TS puro con visual_version, PRNG visual y algoritmos orbitales, vectores y tolerancias validados. Monitor sistema/planeta/luna, migas, listado alternativo, geometría seleccionable, accesibilidad; estrella no destino. Cálculo absoluto de órbita desde hora estimada servidor, no escritura DB por tick, sin eventos por posición. Radio visual comprimido no determina distancias reales. Indicador simple con paleta nave activa, tránsito representativo, no pilotaje, cero restante «Finalizando…» hasta commit confirmado. No usar maquetas ni colores ilustrativos como catálogo.

## Navegación real y operación persistente

[Contrato T04.5.2](../game-api/02-universe-navigation.md) y [NAV-02/R01.3](../../consolidation/03-navigation-recovery.md): preview POST /game/navigation/internal-travels/preview sin reserva ni mutación voluntaria; POST /game/navigation/internal-travels WRITE/I, destinationBodyId, expectedShipId/ShipRevision/LocationRevision/RulesVersion, maximumFuel, maximumDurationMs. Recalcular distancia euclídea entre posiciones físicas origen/destino al inicio, duración D/V y Veltrio D*K con unidades, modificadores, redondeos y precisión del registro vigente; aceptar máximos explícitos, sin tolerancias ocultas. Revalidar bajo locks cuenta/personaje/términos/conexión, modo, nave, ubicación, elegibilidad, revisiones, combustible y acción principal única. Fijar snapshot de posiciones/velocidad/consumo/duración/fechas; consumir combustible y movimiento al inicio, operación y Outbox atómicos; viaje no cancelable, no recalcular llegada por movimiento orbital. No anticipar destino ni permitir segunda operación en tránsito.

Worker detecta vencimiento, reclama, revalida/fencing, mismo resolutor que reconciliación REST autorizada, confirma ubicación y finalización, estadísticas, contribuciones/recompensa única y Outbox según contrato. Separar tiempo efectivo de procesamiento. Offline continúa. Reinicio worker, commit incierto, reintento, pérdida de respuesta/evento y reconciliación no duplican efectos. No GET administrativo resolutivo; VoidAdmin observa. Usar presupuestos, tolerancias y vectores T05/T06/R01, sin afirmar autonomía universal. Recorridos de prueba viables con combustible inicial; reset fixture autorizado sólo en test/development, no combustible infinito ni recarga provisional. Recuperación solar/ordinaria/económica y autonomía ampliadas V01/V03/V05 antes de expansión libre y usuarios reales.

## Iniciación y progresión

[Contrato T04.5.7](../game-api/07-npcs-missions.md): ocho opcionales inicializadas, sin aceptación individual/caducidad/huecos. A1 dos realizables: Un nuevo comienzo (250 CR: consultas satisfactorias GET /game/ships/active y GET /game/universe/bodies/:bodyId/installations natal, hechos idempotentes, no precarga ni bootstrap que conceda aprendizaje) y Más allá de casa (500 CR: viaje interno completado a otro cuerpo natal). Recompensas automáticas únicas, modo autorizado y efecto permanente; no cliente declara aprendizaje. Saldo tras sólo segunda recompensa 5500 CR sin otros movimientos. Las seis restantes existen y se completan sólo cuando su mecánica esté disponible. Total iniciación 5000 CR, no reescribir ni anticipar progreso. Registrar estadísticas/colecciones/efectos desde primer consumidor, evaluadores/logros conforme diseño y evidencia; V11 completa presentación.

## Conectividad y administración

Plugin WS2.1, runtime y generador auxiliar antes del cierre A1; no cliente descartable. Ticket prepare/auth/confirm y proof REST, presencia conjunta por instancia, 5 acciones aprobadas (authenticate, heartbeat, sync/add/remove), autorización suscripciones, buffer previo a bootstrap, revisión y resync, eventos del alcance real de 58, Outbox confirmado y destinatarios revalidados, no ACK supuesto. Reentrada restaura estado consistente antes de interacción. Dos cuentas y dos dispositivos de misma cuenta; sin interacción directa todavía, aislar información y probar presencia agregada. Si falla REST o WS, no acceso jugable degradado.

VoidAdmin mínimo real: dashboard, cuenta/términos/personaje, patrimonio y ubicación, operaciones activas, sistemas natales, estado servicio, incidencias/Outbox aplicables, auditoría y MFA. REST independiente, sin CRUD arbitrario, sin shell, sin monitor de servidor. [T15.9](09-administration-operations.md) amplía capacidades. A1 integra mantenimiento, worker/WS y scheduler inicial cuando necesario, OLog concurrencia antes de uso simultáneo, systemd/HTTPS/CORS/cookies/permiso efectivos sujetos a pruebas. No SMTP real bloqueante por cuentas sintéticas. Aplicar T14 y revisión de seguridad según perfil.

## Tareas A1.1–A1.12

| ID | Tarea |
|---|---|
| A1.1 | Inicialización ApiVoid, OConfig y entornos. |
| A1.2 | Migraciones, banco ORM y persistencia inicial. |
| A1.3 | Contratos HTTP, autenticación, sesiones y términos. |
| A1.4 | Catálogos, sistemas natales y datos iniciales. |
| A1.5 | Creación de personaje y dotación completa. |
| A1.6 | Void UI inicial y fundamentos de VoidAdmin. |
| A1.7 | Bibliotecas WebSocket e integración servidor. |
| A1.8 | Void Utils y generación visual orbital. |
| A1.9 | Cabina, monitor orbital y terminales iniciales. |
| A1.10 | Motor temporal, combustible y navegación. |
| A1.11 | Iniciación, Outbox, sincronización y recuperación. |
| A1.12 | Validación conjunta y cierre del hito. |

Orden orientativo, no dependencias artificiales: Outbox y efectos antes de primera mutación que los necesita, MFA/AAD/cuotas antes de acceso admin, locks y transacción antes de creación, WS antes de acceso jugable y Utils antes de monitor. No clases ni contratos incompletos expuestos como funcionalidad. Cada tarea puede dividirse, no fechas ni duración comprometida.

## Aceptación y evidencia

- Cinco proyectos y bibliotecas necesarias integrados, manifiesto exacto T13.11 (commits, lockfiles, versiones, hashes, migraciones, reglas/catálogos, configuración no sensible).
- Autenticación real, términos y sesiones, seis razas, dotación atómica, proyecciones autorizadas, monitor persistente, conectividad conjunta y bootstrap/resync.
- Viaje ordinario, cierre navegador/vencimiento/reentrada, caída worker/recuperación, doble confirmación, respuesta HTTP perdida, dos dispositivos, recompensa única, seis civilizaciones. Añadir límites y revisiones, rechazo por combustible/actividad/permiso, privacidad y recuperación de efectos, pruebas de mantenimiento y diagnóstico correspondientes.
- MariaDB real, ORM/PDO y dos conexiones, REST/WS/Outbox/worker reales para integración; UI navegador/móvil, seguridad/perf aplicables. No sustituir por mock ni dar por superado un resultado de referencia aislado.
- VoidAdmin puede inspeccionar, recuperación segura disponible donde necesaria, P0/P1 aplicables superados, ocho condiciones DoD, evidencia y no aplicabilidad justificada. No se declaran completadas funciones fuera de alcance.

Aplazados: registro/correo real, exploración cuerpo, extracción, comercio/repostaje, equipamiento, salto/generación interestelar, bases, combate, misiones ordinarias/especiales, social/rankings. No usuarios reales antes de A2, no promesa de conservación de progreso. [V01–12](08-development-verticals.md) completan mecánicas. Inventario global 214 tablas,2195 columnas,379 REST (211 juego/168 admin),119 cálculos,5 WS/58 eventos/3 controles,32 notificaciones,288 T13 (0 ejecutados en apps),105 PERF,22 SEC,130 INF; sin cambio ni código.
