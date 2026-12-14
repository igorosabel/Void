# T14.1 — Arquitectura física y separación de entornos

**Aprobado con rectificaciones expresas del usuario · TDD v0.45.0 · 14/12/2026.** [T14](../infrastructure.md) · [T13.2](../testing/02-environments-fixtures.md) · [T12.2](../performance/02-server-resources.md) · [Desarrollo público](../public-development.md) · [INF](decision-registry.md).

## Objetivos y arquitectura

Aprovechar servidor OVH/Debian/Plesk, no perjudicar las demás aplicaciones, desarrollar y probar de forma segura, landing pública independiente, proteger partidas privadas y facilitar migración futura sin rediseñar negocio. Un monolito modular ApiVoid autoritativo, Nginx HTTPS/WSS, PHP-FPM REST, PHP CLI WebSocket y Game Worker, tareas periódicas y MariaDB InnoDB. Precisión T14.3: el consumidor Outbox se integra inicialmente en WS mediante su temporizador propio (T07/T12.7), no un daemon adicional obligatorio. Almacenamiento persistente y configuración fuera de artefactos reemplazables. Frontends estáticos; Node sólo para toolchain, sin SSR ni servidor Node permanente. Void Utils y dos bibliotecas auxiliares WS/AsyncAPI no requieren servicios propios. Compartir servicios de infraestructura no equivale a compartir estado de aplicación.

## Entornos aprobados (rectificación prevalente)

| Destino/perfil | Ubicación | Datos y uso | Ejecución |
|---|---|---|---|
| Landing pública | OVH | Contenido público, A0 | Permanente |
| development | Ordenador del usuario | Desarrollo e integración, datos desechables | Según necesidad |
| test | Local y GitHub Actions | Fixtures sintéticos, suites aisladas | Temporal |
| benchmark | Local o entorno autorizado | Datos sintéticos, medición controlada | Temporal y autorización expresa |
| private | OVH actual | Partidas reales de 5–10 probadores | Permanente durante pruebas |
| production | Infraestructura por decidir | Universo público definitivo | No desplegar inicialmente |

Cinco perfiles de T13.2, no cinco servidores. Landing no es sexto entorno de simulación. El usuario desarrolla en local y despliega versiones preparadas al servidor; no mantener dos instalaciones jugables permanentes en OVH. Evitar benchmarks intensivos durante sesiones de prueba privada y cualquier estrés del host compartido; preflight y límites T12/T13. Si hay pruebas temporales en el host, separarlas y priorizar estabilidad de las demás aplicaciones y private. No CI runner ni compilación Angular habitual en OVH. No confundir nombre DNS con perfil OConfig. Los probadores no usan datos desechables ni reloj TestClock. Informar posible no conservación de progreso, decisión posterior expresa sobre trasladar universo o empezar uno nuevo.

## Dominios

Distribución final de T14.3: `void.osumi.es` landing, `void-dev.osumi.es` juego privado, `apivoid.osumi.es` REST/WSS y contratos públicos selectivos, `voidadmin.osumi.es` administración privada, `voidui.osumi.dev` showcase. Se descartan como necesarios los tres nombres `-private` y los candidatos `apivoid-dev` y `voidadmin-dev`. `void-dev` usa perfil private en servidor, no development. Usuario confirma creación de los subdominios mencionados; no comprobación DNS/TLS/despliegue. `voiduniversegame.com` candidato indicado por el usuario para lanzamiento (no compra ni decisión definitiva; no se ha verificado disponibilidad). Eventuales `api.voiduniversegame.com` y `admin.voiduniversegame.com`, no compromisos. [Detalle web](03-web-services.md).

## Aislamiento

| Perfil | BD lógica candidata |
|---|---|
| development | void_dev |
| test | void_test |
| benchmark | void_bench |
| private | void_private |
| production | void_prod |

Nombres físicos/grants Plesk T14.5. Instancia MariaDB compartida inicialmente en el host, una BD independiente por perfil; local independiente. Credenciales diferentes por entorno, app sin DDL y migraciones mediante usuario separado, privilegios backup/restore según mecanismo, no root ordinario. Pruebas destructivas sólo con todas las barreras T13.2, permisos reales que impidan acceder a private/prod. No compartir usuarios, configuración, claves de cinco familias, correo, cache, logs, tmp, cookies/orígenes PWA, archivos mutables ni locks Argon2id. Procesos REST, WS/Outbox, Worker y tareas asociados a un entorno, puertos distintos cuando coexistan. Loopback WS no público. Compartir binarios/dependencias instaladas sólo si no se comparte estado mutable. Aislar usuarios del SO y permisos según T14.5.

## Acceso, backups y crecimiento

Landing, docs y contratos expresamente publicados públicos; juego privado y administración con doble capa (barrera infraestructura + auth/autoridad aplicación T11), administración separada. MariaDB/puertos CLI/secretos/logs/backups internos. Lista IP como primera opción condicionada (T14.3). No confiar en URL desconocida, robots.txt o CORS. Landing A0 `/terms` y `/privacy`, sin inicializar backend/WS/DB/registro ni SW jugable, no depender de publicación Void UI/Utils o libs auxiliares. Mantener presentación accesible durante mantenimiento backend, sin prometer SLA.

Landing reconstruible desde Git/artefactos; dev copias selectivas de datos útiles; test/benchmark reconstruibles con fixtures/semillas; private y production copias consistentes y restauración probada. Aprovechar backups externos existentes, no sustituirlos. T14.9/10 definen conservación, consistencia y reconciliación de seguridad. No acumular copias sintéticas innecesarias.

No introducir Redis, broker, Kubernetes, Docker, microservicios, HA, múltiples nodos ni contratar recursos anticipadamente. Si se justifica, migrar a servidor dedicado al juego y después separar selectivamente recursos, conservando configuración, semillas/versiones/IDs/compromisos y un único escritor autoritativo. Cambio de origen requiere reautenticación; cookies/PWA no se trasladan automáticamente. No dimensionar para cientos de usuarios ni afirmar capacidad privada. T12.9 mantiene sus condiciones.

INF-01–12 aprobadas con rectificaciones anteriores, INF-04 se refiere a separación landing/instalación privada/desarrollo local, no a tres subdominios `-private` ni doble instalación servidor. [Registro](decision-registry.md).

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

**Rectificación prevalente expresa del usuario:** Angular local ng serve/VSCode, PHP editado en servidor OVH por Atom SFTP con usuario Plesk osumi y repo en carpeta destino de apivoid.osumi.es, no desarrollo PHP local obligatorio. Backend único inicialmente: development antes de probadores; transición controlada a private con DB/credenciales/claves/estado separados, sin fixture ni reloj simulado, cambios sensibles con ventana; segunda instalación/apivoid-dev sólo si necesaria para desarrollo simultáneo. No estructura releases PHP obligatoria. Test/bench temporal aislado o CI, sin estrés host. Frontends GitHub Actions después de push y validación. [T14.5](05-configuration-secrets-storage.md) · [T14.6](06-deployment-migrations-rollback.md). Dominios de T14.3 intactos, sin verificar DNS/TLS; producción por decidir. Revisión aislamiento de UID y permisos antes de pruebas/público, no afirmar aislamiento físico por perfil. Preservar cinco perfiles y barreras destructivas.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

Plesk/herramientas existentes monitorizan servidor; VoidAdmin sólo juego. Proveedor ya realiza backups diarios/semanales, no gestión propia ni nuevos requisitos T14.9. Gmail dedicado dev/private permitido, no supone compartir credenciales del juego o datos; tests/CI sin correo real. [T14.7](07-game-monitoring.md) · [T14.8](08-logging-mail-alerts.md) · [T14.9](09-backups.md).

## Precisión v0.52.0 — posible evolución posterior a A3

[A2](../implementation/10-a2-private-testing.md) conserva transición única dev→private con separación efectiva y universo limpio, admisión progresiva y lista privada de correos más barrera infraestructura. [A3](../implementation/11-a3-public-launch.md): preferencia del usuario si v1 pública con dominio propio y servidor dedicado, universo público nuevo e instalación Osumi conservada como laboratorio privado de futuras funcionalidades. No nueva instalación obligatoria ahora, ni reset acordado; separación de estados, claves, datos y credenciales, sólo promover código/reglas validados. Distribución final de subdominios y tratamiento de datos/cuentas anteriores por decidir. No relajar aislamiento, seguridad, privacidad o restauración. 
