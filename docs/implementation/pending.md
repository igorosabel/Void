# Registro central de pendientes de implementación

**Inicial · TDD v0.52.0 · 14/12/2026.** [Hoja de ruta](roadmap.md) · [Cierre T15](../technical/implementation/12-final-audit-roadmap.md). Todos abiertos salvo las publicaciones de bibliotecas indicadas. Índice de grupos, no sustituto de los requisitos específicos, ni nuevo registro de pruebas o certificación exhaustiva. Resolver antes del primer consumidor afectado aunque se adelante una vertical. Responsable indica proyecto/operador, no asignación a otra persona. El usuario ejecuta y aprueba, el asistente prepara y revisa. Evidencia y decisión de cierre se incorporarán cuando existan.

## A0 y dependencias generales

| Pendiente y origen | Responsable | Límite y evidencia |
|---|---|---|
| [A0](../technical/implementation/03-a0-landing.md), copy y arte R01.7 | Void | A0.1–9; build preview independiente, assets reproducibles, a11y, CI, postchecks |
| [T15.4](../technical/implementation/04-legal-terms.md), contacto Gmail no confirmado, responsable/licencias/edad/retención y revisión jurídica | Usuario | Antes de cada publicación aplicable; A0 puede desarrollarse sin correo, no publicarse sin información aplicable confirmada; revisión juego antes de reales y A3 |
| [T15.2](../technical/implementation/02-projects-dependencies.md) | Void UI, Void Utils | VUI-00 y componentes iniciales antes consumidor A1; Utils antes visual orbital; publicación, tarball, consumidores, tree-shaking/vectores |
| [L01–10](../technical/asyncapi-to-angular-development-plan.md) | websocket-client / asyncapi-to-angular | Antes conexión jugable A1; contratos, runtime genérico, Angular21/22 y pruebas reales |
| [OFW-S01–18](../technical/ofw-suggestions.md) | OFW / ApiVoid | Revisar versión instalada antes de cada consumidor; resolver garantía necesaria, no exigir OFW10 entero ni editar vendor |
| [WS-S01–05](../technical/plugin-websocket-suggestions.md) | plugin-websocket / ApiVoid | S01–04 publicadas 2.1.0, integración no verificada; S05 aplazada no bloqueante; contrato manual mientras tanto |
| [SMTP-S01–05](../technical/infrastructure/smtp-plugin-suggestions.md) | plugin-email-smtp / ApiVoid | Antes flujo correo real; conversación independiente, tests y SMTP real autorizado |
| [OLog](../technical/infrastructure/08-logging-mail-alerts.md) | OFW / ApiVoid | Antes escritura simultánea afectada; prueba concurrencia/rotación, no fallo demostrado |

## Backend y persistencia

| Pendiente y origen | Responsable | Límite y evidencia |
|---|---|---|
| [FT-01](../technical/implementation/06-cross-cutting-foundations.md), OConfig estricto, perfil, permisos y cinco barreras | ApiVoid | Inicialización A1; tests de configuración ausente/incorrecta y conexión efectiva, sin bypass |
| [T15.5](../technical/implementation/05-physical-schema.md), ORM timestamps, tipos exactos, PK/compuestas, subdirectorios/cache | ApiVoid/OFW | Primer modelo afectado, banco ORM/MariaDB real y round-trip |
| Grafo FK, DDL, índices, CHECK/UNIQUE, comentarios, semillas y manifest [T03](../technical/data-model.md), [T15.5](../technical/implementation/05-physical-schema.md) | ApiVoid | Antes migración por dominio, tipos/orden/ciclos, introspección, EXPLAIN y actualización desde versión anterior |
| SQL runner, exclusión, hash y DDL parcial, [T14.6](../technical/infrastructure/06-deployment-migrations-rollback.md) | ApiVoid | Antes migraciones reales, conflictos/recuperación sin rerun ciego, seeds no sobrescribir reglas |
| Transacción compartida ORM/PDO, lock plan físico 14 niveles, causalidad, revisiones y retries [T06](../technical/action-engine/10-validation-closure.md) | ApiVoid | Antes primera mutación y cada dominio; dos conexiones, commit incierto, rollback, orden/índices |
| JSON duplicado/malformado, tipos, canonicalización/huella HTTP, validadores/OpenAPI/clientes [T04](../technical/api-contract.md), [T13](../technical/testing.md) | ApiVoid/OFW/Void/VoidAdmin | Antes contrato afectado; pruebas pre-router, DTO, idempotencia, autorización y tipos |
| Identidades de efecto permanentes, correlaciones, claims/fencing, fechas y reconciliación [T06](../technical/action-engine/10-validation-closure.md) | ApiVoid | Primera resolución y cada efecto; concurrencia, caída/replay, no doble premio ni gasto |
| Reloj UTC/monotónico, discontinuidad, cuotas Token Bucket exactas y transición [T14.10](../technical/infrastructure/10-restore-recovery.md) | ApiVoid | Autenticación real/primera operación según consumidor; límites/overflow, no crédito por tiempo incierto |

## Universo, juego y equilibrio

| Pendiente y origen | Responsable | Límite y evidencia |
|---|---|---|
| [T05](../technical/universe-generation.md), catálogos y referencias natales, seeds/topología inicial | ApiVoid | A1; seis natales oficiales, integridad y determinismo, no improvisar catálogos |
| [R01.3](../consolidation/03-navigation-recovery.md) autonomía y reglas NAV | ApiVoid/Void | A1 y V03/V05; recorridos realistas ida/vuelta y límites, no combustible ficticio |
| [R01.3](../consolidation/03-navigation-recovery.md) / [R01.4](../consolidation/04-economy-extraction.md) recuperación, asistencia, rescate ordinario | ApiVoid | V03 y antes expansión V05; aplicar reglas consolidadas y probar alternativas, no transporte gratis |
| [R01.9](../consolidation/12-final-audit.md), framing/canonicalización RNG privado/procedural, semillas comprometidas y rotación, scopes y tolerancias | ApiVoid/Utils | Antes consumidor aleatorio; vectores reproducibles, sin reroll |
| [T05](../technical/universe-generation.md), topología seis corredores y materialización integrada, expansión y escala | ApiVoid | V05; simulaciones y pruebas concurrencia, sin alterar probabilidades, libre sólo V09 |
| [T13.8](../technical/testing.md), extracción, agotamiento, economía, autonomía, arbitraje, equilibrio integrado, perfiles/razas/horizontes | ApiVoid/VoidAdmin | V02–11, A2; simulaciones aisladas y datos reales, no automatizar equilibrio |
| Transición capacidades/combustibles/carga/casco/escudos y contratos activos [R01](../design-consolidation.md) | ApiVoid | V04/V08 y publicación reglas correspondiente; conservación y validación |
| Misiones: enumeración, pesos, fixtures, viabilidad y contenido editorial NPC [R01.9](../consolidation/12-final-audit.md) | ApiVoid/Void/usuario | V07, completar combate tras V08/09; no ofertar mecánicas ausentes, diálogos aprobados antes de activar |
| Progresión/vestigios, efectos históricos y premios únicos [V01–12](../technical/implementation/08-development-verticals.md) | ApiVoid | Desde origen; V11 presentación/evaluadores, no inventar pasado ni nuevas tiradas |
| Comercio, bloqueos y custodia [V10](../technical/implementation/08-development-verticals.md) | ApiVoid/Void | Antes V10; bloqueos previos, doble venta, reservas, cierre y recuperación |

## Tiempo real, frontend y pruebas

| Pendiente y origen | Responsable | Límite y evidencia |
|---|---|---|
| [T07](../technical/realtime/10-validation-closure.md) presencia conjunta, autorización/recuperación Outbox, TTL/epoch/cursor, pérdida silenciosa, buffer real, backpressure, presupuestos y destinos | ApiVoid / WS / Void | A1 antes conexión jugable, cada nuevo evento; pruebas transporte real y privacidad, no garantía entrega |
| [T09](../technical/interface/10-validation-closure.md) PRNG visual/perfiles congelados, geometrías, LOD, escalas/tolerancias, IDs SVG | Void Utils / Void UI / Void | A1 orbital y V05 mapa; vectores y dispositivos, no calcular viaje en píxeles |
| Paletas/tokens, foco/contraste contextual, teclado, lector, movimiento reducido, responsive, i18n [T09](../technical/interface.md) | Void / VoidAdmin / UI | Cada interfaz; WCAG AA objetivo, no certificación, cobertura estructural y capturas selectivas |
| [T08](../technical/frontend/10-validation-closure.md) identidad/revisiones y generaciones, PWA, suspensión/bfcache, cachés, actualizaciones, navegadores físicos | Void / VoidAdmin | Desde consumidor; antes A2 real; preview sin SW jugable, admin sin SW, no filtraciones |
| [T13 registro](../technical/testing/validation-registry.md), 288 escenarios, 119 cálculos, políticas 379 REST y 5 acciones/58 eventos, CI/cobertura/lint/contratos y E2E | Todos | Cada alcance y regresiones, 0 ejecutados en apps; no confundir referencias con pruebas, no sumar registros |
| [T12](../technical/performance/10-validation-closure.md) EXPLAIN/caché, memoria, event loop/lag, carga, presupuestos UI, estabilidad/retención | Todos | Cada consumidor y A2/A3; 105 PERF, medir mezcla representativa, no estrés host compartido |

## Seguridad, operación y apertura

| Pendiente y origen | Responsable | Límite y evidencia |
|---|---|---|
| [T11](../technical/security/12-validation-closure.md), AAD MFA y gramáticas, perfiles nombre, cuotas/Argon2id y rotaciones | ApiVoid/OFW | Antes auth real o MFA afectada; pruebas criptográficas/roles/revocación, no asumir CLI=FPM |
| [T15.4](../technical/implementation/04-legal-terms.md), aceptación provisional tras reset y unicidad historial; evidencia CLI activación sin actor inventado | ApiVoid | Antes flujo pendiente/reset y activación términos; precisar solución física, no añadir campos sin acuerdo; restauración versión obligatoria |
| [T11.11](../technical/security/11-privacy-retention.md) cierre irreversible, liquidación compromisos, retención y derechos | ApiVoid/usuario | Antes cuentas reales; matriz física, evidencia, supresión/bloqueo, no reactivar por restore |
| [T14](../technical/infrastructure.md) Plesk/Nginx/FPM/OPcache, DNS/TLS/Origin/CORS/CSP, CI/credenciales, puertos y permisos/UID | Usuario/ApiVoid/Angular | Implantación correspondiente, pruebas reales sin impacto otros sitios, no asumir aislamiento |
| [T15.9](../technical/implementation/09-administration-operations.md) service_instances, systemd, scheduler, OLog/Outbox, diagnóstico y corrección autorizada | ApiVoid/VoidAdmin/usuario | Desde A1 y cada dominio; observación no muta, recuperación por resolutor original, logs saneados |
| [T14.10](../technical/infrastructure/10-restore-recovery.md) barrera independiente, soporte/identidad/completitud del registro de decisiones irreversibles | ApiVoid/usuario | **Antes primera cuenta real**; prueba restore aislado, intent/confirmación, reentrada y fallos, si incierto no reapertura; proveedor backups existente, no sistema propio |
| [A2](../technical/implementation/10-a2-private-testing.md) capacidad y margen, acceso IP/alternativa, lista privada de correos, SMTP, permisos y feedback | Usuario/ApiVoid | Antes admisión correspondiente, medidas 0/1/5/10 y expansión condicionada; no datos dev/fixture |
| [A3](../technical/implementation/11-a3-public-launch.md) decisión, universo nuevo o traslado, dominio/servidor/correo, revisión legal y cinco puertas | Usuario/todos | Sólo tras A2; capacidad, evidencia, restauración y apertura expresa; preferencia nuevo público y Osumi privado, sin decisión irreversible |

Los 22 SEC, 130 INF, 105 PERF, 288 T13 y requisitos de dominio conservan sus propios IDs y granularidad; consultar todos los documentos de origen antes del consumidor. Cinco puertas 0/5. No fecha de lanzamiento. Revisar esta lista con cada checkpoint; marcar resuelto sólo con evidencia y referencia, conservar historial de resolución.
