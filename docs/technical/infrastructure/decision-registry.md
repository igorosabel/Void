# Registro de decisiones de infraestructura (INF)

**TDD v0.45.0 · 14/12/2026 · 38 decisiones aprobadas como diseño.** [T14](../infrastructure.md). Los identificadores son decisiones operativas, no escenarios de validación. No sumar a SEC, PERF ni T13. Los valores candidatos requieren comprobación efectiva. Historial de aprobaciones y rectificaciones preservado.

| ID | Decisión vigente | Fuente |
|---|---|---|
| INF-01 | OVH actual para landing y una instalación privada; desarrollo local. | T14.1 rectificado |
| INF-02 | Cinco perfiles development/test/benchmark/private/production. | T14.1/T13.2 |
| INF-03 | Landing independiente, A0, /terms y /privacy. | T14.1 |
| INF-04 | Separar landing, local y juego privado; sin tres subdominios -private ni dos instalaciones jugables en OVH. | T14.1 rectificado/T14.3 |
| INF-05 | Una BD independiente por perfil. | T14.1 |
| INF-06 | Credenciales app/migraciones separadas. | T14.1 |
| INF-07 | Procesos, configuración, claves, logs y almacenamiento mutable aislados por perfil. | T14.1 |
| INF-08 | Test/benchmark bajo demanda, sintéticos, preflight. | T14.1 |
| INF-09 | Priorizar estabilidad privada y de aplicaciones existentes. | T14.1 |
| INF-10 | Barrera de infraestructura más autenticación/autorización aplicación. | T14.1 |
| INF-11 | No nueva infraestructura sin necesidad medida. | T14.1 |
| INF-12 | Portabilidad mediante configuración y estado persistente separado. | T14.1 |
| INF-13 | Presupuesto incremental RAM objetivo512–768MiB. | T14.2 |
| INF-14 | Objetivo disco incremental2GiB, no cuota. | T14.2 |
| INF-15 | Distinguir recursos visibles, efectivos y capacidad sostenible. | T14.2 |
| INF-16 | Diagnóstico inicial pasivo, no carga artificial. | T14.2 |
| INF-17 | Estudiar void.slice para CLI, sujeto a viabilidad. | T14.2 |
| INF-18 | No límites estrictos sin evidencia. | T14.2 |
| INF-19 | No modificar configuraciones globales compartidas inicialmente. | T14.2 |
| INF-20 | Compilar frontends local o GitHub Actions. | T14.2 |
| INF-21 | Mantener umbrales de protección T12.2, ventanas T14.7/8. | T14.2 |
| INF-22 | Documentar límites/ámbitos no observables desde LXC. | T14.2 |
| INF-23 | Dominios existentes y void-dev.osumi.es único adicional necesario para juego privado. Usuario confirma creación, sin validación DNS/TLS. | T14.3 |
| INF-24 | Nginx sin Apache para sitios propios, no cambios globales. | T14.3 |
| INF-25 | Frontends estáticos sin PHP/Node permanente. | T14.3 |
| INF-26 | Document root ApiVoid public/. | T14.3 |
| INF-27 | FPM ondemand, tres hijos máximos candidatos. | T14.3 |
| INF-28 | WSS por proxy a loopback, puerto candidato. | T14.3 |
| INF-29 | TLS/certificados gestionados por Plesk. | T14.3 |
| INF-30 | Lista IP primera opción, condicionada; alternativa VPN/proxy si necesario. | T14.3 |
| INF-31 | Exposición pública selectiva contratos/recursos autorizados. | T14.3 |
| INF-32 | CORS origen exacto, sin duplicados. | T14.3 |
| INF-33 | Cabeceras de seguridad y CSP específicas por app. | T14.3 |
| INF-34 | Cache por clase y acceso. | T14.3 |
| INF-35 | Compresión selectiva Nginx. | T14.3 |
| INF-36 | Límites y timeouts técnicos independientes del juego. | T14.3 |
| INF-37 | Desarrollo local ordinario e integración HTTPS. | T14.3 |
| INF-38 | Configuración persistente por mecanismos soportados Plesk. | T14.3 |

No se han aplicado configuraciones ni ejecutado validaciones de ApiVoid. Referencias de diseño: [T14.1](01-physical-environments.md), [T14.2](02-server-resources.md), [T14.3](03-web-services.md). INF-01/04 conservan ID y se precisan tras confirmación expresa del usuario (no renumerar). INF-17 no declara systemd/delegación comprobados; Outbox integrado inicialmente en WS conforme T07/T12.7. INF-30 no declara lista IP viable ni instalada.
