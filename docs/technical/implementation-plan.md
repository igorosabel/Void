# T15 — Plan de implementación, fases e hitos

**TDD v0.48.1 · 14/12/2026 · Índice propuesto, pendiente de aprobación.** T15 0/12; diseño técnico T01–T14 14/15, funcional 15/15, R01 9/9, fase C 388/388. No se ha iniciado implementación. No se aprueba un apartado por publicar este índice.

[Continuidad](../continuity.md) · [TDD](../technical-design.md) · [T11.12](security/12-validation-closure.md) · [T13.12](testing/12-joint-validation-closure.md) · [T14.12](infrastructure/12-operational-validation-closure.md) · [Desarrollo público](public-development.md)

## Objetivo y límites

Ordenar dependencias y resultados verificables, no rediseñar v1. Propuesta de trabajo vertical: migraciones/modelos y datos, servicios/reglas, REST/WS y contratos, clientes/estado/UI y pruebas aplicables de extremo a extremo. No construir todas las tablas, luego todas las rutas y luego todas las pantallas. No introducir capas ni infraestructura sin necesidad. Reutilizar criterios y registros T11–T14, mantener evidencia por versión, preservar pendientes; los resultados reales de pruebas se incorporarán durante implementación.

## Índice propuesto

| ID | Apartado | Estado |
|---|---|---|
| T15.1 | Estrategia de implementación y metodología | Pendiente |
| T15.2 | Proyectos, bibliotecas y dependencias | Pendiente |
| T15.3 | A0 — Landing pública | Pendiente |
| T15.4 | Aceptación versionada de términos y documentación legal | Pendiente |
| T15.5 | Modelo físico, migraciones y datos iniciales | Pendiente |
| T15.6 | Fundamentos técnicos y servicios transversales | Pendiente |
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

## Contenido a distribuir (propuesta)

- T15.1–3: método y definición de terminado; cinco proyectos principales y bibliotecas independientes, versiones/dependencias y sugerencias separadas; plan exacto de landing A0 según T09.4 y R01.7, publicación independiente y revisión legal aplicable.
- T15.4–6: aceptación contractual versionada, diferenciada de información de privacidad y posibles consentimientos; persistencia, contratos y recuentos sólo tras acuerdo expreso; orden físico FK/DDL/índices/seeds/fixtures, migraciones OFW separadas de SQL del juego; fundamentos y pendientes de locks, identidades, AAD/RNG, cuota/reloj, seguridad y servicios por vertical.
- T15.7–9: alcance A1 y verticales sucesivas; navegación/exploración, patrimonio/extracción/economía, equipamiento/instalaciones, combate/NPC/misiones, progresión/social, recuperación y balance; VoidAdmin incremental, operación del juego, WS/Outbox/worker/scheduler, SMTP/OLog, integración y recuperación. No decide todavía el orden exacto de todas las verticales.
- T15.10–12: transición private, 5–10 usuarios, controles y evidencia independiente de restauración antes de cuentas reales, mediciones, P0/P1; eventual A3 con puertas T11 y decisión expresa; auditoría de pendientes y entrega de continuidad para A0.

## Pausas documentales propuestas

| Apartados | Versión candidata |
|---|---|
| T15.1–3 | v0.49.0 |
| T15.4–6 | v0.50.0 |
| T15.7–9 | v0.51.0 |
| T15.10–12 | v0.52.0 |

Ajustables por volumen o nuevas decisiones. GDD v0.33.4 sin cambio funcional previsto. Cada apartado requiere aprobación del usuario antes de continuar; ZIP + Python con `--check`, usuario aplica, revisa y publica. No modificar directamente repositorios.

## Inventario y restricciones

213 tablas/2186 columnas/378 REST (210 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF, puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación de concurrencia OLog independiente. Preservar pendientes de todos los documentos; esta propuesta no modifica los recuentos ni los contratos. No añadir sistema de backups, segundo backend, subdominios, daemons o servicios innecesarios. No cambiar código de las aplicaciones, servidor, DDL ejecutable, dependencias instaladas ni recursos gráficos durante T15. El diseño de términos podrá modificar recuentos sólo tras acuerdo expreso.

**Siguiente:** confirmar el índice y comenzar T15.1; no iniciar A0 todavía.
