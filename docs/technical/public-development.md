# Desarrollo público, landing y escaparate profesional

**Decisión expresa del usuario · TDD v0.22.0 · 12 de diciembre de 2026.** [T08](frontend.md) · [TDD](../technical-design.md). Sustituye la premisa de repositorios/desarrollo privado hasta v1 en documentos anteriores; se mantiene acceso jugable restringido al autor y colaboradores autorizados hasta lanzamiento. No cambia dimensionamiento ni publicación de v1. No se ha cambiado visibilidad de ningún repositorio desde esta actualización documental.

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. La política pública sigue vigente; topología y correo según T14. A0 no se ha implementado.

## Repositorios, documentación y contratos

Void Universe es juego y escaparate profesional del autor. Código y documentación funcional/técnica públicos durante desarrollo, no esperar v1. Enlaces públicos a GitHub y contratos desde landing; posibles spoilers en diseño/código, advertir cuando proceda. No asumir licencia concreta para repos del juego por ser públicos; decidir licencia y derechos de recursos antes de publicación, void-ui mantiene MIT acordada. No publicar secretos, tokens, claves, semillas de producción, datos personales, dumps, logs, configuración sensible ni estado real de partidas. Algoritmos, reglas, catálogos y ejemplos sintéticos pueden ser públicos; API filtra información que el jugador puede conocer, no confundir visibilidad de repositorio con acceso a datos. Revisar historial y recursos antes de hacer público; si secretos previos, retirar/rotar. CORS no sustituye autorización.

Contratos previstos públicos: https://apivoid.osumi.es/openapi/openapi-game.json, https://apivoid.osumi.es/openapi/openapi-admin.json y https://apivoid.osumi.es/websocket/asyncapi-game.json. Publicación del contrato OpenAPI admin confirmada (no acceso administrativo público); operaciones administrativas siempre autenticadas y autorizadas por backend; sin ejemplos privados o secretos. No publicar especificaciones como operativas hasta implementar/verificar operaciones. Contratos únicos en ApiVoid/public; generados versionados en clientes con manifiesto, no duplicar JSON. En desarrollo backend jugable/test protegido incluso si código público. No confiar en rutas ocultas, builds, robots.txt o conocimiento de endpoints como autorización.

## Landing, primer hito de implementación T15

`https://void.osumi.es`, antes de funcionalidades jugables, sin necesidad de backend, DB, WS, SW jugable ni futuras librerías. Incluye `/terms` y `/privacy`, contacto real confirmado y revisión aplicable a A0. Tema neutral, responsive, logotipo oficial, introducción narrativa sin spoilers, cuatro pilares exploración/recursos/comercio/combate, presentación visual seis razas jugables, «Próximamente», sin fecha de lanzamiento no acordada, enlaces repositorios y sección técnica. Recursos ya aprobados seleccionados explícitamente; no copiar docs completos a web pública. Diseño visual T09. Integrada en Void features/public/home; build preview independiente (sin inicializar transportes, ni código jugable/registro operativo); producción completa sólo si se aprueba lanzamiento A3, reutilizar home y cambiar CTA a login/registro/continuar. T14 configuración Plesk, T15 primer hito. Desarrollo posterior vertical por funcionalidad (DB+API+clientes+estado+UI+pruebas).

## README y enlaces cruzados

| Repositorio | Relacionados |
|---|---|
| [Void](https://github.com/igorosabel/Void) | ApiVoid, VoidAdmin, void-ui, swagger-to-angular, asyncapi-to-angular, websocket-client |
| [ApiVoid](https://github.com/igorosabel/ApiVoid) | Void, VoidAdmin, [Osumi Framework](https://github.com/osumionline/framework), [plugin-websocket](https://github.com/osumionline/plugin-websocket) |
| [VoidAdmin](https://github.com/igorosabel/VoidAdmin) | ApiVoid, void-ui, swagger-to-angular |
| [void-ui](https://github.com/osumionline/void-ui) | [Showcase](https://voidui.osumi.dev), aplicaciones consumidoras |
| Nuevas librerías | Documentación, ejemplos, consumidores |

[swagger-to-angular](https://github.com/osumionline/swagger-to-angular) publicado; nuevos paquetes y repositorios pendientes, añadir enlaces reales cuando existan (no inventar URL ni afirmar publicación). Landing enlaza los cuatro repos principales y librerías cuando disponibles, contratos publicados y documentación. README raíz de cada proyecto explica papel, estado, stack, instalación/validación cuando implementado, documentación, dependencias propias y enlaces. Prepararlos cuando se desarrollen los repos correspondientes; esta actualización no escribe otros repositorios ni crea README de aplicación prematuramente.

## Dependencias futuras

Plugin WebSocket 2.1.0 publicado según informe, WS-S01–04 disponibles, S05 aplazada. Las dos librerías cliente siguen el [plan independiente L01–L10](asyncapi-to-angular-development-plan.md); no afirmar publicación ni imponerlas como dependencia de A0. La integración SMTP tiene cinco sugerencias separadas. T15 ordenará dependencias y versiones; usuario aplica commits, pruebas y publicaciones.

## Precisión T08.6–10 (v0.23.0)

[T08.8](frontend/08-persistence-pwa.md): preview landing inicialmente sin Service Worker ni inicialización juego; PWA funcional posterior. [T08.9](frontend/09-errors-lifecycle.md): documentar showLog(), filtro de severidad y clearLog() en README de desarrollo de Void cuando implementados, sólo builds desarrollo por defecto. Sin cambios de visibilidad ni publicación efectiva.

## Precisión T09.4 (v0.24.0)

Consultar [landing pública](interface/04-landing.md): siete secciones aprobadas, textos recuperados y corrección de generación procedural. Preview independiente, sin backend ni juego operativo; primer hito T15. No se han publicado cambios. R01.7 consolidó los textos de landing; revisión editorial/publicación efectiva de A0 aún pendientes. No reabrir recuperación.

## Precisión T11.1–3

[Modelo de amenazas](security/01-architecture-threat-model.md) confirma contratos públicos juego/admin/AsyncAPI, no reabrir decisión de exposición admin pese a pendiente histórico T10. T11.8 concretará controles, T14 despliegue. [Plugin 2.1.0](websocket-v2.1.0.md) publicado; las dos librerías cliente siguen plan separado. Mantener repos públicos y juego restringido, cinco proyectos principales, no secretos ni fixtures reales.

## Precisión T11.8–9 (v0.33.0)

Contratos JSON públicos sin credenciales, CORS * únicamente para recursos verdaderamente públicos, no-cache/revalidación; no consola administrativa pública conectada a operaciones reales inicialmente. Código y fórmulas públicos; secretos/semillas reales/configuración/estado privado excluidos. Propuesta histórica de entornos, sustituida por T14.1–6: candidatos void-dev.osumi.es, voidadmin-dev.osumi.es, apivoid-dev.osumi.es; sin afirmar DNS ni despliegue; gating infraestructura VPN/red privada/lista de acceso a concretar T14 y registro deshabilitado. Landing independiente pública. Secret scanning, auditorías dependencias, fixtures sintéticos y lockfiles; ante filtración revocar/rotar, no solo borrar commit. [HTTP](security/08-http-browser-security.md) · [Criptografía](security/09-cryptography-secrets.md).


## Entregables legales T11.11–12 (v0.34.0)
Incluir páginas públicas `/terms` (términos y condiciones) y `/privacy` (política de privacidad) en Void: sin login/backend/WS, tema oscuro, responsive, i18n, versión y fecha, enlaces pie landing/registro/preferencias. Términos cubren participación, cuentas, conducta, bots, colusión, sanciones, propiedad virtual, cierre y disponibilidad. Privacidad cubre datos, finalidades/bases, retención, cookies, proveedores, seguridad y derechos; no consentimiento universal. Landing debe tener información legal aplicable desde publicación. Textos revisados antes del registro público; T14 responsable/proveedores/menores/cookies/buzón candidato privacy@void.osumi.es, derechos/bloqueo/incidentes; T15 diseñar aceptación expresa de versión de términos y evidencia/persistencia/contrato, sin añadir esquema/rutas aún. Sin afirmar buzón, páginas o textos publicados. [Privacidad](security/11-privacy-retention.md) · [Cierre](security/12-validation-closure.md).

## Precisión expresa del usuario — T12.2 (v0.35.0)

Tres fases diferenciadas: (1) desarrollo e integración en el servidor actual OVH/Plesk; (2) primera implantación y pruebas privadas en ese mismo entorno con 5–10 usuarios autorizados, comprobar funcionalidades, textos, interfaz, equilibrio y experiencia; (3) si se valida el proyecto y se aprecia potencial, decidir infraestructura de mayor capacidad y dominio propio antes de abrir al público. No compromiso de lanzamiento, fecha, proveedor, dominio ni capacidad pública. Los subdominios acordados son iniciales; no cambiar ahora URLs/contratos. Código y documentación públicos, acceso jugable restringido hasta lanzamiento. Landing primer hito, información legal aplicable desde publicación; términos y privacidad, aceptación/versionado, revisión legal y puertas T11.12 antes de registro público; también informar y proteger datos de los probadores privados. Ver [T12.2](performance/02-server-resources.md).


## Precisión T12.9–10 — v0.37.0

[Escalabilidad](performance/09-growth-scalability.md) y [validación](performance/10-validation-closure.md): 5–10 probadores privados, separar sus partidas de fixtures/desarrollo aunque compartan host. Informar antes de participación de posible no conservación de progreso; decisión posterior entre trasladar universo o inicializar uno nuevo, no reinicio automático ni función destructiva. Si lanzamiento, reevaluar capacidad/privacidad/dominio/infraestructura. Migración con un solo escritor autoritativo, semillas/versiones/IDs y compromisos conservados; cookies y PWA no transferibles automáticamente entre orígenes, reautenticar. Landing sigue primer hito, no acceso jugable público antes de aprobación. Sin fecha o compra de dominio acordada.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.11](testing/11-quality-coverage-ci.md). T13.11: 16 QAVAL previstos; comandos composer lint/test/test:integration/test:contract/test:concurrency/test:coverage/test:all/check y npm lint/typecheck/test/watch/integration/coverage/e2e/build/check según proyecto. Cobertura orientativa líneas/ramas: motores puros/Utils95/90, economía/reservas/seguridad90/85, UI/estado/servicios85/80, ordinario80/75; umbrales tras medición, P0 no compensable. CI independiente reproducible lockfiles, PHP8.6/MariaDB12.3.3, Node26.15.0, permisos mínimos/SHA acciones, sin secretos/runner OVH, artefactos14/30d, flaky P0/P1 no superado, manifiesto conjunto, release y CD deliberados; PHPStan/mutation testing candidatos. T14 despliegue/rollback, T15 plan. [T13.10](testing/10-frontend-ui-pwa.md) mantiene landing independiente de bibliotecas y servicios.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

[T13.12](testing/12-joint-validation-closure.md). T13.12: 28 E2E previstos; pila real y manifiesto por versión, contextos independientes, reloj test aislado, invariantes y autorización además de UI. A0 landing, A1 hito vertical, A2 privado5–10 (capacidad no probada), A3 lanzamiento v1 con cinco puertas T11 superadas (actualmente0/5), revisión legal, capacidad y margen medidos. Definición de terminado 8 condiciones aplicables, P0 bloqueante, P1 bloqueante para alcance, no concluir skip/flaky ni trasladar evidencia automáticamente. 105 PERF preservados, no SLA ni estrés servidor compartido; conservar referencias históricas. T14 infraestructura, operación, secretos, restore reconciliado y privacidad; T15 plan vertical, orden físico FK/locks, contratos y pendientes, aceptación términos versionada y landing primero.

## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](infrastructure.md). Rectificación expresa: desarrollo local, servidor OVH para landing y una sola instalación jugable privada de 5–10 probadores, no dos instalaciones servidor. void.osumi.es landing, void-dev.osumi.es juego privado, apivoid.osumi.es REST/WSS y contratos públicos selectivos, voidadmin.osumi.es admin restringido, voidui.osumi.dev showcase. No -private, apivoid-dev ni voidadmin-dev necesarios. Usuario confirma creación de los subdominios tratados, no DNS/TLS/despliegue verificados. Dominio futuro candidato voiduniversegame.com, no compra/decisión. Lista IP primera opción condicionada, alternativa VPN/proxy si necesario, sin sustituir auth/MFA. Landing A0 /terms /privacy independiente; no implementar hasta T15. No asumir progreso privado conservado ni capacidad.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.5](infrastructure/05-configuration-secrets-storage.md) · [T14.6](infrastructure/06-deployment-migrations-rollback.md). Rectificación del usuario: Angular local, backend directamente en carpeta Plesk de apivoid.osumi.es, repo Git y usuario de suscripción para SFTP/SSH, no segundo backend/apivoid-dev ni releases PHP obligatorios. Un perfil development inicialmente, transición private separando datos/claves, cambios con probadores controlados. Frontends GitHub Actions tras push autorizado y validación. Landing pública A0 independiente, contratos selectivos, /terms /privacy; capacidad privada no probada, dominio público por decidir. Código público no implica secretos/partidas públicas. No cambio de alcance ni registro público.

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

T14 cerrado; A0 landing primero tras T15 aprobado, /terms y /privacy sin API/DB/WS/SW jugable. Una cuenta Gmail dedicada para contacto y correo hasta producción, usuario aún no la ha creado ni confirmado dirección; no publicar ejemplo, no imponer privacy@. Revisión legal aplicable desde publicación, aceptación términos versionada T15. [Cierre T14](infrastructure/12-operational-validation-closure.md).

## T15.3 — Plan A0 aprobado (v0.49.0)

[A0: alcance, tareas y aceptación](implementation/03-a0-landing.md). Tres rutas públicas, siete secciones, textos R01.7, arte optimizado, ES inicial i18n, SEO y preview separado, GitHub Actions/Plesk; no registro, backend, WS, SW ni dependencias propias pendientes. Sin formularios/lista de espera/newsletter/analítica externa/publicidad. Contacto Gmail confirmado y revisión legal aplicable antes de publicación; aceptación de participación T15.4 separada. No publicar ejemplo de dirección ni contratos inexistentes. A0.1–9 tareas, no nuevos escenarios. No implementación hasta aprobar T15.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](implementation/04-legal-terms.md) documentos legales estáticos con fuente `docs/legal`, versiones/idiomas/hash, rutas históricas, revisión legal y contacto real. A0 sólo información aplicable a landing sin aceptación/API; juego aceptación expresa al registrar y actualizar términos, privacidad no consentimiento universal. No editor admin ni fecha de lanzamiento. Implementación pendiente.

## Checkpoint v0.51.0 — T15.7–9 (14/12/2026)

A1 aprobado con cuentas sintéticas verificadas mediante fixtures autorizados, autenticación real, seis razas/natales, navegación intrasistema persistente, sin correo real ni registro público; A0 independiente. [T15.7](implementation/07-a1-first-playable.md). [V01–12](implementation/08-development-verticals.md) y [admin paralelo](implementation/09-administration-operations.md) antes de A2, no admitir usuarios reales sin barreras y evidencia de seguridad/recuperación/privacidad. A2 y A3 aún pendientes T15.10–11.

## Checkpoint de cierre v0.52.0 — A2/A3

[T15.10](implementation/10-a2-private-testing.md) · [T15.11](implementation/11-a3-public-launch.md). Juego privado con doble barrera y registro real restringido a correos autorizados en OConfig privado, sin nuevo endpoint/tabla; 1–2/5/10 participantes condicionado a evidencia. Tras eventual lanzamiento con dominio propio y servidor dedicado, preferencia expresa del usuario por universo público nuevo y Osumi como entorno privado continuado de desarrollo, ideas y pruebas; no decisión irreversible, ni transferencia de patrimonio, ni apertura automática. Dominio/proveedor/correo definitivos por decidir. Código/documentación públicos, no datos reales. A0.1 siguiente; contacto real y revisión legal antes de publicar A0. [Continuidad](../continuity.md).
