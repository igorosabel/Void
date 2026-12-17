# T15 — Plan de implementación, fases e hitos

**TDD v0.52.0 · 14/12/2026 · T15.1–12 aprobados.** T15 12/12 (100 %); diseño técnico T01–T15 15/15, funcional 15/15, R01 9/9, fase C 388/388. Implementación iniciada; A0.1–4 y A0.6 completadas; A0.5 cerrada técnicamente (cierre jurídico C pendiente). [Registro vivo](../implementation/README.md) · [Siguiente A0.7.D](../implementation/milestones/a0.md).

[Continuidad](../continuity.md) · [TDD](../technical-design.md) · [T11.12](security/12-validation-closure.md) · [T13.12](testing/12-joint-validation-closure.md) · [T14.12](infrastructure/12-operational-validation-closure.md) · [Desarrollo público](public-development.md)

## Objetivo y límites

Ordenar dependencias y resultados verificables, no rediseñar v1. Metodología aprobada de trabajo vertical: migraciones/modelos y datos, servicios/reglas, REST/WS y contratos, clientes/estado/UI y pruebas aplicables de extremo a extremo. No construir todas las tablas, luego todas las rutas y luego todas las pantallas. No introducir capas ni infraestructura sin necesidad. Reutilizar criterios y registros T11–T14, mantener evidencia por versión, preservar pendientes; los resultados reales de pruebas se incorporarán durante implementación.

## Índice y estado

| ID | Apartado | Estado |
|---|---|---|
| T15.1 | [Estrategia de implementación y metodología](implementation/01-methodology.md) | Aprobado |
| T15.2 | [Proyectos, bibliotecas y dependencias](implementation/02-projects-dependencies.md) | Aprobado |
| T15.3 | [A0 — Landing pública](implementation/03-a0-landing.md) | Aprobado como plan; no implementado |
| T15.4 | [Aceptación versionada de términos y documentación legal](implementation/04-legal-terms.md) | Aprobado como diseño |
| T15.5 | [Modelo físico, migraciones y datos iniciales](implementation/05-physical-schema.md) | Aprobado como diseño |
| T15.6 | [Fundamentos técnicos y servicios transversales](implementation/06-cross-cutting-foundations.md) | Aprobado como diseño |
| T15.7 | [A1 — Primera vertical jugable](implementation/07-a1-first-playable.md) | Aprobado como plan; no implementado |
| T15.8 | [Verticales de desarrollo del videojuego](implementation/08-development-verticals.md) | Aprobado como plan; no implementado |
| T15.9 | [Administración, operación e integración transversal](implementation/09-administration-operations.md) | Aprobado como plan; no implementado |
| T15.10 | [A2 — Implantación y pruebas privadas](implementation/10-a2-private-testing.md) | Aprobado como plan; no implantado |
| T15.11 | [A3 — Preparación del lanzamiento público](implementation/11-a3-public-launch.md) | Aprobado como plan condicionado; no lanzado |
| T15.12 | [Hoja de ruta definitiva, auditoría y cierre del diseño](implementation/12-final-audit-roadmap.md) | Aprobado; cierre de diseño |

## Niveles de aceptación ya aprobados (no nuevos hitos)

| Nivel | Alcance de referencia |
|---|---|
| A0 | Primer hito tras aprobación de T15: landing pública independiente, siete secciones, `/terms` y `/privacy`, sin backend, MariaDB, WS, SW jugable, registro ni librerías auxiliares pendientes; contacto confirmado y revisión aplicable. |
| A1 | [Primera vertical jugable aprobada](implementation/07-a1-first-playable.md): cuentas sintéticas con autenticación real, seis razas/natales, dotación completa, monitor orbital y navegación intrasistema persistente/offline, dos misiones iniciación realizables, cinco proyectos integrados, VoidAdmin con MFA, evidencia P0/P1 aplicable. Sin registro/correo real. |
| A2 | [Pruebas privadas](implementation/10-a2-private-testing.md), 5–10 autorizados, incorporación 1–2/5/10 condicionada, lista privada de correos y barrera infraestructura, universo limpio separado, restore seguro antes de cuentas reales, capacidad no demostrada. No prometer conservar progreso. |
| A3 | [Eventual lanzamiento v1](implementation/11-a3-public-launch.md), decisión expresa futura, cinco puertas T11 verificadas, legal, capacidad/margen demostrados; dominio/infra/proveedor por decidir. Preferencia: universo público nuevo y Osumi para pruebas privadas continuadas, no decisión irreversible. |

Entre A1 y A2 se aprueba [V01–V12](implementation/08-development-verticals.md) con [administración y operación paralelas](implementation/09-administration-operations.md), dependencias y validaciones incrementales. No se renumeran A0–A3 ni se introducen nuevos niveles de aceptación por este índice.

## Contenido aprobado y pendiente

- T15.1–3 aprobados: [metodología](implementation/01-methodology.md), [dependencias](implementation/02-projects-dependencies.md), [A0 y nueve tareas](implementation/03-a0-landing.md). A1 aprobado en T15.7.
- T15.4–6 aprobados: [términos versionados](implementation/04-legal-terms.md), [modelo físico y migraciones](implementation/05-physical-schema.md), [fundamentos FT-01–10](implementation/06-cross-cutting-foundations.md). +1 tabla/+9 columnas/+1 REST juego. Precisiones de T15.4, FK/locks, canonicalización, RNG/AAD, cuota/reloj, seguridad y pruebas pendientes antes de su uso.
- T15.7–9 aprobados: [A1 navegación intrasistema y 12 tareas](implementation/07-a1-first-playable.md), [verticales V01–12](implementation/08-development-verticals.md), [administración y operación](implementation/09-administration-operations.md). Recuperación antes de expansión, Nul antes de expansión libre, bloqueos antes de comercio, progresión desde origen, SMTP antes de cuentas reales. Orden flexible por dependencias.
- T15.10–12 aprobados: [A2](implementation/10-a2-private-testing.md), [A3](implementation/11-a3-public-launch.md), [cierre](implementation/12-final-audit-roadmap.md). Registro vivo y pendientes inicializados; A0.1–4 y A0.6 completadas; A0.5 cerrada técnicamente (cierre jurídico C pendiente); A0.7.A–C completadas; siguiente A0.7.D. Preservar todos los requisitos físicos y evidencia pendiente.

## Pausas documentales propuestas

| Apartados | Versión candidata |
|---|---|
| T15.1–3 | v0.49.0 (publicado) |
| T15.4–6 | v0.50.0 (histórico) |
| T15.7–9 | v0.51.0 (histórico) |
| T15.10–12 | v0.52.0 (cierre de diseño) |

Ajustables por volumen o nuevas decisiones. GDD v0.33.4 sin cambio funcional previsto. Cada apartado requiere aprobación del usuario antes de continuar; ZIP + Python con `--check`, usuario aplica, revisa y publica. No modificar directamente repositorios.

## Inventario y restricciones

214 tablas/2195 columnas/379 REST (211 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF, puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación de concurrencia OLog independiente. Preservar pendientes de todos los documentos; T15.4 amplía recuentos y contratos según acuerdo expreso; T15.5–6 no añaden otros. No añadir sistema de backups, segundo backend, subdominios, daemons o servicios innecesarios. No cambiar código de las aplicaciones, servidor, DDL ejecutable, dependencias instaladas ni recursos gráficos durante T15. Toda ampliación posterior requiere acuerdo expreso.

**Siguiente:** [A0.7.D — Validación integral del artefacto, almacenamiento, conexiones externas y exclusión de funcionalidades privadas](../implementation/milestones/a0.md). Diseño cerrado, A0 en desarrollo.

## Checkpoint v0.49.0 — T15.1–3

T15.1–3 aprobados (3/12, 25 %): metodología vertical, proyectos/dependencias y A0 landing. Siguiente T15.4 — Aceptación versionada de términos y documentación legal. No iniciar código hasta aprobar T15 completo. GDD v0.33.4 sin cambios; 213 tablas/2186 columnas/378 REST (210 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos, 32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG), 288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente; sin cambio de reglas, esquema, contratos, código, dependencias, infra ni arte. A0 pendiente de implementación/publicación; contacto y revisión legal pendientes. Preservar todos los pendientes previos de T05–T14 y R01; no reabrir diseño ni dar pruebas por superadas.

## Checkpoint histórico v0.50.0 — T15.4–6 (14/12/2026)

T15.1–6 aprobados (6/12, 50 %); siguiente T15.7 — A1: Primera vertical jugable. T01–T14 cerrados (14/15, 93,3 %); GDD v0.33.4, R01 9/9, arte 388/388. T15.4 añade account_terms_acceptances (8 columnas), system_runtime_state.required_terms_version (+1) y POST /api/v1/auth/terms/accept (+1 REST juego), más ampliaciones de registro/status/SessionState/admin detalle. 214 tablas/2195 columnas/379 REST (211 juego,168 admin); 119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en apps),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente (no fallo demostrado). T15.5 migraciones/manifest/seed/fixtures/grafo por vertical; T15.6 FT-01–10 y dependencias de cierre. No DDL, código, cambios de reglas funcionales, arte, pruebas reales ni despliegue. Mantener todos los pendientes previos de T05–T14/R01 y T15.4 (invalidación provisional/reset, evidencia de activación CLI, revisión jurídica/retención); contacto Gmail por confirmar. A0 primero tras aprobar T15 completo, A1 alcance por definir, A2 private5–10 capacidad no demostrada, A3 decisión expresa futura. Usuario aplica commits, no modificación directa. Próxima pausa ordinaria tras T15.9, v0.51.0 candidata.

## Checkpoint v0.51.0 — T15.7–9 (14/12/2026)

T15.1–9 aprobados (9/12, 75 %); siguiente T15.10 — A2: Implantación y pruebas privadas. T01–T14 cerrados (14/15, 93,3 %); GDD v0.33.4, funcional15/15, R01 9/9, fase C 388/388. A0 landing primero tras T15 completo; A1 navegación intrasistema real, seis razas/natales, dotación completa, ocho misiones inicializadas/dos realizables, cuentas sintéticas y autenticación real, sin SMTP real, cinco proyectos y dos librerías WS integrados, VoidAdmin MFA/inspección/operación inicial. V01–12 después A1 y antes A2, expansión libre condicionada a Nul V09, recuperación antes de expansión y bloqueos antes de comercio, efectos progresivos desde origen, admin paralelo y operación T14. A2 private5–10 capacidad no demostrada ni continuidad de progreso garantizada; A3 decisión futura. Inventario sin cambios desde T15.4: 214 tablas/2195 columnas/379 REST (211 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en apps),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente (no fallo demostrado). No código, DDL, cambio de reglas/contratos/arte/infra, pruebas de aplicación ni despliegue. Mantener todos los pendientes previos T05–T14/R01, T15.4–6 (reset provisional términos, evidencia CLI, revisión jurídica/retención, contacto Gmail, FK/locks, RNG/AAD/canonicalización, cuotas/reloj, evidencia independiente restore, etc.). Usuario aplica cambios y commits, no modificación directa. Próxima pausa ordinaria tras T15.12, v0.52.0 candidata.

[A1](implementation/07-a1-first-playable.md) · [V01–12](implementation/08-development-verticals.md) · [Administración](implementation/09-administration-operations.md).

## Checkpoint de cierre v0.52.0 — T15.10–12 (14/12/2026)

GDD v0.33.4 sin cambio funcional; TDD v0.52.0. Funcional 15/15 (bloque 09 fuera de v1), R01 9/9, arte 388/388 (383 WebP + 5 PNG), técnico T01–15 15/15, T15 12/12. Diseño aprobado; implementación nueva no iniciada. Siguiente A0.1, inicialización Angular de Void. A0 0/9 tareas; 214 tablas/2195 columnas/379 REST (211 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y prueba concurrencia OLog pendiente (no fallo demostrado). No nuevo código, DDL, pruebas integradas, despliegue, arte ni cambio de reglas/inventario. Mantener todos los pendientes R01/T05–T14/T15, incluidos FK/locks, RNG/AAD/canonicalización, cuotas/reloj, evidencia independiente restore, aceptación provisional/evidencia CLI, revisión legal/contacto Gmail. Backups proveedor existentes. A2: private limpio 5–10 autorizados, admisión progresiva 1–2/5/10, correos autorizados privados más barrera infraestructura, restore seguro antes de reales; capacidad no demostrada. A3: decisión futura, dominio/servidor/correo por decidir, preferencia expresa por universo público nuevo y Osumi como entorno privado continuo de experimentación, sin decisión irreversible ni traslado de patrimonio. Código/documentación públicos, juego restringido hasta autorización. No reabrir R01 ni fase C. Usuario aplica cambios y commits; no modificación directa.

[A2](implementation/10-a2-private-testing.md) · [A3](implementation/11-a3-public-launch.md) · [Cierre](implementation/12-final-audit-roadmap.md) · [Registro vivo](../implementation/README.md) · [Pendientes](../implementation/pending.md) · [Roadmap](../implementation/roadmap.md) · [A0.1](../implementation/milestones/a0.md).
