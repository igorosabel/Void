# T15 — Plan de implementación, fases e hitos

**TDD v0.50.0 · 14/12/2026 · Índice aprobado, T15.1–6 aprobados.** T15 6/12 (50 %); diseño técnico T01–T14 14/15, funcional 15/15, R01 9/9, fase C 388/388. No se ha iniciado implementación. No se aprueba un apartado por publicar este índice.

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
| T15.7 | A1 — Primera vertical jugable | Pendiente |
| T15.8 | Verticales de desarrollo del videojuego | Pendiente |
| T15.9 | Administración, operación e integración transversal | Pendiente |
| T15.10 | A2 — Implantación y pruebas privadas | Pendiente |
| T15.11 | A3 — Preparación del lanzamiento público | Pendiente |
| T15.12 | Hoja de ruta definitiva, auditoría y cierre del diseño | Pendiente |

## Niveles de aceptación ya aprobados (no nuevos hitos)

| Nivel | Alcance de referencia |
|---|---|
| A0 | Primer hito tras aprobación de T15: landing pública independiente, siete secciones, `/terms` y `/privacy`, sin backend, MariaDB, WS, SW jugable, registro ni librerías auxiliares pendientes; contacto confirmado y revisión aplicable. |
| A1 | Primera vertical jugable con alcance a concretar y evidencia P0/P1 aplicable. Propuesta inicial, no aprobada: cuenta sintética, personaje/natal/nave inicial, visualización del universo y una acción persistente real, reentrada y recuperación. |
| A2 | Pruebas privadas con 5–10 usuarios autorizados, capacidad no demostrada; controles de seguridad/privacidad efectivos, separación de datos, recuperación segura antes de cuentas reales, medidas y aceptación por alcance. No prometer conservar progreso. |
| A3 | Eventual lanzamiento v1, decisión expresa futura, cinco puertas T11 verificadas, revisión legal, capacidad y margen demostrados; dominio, infraestructura y proveedor definitivos por decidir. |

Entre A1 y A2 se propone desarrollo incremental de verticales, administración y validaciones. No se renumeran A0–A3 ni se introducen nuevos niveles de aceptación por este índice.

## Contenido aprobado y pendiente

- T15.1–3 aprobados: [metodología](implementation/01-methodology.md), [dependencias](implementation/02-projects-dependencies.md), [A0 y nueve tareas](implementation/03-a0-landing.md). A1 alcance por definir.
- T15.4–6 aprobados: [términos versionados](implementation/04-legal-terms.md), [modelo físico y migraciones](implementation/05-physical-schema.md), [fundamentos FT-01–10](implementation/06-cross-cutting-foundations.md). +1 tabla/+9 columnas/+1 REST juego. Precisiones de T15.4, FK/locks, canonicalización, RNG/AAD, cuota/reloj, seguridad y pruebas pendientes antes de su uso.
- T15.7–9: alcance A1 y verticales sucesivas; navegación/exploración, patrimonio/extracción/economía, equipamiento/instalaciones, combate/NPC/misiones, progresión/social, recuperación y balance; VoidAdmin incremental, operación del juego, WS/Outbox/worker/scheduler, SMTP/OLog, integración y recuperación. No decide todavía el orden exacto de todas las verticales.
- T15.10–12: transición private, 5–10 usuarios, controles y evidencia independiente de restauración antes de cuentas reales, mediciones, P0/P1; eventual A3 con puertas T11 y decisión expresa; auditoría de pendientes y entrega de continuidad para A0.

## Pausas documentales propuestas

| Apartados | Versión candidata |
|---|---|
| T15.1–3 | v0.49.0 (publicado) |
| T15.4–6 | v0.50.0 (este checkpoint) |
| T15.7–9 | v0.51.0 |
| T15.10–12 | v0.52.0 |

Ajustables por volumen o nuevas decisiones. GDD v0.33.4 sin cambio funcional previsto. Cada apartado requiere aprobación del usuario antes de continuar; ZIP + Python con `--check`, usuario aplica, revisa y publica. No modificar directamente repositorios.

## Inventario y restricciones

214 tablas/2195 columnas/379 REST (211 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF, puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación de concurrencia OLog independiente. Preservar pendientes de todos los documentos; T15.4 amplía recuentos y contratos según acuerdo expreso; T15.5–6 no añaden otros. No añadir sistema de backups, segundo backend, subdominios, daemons o servicios innecesarios. No cambiar código de las aplicaciones, servidor, DDL ejecutable, dependencias instaladas ni recursos gráficos durante T15. Toda ampliación posterior requiere acuerdo expreso.

**Siguiente:** T15.7 — A1: Primera vertical jugable; no iniciar A0 todavía.

## Checkpoint v0.49.0 — T15.1–3

T15.1–3 aprobados (3/12, 25 %): metodología vertical, proyectos/dependencias y A0 landing. Siguiente T15.4 — Aceptación versionada de términos y documentación legal. No iniciar código hasta aprobar T15 completo. GDD v0.33.4 sin cambios; 213 tablas/2186 columnas/378 REST (210 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos, 32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG), 288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente; sin cambio de reglas, esquema, contratos, código, dependencias, infra ni arte. A0 pendiente de implementación/publicación; contacto y revisión legal pendientes. Preservar todos los pendientes previos de T05–T14 y R01; no reabrir diseño ni dar pruebas por superadas.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

T15.1–6 aprobados (6/12, 50 %); siguiente T15.7 — A1: Primera vertical jugable. T01–T14 cerrados (14/15, 93,3 %); GDD v0.33.4, R01 9/9, arte 388/388. T15.4 añade account_terms_acceptances (8 columnas), system_runtime_state.required_terms_version (+1) y POST /api/v1/auth/terms/accept (+1 REST juego), más ampliaciones de registro/status/SessionState/admin detalle. 214 tablas/2195 columnas/379 REST (211 juego,168 admin); 119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en apps),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente (no fallo demostrado). T15.5 migraciones/manifest/seed/fixtures/grafo por vertical; T15.6 FT-01–10 y dependencias de cierre. No DDL, código, cambios de reglas funcionales, arte, pruebas reales ni despliegue. Mantener todos los pendientes previos de T05–T14/R01 y T15.4 (invalidación provisional/reset, evidencia de activación CLI, revisión jurídica/retención); contacto Gmail por confirmar. A0 primero tras aprobar T15 completo, A1 alcance por definir, A2 private5–10 capacidad no demostrada, A3 decisión expresa futura. Usuario aplica commits, no modificación directa. Próxima pausa ordinaria tras T15.9, v0.51.0 candidata.
