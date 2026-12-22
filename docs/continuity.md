# Void Universe — Guía de continuidad

**Punto de recuperación:** 22 de diciembre de 2026 · GDD v0.33.4 ·
TDD v0.52.0 · Void/ApiVoid 0.1.0 · A0 completado (9/9);
A1 en desarrollo (1/12), A1.2 en desarrollo (3/8).
Pausa temporal tras A1.2.D.2.1 hasta la publicación de OFW 10.
ApiVoid permanece suspendido y la landing pública independiente.

[Índice documental](README.md) · [GDD maestro](void-universe-gdd.md) · [Catálogo de naves](ship-catalog.md) · [TDD](technical-design.md) · [Cierre funcional](block-16-continuity.md)

Este documento permite continuar el diseño sin depender de la disponibilidad del chat original. Complementa el GDD y sus documentos especializados; no sustituye sus reglas detalladas. Si se detecta una discrepancia o un acuerdo no documentado, consultar al usuario antes de cambiar reglas.

## 1. Punto exacto para continuar

**Checkpoint vigente A1.2.D.2.1 — 22/12/2026.**

A1.2.A–C completados, D.1 completado y D.2.1 diagnosticado.
299 tests PHPUnit y pruebas adicionales sobre MariaDB real.

Se confirman las incompatibilidades OFW-S01 y OFW-S05.

Por decisión del titular, se pausa Void Universe hasta la
publicación de OFW 10 y su integración validada en ApiVoid.

Fuente de recuperación prioritaria:
[checkpoint de pausa](implementation/a1-2-ofw10-pause.md).

Punto exacto de reanudación: A1.2.D.2.2.

Los checkpoints siguientes describen estados históricos y no deben
interpretarse como el estado actual de MariaDB o ApiVoid.

**Checkpoint histórico de implementación A1.1 — 22/12/2026.**

A1.1 completada en su alcance de inicialización (7/7 de A1.1, 1/12 de A1). A0 sigue completado (9/9) y públicamente disponible desde 21/12/2026, operación confirmada 8. No se ha habilitado el backend ni acceso jugable. [Ficha A1](implementation/milestones/a1.md) · [Evidencia ApiVoid](https://github.com/igorosabel/ApiVoid/blob/127a22693f20ef5430365763da764585edf0f581/docs/validation/a1.1-initialization.md).

ApiVoid: commit de aplicación validado `3ba340a81dfb9594f52e2b83dff749a7d182f2f5`; documentación `127a22693f20ef5430365763da764585edf0f581`; CI [51021201750](https://github.com/igorosabel/ApiVoid/actions/runs/51021201750) success, job 157521377333, 83 tests/3057 aserciones, 21 peticiones HTTP, OLog 5/5 escenarios y 1056/1056 registros, 49/49 archivos exportados intactos. Usuario confirma validaciones Debian, incluido perfil test aislado y exclusión/recuperación tras SIGKILL en fixture. OFW 9.12.2 corrige fallo de rotación reproducido en 9.12.1; no editar vendor. La validación no certifica durabilidad ante caída, retención temporal ni concurrencia FPM.

Entorno real: Debian 13.8, Plesk, usuario `osumi` sin sudo; aplicación `/var/www/vhosts/osumi.es/apivoid.osumi.es`, document root `public`, PHP CLI `/opt/plesk/php/8.6/bin/php` (8.6.1), Composer local verificado `.tools/composer-2.11.4.phar`, Node `/opt/plesk/node/26/bin` (26.15.0), npm 12.2.3 y Python 3.13.5. Desarrollo directo con Atom/SFTP y Termius; Git SSH configurado por el titular. No se incluye ninguna clave o token. FPM seleccionado 8.5.14 al inventario; versión/capacidades efectivas y permisos FPM pendientes, no levantar suspensión para probar sin procedimiento autorizado.

Configuración común/overlay privados OConfig v1 con guard estricto, perfil real development y raíz externa `/var/www/vhosts/osumi.es/apivoid-data`. Cinco perfiles probados con fixtures; no provisionar private/production reales. CLI restringida, HTTP cerrado 503, UTC/monotónico, locks privados y logging saneado. El titular eliminó aplicación y BD/usuario legacy; no se ha creado ninguna BD en A1.1. CI independiente sin despliegue. Pruebas T13 no asignadas formalmente por IDs; no sumar casos ni dar puertas T11 por superadas.

**Siguiente A1.2:** leer [T15.5](technical/implementation/05-physical-schema.md), [T15.6](technical/implementation/06-cross-cutting-foundations.md), [T15.7](technical/implementation/07-a1-first-playable.md), T03/T04 ORM, T13 y T14 relevantes; comprobar MariaDB servidor real/versión y estado, acordar entornos y cuentas separadas, revisar dependencias y orden físico antes de DDL. Banco ORM/ODB/PDO real y migrador SQL con garantías; no generar 214 tablas de golpe, no usar build/generate. No solicitar ni registrar secretos, ejecutar como usuario adecuado sólo tras verificar estado. El titular aplica todos los comandos y commits, el asistente revisa en lectura. No habilitar usuarios reales ni modificar landing activa.

**Checkpoint histórico de implementación A0.9 — 21/12/2026.**

A0 completado en el alcance operativo de la landing pública (9/9 tareas; A0.5.C con reserva jurídica expresa del titular). Primera publicación el 21/12/2026, Void 0.1.0, operación privada confirmada 8; apertura pública autorizada y verificada por el operador. Siguiente: preparar A1, sin habilitar todavía acceso jugable.

Consultar [cierre A0](implementation/milestones/a0.md) y [decisión de publicación](implementation/publication-decision-a0.md). Estado público desde 21/12/2026: operación privada 8 confirmada; vhost público autorizado sólo para el candidato indicado en docs/implementation/publication-decision-a0.md. No ejecutar activación, rollback, confirmación ni retención privada con acceso público activo. Restaurar preview-nginx.conf y verificar 401 antes de cualquier cambio de release. No modificar publicationAuthorized en manifiestos, recibos o journal. Mantener no-store y CSP/HSTS; no servir el pool retenido privado en modo público. Publicación posterior requiere autorización independiente por candidato.

Conservar los pendientes GDD/TDD/R01, T13, T14 y T15. No reabrir diseño, no dar por verificadas las cinco puertas T11 ni iniciar servicios jugables. El titular ejecuta y aprueba los cambios; no escribir directamente en GitHub.

**Checkpoint histórico de implementación A0.8.E.5 — 20/12/2026.**

A0.8.E completada en su alcance técnico privado el 20/12/2026 (E.1–5); autorización pública pendiente por A0.5.C. Operación real confirmada ID 6, manifest `16a06938f382bac585dabe441a4a693770d808798d1f346ca21a37b0235d6fa9`, pending null, publicationAuthorized false. 452/452 comprobaciones HTTP reales antes de regenerar Plesk (salida aportada), y repetición satisfactoria tras regeneración específica del dominio confirmada por el operador. Directivas sincronizadas en `755f3ed36c0cd3ce6841bcd3e0f5f1ef2e1a99d9`, únicamente reordenación, SHA-256 normalizado `205dfe0ecdcb1dd980402129909b03a09131718eef5e7769cb004b677e6bebb1`; CI 45 ([50678194784](https://github.com/igorosabel/Void/actions/runs/50678194784)) superada. El operador confirma certificado/hostname/cadena, TLS 1.2 y 1.3 permitidos, 1.0 y 1.1 rechazados, revisión de renovación y DNS, gate legal rechazado como se esperaba, candidato histórico sin ediciones publicadas y 6/6 rutas anónimas 401. No se aportaron nuevas fechas/huella del certificado, NS concretos ni hashes posteriores de configuración generada; no estimarlos. No se ha forzado ni observado una renovación efectiva. A0.8: 5/5 técnicas, 4/5 completamente cerradas; A0: 8/9 técnicas, 6/9 completamente cerradas. Siguiente A0.9 — validación conjunta de la preview privada; publicación y primera release pública bloqueadas por A0.5.C.

Manual operativo [preview-operations.md](../deploy/plesk/preview-operations.md), [registro A0](implementation/milestones/a0.md) y [Plesk](../deploy/plesk/README.md). Mantener Basic Auth, noindex/no-store, CSP/HSTS y publicación false, no seleccionar HEAD, no aplicar retención destructiva ni preparar el candidato runner sin decisión. Siguiente A0.9 en modo privado: aceptación y Lighthouse desplegado; A0.5.C y publicación pública pendientes. No iniciar A1 en este checkpoint.

**Checkpoint histórico de implementación A0.8.D.6.5 — 20/12/2026.**

A0.8.D.6 completada técnicamente el 20/12/2026: auditoría de integridad, estado, permisos, credenciales, manual operativo y cobertura de pruebas. CI 42 ([50658446147](https://github.com/igorosabel/Void/actions/runs/50658446147)) superada; logs acreditan 380 pruebas de despliegue en 19 suites, 18 legales, 14 de gate, 16 de paquete, 18 Vitest, 107 E2E desarrollo (3 CSP omitidas en esa modalidad) y 110 E2E sobre compilado (incluidas las tres CSP), npm audit 0 vulnerabilidades. El operador confirma integridad de 15 archivos instalados, estado mixto, plan de retención sin eliminación, 43 comprobaciones de permisos/acceso, 14 restricciones SSH, claves y credenciales, y ausencia de preparación del candidato transferido (ruta real-<manifest> corregida). Release histórica privada confirmada; candidato runner en cuarentena con procedencia registrada, sin nueva activación. No se aportaron IDs finales de operaciones reales, recuentos de bundles/elegibles ni logs administrativos desglosados; no estimarlos. A0.8.D cerrada (6/6); A0.8 4/5; A0 6/9. Siguiente A0.8.E — validación del entorno en modo privado; autorización pública bloqueada por A0.5.C.

Manual operativo [preview-operations.md](../deploy/plesk/preview-operations.md), commit `7a73ff15f34f16606d31c7059334b3ea8ac1f830`. Consultar estado mixto antes de intervenir; no aplicar retención destructiva, no seleccionar HEAD automáticamente. El comprobador HTTP real está fijado al candidato histórico: adaptar expectativas y pruebas a una selección nueva antes de activarla. Regeneración Plesk, renovación TLS efectiva, Lighthouse desplegado, caché pública y A0.9 pendientes; ninguna autorización de publicación. Código de despliegue último `09dea7c4d20f06f7f2e98af0519574bee3511c72`.

**Checkpoint histórico de implementación A0.8.D.5.5.7 — 20/12/2026.**

A0.8.D.5.5 completada el 20/12/2026: transferencia manualmente aprobada desde GitHub Actions con candidato CI explícito, entorno `preview-transfer`, clave SSH dedicada restringida y host key fijada. CI 41 ([ejecución 50654923398](https://github.com/igorosabel/Void/actions/runs/50654923398)) superada: 380 pruebas de despliegue en 19 suites. Se verificaron los modos verify, probe y transfer, rechazo de aprobación y rechazo de hash incorrecto. El operador confirma importación a cuarentena y procedencia registrada del nuevo candidato; sin preparación, materialización ni activación. La release histórica Angular confirmada permanece activa, sin operación pendiente; acceso anónimo 401. A0.5.C mantiene Basic Auth, noindex/no-store y `publicationAuthorized=false`. No hay activación automática. D.1–5 cerradas (5/6 de D); A0.8 3/5; A0 6/9. Siguiente D.6 — Pruebas y cierre documental.

Código último `09dea7c4d20f06f7f2e98af0519574bee3511c72`. Candidato transferido por runner: run 50654923398/1, artifact 17377856773, manifest `e9453b6e4c3ecc6de0766c1d2b986bb470e553120ef53cf195d7760b4320a26e`, archive `ba7c57e2606f8c933d2900f319f0110615c0aa5807a9577ab980e81e538a7fb3`, artifact SHA `8e8fd6d10de49ae65eceffaaf14888abe224709d9b286e2d39e64d1df166eeea`. Mantener ambos candidatos y evidencia; no aplicar retención destructiva ni seleccionar HEAD automáticamente. Ver [registro A0](implementation/milestones/a0.md) y [operación Plesk](../deploy/plesk/README.md).

**Checkpoint histórico de implementación A0.8.D.5.4.9 — 20/12/2026.**

A0.8.D.5.1–4 completadas técnicamente hasta D.5.4.9 (20/12/2026): candidato histórico CI con procedencia GitHub/Sigstore verificada, recepción manual restringida, preparación y materialización real, activación provisional, rollback a A y reactivación confirmada de Angular. El operador confirma estado final sin transacción pendiente, HTTPS anónimo y autenticado, inventario/bytes, rutas, Gzip JS/CSS, navegador y aislamiento privado; no se aportaron logs finales desglosados ni identificadores exactos de las dos operaciones reales. CI 34 y 35 superadas; 339 pruebas de despliegue en 17 suites acreditadas por logs de Ubuntu CI 35. A0.5.C mantiene bloqueo público; no secretos de despliegue en Actions ni activación automática. A0.8 sigue 3/5; A0 sigue 6/9; D.1–4 cerradas (4/6), D.5 en curso. Siguiente D.5.5 — revisar transferencia desde runner y controles de aprobación.

Candidato activo commit `cdf0ccc86436e5f42426c15cf9546f7f4da2e7a5`, run 50558050524/1, artifact 17338056701, manifest `16a06938f382bac585dabe441a4a693770d808798d1f346ca21a37b0235d6fa9`, archive `ba7c57e2606f8c933d2900f319f0110615c0aa5807a9577ab980e81e538a7fb3`. Código último `3cdf3eb46332c1fe563e68d448626e612cec976f`. Ver [registro A0](implementation/milestones/a0.md) y [operación Plesk](../deploy/plesk/README.md). Consultar estado mixto antes de cualquier intervención; no sustituir candidato por HEAD, repetir trabajo completado, eliminar evidencia ni levantar restricciones. Windows PowerShell multilínea usar & { ... }, variables dentro del bloque y comprobar LASTEXITCODE; Python Windows python, curl.exe y npm.cmd; suites administrativas fcntl en Ubuntu CI. SSH root rutas absolutas y variables por bloque.

**Checkpoint de implementación A0.8.D.4 — 20/12/2026.**

A0.8.D.4 completada técnicamente el 20/12/2026: preparación privada y revalidación de releases, activación con journal y confirmación explícita, recuperación/rollback, pool de bundles versionados y retención planificada. El operador confirma 117 pruebas unitarias (23 preparación, 19 activación, 22 recuperación, 16 bundles, 16 retención, 8 fixtures y 13 HTTP), 750 comprobaciones HTTP sobre fixtures sintéticos (120 + 126 + 4 × 126), regresión SSH 8/8 y retención sin candidatos elegibles. Operaciones 1 A confirmada, 2 B confirmada, 3 A revertida a B, 4 A confirmada; A activa, sin transacción pendiente, siete bundles retenidos, tres releases sintéticas conservadas y directorio public original preservado. Basic Auth, noindex/no-store y A0.5.C siguen activos. Sin artefacto Angular desplegado, sin procedencia CI verificada ni autorización de publicación, sin secretos en GitHub. A0.8 sigue 3/5; A0 sigue 6/9; D.1–4 completadas (4/6 de D). Siguiente A0.8.D.5 — Integración con GitHub Actions.

Ver detalle, hashes, estado y procedimiento en [registro A0](implementation/milestones/a0.md) y [operación Plesk](../deploy/plesk/README.md). Mantener fixtures y evidencia; después de reconectar SSH redefinir variables y consultar --status antes de actuar. D.5 no autoriza publicación ni activar un artefacto real.

**Checkpoint de implementación A0.8.D.3 — 19/12/2026.**

A0.8.D.3 completada técnicamente el 19/12/2026: protocolo binario acotado, receptor SSH `upload-v1`, emisor con host verificado, importación administrativa con SHA-256 independientes y cuarentena privada. Usuario confirma 23 pruebas de transporte, 21 de recepción, 16 del emisor, 19 de cuarentena y 13 vectores negativos locales/13 por SSH real; regresión SSH 8/8. Recepción sintética positiva y duplicado rechazado; paquete y recibo íntegros tras pruebas, incoming/public/releases vacíos, HTTP anónimo 401. Sin artefacto Angular desplegado, sin procedencia CI verificada ni autorización de publicación, sin secretos en GitHub. A0.8 sigue 3/5; A0 sigue 6/9; D.1–3 completadas (3/6 de D). Siguiente A0.8.D.4 — Activación, rollback y retención; A0.5.C mantiene bloqueo público.

Ver detalle de scripts, fixture, permisos y pruebas en [registro A0](implementation/milestones/a0.md). No limpiar la cuarentena ni activar nada sin el siguiente procedimiento.

**Checkpoint de implementación A0.8.D.2 — 19/12/2026.**

A0.8.D.2 completada el 19/12/2026: usuario de sistema exclusivo `void-deploy` (UID 986, GID 983, sin grupos adicionales, contraseña bloqueada), home y authorized_keys administrados por root, entrada SSH forzada limitada a `probe`; spool root:void-deploy 0710 e incoming void-deploy:void-deploy 0700. 30/30 permisos, 3/3 pruebas locales, configuración SSH global/root/osumi sin diferencias en los contextos comprobados, 14/14 restricciones efectivas y recarga correcta. Clave ED25519 dedicada instalada con restrict y command; clave privada fuera de Git, sin passphrase para futura automatización, todavía no en GitHub. Host ED25519 verificado desde sesión administrativa de confianza y known_hosts local; TCP 22 a void.osumi.es confirmado; 8/8 pruebas SSH Windows (incluida denegación SFTP con 126 y stderr vacío admisible). Sin recepción real, activación ni publicación; A0.5.C mantiene bloqueo público. A0.8 sigue 3/5; A0 sigue 6/9. Siguiente A0.8.D.3.

**Checkpoint de implementación A0.8.D.1 — 19/12/2026.**

A0.8.D.1 completada el 19/12/2026: estructura de releases independiente, recepción en `/var/spool/void-preview-deploy/incoming` y estado administrativo en `/var/lib/void-preview-deploy/`, todos en ZFS (dispositivo 78). Prueba sintética A→B→A mediante enlace simbólico root y sustitución atómica: 32/32; permisos efectivos nginx/osumi: 24/24. `public/` restaurado vacío (osumi:psaserv 750), directorios permanentes creados sin release; HTTPS externo 401 con Basic Auth, no-store, noindex y cabeceras de seguridad. No credencial automatizada, activador real, artefacto Angular desplegado ni autorización de publicación. A0.8 sigue 3/5; A0 sigue 6/9. Siguiente A0.8.D.2; mantener gate legal A0.5.C.

**Checkpoint de implementación A0.8.C — 19/12/2026.**

A0.8.C completada técnicamente el 19/12/2026: alojamiento Nginx sin proxy/PHP, TLS 1.2/1.3 verificado y TLS 1.0/1.1 rechazado, autenticación Basic temporal, routing y 404 reales, MIME, HSTS 6 meses sin includeSubDomains, CSP efectiva, no-store/noindex y Gzip selectivo. Usuario confirma 102 pruebas de routing, 5 grupos de compresión, 111 resultados de validación consolidada y retirada de los 17 archivos sintéticos fuera de public/. [CI](https://github.com/igorosabel/Void/actions/runs/50406523754) del commit `96b1cb02dc48e1cea6d7bf84b8f13ab9c5256beb` superada: 107 E2E de desarrollo (3 omitidas), 110 de artefacto con CSP, 18 Vitest, 18 legales, 16 de paquete y 14 de publicación; 176 casos distintos, 283 ejecuciones superadas, audit 0. Configuración y herramientas consolidadas en `891fd7e32b4f17eeca597b8191d4ffb6f47791b9`; [CI de consolidación](https://github.com/igorosabel/Void/actions/runs/50409130734) superada. Sin artefacto real desplegado, sin autorización de publicación ni baseline de release. A0.8 3/5; A0 6/9, siete con trabajo técnico terminado. Siguiente A0.8.D — Despliegue automatizado, permisos, secretos y rollback; preservar acceso restringido y gate legal. Ver [registro A0](implementation/milestones/a0.md).

**Checkpoint de implementación A0.8.B — 17/12/2026.**

A0.8.B completada técnicamente el 17/12/2026: paquete candidato reproducible (ZIP y manifiesto SHA-256), historial legal contrastado con Git y gate de publicación separado. [CI 6](https://github.com/igorosabel/Void/actions/runs/50174701787), commit `b4b82ab4347f3cf8465164882e51234fe8655017`: ambos jobs OK, 0 vulnerabilidades npm, 18 Vitest, 18 Python legales, 16 de paquete, 14 de publicación y 107 E2E por modalidad (173 casos distintos, 280 ejecuciones). Candidato limpio de 71 archivos (6.161.365 B), SHA-256 ZIP `3f35f6247116fc47109f8b257e492e4ea1f46593ef77a4d3881152915b76514f`; retención 30 días. Gate real bloqueado por cero ediciones legales publicadas; éxito positivo sólo en fixtures sintéticos. Sin despliegue, autorización, baseline de release confiable ni protección de rama acreditados. A0.8 2/5; A0 6/9, siete con trabajo técnico terminado. Siguiente A0.8.C — Plesk, HTTPS, cabeceras, rutas y caché; preparar entorno restringido, sin publicación. Ver [registro A0](implementation/milestones/a0.md).

**Checkpoint de implementación A0.8.A — 17/12/2026.**

A0.8.A completada el 17/12/2026: CI verificada en GitHub Actions [ejecución 2](https://github.com/igorosabel/Void/actions/runs/50163739805), commit `4d18ca2463d5f9afa5e49ce52bce5daffcab0eb2`. Jobs Windows (regeneración gráfica exacta) y Ubuntu 24.04 (validación completa) superados; npm audit 0 vulnerabilidades, 18 Vitest, 18 Python legales y 107 E2E en cada modalidad, 250 ejecuciones/143 casos distintos. Informes E2E separados, retención 14 días. Sin despliegue, gate de publicación, rama protegida ni validación HTTP real acreditados. A0.8 1/5; A0 6/9, siete con trabajo técnico terminado. Siguiente A0.8.B: empaquetado y manifiesto de candidato sin despliegue. A0.5.C sigue bloqueando publicación. Ver [registro A0](implementation/milestones/a0.md).

**Checkpoint de implementación A0.7.E — 17/12/2026.**

A0.7.E completada técnicamente el 17/12/2026: usuario confirma regresión y prueba manual en navegador satisfactorias. Lighthouse local móvil/escritorio: rendimiento 100/100, LCP 1.433,007/530,017 ms, TBT 34,5/0 ms, CLS 0/0; todos los objetivos OK. No se aportaron logs desglosados de la última regresión, audit, gate legal ni checklist específico de zoom; no acreditar verificaciones independientes ni entorno desplegado. Batería prevista: 18 Vitest, 107 E2E (mismos casos en desarrollo y artefacto), 18 Python legales; 143 pruebas distintas. A0.7 5/5, A0 6/9 íntegramente cerradas, siete con trabajo técnico terminado. Siguiente A0.8.A: CI sin despliegue. A0.5.C sigue bloqueando publicación. Ver [registro A0](implementation/milestones/a0.md).

**Checkpoint de implementación A0.7.D — 17/12/2026.**

A0.7.D completada técnicamente: 107 E2E Chromium sobre artefacto (log de 107/107 en 1,5 min anterior a la corrección final; usuario confirma nueva validación íntegra), inventario cerrado, integridad de recursos, precargas, HTTP local GET/HEAD, privacidad y aislamiento público. `python scripts/validate-preview.py` compila y ejecuta inventario, bundles, SEO/HTTP y toda la suite E2E; comprobación separada de `npm run validate`. Estadísticas `browser-stats.json` y licencias de terceros fuera de `browser/`; no se publican. 18 Vitest y 18 Python legales previamente validadas, 143 pruebas distintas previstas. Sin nueva dependencia, cambio funcional ni despliegue. Siguiente A0.7.E; revisión jurídica A0.5.C mantiene bloqueo publicación. Commits de código verificados `933aa941a07cea03d0c51f7fdca4749857d9664b` y `8bdb8879504380a94e169813b2c5a2c47b8655bf`. Ver [ficha A0](implementation/milestones/a0.md) para detalle y limitaciones. En E no iniciar CI/CD todavía; revisar regresión conjunta, evidencia y zoom manual si falta. A0.8–9 conservan CSP/TLS, Plesk, gate legal, publicación y pruebas desplegadas pendientes. Diseño GDD/TDD intacto, A0 5/9; A0.7 4/5.

**Checkpoint de implementación A0.7.C — 17/12/2026 (histórico).**

A0.7.C completada: Lighthouse 13.8.0 (dev, pin exacto y lock) sobre artefacto estático, precarga local de Inter/Orbitron y del logo sólo en index.html de landing (app-shell.html para otras rutas), 14 variantes WebP adicionales sin cambiar los 41 derivados previos ni los 17 originales. Candidato final 100/100 en las seis ejecuciones; mediana 1.458/533 ms LCP, 34/0 ms TBT, CLS 0 y 743.445/978.110 B (móvil/escritorio). Auditoría automatizada posterior: 96/100, LCP 1.679/402 ms, TBT 187/0 ms, CLS 0, mismos bytes; todos los objetivos superados. Medición local Windows, no campo ni producción; Lighthouse informativo, sin gate CI por puntuación. Commits verificados `97c65161dcd68c3fcd40ebfc5702bddcd9631fa1` y `c616d5c15c2908792e0ba0dd9eae0617bbfbdab1`. Presupuesto inicial preview 350/500 KiB (actual 309.357 B), estilos componente 8/16 KiB, fuentes 60.168 B; 55 derivados 5.281.863 B. C01 desactivar transición inicial descartado, C02 precarga fuentes y C03 logo conservados en C04 con resoluciones 720/128, sin aumentar compresión; historial completo en [ficha A0](implementation/milestones/a0.md). Ejecutar `npm run build:preview` seguido de `python scripts/audit-preview-performance.py` con puerto 4300 libre. Usuario confirma commits subidos tras validación solicitada; sin logs detallados de npm audit/validate de última ronda. Suite prevista 18 Vitest, 94 E2E, 18 Python legales previas; sin nuevas pruebas distintas.

Siguiente A0.7.D: comprobar artefacto completo y ejecutar toda la suite E2E en modo VOID_E2E_ARTIFACT=1, rutas directas/404 y recursos, precargas, exclusión de API/WS, funcionalidades privadas y SW, cookies/storage y conexiones externas. Comprobar en A0.8 el routing específico del shell en Plesk, HTTPS/cabeceras, caché y rendimiento desplegado. A0.5.C conserva bloqueo publicación; después E, A0.8–9.

**Checkpoint de implementación A0.7.B — 16/12/2026.**

A0.7.B completada técnicamente el 16/12/2026. Commit de código verificado: `1bd6a66650356176ec385a3d9c63ff58687c2170`. Diez archivos modificados: Router y SCSS de movimiento reducido, package.json/lock y seis rutas E2E (helper, pruebas legales, teclado, auditoría pública, contraste de degradados y View Transitions). `@axe-core/playwright` 4.14.1 fijado en devDependencies, axe-core 4.14.1 transitiva dev; no actualización de dependencias de producción. El Router consulta `prefers-reduced-motion` en cada transición y llama a skipTransition; CSS global cancela animaciones de los pseudo-elementos bajo reduce. Se verifican cambio de preferencia en ejecución, foco/historial y ausencia simulada de API nativa. Tab/Shift+Tab recorren enlaces de landing en orden DOM a 320/1280 px, con foco visible y en viewport.

Auditorías automatizadas: helper AxeBuilder con tags wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa, JSON de violations e incomplete adjunto al informe Playwright y resumen/log de inconclusos. Sin excluir reglas ni elementos. Ocho auditorías de rutas (home, terms, privacy, 404) a 1280×720 y 320×568; seis adicionales reutilizando fixtures legales (documentos publicados, edición vigente e histórica de terms/privacy). Log de 92/92 E2E en la primera ronda (1,7 min); log posterior de 23/23 pruebas seleccionadas (37,6 s) con 14 auditorías, cero infracciones detectadas, 12 sin resultados inconclusos y dos con color-contrast/bgGradient: los mismos 15 elementos en home desktop/móvil (hero 5, Nul 6 y estado 4), no contraste real cero. Se revisó el SCSS y calculó contraste mínimo conservador de textos sobre los extremos más claros de los degradados actuales: hero 6,37:1, Nul 5,84:1, estado 6,37:1; no cambiar colores ni eliminar degradados. Dos E2E adicionales a 320/1280 px comprueban dos stops RGB opacos de los degradados actuales, luminancia relativa frente al máximo por canal, 15 elementos y umbral conservador 4,5:1 sin distinguir texto grande; guardas explícitas de undefined para noUncheckedIndexedAccess. No son analizador universal de fondos, ni se eliminan los resultados incomplete de axe.

Usuario confirma todas las pruebas superadas y cambios publicados tras la corrección TS (lint, tipos, contraste específico, validate y audit solicitados); no aportó logs desglosados de la última ronda ni confirmación separada del checklist manual de zoom 200 %. Conservar esa limitación y confirmar revisión manual si falta antes de aceptación A0.9. Batería prevista: 18 Vitest, 94 E2E (14 nuevas desde A0.7.A), 18 Python legales previamente validadas, total 130 pruebas de proyecto; las 14 auditorías axe no se suman aparte. No se acredita ejecución independiente, conformidad WCAG completa, validación con lector de pantalla, pruebas formales T13/T11, despliegue o release. A0.7 2/5; A0 5/9 íntegramente cerradas, seis técnicas, A0.5.C mantiene bloqueo publicación.

Siguiente A0.7.C: medir Lighthouse y presupuestos del artefacto preview, fuentes e imágenes; distinguir tamaños brutos, estimación de transferencia, mediciones locales y producción. Después D–E. Consultar [ficha A0](implementation/milestones/a0.md) y [pendientes](implementation/pending.md).

**Checkpoint de implementación A0.7.A — 16/12/2026.**

A0.7.A completada el 16/12/2026. Commit de código verificado: `96b3c53a3e0e62dcefa0a27cec61a303f765dcca`. Instalación limpia npm ci: 401 paquetes añadidos, 402 auditados; npm audit: 0 vulnerabilidades en la ejecución aportada. Aviso deprecación transitiva dts-resolver@3.0.0 y cuatro scripts de instalación bloqueados (@parcel/watcher, esbuild, lmdb, msgpackr-extract); lint, typecheck, 18 Vitest, build preview y 80 E2E Chromium superados según logs. No autorizar scripts ni forzar actualizaciones por estos avisos; conservar npm 12.2.3 y TS 6.0.3. Bundle inicial 309,06 kB bruto, 82,97 kB transferencia estimada (no medición Lighthouse). `npm audit --omit=dev` y la regresión posterior a la adopción se solicitaron; usuario confirma cambios subidos y continuidad, sin logs desglosados de esa segunda ronda.

Pillow 13.0.0 adoptada tras comparación aislada: 40/42 derivados idénticos en bytes; ICO y JPEG social difieren, un archivo con píxeles decodificados distintos, cero cambios de píxeles ICO/sin pérdida y de alfa. Aspecto aprobado por usuario; ambos --check del candidato superados antes de adopción. Baseline 12.3.0 en Windows: JPEG --check OK; ICO/manifiesto no reproducían bytes del baseline (zlib 1.3.1 frente a 1.3.1.zlib-ng). Nuevo total 4.859.106 B frente a 4.859.324 B (−218 B); 41 derivados landing 4.422.487 B, JPEG 436.619 B, ICO 7.615 B. 17 originales sin cambios, 40 WebP sin cambios; pin y constante 13.0.0, manifiestos y dos binarios, exactamente seis rutas modificadas en GitHub. Codecs actuales WebP 1.6.0, LittleCMS 2.19, zlib 1.3.1.zlib-ng, libjpeg 8.0/libjpeg-turbo 3.2.0. Identidad binaria entre plataformas condicionada a toolchain; no se acredita reproducción independiente en Debian. Sin nuevos tests, dependencias npm o cambios de diseño. 116 pruebas previstas (18 Vitest, 80 E2E, 18 Python legales previamente validadas); A0 5/9 completas, seis técnicas; A0.7 1/5. Sin resultados formales T13/T11, despliegue ni release.

Actualización de implementación 16/12/2026: [plugin-email-smtp v4.0.0](https://github.com/osumionline/plugin-email-smtp/releases/tag/v4.0.0), tag verificado `686ce26ad3d4d49b578aecb0bcefd99cb47ff552`. SMTP-S01–05 publicados: timeouts por operación (no deadline global), resultados/logs saneados y códigos estables, HTML/texto y alternativa, traducción/fallback, remitente explícito/configurado/general. PHP >=8.5, PHPMailer ^7.5, OFW ^9.12.1 en require-dev; compatibilidad PHP 8.5/8.6 declarada y OFW10 pendiente. Usuario confirma publicación en Packagist y smoke test correctos; 109 pruebas del plugin (95 unitarias, 14 integración) según registro de desarrollo independiente. No son pruebas de Void. Versión candidata ^4.0 para ApiVoid al integrar correo; revisar guía de migración, Composer/lock, configuración privada y entrega SMTP real autorizada antes de flujos reales. No instalada ni validada en ApiVoid; contacto Gmail pendiente, sin correo real en CI ni envío en A0.

Siguiente A0.7.B: contraste, teclado, foco, accesibilidad y reduced motion incluidas View Transitions. A0.5.C mantiene bloqueo publicación. Consultar [ficha A0](implementation/milestones/a0.md) y [pendientes](implementation/pending.md).

**Checkpoint de implementación A0.6.D — 15/12/2026.**

Commit de código verificado: `22e81dcd1cbacbc757734520e85c3221c129345d`.
A0.6 completada (A–D). Validador SEO Python stdlib y servidor local
127.0.0.1, puerto 4300 por defecto, sobre dist/void-preview/browser
previamente compilado. Comprueba HTML inicial y traducciones, 16
etiquetas sociales, robots/sitemap, copia de recursos y hash/tamaño
JPEG; no escribe. VOID_E2E_ARTIFACT=1 activa el servidor estático
para Playwright; modo habitual sin cambios. Usuario confirma todas
las pruebas solicitadas: 18 Vitest, 80 E2E previstas, 12 ejecuciones
adicionales de SEO en artefacto (no pruebas nuevas) y 18 Python legales
previamente validadas. Sin logs detallados ni ejecución independiente.
A0: 5/9 íntegramente cerradas, seis con trabajo técnico terminado.
Siguiente A0.7.A: instalación limpia, audit y revisión aislada de Pillow
13; B accesibilidad/reduced motion; C rendimiento; D validación integral
del artefacto; E regresiones. Después A0.8 CI, artefacto, Plesk, CD y
validación/autorización; A0.9 aceptación y release. Subdivisión operativa
según propuesta del repaso anterior, sin ampliar alcance aprobado.
A0.5.C sigue bloqueando publicación. No iniciar backend ni juego;
no afirmar indexación, cabeceras de producción, release ni despliegue.
Consultar [ficha A0](implementation/milestones/a0.md) y
[pendientes](implementation/pending.md). Preservar checkpoints previos.

**Checkpoint de implementación A0.6.C — 15/12/2026.**

Commit de código verificado: `0495b538ca22370f031f00457df03fc781fdc30d`.
Robots público permite rastreo y referencia sitemap; sitemap con única
URL https://void.osumi.es/, sin rutas legales ni anclas. Angular mantiene
noindex, follow en legales/versiones/desconocidas, index, follow en home.
Tres E2E nuevas, 18 Vitest y 80 E2E previstas confirmadas por usuario,
18 Python legales anteriores sin cambios (116 pruebas de proyecto).
Sin logs separados del artefacto o ejecución independiente. A0.6 3/4;
siguiente D integración y coherencia de metadatos/recursos compilados.
A0.7 artefacto, rendimiento, accesibilidad y reduced motion, Pillow 13
aislado y audit/instalación limpia pendientes; A0.8 cabeceras HTTP,
404, acceso restringido a entornos privados y previsualización real.
Robots no sustituye autorización ni garantiza exclusión del índice.
A0 sigue 4/9 íntegramente cerradas y cinco técnicas; no publicar antes
de cerrar A0.5.C. Sin release ni despliegue. Consultar [ficha A0](implementation/milestones/a0.md)
y [pendientes](implementation/pending.md). Preservar checkpoints previos.

**Checkpoint de implementación A0.6.B — 15/12/2026.**

Commit de código verificado: `e6662d5bdf2c1685b37aabc467c2a395a73b97f7`.
Imagen social JPEG 1200×630, 436704 bytes (426,47 KiB), calidad 90,
seis civilizaciones jugables y logotipo oficial, sin nuevo arte original.
`public/assets/social/void-universe-1200x630.jpg`, manifiesto y generador
independientes del árbol landing. Pillow 12.3.0, libjpeg 8.0,
libjpeg-turbo 3.1.4.1, WebP 1.6.0, LittleCMS 2.19; intento inicial con
Pillow 13.0.0 rechazado, resuelto reinstalando la versión fijada.
Evaluar actualización aislada de Pillow en A0.7 y verificar ambos
manifiestos antes de cambiar pin. OG (11 etiquetas) y Twitter Cards (5)
en HTML inicial y actualización mediante PublicSeoStrategy; URL absoluta,
alt traducido; og:url ausente tras Angular en versiones explícitas y
rutas desconocidas. Sin JS, la SPA entrega tarjeta genérica de landing.
Cuatro E2E nuevas, 18 Vitest y 77 E2E previstos confirmados por usuario;
18 Python legales anteriores sin cambios (113 pruebas de proyecto).
Sin logs separados de generadores, instalación limpia o audit; no
certificar ausencia de vulnerabilidades ni previsualización desplegada.
Siguiente A0.6.C: robots, sitemap e indexación; D integración.
A0.7 artefacto, rendimiento, a11y y View Transitions/movimiento reducido;
A0.8 control HTTP y despliegue. A0 sigue 4/9 íntegramente cerradas y cinco
técnicas; A0.5.C mantiene bloqueo jurídico de publicación. Sin release
ni despliegue. Consultar [ficha A0](implementation/milestones/a0.md) y
[pendientes](implementation/pending.md). Preservar checkpoints previos.

**Checkpoint de implementación A0.6.A — 15/12/2026.**

Commit SEO verificado: `881d110d07212d179b15d56fc7c1b6787acf28b6`.
Commits adicionales: `c8a778c49e139e851785742eda7855323f3bb7bb` (View Transitions) y
`84ca3b576ff6dfc99d8865c2fd54582a41f8d83a` (dependencias; checkpoint de código vigente).
PublicSeoStrategy centraliza Title/Meta, claves traducibles por ruta,
canonical home sin query/fragmento y legal sin version; sin canonical
para versiones explícitas/desconocidas, noindex follow para legal y
error. HTML inicial título/descripción ES, sin robots/canonical estáticos;
no SSR. 18 Vitest y 73 E2E previstos confirmados por el usuario para SEO;
18 Python sin cambios, previamente validadas (109 pruebas del proyecto).
Node 26.15.0, npm 12.2.3, Angular 22.3.3, CLI 22.3.1, TS 6.0.3
(peer compiler-cli >=6.0 <6.1), typescript-eslint 8.76.0. Lockfile
598 → 563 entradas; sin informe audit ni ejecución separada confirmada
tras los cambios adicionales. Verificar npm ci/audit/validate; no forzar
TS 7. View Transitions: adaptar/verificar movimiento reducido en A0.7.
Siguiente A0.6.B: imagen social de arte existente, OG y Twitter Cards
incluidos en HTML inicial; A0.6.C robots/sitemap, D integración.
A0 sigue 4/9 íntegramente cerradas; cinco técnicas. Cierre jurídico C
obligatorio antes de publicación, sin release ni despliegue. Mantener
preview autónomo. Consultar [ficha A0](implementation/milestones/a0.md)
y [pendientes](implementation/pending.md). Preservar checkpoints previos.

**Checkpoint técnico A0.5.D — 15/12/2026.**

Commit de código verificado: `c951e30affcdd03ac9685a9cdfdbc935309d4a76`.
A0.5.A, B y D completadas; C preparación editorial terminada, cierre
jurídico pendiente. Historial legal por puntero explícito, vigente primero,
resto por publicación descendente y desempate por identificador. Foco en
h1 al cambiar query param, navegación semántica y verificación individual
SHA-256; switchMap cancela la suscripción anterior. 18 Vitest, 68 E2E y
18 Python previstas (104 pruebas), usuario confirma todos los tests;
sin logs finales ni resultado separado de las 45 repeticiones solicitadas
ni del gate negativo. No se exportan borradores ni fixtures. A0 sigue 4/9
tareas completamente cerradas; cinco con trabajo técnico terminado.
Siguiente A0.6: SEO, metadatos, imagen social, canonical, robots y sitemap.
Antes de publicar resolver C (titular, contacto, proveedores, tratamiento,
revisión y autorización), comprobar artefacto A0.7 y gate A0.8. No iniciar
backend ni aceptación del juego. En Windows usar python, en Debian python3.
Consultar [ficha A0](implementation/milestones/a0.md) y
[pendientes](implementation/pending.md). Los checkpoints anteriores se
conservan como antecedentes.

**Checkpoint editorial A0.5.C — 15/12/2026.**

Commit editorial verificado: `bea6e3ae4c02fc54287eb006c21e49f20a20be28`.
A0.5.A–B completadas; preparación editorial C terminada, cierre legal
pendiente. Dos borradores 1.0/es redactados: 10 secciones términos,
14 privacidad, fechas null, sin ediciones exportadas. JSON y bloques
revisados en GitHub; sin cambios Angular/generador ni nueva ejecución
confirmada de pruebas. Última evidencia previa: 18 Python, 18 Vitest,
62 E2E. Contacto, titular/responsable, proveedor y tratamiento real
(incluidos logs/correo/copia), bases y retención, licencias y revisión
jurídica pendientes; no inventar datos ni publicar sin autorización.
Sin banner de cookies condicionado a comprobaciones A0.7–8.
Siguiente tarea técnica A0.5.D: listado histórico y validación conjunta
con fixtures aisladas. A0 sigue 4/9, sin release ni despliegue.
Consultar [ficha A0](implementation/milestones/a0.md),
[fuente editorial](legal/README.md) y [pendientes](implementation/pending.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.5.B — 15/12/2026.**

Commit de código verificado: `0ce7c45b94e74c0f4add6910832efef19ecc6d6d`.
A0.5.A–B completadas, A0 sigue 4/9. Visor LegalPage para /terms y
/privacy con manifest esquema 1, versión explícita y ES, ArrayBuffer,
longitud/SHA-256 con Web Crypto, validación de identidad y bloques seguros.
Cinco estados, metadatos de edición y aviso histórico, sin fallback
silencioso; LegalPlaceholder eliminado, TS/HTML/SCSS independientes.
18 Vitest y 62 E2E superadas según confirmación del usuario tras corregir
aserción redundante detectada por lint; 18 Python sin cambios y previamente
validadas (98 pruebas del proyecto). Sin logs finales detallados ni nueva
confirmación separada Python/visual. Dos borradores 1.0/es y manifiesto
sin ediciones. Siguiente A0.5.C: contenido de la landing, contacto real,
revisión legal aplicable y autorización expresa antes de exportar. A0.5.D
históricos y validación conjunta. No publicar sin requisitos legales;
A0.7 auditoría/artefacto y A0.8 gate CI e historia frente a release.
No iniciar aceptación del juego, API, cuentas ni SMTP. Consultar
[ficha A0](implementation/milestones/a0.md), [fuente editorial](legal/README.md)
y [T15.4](technical/implementation/04-legal-terms.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.5.A — 15/12/2026.**

Commit de código verificado: `9314dab02c99dfc6dbc1c39584464da150eae6ac`.
A0.5.A completada, A0 sigue 4/9. Fuente editorial `docs/legal`, dos
borradores 1.0/es sin contenido ni fechas, catálogo y manifiesto sin
ediciones, esquema seguro paragraph/list, SHA-256 de bytes y LF/UTF-8.
Generador Python con historia protegida localmente, --check y gate
--require-published; 18 Python, 11 Vitest y 53 E2E superadas según
confirmación del usuario, sin logs detallados. Sin cambios Angular ni
ediciones publicadas. Siguiente A0.5.B: consumidor Angular, comprobación
de integridad, estados de interfaz y sustitución de LegalPlaceholder.
A0.5.C contenido/contacto, A0.5.D históricos y validación conjunta.
Contacto real, revisión legal y ediciones vigentes pendientes; gate CI
y comparación de historia con última release en A0.8. No iniciar
aceptación del juego ni backend. Consultar [fuente editorial](legal/README.md),
[ficha A0](implementation/milestones/a0.md) y [T15.4](technical/implementation/04-legal-terms.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.4.F — 15/12/2026.**

Commit de código verificado: `5c8ffb139bba7524de4068dae429e5944c098ba1`.
A0.1–4 completadas (4/9); A0.4 cerrada, siete secciones integradas y
6/6 subtareas. Cabecera con ocho enlaces visibles, 2/4/flex según
anchura, activo por URL/fragmento; foco de secciones mediante Scroll
y restauración del historial a cargo de Angular. Copy R01.7 y arte
oficial conservados. Suite final prevista de 11 Vitest y 53 E2E
superada según confirmación del usuario. Primer intento E2E 52/53:
WebSocket de desarrollo; resuelto en configuración Playwright con
--live-reload=false --hmr=false, sin relajar la aserción. Pruebas
1x/2x y recorrido autónomo confirmados; sin logs finales detallados
ni resultado separado de las repeticiones adicionales solicitadas.
Siguiente A0.5: páginas legales y contacto, T15.4, sustituir placeholder,
versionado estático y revisión aplicable; contacto real aún pendiente.
Mantener preview autónomo, sin publicación hasta requisitos legales,
y convenciones TS/HTML/SCSS. A0.6 SEO, A0.7 auditoría y artefacto,
A0.8–9 CI/publicación/aceptación. Sin release, despliegue, nueva evidencia
formal T13 o puertas T11. Consultar [ficha A0](implementation/milestones/a0.md)
y [T15.4](technical/implementation/04-legal-terms.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.4.E — 15/12/2026.**

Commit de código verificado: `b647b4b4d46e353937d3d546321a8c32d5a3824d`.
A0.4.A–E completadas: siete secciones implementadas con copy R01.7,
arte oficial WebP y componentes TS/HTML/SCSS independientes. Ecosistema
con siete repositorios públicos comprobados, cuatro proyectos y tres
herramientas; tres rutas candidatas de futuras bibliotecas omitidas por 404. Cierre informativo y CTA a GitHub, sin porcentajes ni fechas.
Anclas de las seis secciones posteriores al Hero y regresiones comprobadas.
Suite prevista de 11 Vitest y 46 E2E superada según confirmación del
usuario; revisión visual confirmada, sin logs detallados. A0.4 7/7
secciones, integración pendiente; A0 sigue 3/9, sin release ni despliegue.
Siguiente A0.4.F: integración, navegación móvil definitiva, foco de
fragmentos, historial, estado activo y validación conjunta. A0.5 legal y
contacto después; A0.7 accesibilidad integral, rendimiento y artefacto.
Mantener preview autónomo, convenciones y pendientes T13/T11.
Consultar [ficha A0](implementation/milestones/a0.md) y
[copy R01.7](consolidation/09-landing-copy.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.4.D — 15/12/2026.**

Commit de código verificado: `515fb78faf22bfe0707fe20b1102c4be0f151d92`.
A0.4.A–D completadas: Hero, Historia, Pilares, seis civilizaciones y
amenaza Nul separada, no jugable. Copy R01.7, componentes TS/HTML/SCSS,
arte oficial WebP responsive y lazy, ruta `_nul`, composición Nul 60/40
escritorio y vertical en móvil. Anclas Historia, Pilares, Civilizaciones
y Nul comprobadas. Suite prevista de 9 Vitest y 42 E2E superada según
confirmación del usuario; revisión visual confirmada. Selección Nul
960/96w en Chromium 1280×720 DPR 1, 150830 bytes según manifiesto;
sin logs detallados ni medición HTTP. A0.4 5/7; A0 3/9, sin release
ni despliegue. Siguiente A0.4.E: ecosistema técnico y estado, copy R01.7,
enlaces verificados y sin fechas ni funcionalidades ficticias. Después
A0.4.F integración, A0.5 legal/contacto. Mantener preview autónomo,
convenciones, pendientes T13/T11, accesibilidad integral y rendimiento.
Consultar [ficha A0](implementation/milestones/a0.md) y
[copy R01.7](consolidation/09-landing-copy.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.4.C — 15/12/2026.**

Commit de código verificado: `1d6ad1484385ed29ef766faf94b785891ed61d84`.
A0.4.A–C completadas: Hero, Historia, Pilares y seis civilizaciones
jugables con copy R01.7, componentes TS/HTML/SCSS, tarjetas 3/2/1,
arte oficial WebP responsive y lazy. Anclas Historia, Pilares y
Civilizaciones comprobadas. Suite prevista de 8 Vitest y 38 E2E
superada según confirmación del usuario, incluida selección 480/96w
para doce imágenes a 1280×720 DPR 1; revisión visual confirmada.
Sin logs detallados ni medición real de transferencia. A0.4 4/7;
A0 3/9, sin release ni despliegue. Siguiente A0.4.D: amenaza Nul,
sección propia no jugable, rutas `_nul`, copy aprobado y arte oficial.
Ecosistema/estado en A0.4.E, integración en A0.4.F, legal en A0.5.
Mantener preview autónomo y convenciones; accesibilidad integral,
rendimiento y artefacto estático pendientes.
Consultar [ficha A0](implementation/milestones/a0.md) y
[copy R01.7](consolidation/09-landing-copy.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.4.B — 15/12/2026.**

Commit de código verificado: `b461c9b97aa9b156341376f390e600974462d8b5`.
A0.4.A–B completadas: Hero, Historia y cuatro pilares con textos R01.7,
componentes TS/HTML/SCSS, iconos SVG decorativos y tarjetas 4/2/1.
Anclas Historia y Pilares verificadas en la suite confirmada; 7 Vitest
y 34 E2E previstas superadas según confirmación del usuario, que
también ha revisado el resultado en navegador. Sin logs detallados.
A0.4 tiene 3/7 secciones; A0 sigue 3/9, sin release ni despliegue.
Siguiente A0.4.C: seis civilizaciones jugables con imágenes y emblemas
WebP oficiales, copy aprobado, composición 3/2/1 y ancla civilizations.
Mantener originales, rutas `_nul`, convenciones TS/HTML/SCSS y preview
autónomo; Nul en A0.4.D, ecosistema y estado en A0.4.E, integración en
A0.4.F, legal en A0.5. Accesibilidad integral y artefacto pendientes.
Consultar [ficha A0](implementation/milestones/a0.md) y
[copy R01.7](consolidation/09-landing-copy.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.4.A — 15/12/2026.**

Commit de código verificado: `07b4aea4c3a203a20fe4e0c0ae7c5a47f8ca9b61`.
A0.4.A completada: Hero e Historia independientes TS/HTML/SCSS, copy ES
aprobado, logo responsive, h1 textual, estado Próximamente informativo,
CTA y enlace real a GitHub, anclas hero/history y navegación a Historia
incluso desde Terms. Home compone las secciones. Suite prevista de
6 Vitest y 31 E2E superada según confirmación del usuario; revisión visual
en navegador confirmada, sin logs detallados. A0 permanece en 3/9.
Siguiente A0.4.B: cuatro pilares, copy R01.7 y composición 4/2/1,
antes de civilizaciones, Nul, ecosistema/estado e integración conjunta.
Mantener convenciones TS/HTML/SCSS, `_nul` en rutas, preview autónomo,
contacto y legal definitivos en A0.5, accesibilidad integral y artefacto
en A0.7/A0.8. Sin release ni despliegue. Los checkpoints anteriores
se conservan como antecedentes.

**Checkpoint de implementación A0.3.C — 15/12/2026.**

Commit de código verificado: `6cf2980913e8b06f5eb9b48085ec7eacde9ba4bb`.
A0.3 completada: layout público, i18n ES, navegación, salto al contenido,
foco entre páginas mediante RouterOutlet/afterNextRender, responsive en
8 viewports y convención TS/HTML/SCSS aplicada también a App y NotFound.
LegalPlaceholder es la única excepción temporal hasta A0.5. Inicialmente
26/27 E2E superadas; el test de salto al contenido se corrigió esperando
que el enlace esté en DOM antes de Tab. Suite final de 5 Vitest y 27 E2E,
validación conjunta y revisión en navegador confirmadas por el usuario;
sin logs finales detallados. A0 3/9, sin release ni despliegue.
Siguiente A0.4: siete secciones, copy y arte oficiales, anclas reales y
navegación asociada. Consultar [ficha A0](implementation/milestones/a0.md),
[copy R01.7](consolidation/09-landing-copy.md),
[plan A0](technical/implementation/03-a0-landing.md) y
[convenciones](implementation/README.md). No reabrir diseño, introducir
juego ni adelantar A0.5. Mantener el preview autónomo y los pendientes
T13/T11, de publicación y de accesibilidad integral.
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.3.B — 15/12/2026.**

Commit de código verificado: `55c0cfa6cdedb335fd23959fca5705689f6260dd`.
A0.3.B completada: cabecera y pie standalone compartidos, logo responsive,
Inicio/GitHub, enlaces legales provisionales, idioma informativo y layout
flexible con un único main. Traducciones ES locales. Suite prevista de
5 Vitest y 16 E2E superada según confirmación del usuario, que también
ha revisado la aplicación en navegador. Sin logs detallados.
Nueva convención expresa: todos los componentes Angular propios tendrán
archivos TS, HTML y SCSS separados, incluso con SCSS vacío; no utilizar
plantillas ni estilos inline. Aplicar a Void, VoidAdmin, Void UI y otras
bibliotecas Angular propias. Adaptar App/NotFound al trabajar en ellos;
LegalPlaceholder se sustituirá en A0.5. Consultar las
[convenciones](implementation/README.md#archivos-de-componentes-angular).
Siguiente A0.3.C: responsive, teclado, foco, salto al contenido, historial
y cierre. Anclas reales y siete secciones en A0.4. Sin release ni despliegue;
A0 permanece en 2/9. No iniciar backend, servicios del juego ni legal final.
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.3.A — 15/12/2026.**

Commit de código verificado: `6b555c068bc20ca18250a0946c1f6f2dbbf58cb8`.
A0.3.A completada: raíz con router-outlet, layout público, páginas lazy,
Home provisional, términos/privacidad provisionales y página desconocida.
ngx-translate 18.1.0: carga HTTP de `/i18n/es/public.json` y espera de
idioma inicial/respaldo ES antes del bootstrap. Rutas comprobadas en
navegador por el usuario. Suite prevista de 5 Vitest y 13 E2E confirmada
mediante el cierre tras `npm run validate`; sin logs de tiempos/tamaños.
A0.2: ilustraciones y emblemas inspeccionados en explorador de archivos,
no integrados todavía en la landing. A0 sigue 2/9. Sin release ni despliegue.
Siguiente A0.3.B: cabecera, navegación y pie de página, antes de A0.3.C
(integración y accesibilidad). No adelantar contenido de A0.4 ni legal A0.5.
Consultar [ficha A0](implementation/milestones/a0.md),
[registro](implementation/README.md) y [pendientes](implementation/pending.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.2.C — 15/12/2026.**

Commit de código verificado: `eeda7b45a9982ffb16d10cb89d638d42200b4072`.
A0.2 completada: fundamentos SCSS, tipografías locales, 41 derivados,
logo responsive y favicon integrados. Rutas `_nul` compatibles con Windows
(y Linux); conservar esta convención. Playwright en Debian falló por
`libnspr4.so` ausente; en Windows se corrigió la prueba de movimiento
reducido normalizando ms/s. Validación final Windows 3 Vitest y 9 E2E y
revisión visual confirmadas por el usuario al cerrar. No se afirma una
repetición exitosa en Debian. Sin release ni despliegue. A0 2/9.
Siguiente A0.3: estructura, navegación e i18n ES local; no implementar
contenido de secciones ni legal todavía. Consultar [ficha A0](implementation/milestones/a0.md),
[registro](implementation/README.md) y [pendientes](implementation/pending.md).
Los checkpoints anteriores se conservan como antecedentes.

**Checkpoint de implementación A0.2.B — 15/12/2026.**

Commit de código verificado: `d25659ce6d4a5dd5ec1f78dc6f74f5567b71c7cb`.
Derivados oficiales generados en Debian: 17 originales (23.260.760 bytes),
40 WebP y un ICO (4.422.620 bytes en total; reducción 80,99 %).
Generador, requisitos y manifiesto en `scripts/`; imágenes en `public/`.
Rutas/tamaños del manifiesto contrastados con GitHub; ningún original
modificado. A0.2.B implementada, en validación: fallo Playwright comunicado
sin diagnóstico; revisión visual, salida --check y validación conjunta
pendientes. Siguiente A0.2.C: integración y cierre sólo tras resolver
las comprobaciones. A0 permanece en 1/9; sin release ni despliegue.
Consultar [ficha A0](implementation/milestones/a0.md) y [pendientes](implementation/pending.md).
Los checkpoints siguientes se conservan como antecedentes de implementación.

**Checkpoint de implementación A0.2.A — 14/12/2026.**

Commit de código verificado: `d433372eb1ae1bce5a8f3f98d81caa7b4a5ea63b`.
Fundamentos visuales SCSS y accesibilidad básica implementados;
16 colores contrastados con el catálogo, tipografías WOFF2 locales
Inter 5.3.2 y Orbitron 5.3.1, copia de licencias configurada en Angular.
Validación conjunta y revisión visual confirmadas por el usuario.
A0.2.A completada; A0.2.B siguiente; A0 permanece en 1/9.
Sin release ni despliegue. Preservar todos los originales gráficos.

Nuevo acuerdo de trabajo: después de cada apartado validado y publicado,
el asistente revisa el código y entrega un script Python de actualización
documental con `--check`; el usuario lo ejecuta, revisa y publica.
Ver [registro de implementación](implementation/README.md) y [A0](implementation/milestones/a0.md).

El checkpoint A0.1 siguiente queda como antecedente de implementación.

**Checkpoint de implementación A0.1 — 14/12/2026.**

Void inicializado con Angular 22.3.3, CLI 22.3.1,
Node 26.15.0, npm 11.21.3 y TypeScript 6.0.3.
Configuración SCSS, ESLint, ngx-translate, Vitest y
Playwright. Perfil preview independiente.

Commit de código verificado:
`72315366f36098998831a91ac75fc3c7c7074e2f`.

A0.1 completada; siguiente A0.2.
Documentación, gráficos y scripts originales preservados.
Sin release ni despliegue.

Convenciones nuevas: alias @app/*, export default obligatorio
si el archivo exporta un único elemento; exportaciones
nombradas exclusivamente si exporta varios.

Consultar las [convenciones de desarrollo](implementation/README.md)
y la [ficha A0](implementation/milestones/a0.md) antes de continuar.

El checkpoint v0.52.0 siguiente se conserva como cierre
histórico del diseño, no como estado de implementación actual.

**Checkpoint de cierre del diseño v0.52.0 (14/12/2026):** GDD v0.33.4; T01–T15 cerrados como diseño (15/15, 100 %), T13, T14 y T15 12/12 (T14.9 delegado al proveedor); funcional 15/15, R01 9/9, fase C 388/388 (383 WebP + 5 PNG), revisión editorial de los 50 vestigios aprobada. Diseño cerrado, implementación nueva no iniciada. Siguiente A0.1 — inicialización Angular de Void. [Registro vivo](implementation/README.md) · [Roadmap](implementation/roadmap.md) · [Pendientes](implementation/pending.md) · [Ficha A0](implementation/milestones/a0.md).

**Inventario vigente tras T15.4:** 214 tablas, 2195 columnas, 379 REST (211 juego, 168 admin), 119 identificadores de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores; 18 sugerencias OFW, 5 WS (S01–04 publicadas, S05 aplazada), 5 SMTP publicadas en 4.0.0 (integración ApiVoid pendiente) y OLog: fallo de rotación reproducido en 9.12.1, corregido en 9.12.2 y revalidado en A1.1 (retención y FPM pendientes). 288 escenarios T13 diseñados, sin nueva asignación formal de resultados en su registro; 105 PERF, 22 amenazas SEC, 130 decisiones INF; cinco puertas T11: 0/5 verificadas.

Cinco proyectos principales (Void, ApiVoid, VoidAdmin, Void UI y Void Utils prevista), más bibliotecas auxiliares independientes. Código/documentación públicos; juego restringido hasta autorización expresa de lanzamiento. [Desarrollo público](technical/public-development.md) · [Cierre T14](technical/infrastructure/12-operational-validation-closure.md). Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación.

Bloque 05 cerrado conceptual y gráficamente (41/41, rutas verificadas en la revisión anterior). Bloque 06 cerrado conceptualmente y gráficamente: reglas y valores iniciales aprobados y 25/25 ilustraciones de recursos aprobadas y subidas según confirmación del usuario. Los 50 vestigios tienen reglas, reparto y revisión editorial aprobados en R01.8. El bloque 07 está cerrado conceptualmente. El bloque 08 también está cerrado conceptualmente. El **bloque 10 — NPC y misiones está cerrado en diseño conceptual y generación gráfica**: 18/18 láminas aprobadas, 108/108 retratos generados. En GitHub están los 108 retratos WebP individuales. Bloques 11 y 12 también cerrados conceptual y gráficamente. Bloque 13 cerrado conceptualmente en cinco partes, sin nuevo arte. Bloque 14 cerrado conceptualmente en cuatro partes, sin nuevo arte. Bloque 15 cerrado conceptualmente en seis partes; fases gráficas A, B y C cerradas. 388 recursos gráficos aprobados y publicados: 383 WebP (307 anteriores, 18 cabeceras y 58 componentes no bélicos) y cinco PNG de identidad corporativa. Cero recortes pendientes. La comprobación de 330 del 8 de diciembre que sigue es histórica. Árbol de `main` verificado el 8 de diciembre de 2026: `80af178aa16dd71f36e1030cf48ea7a772afcde4`. 330 recursos publicados (325 WebP y 5 PNG), con las 18 cabeceras y los cinco PNG de identidad en las rutas acordadas y tamaños no nulos. Sin lienzos gráficos pendientes. Comprobación de rutas, extensiones y tamaños; no se han inspeccionado los binarios remotos, dimensiones ni transparencia. El bloque 09 queda fuera de v1.

- Consultar primero [economy-trade.md](economy-trade.md), [inventory-storage.md](inventory-storage.md), [resources.md](resources.md), [ships-equipment.md](ships-equipment.md) y [GDD](void-universe-gdd.md). No redefinir reglas aprobadas.
- Bloque 16 y definición funcional aprobados (15/15). [Administración y equilibrio](administration-balance.md) y [cierre funcional histórico](block-16-continuity.md); consolidación R01 9/9 aprobada mediante recuperación/reconstrucción ratificada, no recuperación literal del chat. No reabrir R01 ni fase C.
- T01 y T02 aprobados en cinco partes cada uno: [arquitectura](technical/architecture.md) · [tecnologías](technical/technologies.md). Cinco proyectos principales (Void, ApiVoid, VoidAdmin, Void UI y Void Utils prevista). Monolito REST+WS con conectividad conjunta, PHP 8.6, OFW 9.12.2 instalado en ApiVoid (migración futura a 10 según necesidades), [plugin WebSocket 2.1.0 publicado](technical/websocket-v2.1.0.md) (`^2.1` previsto), MariaDB 12.3.3, Outbox integrado en WS y Game Worker a 5 s configurables, scheduler systemd periódico. Angular local, PHP en Plesk, una instalación inicialmente; Plesk servidor y VoidAdmin juego. Backups delegados al proveedor. [T14](technical/infrastructure.md).
- Angular 22, TypeScript 6, Node 26.15.0, SCSS, tipado explícito, ESLint, ngx-translate y OpenAPI 3.0.3 + swagger-to-angular 1.4.0. @osumi/void-ui (vui-, MIT, showcase voidui.osumi.dev), desarrollo independiente e incremental; usuario confirma plan en su repo. PHPUnit, Vitest y Playwright, migraciones SQL, seeds JSON, integración MariaDB real.
- T03–T14 cerrados como diseño. [Modelo de datos](technical/data-model.md), [119 cálculos vigentes](technical/calculation-rules-current.md), [integridad](technical/schema-integrity.md), [migraciones](technical/database-migrations.md), [arquitectura backend](technical/backend-architecture.md), [servicios](technical/backend-services.md), [HTTP](technical/http-pipeline.md), [contrato](technical/api-contract.md), [API juego](technical/game-api.md), [API admin](technical/admin-api.md), [OpenAPI](technical/openapi-angular-clients.md), [generación](technical/universe-generation.md), [motor temporal](technical/action-engine.md), [WS](technical/realtime.md), [frontend](technical/frontend.md), [interfaz](technical/interface.md), [administración](technical/administration.md), [seguridad](technical/security.md), [rendimiento](technical/performance.md), [pruebas](technical/testing.md), [infraestructura](technical/infrastructure.md). Los catálogos y contratos se consultan en sus fuentes; los resúmenes históricos no redefinen reglas. [Plan T15](technical/implementation-plan.md).
- T15.1–12 aprobados: metodología, dependencias, A0, términos, modelo físico, FT-01–10, [A1](technical/implementation/07-a1-first-playable.md), [V01–12](technical/implementation/08-development-verticals.md), [Administración](technical/implementation/09-administration-operations.md), [A2](technical/implementation/10-a2-private-testing.md), [A3](technical/implementation/11-a3-public-launch.md), [cierre](technical/implementation/12-final-audit-roadmap.md). A0 completado (9/9, reserva jurídica expresa); A1.1 completada (7/7, 1/12 de A1); siguiente A1.2 — migraciones, banco ORM y persistencia inicial, sin reabrir diseño. Preferencia A3: universo público nuevo y Osumi como entorno de desarrollo y pruebas privadas continuadas, sin decisión irreversible de reset ni transferencia de patrimonio. A0 landing pública, /terms y /privacy sin backend/DB/WS/SW jugable; A1 navegación natal con cuentas sintéticas, seis razas, dotación completa y cinco proyectos integrados; V01–12 y VoidAdmin paralelo; A2 private 5–10 usuarios con capacidad no demostrada, A3 decisión futura. El usuario aplica cambios y commits. No modificar repositorios directamente.

## 2. Fuentes de verdad y estado de bloques

| Bloque                                 | Estado y documento                                                                                                                                                   |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 01 Jugador y civilizaciones            | Cerrado conceptualmente y gráficamente. [GDD](void-universe-gdd.md), fichas raciales e [historia](lore/history.md).                                                  |
| 02 Universo y generación procedural    | Cerrado conceptualmente. [Universo](universe.md).                                                                                                                    |
| 03 Estrellas, planetas y lunas         | Cerrado conceptualmente. [Cuerpos celestes](celestial-bodies.md).                                                                                                    |
| 04 Tiempo, acciones y navegación       | Cerrado conceptualmente. [Navegación](time-actions-navigation.md).                                                                                                   |
| 05 Naves y equipamiento                | Cerrado conceptual y gráficamente. [Reglas](ships-equipment.md) y [catálogo](ship-catalog.md).                                                                       |
| 06 Recursos y extracción               | Cerrado conceptual y gráficamente (25/25); revisión editorial de vestigios aprobada en R01.8. [Recursos](resources.md).                                              |
| 07 Inventarios y almacenamiento        | Cerrado conceptualmente. [Inventarios](inventory-storage.md).                                                                                                        |
| 08 Economía y comercio                 | Cerrado conceptualmente. [Economía](economy-trade.md).                                                                                                               |
| 09 Refinado y fabricación              | Fuera de v1; posible ampliación posterior, sin renumerar.                                                                                                            |
| 10 NPC y misiones                      | Cerrado conceptual y gráficamente; 108/108 retratos, 18/18 láminas; 108/108 individuales WebP publicados. [Reglas](npcs-missions.md) · [Catálogo](npc-catalog.md).   |
| 11 Combate                             | Cerrado conceptual y gráficamente. [Reglas](combat.md) · [Catálogo](combat-components.md), 35/35 diseños, 7/7 láminas aprobadas, 35/35 individuales WebP publicados. |
| 12 Instalaciones, bases y construcción | Cerrado conceptual y gráficamente. [Reglas](installations.md) · [Catálogo](installation-catalog.md), 48/48 diseños individuales WebP, 8/8 láminas aprobadas.         |
| 13 Interacción social                  | Cerrado conceptualmente. [Reglas](social.md) · [Ideas futuras](future-versions.md).                                                                                  |
| 14 Progresión y objetivos              | Cerrado conceptualmente; [reglas](progression.md) · [42 logros](achievement-catalog.md).                                                                             |
| 15 Interfaz y experiencia de usuario   | Cerrado conceptualmente; [interfaz](interface-ux.md), [arte A/B/C aprobado y publicado](interface-art.md).                                                           |
| 16 Administración y equilibrio         | Aprobado; [documentación con reconstrucción R01](administration-balance.md) · [cierre histórico](block-16-continuity.md).                                            |

15/15 bloques funcionales de v1 aprobados (100 %), R01 9/9 y fase C 388/388. Diseño técnico T01–T15 15/15 (100 %); T15 cerrado 12/12. El progreso por bloques no mide esfuerzo ni avance de implementación. Los 214/2195/379 son recuentos de diseño, no objetos implementados.

## 3. Recordatorio de reglas fundamentales

- Universo persistente web, móvil y ordenador, recursos, comercio, exploración y combate sin pilotaje manual. Un personaje por cuenta, raza irreversible, avatar de su raza y nombre único modificable. Sin experiencia del personaje. Seis razas jugables, Nul hostiles no jugables; reputación por raza y matriz diplomática en el GDD. Jugadores desconectados no reciben nuevos ataques; natales y santuarios sin combate. Nul territoriales permanentes, temporizadores y autorreparación individuales; reconexión/reentrada reinician cuenta inicial. Combate iniciado sigue offline; derrota, pérdidas y rescate definidos en bloque 11.
- Universo bidimensional de coordenadas enteras, Sol (0,0), seis sistemas natales iniciales. Separación mínima 10 al, conexiones de 10 a 30 al; 1–3 conexiones permanentes bidireccionales incluyendo llegada, 3 en natales. Generación a primera llegada, escaneo gratuito instantáneo, mapa personal y compartible, garantía de expansión y futura conexión de las regiones; objetivo aproximado 20–30 saltos entre natales vecinos. Sin estaciones espaciales jugables.
- 1–3 objetos centrales, 0–10 planetas y 0–5 lunas por planeta en sistemas procedurales. Condiciones astronómicas influyen en generación, no producen peligros jugables; catálogo fijo de recursos e instalaciones. Exploración de cada cuerpo gratuita, duración según radio con límites configurables. Recompensas únicas por primer descubrimiento, derechos de renombrado del descubridor del sistema; natal fijo. Gráficos SVG procedurales para cuerpos celestes.
- Acciones en tiempo real persistentes durante desconexión, una principal a la vez, sin colas. Los trabajos cancelados no entregan resultados parciales; viajes no cancelables. Barra global, historial y resultados automáticos. Pantalla Sistema: tres niveles con zoom y migas de pan, órbitas lentas circulares y sincronizadas, ficha contextual; selección visual no equivale a viajar. Distancia dinámica interna en UA, duración y consumo fijados al iniciar viaje; saltos en al por conexiones conocidas. Saltos múltiples hasta tres enlaces con intermedios ya visitados, tránsito Nul sin parada permitido. Veltrio para pulso, Astralio para hipermotor, depósitos separados. Recarga de emergencia solo pulso: 10 min, +10 puntos porcentuales, disponible por debajo del 10 %. Rescate de una hora al planeta natal sin combustible; condiciones detalladas pendientes.
- Naves: seis clases, seis modelos por raza, tecnología universal y diez huecos fijos, una nave activa. Multipropósito inicial equivalente por raza antes de modificadores. Naves nuevas con diez componentes básicos idénticos y depósitos llenos. Componentes no se fabrican ni desgastan, no reciben daños individuales; instalación gratuita e instantánea en taller o hangar. Cinco categorías de componentes y talleres; existencias finitas compartidas, reposición nocturna. Hangar natal de diez niveles, ampliación presencial instantánea por créditos y recursos; nivel 1 una nave/200 de almacén, nivel 2 dos/500; activa cuenta. No comprar con hangar lleno. Compra con envío al hangar o estreno enviando la anterior, transporte instantáneo con coste excepto planeta natal. Venta desde cualquier taller, mínimo una nave; vender activa traslada inmediatamente al natal. Carga se transfiere al almacén en orden de inventario y se pierde exceso; combustible en depósitos y componentes instalados se venden con la nave. Inventarios independientes, almacén consultable remotamente y transferencias ordinarias presenciales. No reducir capacidades por debajo del contenido.

- Recursos: 15 minerales, 10 gases, rareza fija y abundancia independiente; dos exclusivos Nul. Reservas compartidas limitadas, reseteo diario configurable, incluso natales sin excepción. Seleccionar recurso sin cantidad; sorteo oculto al iniciar, reserva de recurso y carga, entrega al completar, cancelación pierde progreso. Tiempo por rareza y dificultad de cuerpo, máximo 5 minutos; equipo, modelo y raza afectan cantidad. Vestigios: 50 huecos personales, 1 % por acción completada, sin repetidos, sin objeto ni recompensa adicional, ampliables. Tablas y valores en resources.md.

- Inventarios: sin inventario físico del personaje; unidades abstractas, recursos y combustible de reserva 1 unidad, diez ocupaciones de componentes por tipo. Módulos I–V: 100/200/350/550/800; multiplicadores por clase y niveles 1–10 de hangar aprobados, 200 a 20.000 de almacén. Ampliaciones solo consumen recursos del almacén; sin exclusivos Nul. Transferencias directas entre naves en hangar, descarte irreversible con confirmación, repostaje de reservas sin vaciar depósitos, recuperación ordenada parcial con salto de piezas indivisibles y confirmación de pérdidas, historial y validación servidor. Véase [inventarios](inventory-storage.md).

- Economía: créditos enteros, inicio 5.000; mercados NPC con base/actual y reset íntegro nocturno, stock y coeficientes según entorno, precios fijos y márgenes 1,20/0,80. Reputación −100/+100, afinidad ±20, denominación visible, bloqueo desde −60, modificador ±10 % más racial ±5 %. Comercio directo presencial sin impuestos; mapas solo sistemas/conexiones, clasificación conocida, sin información de cuerpos. Bazar universal en natal propio, custodia, pujas, compra directa, recogidas, diez lotes conjuntos, 72 h, 2 %. Precios de naves/componentes, transporte 3 %, reventa 50 %, reparación 10 % de estructura proporcional, recompensas 2.000–4.000 / 500–1.000 / 200–500, asistencia 500 cr./10 min si saldo inferior a 500 y abastecimiento de emergencia. Véase [economía](economy-trade.md).

- NPC y misiones: seis profesiones, NPC persistentes, 36 natales, neutralidad de santuarios; cinco ofertas personales por centro y ciclo diario con regeneración diferida, cinco activas, ocho categorías, cinco dificultades, plazos reales y recompensas fijas. Progreso personal, entregas presenciales, carga de misión protegida, reputación cruzada +100/+50/−50 % (proporciones), requisitos al aceptar, reconciliación diaria y ocho misiones de iniciación por 5.000 créditos. Ver [reglas](npcs-missions.md) y [catálogo](npc-catalog.md).

- Social: perfil básico, presencia solo local y conexión real, amistad bilateral (100, solicitudes 20/100, 7 días, rechazo 24 h), mensajes privados incluso desconocidos (1.000 caracteres, 10/min, 500/día, retención 90 días), ubicación voluntaria en texto con nombre visible y código original S#{X}#{Y}, sin mapa. Bloqueo impide mensajes/amistad/comercio directo, cancela negociaciones pendientes, no protege de PvP ni afecta al bazar. Denuncias de perfiles/mensajes (5/día), evidencias y sanciones manuales; notificaciones generales y contador no leídos separado. Sin organizaciones ni mecánicas colectivas. [Reglas](social.md).

- Progresión: Progresión natural en seis dimensiones, sin nivel/XP, profesión elegible ni progresión artificial; ocho misiones de iniciación como tutorial opcional. Estadísticas privadas acumuladas, récords, historial ordinario 90 días, colecciones de 36 naves y 25 recursos, 42 logros en siete categorías sin premios, reconocimiento destacado opcional. Seis rankings históricos (descubridores, exploradores, mineros, recolectores, combatientes Nul, aventureros), top 100, actualización diaria 03:00 UTC, participación activada por defecto con exclusión inmediata voluntaria, sin premios ni clasificación global. Autoría y fecha de descubrimientos visibles solo cuando se conoce el objeto; no revelar cartografía. Sin eventos ni temporadas v1; preservar progreso en ampliaciones. Sin nuevo arte. [Reglas](progression.md).

- Interfaz: [bloque 15](interface-ux.md) cerrado en seis partes; doble identidad software/personaje y marco/fabricante, geometrías propias, menú completo/compacto, «Otros terminales», radios orbitales persistentes por cuerpo y separación visual variable. Registro de a bordo, una misión destacada, comunicaciones, avisos, acceso por correo verificado, creación en tres pasos, castellano traducible, PWA sin juego offline. Sonido/música v2. [Plan gráfico](interface-art.md): A/B/C aprobadas y publicadas (388 recursos en total).

## 4. Pendientes que no deben resolverse por suposición

- **Datos y motores:** matriz física FK/DDL/índices, modelos ORM, locks, identidades de efecto, dependencias, canonicalización, AAD/RNG, cuotas y reloj; validación de generación, catálogos y autonomía, rescate ordinario, equilibrio y simulaciones. Las reglas reconstruidas y aprobadas en R01 no se reabren.
- **Integración:** REST/WS, Outbox, backpressure, clientes generados, PRNG visual/perfiles/tolerancias, PWA y navegadores reales; tests, contratos, CI y mediciones según T11–T13.
- **Operación:** permisos y aislamiento, TLS/CORS, configuración/OPcache, systemd, SMTP y garantías operativas de OLog (rotación concurrente validada en A1.1; FPM y retención pendientes); restauración reconciliada y evidencia independiente de cierres/revocaciones antes de cuentas reales; liquidación física de compromisos. Backups diarios/semanales delegados al proveedor, sin sistema propio.
- **Publicación y privacidad:** contacto Gmail publicado en A0; entrega y flujos SMTP reales no validados, revisión jurídica por fase, términos versionados y persistencia/contrato aprobados en T15.4, implementación y precisiones pendientes; capacidad privada no demostrada, A3 decisión expresa futura.
- **Trazabilidad:** conservar los pendientes específicos de cada dominio en sus documentos, la [auditoría R01](consolidation/12-final-audit.md), los cierres [T11](technical/security/12-validation-closure.md), [T13](technical/testing/12-joint-validation-closure.md) y [T14](technical/infrastructure/12-operational-validation-closure.md). La lista anterior agrupa pendientes, no sustituye ni declara resuelto ningún requisito sin evidencia.

## 5. Repositorios, recursos y procedimiento (incluye comprobaciones históricas)

Frontend: https://github.com/igorosabel/Void. Backend: https://github.com/igorosabel/ApiVoid. Se empieza de cero. El usuario realiza todas las subidas y commits; el asistente solo revisa en lectura cuando se solicita y prepara ZIPs o archivos. No consultar ni recuperar el código antiguo como fuente de reglas vigentes. Revisión histórica del frontend: árbol `08ee9c7a0810af8e264295a748fdfca109fd1b33`, rama main, documentación v0.22.0 (24 Markdown coinciden con ZIP anterior), 41 rutas PNG de naves verificadas. 7 emblemas y 7 ilustraciones aprobados; 36 avatares individuales aprobados, recortados y subidos según confirmación del usuario. Nul no tiene avatares. El backend no se ha revisado en esta fase.

La v0.27.0 está publicada; los 17 Markdown que modifica esta v0.27.1 coinciden en SHA con la copia ZIP v0.27.0 antes de editar. Revisión del árbol main el 7 de diciembre de 2026: 17 lienzos NPC y 6 PNG individuales natales humanos presentes. Los dos lienzos procedurales humanos no llevan sufijo -lienzo; conservar sus rutas reales. No se ha comprobado contenido binario ni dimensiones remotas. Las 18 láminas están aprobadas según el usuario, y los 116 diseños anteriores permanecen aprobados: total 224 diseños. No se ha escrito en GitHub. En aquella revisión se conservaban los PNG y otros Markdown; sustituido por la convención WebP de v0.29.1. En otra conversación, leer este archivo y el GDD para iniciar combate; consultar el catálogo NPC al completar los recortes.

> A partir de aquí se conserva la secuencia de checkpoints históricos. El punto vigente es §1; una indicación de siguiente bloque dentro de un checkpoint se refiere exclusivamente a su fecha/versión.

## 6. Acuerdos definitivos de combate y verificación v0.28.0

La v0.27.1 está publicada, confirmada por usuario y GDD en main. Archivos base de esta actualización cotejados con hashes GitHub; GDD reconciliado añadiendo la línea en blanco del historial remoto. No se han realizado commits ni cambios remotos. El bloque 11 tiene seis partes aprobadas y sustituye los intervalos independientes por turnos alternos de 3 s, 20 rondas/120 s; iniciativa por velocidad, huida automática o manual, Nul alerta 5/30 min, PvP con reputación y bloqueos, botín y pérdidas del 50 % de carga y 10–50 % de precio base de nave limitado a saldo. PvP transfiere créditos, PvE genera recompensa según enemigo y destruye pérdidas. Rescate gratuito de 60 min con casco al 10 %; reparación parcial o completa. Ver combat.md para tablas y reglas completas; no recuperar versiones provisionales. Arte: 224 diseños anteriores aprobados, 35 nuevos pendientes (objetivo 259), siete láminas. Pendientes los 102 recortes NPC según última verificación, no bloqueantes. No iniciar desarrollo hasta cierre de diseño y planificación.

## 7. Cierre gráfico de combate y verificación v0.28.1

La v0.28.0 y los siete lienzos de combate están publicados en main según confirmación del usuario y comprobación del árbol GitHub del 7 de diciembre de 2026. Los seis Markdown modificados coinciden en SHA con la copia ZIP v0.28.0 antes de editar. Los siete PNG tienen las rutas acordadas, tamaños no nulos, y se han aprobado en conversación; no se han inspeccionado los binarios remotos ni sus dimensiones. No hay PNG individuales de combate todavía; siguen presentes los 17 lienzos y seis individuales NPC. Total 259 diseños aprobados, 122 individuales publicados según comprobaciones y confirmaciones disponibles, 137 recortes pendientes (102 NPC y 35 combate). No se han modificado reglas ni escrito en GitHub. Próximo bloque 12: instalaciones, bases y construcción, revisar instalaciones públicas ya aprobadas, alcance de bases y seis hangares raciales; no dar por aprobadas nuevas instalaciones ni construcción de bases antes de discutirlas.

## 8. Cierre conceptual de instalaciones v0.29.0 (histórico)

Las cinco partes aprobadas están en [installations.md](installations.md): generación 10/15 %, máximo cinco públicas sin tipo repetido por sistema procedural; natal hasta tres adicionales sin otro mercado; categorías y catálogos de talleres, abastecimiento, reparaciones y restricciones, reset 03:00 UTC; hangar de diez niveles y operaciones sobre inactivas; una base logística privada de tres niveles, construcción cancelable con reservas, sin producción ni transferencia remota, sin ataques contra propiedad ni protección a nave, sin mantenimiento, desmantelar vacío sin reembolso. El catálogo gráfico fija ocho familias × seis civilizaciones, orden Humanos/Nexari/Varkhan/Aqualis/Elyth/Kryon, rutas y nombres. No iniciar imágenes antes de publicar documentación. Copias locales de todos los 15 Markdown de primer nivel de v0.28.1 comprobadas contra SHA del árbol main; no se ha escrito en GitHub. Total 259 aprobados, 122 individuales previos según confirmaciones y verificaciones disponibles, 137 recortes anteriores pendientes; objetivo 307.

## 9. Cierre gráfico y unificación WebP v0.29.1

Árbol de `main` verificado el 7 de diciembre de 2026: `42a1c0f8dd0e908bd96793c3805f2d7f764889ba`. 307/307 ilustraciones individuales aprobadas y publicadas en WebP; cero recortes pendientes, cero PNG y cero lienzos en el árbol actual. Verificación de rutas, extensiones y tamaños (no de contenido visual, dimensiones ni codificación binaria). Las 40 copias Markdown vigentes cotejadas con hashes de blob antes de editar. 7 emblemas, 7 ilustraciones raciales, 36 avatares, 41 naves, 25 recursos, 108 NPC, 35 componentes de combate y 48 instalaciones. Se verificaron los tres nombres NPC antes incorrectos, retirada de lienzos y conversión de los 122 PNG restantes. Sufijos de combate 01–05 corresponden a I–V; instalaciones por slug racial. Tamaño gráfico: 195.883.738 bytes frente a 273.123.434 bytes en la revisión anterior (incluía un lienzo). El historial precedente refleja revisiones históricas, no tareas vigentes. No se han cambiado reglas ni escrito en GitHub. Próximo bloque 13; 11/15 bloques cerrados (73,3 %).

## 10. Cierre conceptual de interacción social v0.30.0

Las cinco partes fueron aprobadas por el usuario: identidad y amistades, mensajería, organizaciones (aplazadas), privacidad y moderación, integración. Mantener el juego básico; crecimiento incremental según base de usuarios. No redes sociales complejas. `social.md` recoge reglas completas y `future-versions.md` ideas no comprometidas (bloque 09, organizaciones, tesorerías, almacenes, bases, misiones, expediciones, cartografía, diplomacia, flotas, territorio y comunicación avanzada). Bloqueo social no equivale a bloqueo temporal de pareja PvP. Se actualizaron los documentos afectados sin cambiar otras mecánicas. 307 ilustraciones WebP publicadas según última auditoría; ninguna nueva. Árbol main de v0.29.1 comprobado (`c32fcdde1aa788b1d6356f53a7133fdd720eb4e6`), copias vigentes cotejadas con hashes antes de editar. El usuario realiza todos los commits. No arquitectura decidida; se contemplan juego, administración y backend(s) como posibilidades, sin compromiso técnico. Próximo bloque 14, 12/15 (80 %).

## 11. Cierre conceptual de progresión v0.31.0

Cuatro partes aprobadas por el usuario. Progresión natural en seis dimensiones, sin nivel/XP, profesión elegible ni progresión artificial; ocho misiones de iniciación como tutorial opcional. Estadísticas privadas acumuladas, récords, historial ordinario 90 días, colecciones de 36 naves y 25 recursos, 42 logros en siete categorías sin premios, reconocimiento destacado opcional. Seis rankings históricos (descubridores, exploradores, mineros, recolectores, combatientes Nul, aventureros), top 100, actualización diaria 03:00 UTC, participación activada por defecto con exclusión inmediata voluntaria, sin premios ni clasificación global. Autoría y fecha de descubrimientos visibles solo cuando se conoce el objeto; no revelar cartografía. Sin eventos ni temporadas v1; preservar progreso en ampliaciones. Sin nuevo arte. El usuario corrigió expresamente la propuesta de rankings desactivados por defecto: activados inicialmente y opción de desactivar. El resto de estadísticas detalladas permanece privado. `progression.md` y `achievement-catalog.md` son fuentes de verdad; códigos editoriales de logros no son esquema técnico. Árbol main de v0.30.0 consultado (`55cea5a3b4b115b79aba69342f5975c1d11cf9e2`), archivos base modificados cotejados con hashes. No commits remotos. Próximo bloque 15; 13/15 (86,7 %). No nueva auditoría gráfica. Revisar requisitos de privacidad y conservación antes del lanzamiento.

## 12. Cierre conceptual de interfaz v0.32.0

Seis partes aprobadas por el usuario. Cambios expresos: favicon, cabina digital modular con opción B (software según personaje, marco según fabricante de activa, formas propias de cada raza), menú completo/compacto, «Otros terminales», radios orbitales propios y distribución no uniforme, 18 cabeceras apaisadas de talleres/hangares/bases y sonido/música v2. [interface-ux.md](interface-ux.md) es la fuente de presentación y [interface-art.md](interface-art.md) el plan gráfico. Los ejemplos de UI no fijan estadísticas ni nuevos catálogos. Se han cotejado las 21 copias Markdown de primer nivel con hashes de blobs del árbol main `6b1adb4a5e843dbe66170d6840dd906de25ffcd5` antes de editar; 307 rutas WebP en ese árbol, sin nueva inspección binaria. No commits remotos ni imágenes nuevas. 14/15 bloques conceptuales cerrados (93,3 %). Tras publicar el ZIP, diseñar logotipo/símbolo con el usuario, derivados y 18 cabeceras; después bloque 16. Pendientes: catálogo de equipo no bélico, parámetros de presentación, accesibilidad, autenticación/privacidad/retención, seguridad y equilibrio. No iniciar desarrollo.

## 13. Cierre gráfico de interfaz v0.32.1

Árbol de `main` verificado el 8 de diciembre de 2026: `80af178aa16dd71f36e1030cf48ea7a772afcde4`. 330 recursos publicados (325 WebP y 5 PNG), con las 18 cabeceras y los cinco PNG de identidad en las rutas acordadas y tamaños no nulos. Sin lienzos gráficos pendientes. Comprobación de rutas, extensiones y tamaños; no se han inspeccionado los binarios remotos, dimensiones ni transparencia. Se han cotejado los siete documentos modificados con hashes del árbol antes de editar. Logotipo orbital (segunda versión), símbolo, monocromo blanco, icono PWA y favicon en `docs/branding/`; 18 cabeceras WebP en `docs/installations/{workshop,hangar,outpost}/` con sufijo `-banner-<race>`. Tres lienzos 2×3 aprobados y recortados por usuario. El catálogo anterior se conserva. Sin modificaciones de reglas ni commits remotos. Próximo bloque 16; 14/15 bloques conceptuales (93,3 %). Fase C y revisión editorial de vestigios pendientes.

## Checkpoint técnico v0.12.0 — cierre T04

Usuario publicó swagger-to-angular 1.4.0 y retomó Void. Revisión estática tag y tests STA-01/02 y V01–03; no ejecución nueva del generador en Void. [T04.7](technical/openapi-angular-clients.md) aprobado. 208 endpoints juego, 162 admin, 370 total; 207 tablas, 2114 columnas, 119 cálculos y 14 sugerencias OFW sin cambios. Contratos REST OpenAPI 3.0.3 únicos en ApiVoid/public/openapi, generación por URL y reproducibilidad por commit/hash, sin copia JSON en frontends; WS separado T07. 4/15 bloques técnicos. T05 siguiente: revisar reglas de universo y diccionario 03, diseñar topología, reserva y materialización, determinismo, expansión garantizada, contenido, versionado y pruebas. Coordenadas, garantías algorítmicas y equilibrio faltante no inferidos. No código ni migraciones hasta T15.

## Checkpoint técnico v0.13.0 — recuperación T05.1–T05.3

T05.1–T05.3 aprobadas; consolidación v0.13.0 parcial por recuperación del chat; siguiente T05.4 — Estrellas, planetas, lunas y órbitas. [Motor del universo](technical/universe-generation.md). Nomenclatura S#X#Y; circuito natal reservado de 147 conexiones; seis corredores y 153 nodos/153 conexiones iniciales (6 materializados); 2516 desplazamientos enteros candidatos; contrato void-rng-v1 y versión de generación fijada al reservar. 208 tablas, 2122 columnas y 370 endpoints REST; se conservan los 119 IDs anteriores de cálculo. Lagunas exactas en T05, pendientes de contraste antes de implementar. Sin código ni DDL; no eliminar pendientes previos.

## Checkpoint técnico v0.14.0

T05.1–T05.5 y T05.6 (arquitectura, A–C) aprobadas; siguiente T05.6D — Abundancia y distribución. T05.1–T05.3 conservan las lagunas de recuperación v0.13.0. [Índice T05](technical/universe-generation.md). 208 tablas, 2122 columnas, 370 endpoints REST y 119 identificadores previos de cálculo (precisiones nuevas en el catálogo, sin nuevos IDs en este checkpoint). A continuación: abundancia, esterilidad y parámetros comerciales pendientes (D); semillas explícitas de 92 cuerpos natales (E); materialización y persistencia (T05.7); simulaciones (T05.8). Nombres/diálogos NPC en preparación de contenidos. No implementación hasta T15. Conservar pendientes del GDD v0.33.0 parcial y del checkpoint v0.13.0; no inventar algoritmo topológico, gramática RNG ni prueba de expansión.

## Checkpoint técnico v0.15.0

T05.1–T05.5 y T05.6 (arquitectura, A–E) aprobadas y consolidadas; siguiente T05.7 — Materialización, persistencia e integración. T05.1–T05.3 conservan las lagunas de recuperación v0.13.0. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 6 sistemas natales, 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC. [T05.6D](technical/universe-generation/06d-abundance-distribution.md), [T05.6E](technical/universe-generation/06e-homeworlds.md), [JSON y validador](technical/universe-generation/homeworlds/README.md). Pendientes: T05.7/8, topología y RNG de v0.13.0, bloque16 funcional parcial, equilibrio de recuperación, catálogos de componentes y diálogos, T09 visual. No implementación hasta T15.

## Checkpoint técnico v0.16.0

T01–T05 cerrados como diseño (5/15, 33,3 %); siguiente T06 — Motor de acciones, tiempo y concurrencia. T05.7 y T05.8A–E consolidadas; referencias reproducibles, no certificación del motor. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. 153 nodos y conexiones comprometidas; seis sistemas natales materializados, 147 posiciones reservadas; 7 estrellas, 38 planetas, 54 lunas, 442 yacimientos, 61 atmósferas, 48 instalaciones y 48 NPC. [T05.7](technical/universe-generation/07-materialization.md), [T05.8](technical/universe-generation/08-validation.md), [referencias](technical/universe-generation/validation/README.md). Pendientes trasladados: catálogo final, serialización canónica y ámbitos RNG restantes, búsqueda topológica opcional de producción, orden causal/locks/fencing/reset, cuantificación de recuperación y equipamiento, validación de equilibrio, PHP objetivo y MariaDB, visual T09, seguridad y pruebas. Bloque16 funcional parcial conservado. No implementación hasta T15.

Reanudar por T06: contrato temporal, acciones principales, vencimiento, cancelación, resolución idempotente y orden causal; luego reclamaciones/concurrencia/reset e integraciones. División detallada de T06 pendiente de aprobar; no reconstruir acuerdos no recuperados como hechos.

## Checkpoint técnico v0.17.0

T01–T05 cerrados como diseño (5/15, 33,3 %); T06.1–5 aprobados (5/10); siguiente T06.6 — Reservas de recursos, inventario y créditos. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. Sin cambios de esquema, API ni fórmulas identificadas; sin implementación. Reloj UTC y precisión ms, seis estados de operación, worker adaptativo y reparto 6/3/1, READ COMMITTED, jerarquía de bloqueos y barreras causales, lease 30s y cinco reintentos por paso, idempotencia HTTP de siete días y unicidad de negocio. Valores configurables, no pruebas de concurrencia ejecutadas. [Índice y parámetros T06](technical/action-engine.md). Pendientes: T06.6 reservas y recuperación; T06.7 combate, Nul y fechas efectivas multipaso; T06.8 reset/vencimientos; T06.9 mantenimiento/recuperación; T06.10 validación, registro exhaustivo de locks/dependencias/correlaciones, contrato RNG de acontecimientos; T07/T11/T12/T13/T14 integración, seguridad, rendimiento y pruebas. Se mantienen pendientes T05 y consolidación funcional v0.33.0 parcial. No implementación hasta T15.

Reanudar por T06.6: reservas de yacimiento, capacidad, mercancía, créditos y combustible, ciclo de vida, consumo/liberación, cruce reset y concurrencia. Mantener especificaciones funcionales existentes y proponer explícitamente cualquier modificación. Próxima pausa documental se acordará según avance. No editar las referencias T05.

## Checkpoint técnico v0.18.0

T01–T05 cerrados como diseño (5/15, 33,3 %); T06.1–7 aprobados (7/10); siguiente T06.8 — Reposiciones, vencimientos y tareas periódicas. 208 tablas, 2122 columnas, 370 endpoints REST, 119 identificadores previos de cálculo. Sin cambios de esquema ni implementación. Reservas especializadas y compromisos atómicos; combate PvP/PvE común, admisión, snapshots, turnos, precisión, huidas, ciclos Nul, pérdidas, botín y rescate. Dos referencias Python reproducidas byte a byte; no validación de producción. [Referencias de combate](technical/action-engine/validation/README.md). Pendientes: T06.8 reset/vencimientos y recuperación de ciclos; T06.9 mantenimiento/recuperación y cambios de depósitos; T06.10 RNG privado, registro de locks/dependencias/correlaciones, recuperación de fechas y validación conjunta; T07 presencia/proyecciones/sincronización, T11 seguridad/colusión, T12 rendimiento, T13 integración MariaDB y T14 operación. Rescate ordinario, catálogo final, autonomía y equilibrio pendientes. T05 y consolidación funcional v0.33.0 parcial conservados. No implementación hasta T15.

Reanudar por T06.8: reset 03 UTC por entidad/ciclo, preservar reservas, orden con finalizaciones, recuperar ciclos omitidos, vencimientos y errores fuera de operations, tasks idempotentes. No editar referencias T05 ni simuladores históricos.

## Checkpoint técnico v0.19.0

T01–T06 cerrados como diseño (6/15, 40 %); T06.1–10 aprobados (10/10); siguiente T07 — Comunicación en tiempo real. 209 tablas, 2146 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo. Reposiciones y vencimientos, barrera de modo, publicación versionada, recuperación de eventos, RNG privado v1 y referencias reproducibles. +1 tabla event_resolution_runs (17 columnas), +7 columnas existentes y +1 endpoint administrativo. Sin implementación ni DDL. Pendientes antes de implementación: registro exhaustivo de locks, dependencias, fechas y correlaciones por dominio; serialización HTTP canónica y JSON duplicado; T07 presencia y Outbox; T08–09 privacidad/UI; T11 secretos y rotación; T12 rendimiento; T13 MariaDB/OFW y pruebas de fallos; T14 despliegue y transiciones. T05, rescate ordinario, catálogos, autonomía, equilibrio y GDD v0.33.0 parcial conservados. No implementación hasta T15.

Reanudar por T07: contrato WS con plugin OFW 2.0.0, presencia efectiva REST+WS, generaciones global y personal, revocación, suscripciones, bootstrap, revisiones, Outbox y recuperación. Referencias matemáticas en [validación](technical/action-engine/validation/README.md).

## Checkpoint T07.1–5 (v0.20.0)

T01–T06 cerrados como diseño (6/15); T07.1–5 aprobados (5/10); siguiente T07.6 — Catálogo de acontecimientos. 209 tablas, 2148 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo; 14 sugerencias OFW 10 y 3 sugerencias plugin WebSocket. Arquitectura WS CLI con Outbox integrado, protocolo v1 correlacionado, autenticación por ticket y prueba REST, presencia conjunta por instancia, vigencias y canales protegidos. +2 columnas de hashes en player_connections, sin nuevos endpoints REST ni tablas. Sin implementación ni DDL. [T07](technical/realtime.md). Pendientes: T07.6 catálogo y audiencias, T07.7 Outbox y reconciliación de canales, T07.8 resync, T07.9 AsyncAPI/generador y mejoras genéricas plugin, T07.10 validación; T11 secretos y sesión/JSON estricto, T12 rendimiento, T13 integración concurrente, T14 despliegue. Mantener pendientes de T05/T06 (locks/correlaciones, recuperación, equilibrio), rescate ordinario y GDD v0.33.0 parcial. No implementación hasta T15.

[Sugerencias plugin WebSocket](technical/plugin-websocket-suggestions.md). Reanudar por T07.6: catálogo exacto de tipos, datos, privacidad, destinatarios y reacción cliente por dominio. No repetir T07.1–5 ni anticipar implementación.

## Cierre T07 (v0.21.0)

T01–T07 cerrados como diseño (7/15, 46,7 %); T07.1–10 aprobados (10/10); siguiente T08 — Arquitectura del frontend. 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Sin implementación ni DDL. Pendientes: T08 estado frontend, T09 UI, T10 administración/recuperación Outbox, T11 sesión/criptografía/JSON estricto, T12 rendimiento, T13 integración concurrente, T14 despliegue, T15 dependencias y plan. Preservar pendientes T05/T06, rescate ordinario y GDD v0.33.0 parcial. Referencia T07 reducida, no certificación de producción. [Plan AsyncAPI y motor WS](technical/asyncapi-to-angular-development-plan.md). Reanudar por T08.1, no repetir T07.

## Checkpoint T08.1–5 (v0.22.0)

T01–T07 cerrados como diseño (7/15); T08.1–5 aprobados (5/10); siguiente T08.6 — Temporizadores, reloj y estado reactivo. 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Sin implementación ni DDL. Pendientes: T08.6–10; T09 interfaz y landing; T10 administración; T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan y dependencias, landing primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Pruebas reales de frontend y librerías pendientes. Código y documentación públicos durante el desarrollo; entorno jugable restringido al autor y colaboradores autorizados hasta v1. Landing pública como primer hito T15, contratos REST juego/admin y AsyncAPI públicos, enlaces cruzados de README y GitHub desde home. Secretos, datos privados y semillas de producción excluidos. No afirmar cambios de visibilidad ni publicación efectivos. [Política](technical/public-development.md). Se mantiene plan de plugin y dos paquetes; el usuario pausará al poder trabajar en ordenador. Reanudar por T08.6, no repetir T07/T08.1–5. Los acuerdos nuevos prevalecen sobre premisas históricas privadas y exposición admin pendiente.

## Cierre T08.6–10 (v0.23.0)

T01–T08 cerrados como diseño (8/15, 53,3 %); T08.1–10 aprobados (10/10); siguiente T09 — Componentes gráficos y sistema de interfaz. 209 tablas, 2149 columnas, 371 endpoints REST (208 juego, 163 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin WebSocket. Reloj estimado RTT/monotónico, ticker compartido, vigilancia temporal, escudo consolidado, ngx-translate y Accept-Language, preferencias concurrentes, PWA sin estado privado persistido, actualización controlada y ciclo de vida; showLog(), showLog('warn') y clearLog() DevTools desarrollo, buffer circular 200 y allowlist. Referencia Python reducida 42 comprobaciones, 384 combinaciones de comandos, 120 permutaciones cartera, 192 combinaciones PWA; no pruebas Angular ni producción. Sin implementación ni DDL. Pendientes: T09 interfaz, tokens y landing; T10 administración; T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan vertical y dependencias, landing primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Pruebas reales de frontend y librerías pendientes. Reanudar por T09.1 (tokens visuales), no repetir T08. [Plan y cierre](technical/frontend/10-validation-closure.md). Mantener desarrollo público, README cruzados, contratos públicos, acceso jugable restringido; pausa independiente del usuario para plugin y dos librerías cuando pueda desarrollarlas. Usuario realiza commits/releases.

## Checkpoint T09.1–5 (v0.24.0)

T09.1–5 aprobados; reconstrucción documental parcial del acuerdo del 12/12/2026. Sistema de tokens y tema oscuro, Void UI 0.1.0 y Lucide Angular, cabina con doble identidad racial y tres estados, landing pública con generación procedural y layout responsive. Siguiente T09.6 — Mapa interestelar. No se recuperó el ZIP original ni todas las propuestas íntegras; los detalles no recuperados quedan pendientes, sin introducir acuerdos nuevos. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios funcionales, esquema, endpoints, implementación, compilación ni pruebas de navegador. Preservar pendientes anteriores y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. [T09 y documentos especializados](technical/interface.md). Reanudar en T09.6, no repetir T09.1–5. Los checkpoints anteriores son históricos.

## Checkpoint T09.6–8 (v0.25.0)

T09.6–8 aprobados y consolidados a partir de la conversación vigente: mapa interestelar SVG con proyección exacta, LOD, carga regional y rutas; monitor orbital de tres niveles, generador SVG determinista y versionado, escala comprimida y reloj común; indicador sencillo compartido con paleta del modelo de nave activa; componentes de dominio, cantidades exactas, reserva oculta, comparadores, transferencias, confirmaciones proporcionales, barra global y estados de presentación. T09.1–8 aprobados (8/10); T09.1–5 conservan sus advertencias de recuperación parcial. T01–T08 cerrados (8/15, 53,3 %); siguiente T09.9 — Animaciones y feedback; T09.10 validación y cierre. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios funcionales, esquema, API, catálogo, implementación, compilación ni pruebas de navegador. Preservar pendientes anteriores y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. [T09 y documentos especializados](technical/interface.md). Reanudar en T09.9, no repetir T09.1–8. Los checkpoints anteriores son históricos.

## Protocolo preventivo de continuidad (v0.25.0)

Tras aprobar cada apartado, presentar índice breve de TODOS los apartados del bloque técnico vigente (una frase de finalidad y estado: aprobado, actual/propuesto, pendiente), porcentaje por apartados cuando se conozca el total, versión publicada y acuerdos aprobados aún no consolidados. El índice diferencia diseño de implementación; no dar por publicado un ZIP hasta que el usuario aplique, revise y suba el commit. Resumir decisiones confirmadas en cada cierre. Pausa documental con ZIP cada 3–5 apartados, o 1–2 si son especialmente extensos; adelantar si se acumulan decisiones o consultas largas. Actualizar siempre continuity.md y registrar el próximo apartado. Proponer renovar preventivamente la conversación tras 2–3 pausas, idealmente después de verificar commit y antes de empezar otro bloque. Son pautas conservadoras, no medición del límite de ChatGPT; no existe contador disponible al asistente ni garantía de aviso. Usuario aplica instalador --check, después aplicación, elimina auxiliares, revisa diff y realiza commit; asistente contrasta commit antes de avanzar. Si falta contexto, recuperar desde repositorio y no inventar acuerdos. Próxima pausa prevista al cerrar T09.10.

## Checkpoint T09 cerrado (v0.26.0)

T09.9–10 aprobados y consolidados desde la conversación vigente: feedback y animaciones CSS/WAAPI/rAF, iluminación combate > alerta > normal, efectos no autoritativos, avisos 4/4/6/8 s con máximo 3/2, alertas críticas persistentes, movimiento reducido, sonido y música v2; validación conjunta, 108 combinaciones de cabina, matriz teórica 1728, cinco laboratorios dev-only, contraste calculado (borde funcional/foco pendientes), objetivos iniciales 60/30 FPS no medidos. T09 cerrado 10/10; T09.1–5 conservan recuperación parcial, T09.6–10 consolidados. T01–T09 cerrados (9/15, 60 %); siguiente T10 — Aplicación de administración (VoidAdmin). 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW 10 y 5 mejoras plugin. Sin cambios de reglas, esquema, API, catálogo, implementación, compilación ni pruebas de navegador. Conservar pendientes T05–T08, rescate ordinario y GDD v0.33.0 parcial. Landing primer hito T15; acceso jugable restringido hasta v1. [T09](technical/interface.md). Reanudar en T10: revisar GDD de administración y T04.6 (163 endpoints admin), arquitectura T08 y repositorio VoidAdmin; proponer índice de T10 antes de definir su primer apartado. Aplicar protocolo preventivo: renovar conversación tras verificar commit v0.26.0 y continuar leyendo este checkpoint. No repetir T09. Checkpoints anteriores históricos.

## Checkpoint T10.1–3 (v0.27.0)

T10.1–3 aprobados: VoidAdmin independiente REST, tema oscuro exclusivo (sin selector ni tema automático), logo SVG V blanca con triángulo invertido azul, layout administrativo responsive, tablas remotas, formularios auditados, cliente OpenAPI separado, dos roles (Administrador único y colaboradores con iguales permisos salvo gestión de colaboradores), invitaciones, sesiones y perfil; dashboard observacional, modo y salud independientes, indicadores y estadísticas con vigencia, refresco 30s visible/pausable/manual, cuatro gráficos genéricos aprobados para Void UI incremental. T10 abierto 3/11, T01–T09 cerrados 9/15 (60 %); siguiente T10.4 — Gestión de jugadores. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales; SVG de identidad de diseño únicamente. No se modifica repo Void UI ni su v0.1.0 inicial. Conservar pendientes anteriores, rescate ordinario, T09.1–5 y GDD v0.33.0 parcial (tablas de equilibrio bloque16), landing primer hito T15. [T10](technical/administration.md). Reanudar T10.4 leyendo [T04.6.2](technical/admin-api/02-accounts-players-assets.md). Mantener índice de 11 apartados. El usuario decidió continuar en el mismo chat tras v0.26.0; la recomendación anterior de renovar entonces es histórica, no requisito. Próxima pausa candidata tras T10.6 o antes si volumen elevado. Mantener protocolo preventivo; no afirmar que se puede medir límite del chat. No repetir T10.1–3 ni T09.

## Checkpoint T10.4–6 (v0.28.0)

T10.4–6 aprobados: cuentas/personajes y ocho secciones de ficha, patrimonio y consultas protegidas sin efectos; cartografía global/reservas, inspección topológica, órbitas con previsualización temporal, recursos, versiones y Generation Lab aislado; catálogos por familias, editores tipados, traducciones, borradores persistentes, validación/simulación/rebase/publicación atómica y restauración como nueva versión. Void Utils aprobado por el usuario como librería TypeScript independiente de Angular, tree shakeable, generador visual/orbital y utilidades reutilizables; @osumi/void-utils, osumionline/void-utils, MIT y v0.1.0 como diseño, sin repo ni paquete creados. T10 abierto 6/11; siguiente T10.7. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), landing primer hito T15. Bocetos sintéticos, no valores de balance. [T10](technical/administration.md) · [Void Utils](technical/void-utils.md). Reanudar T10.7 leyendo [T04.6.7](technical/admin-api/07-statistics-balance-analysis.md), T04.6.4 y T10.3. No repetir T10.1–6. Mantener índice de 11 apartados. Próxima pausa candidata tras T10.9, antes si volumen elevado. Valorar renovar chat según protocolo preventivo; no afirmar disponibilidad de contador de contexto.

## Checkpoint T10.7–9 (v0.29.0)

T10.7–9 aprobados: ocho paneles estadísticos, explorador de métricas, cobertura, matriz PvP y comparador de versiones, Balance Lab aislado; moderación con evidencia protegida, resolución atómica, medidas combinadas y acceso restringido; monitor de operaciones, incidencias, retry y retry-work, inspección económica, integridad y once correcciones tipadas con preview y trazabilidad. Sin ajustes automáticos, CRUD arbitrario ni efectos de consulta. T10 abierto 9/11; siguiente T10.10. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (tablas bloque16), instrumentación/retención T12/T14, seguridad T11, landing primer hito T15. Void Utils aprobada, todavía sin repo ni paquete. Bocetos sintéticos, no valores de balance. [T10](technical/administration.md). Reanudar T10.10 leyendo [T04.6.8](technical/admin-api/08-maintenance-system-audit.md), T06.9–10 y T10.3. No repetir T10.1–9. Mantener índice de 11 apartados. Próxima pausa tras cierre T10.11 o antes si volumen elevado. Se recomienda renovar conversación tras esta pausa por volumen acumulado; no hay contador exacto de contexto. Mantener protocolo preventivo.

## Checkpoint cierre T10 (v0.30.0)

T10.10–11 aprobados: mantenimiento y barrera de modo, comunicaciones globales/individuales, salud e instancias, tareas periódicas y recuperación, Outbox y auditoría; revisión de cobertura documental de 163 combinaciones método/ruta únicas en T04.6, navegación y dominios consolidados, diez componentes Void UI identificados (incl. vui-diff-viewer progresivo), Void Utils y laboratorios admin sintéticos excluidos de producción, recorridos integrales y criterios de aceptación. T10 cerrado 11/11, T01–T10 cerrados 10/15 (66,7 %). 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10 y 5 mejoras plugin. No código, DDL, API, catálogo, implementación, compilación ni pruebas reales; sólo recuento documental admin recalculado. Mantener pendientes T05, T06, T07, T08, rescate ordinario, recuperación parcial T09.1–5 y GDD v0.33.0 (bloque16), instrumentación/retención T12/T14, recuperación Outbox T13, seguridad T11, landing primer hito T15. Void Utils aprobada, todavía sin repo ni paquete. Bocetos sintéticos, no valores de balance. Nombre candidato de tarea collectGameMetrics según T06.8. Siguiente T11 — Autenticación y seguridad. [T10](technical/administration.md) · [Cierre](technical/administration/11-validation-closure.md). T11 — Autenticación y seguridad. Consultar contratos de autenticación de juego/admin, HTTP, T06/T07, T08 y [cierre T10](technical/administration/11-validation-closure.md) antes de proponer subíndice. T01–T10 aprobados, no repetir. [Void Utils](technical/void-utils.md) forma parte de planificación T15. Sin implementación ni DDL. Pendientes: T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan vertical, landing primer hito. Preservar pendientes anteriores y GDD v0.33.0 parcial. Seguir [protocolo preventivo](continuity.md#protocolo-preventivo-de-continuidad-v0250). Renovar conversación dentro de Juegos tras verificar commit v0.30.0 (Void Universe 5), según acuerdo del usuario. Mantener metodología de subíndice, pausas, ZIP/instalador con --check, commit por usuario y verificación; no afirmar contador exacto de contexto.

## Checkpoint T11.1–3 — v0.31.0 (13/12/2026)

T11.1–3 aprobados (3/12), T01–T10 cerrados como diseño (10/15, 66,7 %); siguiente T11.4 — Sesiones HTTP y gestión de credenciales. 209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC. Argon2id 64 MiB/3/1 verificado por usuario en PHP CLI 8.6.0 (72,53 ms/66,63 ms), intl/mbstring/pcre OK, ICU 76.1; FPM y concurrencia pendientes. Verificación jugador exige token y password, única ampliación de entrada, sin rutas ni columnas nuevas. Plugin 2.1.0 publicado, integración T13 pendiente; contrato admin público ya aprobado. No código/DDL/pruebas reales de aplicación. Cinco proyectos principales, landing primer hito T15. Mantener pendientes de GDD v0.33.0 parcial, T05/T06/T07/T08/T09, rescate ordinario, fase gráfica C y revisión de vestigios; T12–15 intactos. Consultar [T11](technical/security.md), [registro SEC](technical/security/threat-register.md), [ciclo de cuentas](technical/security/03-account-lifecycle.md) y [evidencia CLI](technical/security/validation/php-cli-argon2id.md). No repetir T11.1–3. Sesiones opacas/JWT/cookies, caducidades y renovación HTTP todavía no decididas. Próxima pausa tras T11.6. El usuario realiza commits.

## Checkpoint v0.32.0 — T11.4–6

T11.1–6 aprobados (6/12, 50 %); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11.7 — Autorización y control de acceso. 212 tablas, 2177 columnas, 377 endpoints REST (209 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC. +3 tablas MFA (27 columnas), +1 columna admin_sessions, +1 REST juego, +5 REST admin desde v0.31.0. No DDL, código de producción ni pruebas de integración. Sesiones normales de jugador deslizantes7d, cookie30d renovable transparentemente sin rotación inicial, sin límite absoluto ni avisos; admin8h/30min, TOTP obligatorio y reauth5min. Plugin2.1.0: integración de diseño WS-S01–04, ticket HMAC versionado y proof, no cambio de presencia. Prevalece este checkpoint sobre resúmenes históricos. Mantener todos los pendientes previos: GDD v0.33.0 parcial, recuperación T09.1–5 parcial, T05 topología/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración y Outbox T13, T08 validaciones, fase gráfica C y revisión de 50 vestigios. T11.7–12 autorización, HTTP/navegador, criptografía, abuso, privacidad y cierre; T12 rendimiento, T13 pruebas reales, T14 Plesk/operación/copias/retenciones, T15 planificación de cinco proyectos y landing primer hito. Desarrollo público, juego restringido hasta v1, contratos públicos; no iniciar implementación hasta planificación aprobada.

Continuar por [T11.7](technical/security.md), revisar autorización, ownership, ámbitos, sanciones, audiencia por evento y catálogo admin con autenticación reciente. No rehacer T11.1–6. Próxima pausa tras T11.9.

## Checkpoint técnico v0.33.0 — T11.7–9

T11.1–9 aprobados (9/12, 75 %); T01–T10 cerrados como diseño (10/15, 66,7 %). Siguiente T11.10 — Protección contra abusos y trampas. 212 tablas, 2178 columnas, 377 endpoints REST (209 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 22 amenazas SEC y 15 middlewares candidatos de aplicación. +1 columna `event_resolution_runs.rng_seed` respecto a v0.32.0; ningún nuevo endpoint ni tabla. PHP 8.6 mínimo, `SortDirection` nativo, Sodium y arquitectura 64 bits comprobados en CLI del usuario; FPM e integración pendientes. T11.7: 28 rutas administrativas con autenticación reciente y política explícita por ruta; T11.8: CSP, CORS/CSRF, JSON estricto, caches y build mínimo; T11.9: cuatro familias independientes, cifrado MFA, rotación y RNG persistente. Sesión ordinaria jugador deslizante7d, cookie30d renovable sin caducidad absoluta ni avisos; admin8h/30min MFA obligatorio, reauth5min. Plugin 2.1.0, WS-S01–04 integradas en diseño. Cinco proyectos principales, desarrollo público y juego restringido hasta v1, landing primer hito. No DDL, código de producción ni pruebas de integración. Prevalece este checkpoint sobre resúmenes históricos, sin alterar sus referencias de validación.

Conservar pendientes: GDD v0.33.0 parcial (bloque16 y tablas numéricas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración real de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C arte equipo no combate y revisión editorial de vestigios. T11.10 cuotas y abuso; T11.11 privacidad/retención; T11.12 cierre; T12 rendimiento/índices/capacidad; T13 pruebas reales, recuperación, cobertura de rutas y vectores; T14 despliegue, Plesk, HTTPS, CSP, configuración privada, backups y rotación/recuperación; T15 plan incremental. No reemplazar contratos RNG ni resolver por inferencia los pendientes. Próxima pausa tras T11.12, TDD v0.34.0.

## Checkpoint técnico v0.34.0 — cierre T11

T01–T11 cerrados como diseño (11/15, 73,3 %); T11.1–12 aprobados (12/12). Siguiente T12 — Rendimiento, caché y escalabilidad. 213 tablas, 2186 columnas, 378 endpoints REST (210 juego, 168 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 22 amenazas SEC con controles diseñados (no verificados), 28 rutas de reauth, 5 familias criptográficas, 14 sugerencias OFW10 y 5 mejoras plugin (4 publicadas, 1 aplazada). T11 añade 4 tablas/37 columnas/7 REST desde v0.31.0; respecto a v0.33.0 +1 tabla `security_rate_limits` (8 columnas), +1 REST cierre cuenta, 6 columnas existentes pasan a nullable y estado admin `retired`. 15 middlewares distintos: en T11.10 se amplía RateLimitMiddleware ya incluido en los 14 de T04, no se duplica; la cifra 16 de la propuesta oral contabilizaba dos veces el mismo middleware. No DDL, código de producción ni pruebas de integración. [Cierre T11](technical/security/12-validation-closure.md).

Conservar todos los pendientes previos: GDD v0.33.0 parcial (bloque16 y tablas numéricas exactas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración real de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C equipo no bélico y revisión editorial de 50 vestigios. T12 índices, EXPLAIN, límites/capacidad, contención, memoria/Argon2id y aislamiento del servidor compartido; T13 cobertura/contratos/seguridad/concurrencia/retención; T14 Plesk, FPM, proxy, claves, backups, reconciliación de cierres/revocaciones, permisos, correo y privacidad; T15 plan vertical de cinco proyectos, dos librerías auxiliares pendientes, landing primer hito. Añadir páginas públicas `/terms` y `/privacy`, textos versionados/revisados, aceptación expresa de versión de términos (persistencia y contrato por diseñar en T15, no contabilizados), información de cookies y canal de derechos. Antes de abrir registro público validar puertas de seguridad, integridad, navegador, operación y privacidad. No implementar hasta planificación aprobada. Usuario realiza commits. Este checkpoint prevalece sobre cifras/pendientes históricos sin reescribir evidencias previas.

## Checkpoint técnico v0.35.0 — T12.1–3

T01–T11 cerrados como diseño (11/15, 73,3 %); T12.1–3 aprobados (3/10, 30 %). Siguiente T12.4 — Rendimiento de la API REST. 213 tablas, 2186 columnas, 378 REST (210 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 22 amenazas SEC, 15 middlewares distintos, 5 familias criptográficas, 28 rutas de reauth, 14 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), 330 recursos gráficos y 5 proyectos principales. Sin cambios de esquema, API, dependencias, configuración ni código de producción. [T12](technical/performance.md).

Decisión expresa: servidor actual para desarrollo, primera implantación y pruebas privadas con 5–10 usuarios autorizados (funcionalidad, textos, experiencia, equilibrio); no dimensionar para lanzamiento público. Si las pruebas son satisfactorias y se aprecia potencial, decidir después nuevo servidor y dominio propio; lanzamiento no comprometido. Código/documentación públicos, entorno jugable restringido; landing primer hito. Los escenarios 25/100/250/500 son referencias futuras, no requisitos de la prueba privada. Diagnóstico pasivo de 13/12/2026, LXC y dos CPU lógicas visibles, 4 GiB, MemAvailable 2608 MiB en una captura, 30 GiB disco asignado; métricas globales no atribuibles sin verificar, última muestra /init.scope no global. No prueba de estrés ni capacidad demostrada. Presupuesto incremental orientativo 512–768 MiB y 2 GiB disco; FPM ondemand 3 hijos candidato, no aplicado. MariaDB buffer pool 128 MiB, max_connections151 y durabilidad actual sin modificaciones. Registro de índices candidatos y pruebas DBPERF-01–15, pendientes DDL/EXPLAIN/ANALYZE. [Evidencia](technical/performance/validation/server-baseline.md).

Mantener todos los pendientes previos: GDD v0.33.0 parcial (bloque16 y tablas numéricas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C gráfica y revisión editorial de50 vestigios. T11 seguridad, privacidad, cierre de cuenta, aceptación/versionado de términos, páginas /terms y /privacy, revisión legal y recuperación siguen pendientes de implementación y validación. T12.4 REST, T12.5 caché, T12.6 worker, pausa v0.36.0; T12.7 WS/Outbox, T12.8 frontend, T12.9 crecimiento, T12.10 cierre y v0.37.0. T13 pruebas reales, T14 Plesk/cgroups/operación/secretos/restauración, T15 planificación de cinco proyectos y landing. No iniciar implementación hasta plan aprobado. Prevalece este checkpoint sobre resúmenes históricos sin alterar sus evidencias.

## Checkpoint técnico v0.36.0 — T12.4–6

T01–T11 cerrados como diseño (11/15, 73,3 %); T12.1–6 aprobados (6/10, 60 %). Siguiente T12.7 — WebSocket, presencia y Outbox. 213 tablas, 2186 columnas, 378 REST (210 juego, 168 admin), 119 cálculos previos, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 notificaciones, 22 amenazas SEC, 15 middlewares distintos, 5 familias criptográficas, 28 rutas de reauth, 17 sugerencias OFW10 (+3), 5 mejoras plugin (4 publicadas, 1 aplazada), 330 recursos gráficos y 5 proyectos principales. 18 índices candidatos registrados en v0.35.0 intactos. Sin cambios de esquema, API, dependencias, configuración ni código de producción. [T12](technical/performance.md).

T12.4: ORM OFW para entidades simples; SQL especializado PDO vía ODB::getInstance, proyecciones autorizadas, agrupación y paginación. OFW-S15 caché de resultados (desactivar en ApiVoid, mantener metadatos); S16 instrumentación SQL opcional. T12.5: reglas y generación por versión inmutable, autoridad MariaDB, barrera T06, caché explícita acotada, OCache candidato sólo para datos regenerables, sin Redis ni persistencia privada del navegador. T12.6: un worker secuencial, polling 5s desarrollo/1s pruebas privadas/250ms experimental, espera adaptativa, lotes100/1000ms, candidatos refresco250ms candidato, reparto6/3/1 por selección, claims individuales y causalidad intacta. S17 mejora de robustez de OCache, no bloqueante. 12 RESTPERF + 12 CACHE + 14 WORKERPERF = 38 escenarios adicionales, no ejecutados. Revisión estática OFW9.12.1/10.x-dev; no benchmark ApiVoid, no afirmar que sugerencias ya estén implementadas. [Sugerencias OFW](technical/ofw-suggestions.md).

Servidor actual OVH/Plesk para desarrollo, primera implantación y pruebas privadas5–10 usuarios; posible lanzamiento público sólo tras evaluación, servidor mejor y dominio propio por decidir. No dimensionar para 500 ni generar estrés en servidor compartido. Conservar baseline v0.35.0, cgroups global/FPM efectivo pendientes T14. Presupuestos candidatos no configuración efectiva. Sin cambios de reglas jugables.

Mantener todos los pendientes previos: GDD v0.33.0 parcial (bloque16 y tablas numéricas), T09.1–5 recuperación parcial, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración de autorización y recuperación Outbox, T08 validación de navegador/PWA, fase C gráfica y revisión editorial de50 vestigios. T11 seguridad, privacidad, cierre de cuenta, aceptación/versionado de términos, páginas /terms y /privacy, revisión legal y recuperación siguen pendientes de implementación y validación. T12.7 WS/Outbox, T12.8 frontend, T12.9 crecimiento, T12.10 cierre y v0.37.0. T13 pruebas reales, T14 Plesk/cgroups/operación/secretos/restauración, T15 planificación de cinco proyectos y landing. No iniciar implementación hasta plan aprobado. Prevalece este checkpoint sobre resúmenes históricos sin alterar sus evidencias.

## Checkpoint técnico v0.37.0 — cierre T12

T01–T12 cerrados como diseño (12/15, 80 %); T12.1–10 aprobados (10/10); siguiente T13 — Tests y simulaciones (pruebas, integración y calidad). Diseño funcional 15/15, conservando recuperación parcial GDD v0.33.0. 213 tablas, 2186 columnas, 378 REST (210 juego, 168 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 22 amenazas SEC, 15 middlewares distintos, 5 familias de claves, 28 rutas de reauth, 330 activos gráficos (325 WebP y 5 PNG), cinco proyectos principales. 17 sugerencias OFW10, 5 mejoras plugin (4 publicadas, 1 aplazada), investigación de backpressure sin contabilizar WS-S06. 18 índices candidatos y 105 escenarios de rendimiento previstos, ninguno ejecutado sobre ApiVoid. Sin DDL, código de producción, nuevas dependencias, tablas, columnas ni rutas.

[T12](technical/performance.md) · [Registro de benchmarks](technical/performance/benchmark-registry.md) · [Cierre](technical/performance/10-validation-closure.md). Servidor actual para desarrollo y pruebas privadas con 5–10 usuarios; posible lanzamiento público condicionado a evaluación, servidor mejor y dominio propio. No decidir aún si se conserva el universo privado, informar de posible reinicio antes de pruebas. Un worker/WS, sin Redis ni broker. Presupuestos candidatos no garantías. No implementar antes de T15 aprobado.

Preservar pendientes anteriores: bloque16 y tablas numéricas GDD parcial, recuperación T09.1–5, T05 topología/ámbitos/catálogos/autonomía/recuperación/balance, rescate ordinario, T06 locks/dependencias/identidades/canonicalización/transiciones, T07 integración autorización y recuperación Outbox, T08 navegador/PWA, fase C gráfica y revisión editorial 50 vestigios, T11 seguridad/privacidad/cierre de cuenta/términos y páginas /terms y /privacy, revisión jurídica, recuperación y registro independiente. T13 pruebas y contratos, T14 Plesk/cgroups/operación/secretos/restauración, T15 planificación de cinco proyectos y landing pública primer hito. Prevalece este checkpoint sin borrar evidencias históricas.

## Consolidación R01.1–3 y T13 — v0.38.0

Checkpoint 13 de diciembre de 2026: GDD v0.33.1 parcial (recuperación del bloque 16, no cierre documental completo), TDD v0.38.0. [R01](design-consolidation.md) 3/9 aprobados, siguiente R01.4 — Economía, extracción y equilibrio. [T13](technical/testing.md) 2/12 aprobados, T13.3 presentado y preservado como propuesta sin confirmación expresa; retomar después de R01.9. Funcional 15/15 aprobado (recuperación parcial), técnico T01–12 12/15 (80 %). Mantener los 119 IDs y precisiones hasta auditoría R01.9. 213 tablas, 2186 columnas, 378 REST (210 juego, 168 admin), 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 22 SEC, 15 middlewares, 5 familias claves, 28 rutas reauth, 330 recursos publicados (325 WebP/5 PNG), 58 WebP no bélicos pendientes, 41 naves, 93 componentes, 16 modificadores, 18 sugerencias OFW10 (S18 propuesta aceptada para backlog, no implementada), 5 plugin WS (4 publicadas 2.1.0, S05 aplazada), investigación backpressure sin ID, 18 índices candidatos, 105 escenarios rendimiento previstos, 12 TESTENV aprobados y 16 UNIT propuestos (28 previstos), 0 pruebas sobre las aplicaciones. [Catálogos](catalogs/ship-stats.json), [componentes](catalogs/components.json), [raza](catalogs/race-modifiers.json) y [referencia matemática](consolidation/validation/README.md): 7128 combinaciones propulsión, 7 Specter y 6+6 garantías de autonomía bajo cotas. No DDL, código de producción ni rutas nuevas.

Mantener pendientes explícitos del checkpoint anterior excepto lo concretado en R01.1–3. R01.4 extracción RES-03, precios/versionado, misiones, recuperación/abuso y equilibrio; R01.5 topología/ámbitos RNG/catálogos; R01.6 locks/causalidad/identidades/correlaciones/transiciones/JSON estricto/idempotencia; R01.7 T09.1–5 parcial; R01.8 arte C y revisión 50 vestigios; R01.9 consolidación. R01.3 fija política de rescate y suministro, no garantiza liveness: comprobar oportunidades remotas circulares, ingresos suficientes, saldo comprometido, DTO/auditoría/locks; T13 probar. T07 presencia/autorización/Outbox, T08 navegador/PWA, T11 seguridad/privacidad/cierre cuenta/FK/retención/aceptación términos versionados y páginas /terms /privacy, revisión jurídica, recuperación y registro independiente, T14 Plesk/cgroups/FPM/HTTPS/CSP/secretos/restauración/operación, T15 planificación de cinco proyectos y landing pública primer hito; pruebas privadas 5–10 usuarios, posible reset comunicado, sin compromiso de conservar universo. No iniciar implementación hasta T15 aprobado. El usuario aplica, revisa y publica; no escribir GitHub directamente. Siguiente pausa documental tras R01.6 o antes si volumen elevado. Prevalece este checkpoint sobre resúmenes históricos sin borrar acuerdos/evidencias.

Método de trabajo: un apartado cada vez, propuesta explícita y confirmación; distinguir valores recuperados, reconstruidos, ilustrativos y evidencia ejecutada; explicar matemáticas/concurrencia; no sustituir reglas aprobadas sin pedir decisión. Código inglés tipado estricto, SQL comentarios español, OFW OConfig/ODB::getInstance(), conservar separación de repos, sin librerías UI externas. Antes de actualización verificar head, preparar ZIP con instalador --check, guardas de hashes, pruebas reproducibles e idempotencia. Usuario confirma subida antes de continuar. No presentar resultado futuro ni marcar T13.3 aprobado por silencio.

## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

**Checkpoint histórico de esta versión:** 14/12/2026 · GDD v0.33.2 parcial · TDD v0.39.0. R01.1–6 aprobados (6/9,66,7%), siguiente **R01.7 — Sistema visual e interfaz**, después R01.8 contenido/arte y R01.9 auditoría final. T01–12 cerrados (12/15,80%); T13.1–2 aprobados (2/12,16,7%), T13.3 preservado como propuesta sin aprobación expresa, T13.4–12/T14/T15 pendientes. Diseño funcional 15/15 aprobado, recuperación bloque16 todavía parcial. No implementación hasta T15 aprobado.

[Índice R01](design-consolidation.md) · [Economía](consolidation/04-economy-extraction.md) · [Procedural](consolidation/05-procedural-generation.md) · [Motor](consolidation/06-engine-consistency.md) · [Registro técnico](consolidation/07-engine-registry.md) · [Validación](consolidation/validation/r01-4-6/README.md). RES-03 uniforme entera inclusiva, producto exacto y floor único con mínimo potencial1, límites natural/carga al final; precios y natal conservados; ECO-11 estructura preservada al cambiar equipo inicial, snapshot coherente. R01.4 prevalece sobre R01.3: ingresos futuros no garantizados y centros remotos recomendación, no veto absoluto rescate; saldo total<500 para asistencia; respetar compromisos legítimos. R01.6 formaliza revalidación y efectos atómicos. R01.5 planificador conjunto con retroceso, grados viables 15/45/40, preferencia nuevo85/existente15, 2516 desplazamientos, franjas, ámbitos/catálogo real, snapshot canónico y versionado. R01.6 jerarquía14 niveles, filas padre, causalidad/precursor, identidad y correlación, JSON estricto/idempotencia, RNG histórico, Outbox parcial y seis políticas de transición. Precisiones y límites en documentos especializados, no eliminar evidencias antiguas.

Magnitudes vigentes: 213 tablas,2186 columnas,378 REST (210 juego,168 admin),119 IDs cálculo históricos,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,22 amenazas SEC (7 críticas/15 altas diseñadas),15 middlewares,5 familias de claves,28 rutas reauth,41 naves (36+5),93 componentes,16 modificadores,19 familias componentes,25 recursos,330 gráficos (325 WebP/5 PNG),58 WebP pendientes,18 sugerencias OFW10 (ampliar S04/12/13; no S19),5 plugin WS (S01–04 publicadas2.1.0, S05 aplazada), investigación backpressure sin ID,18 índices candidatos,105 escenarios rendimiento previstos y28 T13 (12 TESTENV aprobados/16 UNIT propuestos),0 pruebas sobre aplicaciones. Nuevas referencias aisladas reproducidas: 6 economías natales,9 hangares,46500 compraventas mismo coeficiente,300 nodos resueltos,5000 talleres/59601 productos/119449 stock/465000 coeficientes,128000 combinaciones de reservas,120 permutaciones de JSON,24 de locks,6 inválidos. Sin DDL, nuevos endpoints/tablas/columnas/dependencias o IDs cálculo.

Pendientes reales: T09.1–5 tokens/UI/fabricantes/landing/responsive R01.7; 58 imágenes no bélicas, NPC nombres/biografías/diálogo, 50 vestigios revisión editorial, catálogos de misión/progresión R01.8; R01.9 revisión fila a fila119 IDs, estados históricos, consistencia y huecos. R01.5/6 no declaran exhaustivos los ámbitos ni la matriz física de locks/FK, identidad presencia, framing RNG fuera de operations (gramática minúscula y fechas T/Z deben conciliarse sin modificar contrato), efectos permanentes por dominio, parser PHP, transiciones específicas, DTO/auditoría emergencia, cierre cuenta/retención, recuperación Outbox/admin. T13 pruebas reales, T14 Plesk/cgroups/FPM/HTTPS/CSP/secretos/restauración/operación, T15 planificación de cinco proyectos y landing pública /terms /privacy primer hito, aceptación términos versionados y revisión jurídica. Sin garantía demostrada de liveness/ausencia de abuso ni equilibrio integral. Conservar supuestos y evidencia, distinguir diseño de implementación. Usuario aplica/revisa/publica, no escribir GitHub directamente. Próxima pausa tras R01.9 o antes por volumen. Método: un apartado cada vez con aprobación, continuidad y ZIP preflight/--check, código inglés estricto, SQL comentarios español, OConfig/ODB, sin librerías UI externas.

## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.3 (cierre de recuperación aprobada, no recuperación literal del chat), TDD v0.40.0, R01 9/9 aprobado. 15/15 bloques funcionales v1, bloque09 aplazado, T01–12 diseño 12/15 (80%), T13.1–2 2/12 (16,7%), T13.3 propuesta preservada. Próximo trabajo inmediato: fase gráfica C en conversación actual según decisión del usuario, después retomar T13.3. No comenzar implementación hasta T15 aprobado. Las advertencias anteriores de recuperación parcial son históricas, no repetir R01 ni asumir que los textos perdidos se recuperaron literalmente. Consultar [auditoría y pendientes](consolidation/12-final-audit.md), [R01](design-consolidation.md), [119 reglas vigentes](technical/calculation-rules-current.md), [referencia](consolidation/validation/r01-7-9/README.md).

R01.7: [interfaz](consolidation/08-interface-design.md), [landing ES](consolidation/09-landing-copy.md), [tokens y perfiles](catalogs/visual-design.json). R01.8: [NPC/misiones/progresión](consolidation/10-content-missions.md), [catálogo editorial NPC](catalogs/npc-editorial-es.json), [misiones](catalogs/mission-generation.json), [fase C](consolidation/11-equipment-art-phase-c.md), [manifiesto arte](catalogs/equipment-art-phase-c.json). R01.9 cierra redondeos, déficit real tras repostaje manual, RNG externo compatible, catálogo reducido, identidad de objetivos, canonicalización y transiciones. No sustituir evidencias históricas ni validar implementación por diseño.

213 tablas,2186 columnas,378 REST (210 juego,168 admin),119 reglas,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,22 amenazas SEC (7 críticas/15 altas diseñadas),15 middlewares,5 familias de claves,28 rutas reauth,41 naves (36+5),93 componentes,25 recursos,16 modificadores,36 NPC natales con biografías y saludos,108 retratos,42 logros,50 vestigios,330 gráficos publicados (325 WebP/5 PNG),58 pendientes en12 lienzos,18 sugerencias OFW10,5 plugin WS,18 índices candidatos,105 escenarios rendimiento previstos,28 T13 previstos (12 TESTENV aprobados/16 UNIT propuesta),0 pruebas sobre aplicaciones. Sin DDL, nuevos endpoints/tablas/columnas/dependencias ni IDs cálculo. No promesa de equilibrio, liveness ni seguridad/concurrencia verificadas.

Trabajo: un apartado cada vez con aprobación, pausa ZIP + instalador Python `--check`, usuario aplica/revisa/publica; no editar GitHub directamente. Código inglés tipado estricto, SQL comentarios español, OConfig/ODB, monolito REST+WS+worker con MariaDB, UI propia, cinco proyectos principales más librerías independientes. T13.3 siguiente técnico tras artes; T13.4–12/T14/T15 y /terms /privacy primer hito según auditoría. Conservar supuestos, catálogos y fuentes. Si hay discrepancia no resuelta, consultar usuario antes de alterar reglas.

## Checkpoint v0.41.0 — T13.3–5 y cierre gráfico C (14/12/2026)

**Checkpoint histórico v0.41.0:** GDD v0.33.4 (cierre gráfico, sin cambio funcional), TDD v0.41.0, funcional 15/15, R01 9/9, técnico T01–12 12/15 (80 %). T13.1–5 aprobados (5/12, 41,7 %); siguiente T13.6 — WebSocket, AsyncAPI, presencia y Outbox. 72 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 18 sugerencias OFW, 5 plugin WS. Sin DDL, código de producción, nuevas dependencias, reglas, tablas, columnas ni rutas. T13.6–12, T14 y T15 pendientes; landing pública y /terms /privacy primer hito, no implementar antes de T15. Los checkpoints anteriores son históricos, no reabrir R01.

Fase gráfica C cerrada: 12/12 lienzos, 58/58 WebP no bélicos publicados y aprobados (15 motores de pulso, 18 hipermotores, 10 depósitos, 5 CargoGrid, 5 extractores minerales, 5 gaseosos). Relay III–V y CargoGrid I–V corregidos. 93/93 componentes ilustrados (35 bélicos + 58 no bélicos). Inventario consolidado: 388 recursos (383 WebP + 5 PNG), sin recortes pendientes. Las 58 rutas se comprobaron en la conversación anterior según el checkpoint de continuidad; commit de publicación 51a962efe57cb4e8791626785b80ef923add32a5. Esta pausa no genera imágenes ni certifica dimensiones o contenido binario.

[T13 y registro](technical/testing.md). Aclaración expresa del usuario (T13.4): OFW 10 busca mantener retrocompatibilidad sin breaking changes que obliguen a reescribir aplicaciones existentes; si hay ajustes necesarios, utilizar su sistema de migraciones. Las pruebas verifican regresiones y capacidades de la versión realmente instalada, no presuponen una reescritura. No confundir migración del framework con migraciones SQL de ApiVoid; mantener sus contratos y 18 sugerencias existentes.

Próxima pausa ordinaria tras T13.8. Mantener los pendientes de ejecución de T13.3–5, matriz física y validador OpenAPI; no confundir aprobación de diseño con pruebas superadas.

## Checkpoint v0.42.0 — T13.6–8 (14/12/2026)

**Checkpoint histórico v0.42.0:** GDD v0.33.4 sin cambio funcional ni gráfico, TDD v0.42.0, funcional 15/15, R01 9/9, técnico T01–12 12/15 (80 %). T13.1–8 aprobados (8/12, 66,7 %); siguiente T13.9 — Seguridad, privacidad y prevención de abusos. 172 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT, 30 WSINT, 24 CONC, 14 REC, 32 SIM), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 388 recursos gráficos (383 WebP +5 PNG), 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). T13.9–12, T14 y T15 pendientes; siguiente pausa ordinaria tras T13.11 y cierre T13.12 aparte. Landing pública y /terms /privacy primer hito; no implementar antes de T15 aprobado. Sin DDL, código de producción, nuevas dependencias, tablas, columnas, reglas, endpoints ni acciones. Checkpoints anteriores históricos. No reabrir R01 ni fase C.

[T13 y registro](technical/testing.md) · T13.6–8 aprobados; T13.6: resultados detallados plugin2.1.0, vacío/denegación legítima concluye, fallo técnico transitorio sin accepted reintento vigente/presupuesto, parcial ordinario con accepted concluye con incertidumbre observable y resync, no reenviar a todo canal. Aborto/configuración/error permanente clasificar todos contadores/motivo, requires_review si no se puede concluir, expiry si pierde utilidad. accepted no es ACK, transportFailures no garantiza cero bytes. Controles internos convergentes al estado actual, no expiry ordinario. Caída BD suspende nuevas reclamaciones, backoff de infraestructura; no incrementar por selección/aplazamiento, conservar intento reclamado confirmado salvo evidencia inequívoca de no confirmación, no decrementar por suposición. CLI interna auditada limitada a destino requires_review, revalidar vigencia, motivo, identidad, audiencia y fencing, un intento manual sin reset ni cambio UUID, fallo vuelve a review; vencidos resolver sin envío, no reabrir terminales. Sin ruta nueva ni reusar retry-work. Permisos/interfaz/auditoría detallados T14/T15.

Identidad TTL de vencimiento agregado aprobada T13.7: `ev1:presence:ttl:<playerId>:<gameplayEpoch>:<connectionEpoch>:<revision>:<effectiveAt>`, decimal canónico positivo, fecha UTC ms, ASCII case-sensitive, máximo112 bytes con INT UNSIGNED + tres BIGINT positivos y fecha24; límite128. Candidato, no prueba de desconexión; revalidar y conservar hueco histórico real, no descartar por revisión mayor sin comprobar. Cierres/revocación/generación no se fuerzan a este formato, identidades adicionales pendientes si requieren registro.

T13.7: 24 CONC +14 REC aprobados/previstos; MariaDB real, conexiones/procesos independientes, barreras de prueba y fallos controlados, ambos órdenes, estado final e invariantes. Conservar 14 niveles/LockPlan, fechas efectivas, reservas, fencing, commit incierto, reintentos por paso y caída infra diferenciada, recuperaciones administrativas existentes. Matriz física por tabla/ordinal/FK/índice e identidades de efecto pendientes T15 antes de implementar cada dominio. No pruebas reales ejecutadas.

T13.8: 32 SIM aprobados/previstos; seis corredores integrados desde natales reales, políticas de exploración, tamaños candidatos1000/10000/100000 resueltos condicionados a coste, cinco perfiles×seis civilizaciones, horizontes1/5/10/25/50h y poblaciones1/6/30/100/500 agentes. Tiempo natural/conectado/activo, sólo conocimiento legítimo, no bots reales. Invariantes estrictos vs distribución estadística vs experiencia humana; economía/escasez, autonomía y recuperación, arbitraje, misiones/vestigios, combate, comparación versionada. No cambio automático ni garantía universal de recuperación/equilibrio; simulación integrada pendiente. Referencias aisladas v0.42.0 no pruebas de aplicación ni carga.

OFW10 retrocompatible conforme aclaración v0.41.0; no reescritura prevista. T13.9 seguridad/privacidad/abuso a continuación.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

**Checkpoint histórico v0.43.0:** GDD v0.33.4 sin cambio funcional ni gráfico, TDD v0.43.0, funcional 15/15, R01 9/9, técnico T01–12 12/15 (80 %). T13.1–11 aprobados (11/12, 91,7 %); siguiente T13.12 — Validación conjunta, rendimiento, criterios de aceptación y cierre. 260 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT, 30 WSINT, 24 CONC, 14 REC, 32 SIM, 36 SECVAL, 36 UIVAL, 16 QAVAL), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 388 recursos gráficos (383 WebP +5 PNG), 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). T13.12, T14 y T15 pendientes; cierre documental T13.12 separado. Landing pública y /terms /privacy primer hito; no implementar antes de T15 aprobado. Sin DDL, código de producción, nuevas dependencias, tablas, columnas, reglas de juego, endpoints ni acciones. Checkpoints anteriores históricos. No reabrir R01 ni fase C.

[T13 y registro](technical/testing.md) · T13.9: 36 SECVAL previstos, trazabilidad 22 SEC y familias T11, pruebas diferenciales privacidad, autorización por ruta/relación, retención y revocación, cierre irreversible/liquidación, restauración y registro protegido T14. AAD, nombres reservados y matriz física liquidación pendientes; cinco puertas T11 no verificadas; términos aceptación versionada T15, revisión jurídica pendiente.

Discrepancia de X-Void-Expected-Session-Id con sesión autenticada del ámbito: HTTP 409 SESSION_CONTEXT_CHANGED antes de efectos/entrega, sin datos de nueva identidad; limpiar contexto anterior, invalidar generaciones, consultar sesión sin ID anterior; no replay ni logout de sesión nueva. Bootstrap/login/flujos sin sesión no requieren valor previo, excepciones explícitas, no bypass en comandos.

Token Bucket MariaDB 1 petición cada T ms enteros: coste T unidades, capacidad B*T, 1 unidad/ms, incremento min(max(0,delta),capacidad-unidades), saturar, referencia no retrocede; aritmética exacta y validar overflow/productos, transacción independiente de negocio. No nueva columna; no aplicar a proxy/ventanas funcionales; transición de configuración/reloj T14 sin reinterpretar antiguos ni reset. SECVAL-23/24.

T13.10: 36 UIVAL previstos; Vitest/TestBed/Playwright y dispositivos físicos, 108 cabinas×8 viewports×2 movimientos=1728 combinaciones teóricas, cobertura estructural completa en cambios visuales relevantes y capturas selectivas, WCAG AA objetivo, pseudolocalización dev-only, pruebas paquetes consumidores, mapa BigInt/LOD, órbita determinista/reloj, dos builds PWA, labs excluidos. Admin sin SW, preview sin juego, dispositivos modernos. PRNG visual/perfiles/escala, tolerancias, watchdog repetido/umbral de corrección y versiones mínimas pendientes; no pruebas Angular ni dispositivos ejecutadas.

T13.11: 16 QAVAL previstos; comandos composer lint/test/test:integration/test:contract/test:concurrency/test:coverage/test:all/check y npm lint/typecheck/test/watch/integration/coverage/e2e/build/check según proyecto. Cobertura orientativa líneas/ramas: motores puros/Utils95/90, economía/reservas/seguridad90/85, UI/estado/servicios85/80, ordinario80/75; umbrales tras medición, P0 no compensable. CI independiente reproducible lockfiles, PHP8.6/MariaDB12.3.3, Node26.15.0, permisos mínimos/SHA acciones, sin secretos/runner OVH, artefactos14/30d, flaky P0/P1 no superado, manifiesto conjunto, release y CD deliberados; PHPStan/mutation testing candidatos. T14 despliegue/rollback, T15 plan.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.4 sin cambio funcional ni gráfico, TDD v0.44.0, funcional 15/15, R01 9/9, técnico T01–13 13/15 (86,7 %). T13.1–12 aprobados (12/12, 100 %); siguiente T14 — Infraestructura, despliegue y monitorización. 288 escenarios T13 aprobados/previstos (12 TESTENV, 16 UNIT, 20 DBINT, 24 RESTINT, 30 WSINT, 24 CONC, 14 REC, 32 SIM, 36 SECVAL, 36 UIVAL, 16 QAVAL, 28 E2E), 0 ejecutados en las aplicaciones. 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 eventos públicos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 388 recursos gráficos (383 WebP +5 PNG), 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). T14 y T15 pendientes. Landing pública y /terms /privacy primer hito; no implementar antes de T15 aprobado. Sin DDL, código de producción, nuevas dependencias, tablas, columnas, reglas de juego, endpoints ni acciones. Checkpoints anteriores históricos. No reabrir R01 ni fase C.

[T13 y cierre](technical/testing.md) · T13.12: 28 E2E previstos; pila real y manifiesto por versión, contextos independientes, reloj test aislado, invariantes y autorización además de UI. A0 landing, A1 hito vertical, A2 privado5–10 (capacidad no probada), A3 lanzamiento v1 con cinco puertas T11 superadas (actualmente0/5), revisión legal, capacidad y margen medidos. Definición de terminado 8 condiciones aplicables, P0 bloqueante, P1 bloqueante para alcance, no concluir skip/flaky ni trasladar evidencia automáticamente. 105 PERF preservados, no SLA ni estrés servidor compartido; conservar referencias históricas. T14 infraestructura, operación, secretos, restore reconciliado y privacidad; T15 plan vertical, orden físico FK/locks, contratos y pendientes, aceptación términos versionada y landing primero.

DeadlineMonitorService: primera consulta tras vencimiento +2s turno/operación/Nul, +5s misión/publicación visible, adaptar a perfil worker/outbox. Si pendiente, siguientes esperas 2/4/8/16/30s, luego30s mientras necesario; desde final de consulta, una equivalente en curso, respetar Retry-After, sustituir/retirar vigilancia por confirmación o pérdida de contexto. No polling permanente ni mutaciones al llegar a cero. Configurable, T12 mide; umbral de corrección reloj pendiente.

## Checkpoint v0.45.0 — T14.1–3 (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.4, TDD v0.45.0, funcional 15/15, R01 9/9 cerrado, fase C 388/388 cerrada (383 WebP +5 PNG), técnico T01–13 13/15 (86,7 %). T13 cerrado 12/12, T14.1–3 aprobados (3/12, 25 %); siguiente T14.4 — Procesos permanentes, systemd y tareas periódicas. T15 pendiente. 288 escenarios T13 aprobados/previstos (0 ejecutados en aplicaciones), 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 acontecimientos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). 38 decisiones INF de infraestructura, no escenarios adicionales. Sin cambios GDD, DDL, código de producción, nuevas dependencias, tablas, columnas, reglas, endpoints ni acciones. No reabrir R01 ni fase C; preservar pendientes históricos. No implementar antes de T15 aprobado, landing A0 con /terms y /privacy primer hito sin backend/DB/WS/SW jugable ni bibliotecas pendientes.

[T14](technical/infrastructure.md) · [Registro INF](technical/infrastructure/decision-registry.md) · [Baseline T14](technical/infrastructure/validation/server-baseline.md). T14.1 rectificación expresa: desarrollo local, subir versiones preparadas a OVH, una única instalación jugable private para 5–10 usuarios, capacidad no demostrada. Dominios: void.osumi.es landing, void-dev.osumi.es juego privado, apivoid.osumi.es API/WS, voidadmin.osumi.es admin, voidui.osumi.dev showcase; usuario confirma creación subdominios tratados, no DNS/TLS/despliegue verificados. No -private, apivoid-dev ni voidadmin-dev necesarios. Dominio lanzamiento candidato voiduniversegame.com indicado por usuario, sin compra/decisión final. Cinco perfiles, DB/credenciales/secretos/estado/CLI aislados, test/bench temporal, app vs migraciones, backups externos existentes, no decisión continuidad progreso privado.

T14.2: 14/12 14:14:17 UTC, cgroup2 raíz visible, LXC kernel6.17.13-1-pve, CPU6,8 nproc2, cpu.max max100000 y throttling0 locales, memory.max/high max, límites superiores no observables. MemAvailable2546/4096MiB, swap0, current raíz1964,13MiB, peak4096,47MiB. oom_kill1 raíz/system.slice jerárquico, no sumar, fecha/causa/proceso desconocidos, baseline para delta; no alerta por histórico. PSI CPU some avg10/60/300 3,03/4,02/3,18%, memoria0, no utilización CPU. Disco30G/19G usados/12G disponibles/64%, inodos3%. Presupuesto incremental512–768MiB y2GiB disco, 1778MiB disponibles hipotéticos tras768, sin garantía. No estrés ni ajustes globales; void.slice candidato, systemd binario no en PATH, comprobar systemctl/PID1/permisos T14.4; FPM/MariaDB efectivos pendientes. Conservar evidencia T12 y no publicar identificadores privados.

T14.3: Nginx sin Apache sólo sitios propios, frontends estáticos y PHP off, ApiVoid document root public, FPM8.6 ondemand 3 hijos/30s idle/500 requests/128M/30s ejecución candidatos. WS CLI loopback puerto8080 candidato y /ws WSS, Outbox integrado según T07/T12.7 (no daemon separado), heartbeat T11 intacto, proxy120s, eliminar Cookie/Authorization hacia WS. Lista IP privada/admin separada como primera opción condicionada; VPN/proxy si inviable, conservar auth/MFA y registro general deshabilitado. Contratos públicos selectivos, CORS exacto sin duplicados, cookie __Host- Secure HttpOnly Strict, CSP/headers por app, TLS1.2/1.3 y certificados Plesk, HSTS por subdominio. Fallback Angular sólo navegación, 404 real recursos inexistentes, cache por clase, gzip selectivo, REST2MiB perímetro candidato con límites T11 intactos, timeouts técnicos, desarrollo local HTTP/WS y modalidad HTTPS/WSS para integración. Sin configuración aplicada ni validación real. Pendientes T14.4–12: systemd, tareas, secretos/permisos, deploy/rollback, monitorización/alertas, backups externos y restauración reconciliada de cierres/revocaciones/tokens consumidos, privacidad y operación. Puertas T11 0/5 verificadas; T15 orden vertical, términos aceptación versionada y pendientes previos.

## Checkpoint v0.46.0 — T14.4–6 (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.4, TDD v0.46.0, funcional 15/15, R01 9/9 cerrado, fase C 388/388 cerrada (383 WebP +5 PNG), técnico T01–13 13/15 (86,7 %). T13 cerrado 12/12, T14.1–6 aprobados (6/12, 50 %); siguiente T14.7 — Monitorización, métricas y comprobaciones de salud. T15 pendiente. 288 escenarios T13 aprobados/previstos (0 ejecutados en aplicaciones), 105 PERF y 22 amenazas SEC independientes. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 acontecimientos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada). 86 decisiones INF de infraestructura aprobadas, no escenarios adicionales. Sin cambios GDD, DDL, código de producción, nuevas dependencias, tablas, columnas, reglas, endpoints ni acciones. No reabrir R01 ni fase C; preservar pendientes históricos. No implementar antes de T15 aprobado, landing A0 con /terms y /privacy primer hito sin backend/DB/WS/SW jugable ni bibliotecas pendientes.

[T14](technical/infrastructure.md) · [Registro INF](technical/infrastructure/decision-registry.md) · [Baseline T14](technical/infrastructure/validation/server-baseline.md). T14.4: usuario confirma PID1 systemd, systemctl257.13, gestor running, MariaDB activo, accounting CPU/memoria/tasks en system.slice, PHP CLI8.6.0 NTS con pcntl/pdo_mysql/posix. No permisos/delegación/servicios propios probados. Dos CLI permanentes (WS con Outbox integrado y Game Worker), target/slice propios, timer cada minuto y scheduler OFW temporal; ocho tareas UTC 364 activaciones lógicas/día, sin duplicar, recuperación causal. Restart on-failure 5s, 5 arranques/300s, stop60s candidatos, Type=exec no readiness. SIGTERM/puntos seguros, leases/fencing/commit incierto, UUID por instancia, no reinicio automático del modo ni servicios ajenos. Scheduler presupuesto20s cooperativo/120s externo, RSS64MiB, respetar T06.8. No límites cgroups estrictos ni reinicio diario rutinario, presupuesto CLI256MiB dentro de768 total. Preservar OOM histórico y restricciones no observables T14.2.

T14.5–6 rectificación expresa: frontend Angular en ordenador local (ng serve y VSCode) contra API remota; PHP editado directamente en `/var/www/vhosts/osumi.es/apivoid.osumi.es` vía Atom/ftp-remote-edit SFTP con usuario Plesk `osumi`, Git en esa carpeta, Composer/PHPUnit/CLI en servidor, commit/push allí. No estructura releases/current ni segunda instalación PHP ni apivoid-dev obligatorios. Un backend apivoid.osumi.es con perfil development hasta pruebas, transición a private con BD, credenciales, claves y estado independientes, no mezclar fixtures, cambios controlados con jugadores, separación futura sólo si necesaria para trabajo concurrente. Mantener cinco perfiles y cinco barreras destructivas. Local HTTPS candidato void-local.osumi.es:4200 y voidadmin-local.osumi.es:4201 (hosts local, cert confiable, sin DNS público), API/WS apivoid.osumi.es, CORS exacto y SameSite Strict/Secure sin rebaja. Orígenes de desarrollo no autorizados automáticamente en private/prod. Dominios previos vigentes, candidato público voiduniversegame.com no adquirido/definitivo; no afirmar DNS/TLS probados. OConfig estricto sin env de aplicación, secretos fuera de Git/public, cinco familias por entorno, rotación y conservación T11 intactas, inicialización CLI sin sobrescribir ni imprimir; storage persistente y locks estables Argon2id. Usuario app vs migraciones, sin root ordinario. Si FPM/CLI comparten UID osumi con editor, no existe aislamiento efectivo de escritura al código; revisar antes de private y reevaluar antes de público, no afirmar seguridad por chmod. Remote SSH VSCode opcional, no cambio de editor obligatorio.

T14.6: frontends despliegue automático GitHub Actions tras push autorizado, validación y artefacto exacto, credencial restringida por destino, serialización, host SSH verificado, PR sin secretos, A0 independiente. Activar builds tras subir recursos y comprobar coherencia (PWA/archivos no versionados), conservar activo+2 anteriores y chunks7d candidatos según espacio/compatibilidad. PHP edición directa en development; con jugadores ventana técnica para cambios incompatibles, bloquear/drenar REST+ejecutores y timer antes de modificar, copia previa, aplicar/validar esquema/config/lockfiles, reiniciar selectivamente y reconciliar antes de reapertura explícita; OPcache efectiva pendiente. Migraciones SQL con schema_migrations, hash, exclusión, DDL parcial no rollback universal, expand-and-contract, correctivas, no of build/generate; OFW9→10 migraciones framework separadas. Rollback código no rollback datos, no reset --hard/clean automático; restore último recurso con reconciliación de seguridad. Identificadores de build crecientes, compatibilidad/actualización obligatoria sin bajar mínimos automáticamente, rollback artefacto sólo compatible o build correctivo nuevo. Mantener evidencia conjunta y puertas T11 0/5. Pendientes: permisos efectivos, config externa, OPcache, TLS/CORS, puertos y CI/rollback reales, monitorización/alertas, políticas reloj/Token Bucket, backups externos, restauración reconciliada de cierres/revocaciones/tokens consumidos, privacidad y validación operativa. T15 orden vertical, términos aceptación versionada y pendientes anteriores.

## Checkpoint v0.47.0 — T14.7–9 (14/12/2026)

**Checkpoint histórico de esta versión:** GDD v0.33.4, TDD v0.47.0; funcional 15/15, R01 9/9 cerrado, fase C 388/388 cerrada (383 WebP +5 PNG), técnico T01–13 13/15 (86,7 %), T13 cerrado 12/12, T14.1–9 cerrados (9/12, 75 %; T14.9 delegado al proveedor por decisión expresa), siguiente T14.10 — Restauración, recuperación y reconciliación de seguridad. T15 pendiente. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin), 119 cálculos, 5 acciones WS, 58 acontecimientos, 3 controles internos, 32 notificaciones, 41 naves, 93 componentes, 25 recursos, 16 modificadores, 18 sugerencias OFW, 5 plugin WS (S01–04 publicadas, S05 aplazada), 5 nuevas sugerencias independientes plugin-email-smtp, no implementadas. 288 escenarios T13 aprobados/previstos (0 ejecutados en aplicaciones), 105 PERF y 22 amenazas SEC independientes. 106 decisiones INF vigentes, no pruebas. Sin cambios GDD, DDL, código, tablas, columnas, contratos, reglas o dependencias instaladas. No reabrir R01 ni fase C; preservar pendientes históricos. No implementar antes de T15 aprobado. Landing A0 con /terms y /privacy primer hito sin backend/DB/WS/SW jugable ni bibliotecas pendientes; cinco puertas T11 0/5 verificadas.

**T14.7 rectificado expresamente:** Plesk y herramientas existentes administran y monitorizan servidor, recursos, TLS y avisos. VoidAdmin sólo supervisa el videojuego (estado REST/DB en cuanto dependencias de ApiVoid, instancias, Worker, WS, Outbox, trabajos vencidos, tasks, incidencias y estadísticas). No monitor Python, timer adicional, series de cgroups/CPU/RAM/disco, almacenamiento técnico de muestras, umbrales propios de servidor, visor de logs del servidor, API Plesk ni plataforma nueva; seis unidades systemd candidatas T14.4 intactas. Consultas acotadas sin efectos, heartbeat no prueba de progreso, ausente/stale no cero, refresco30s visible, reutilizar contratos/tablas existentes. T12 objetivos y diagnósticos pasivos conservados como referencias de pruebas/mediciones justificadas, no instrumentación continua obligatoria. No auto reparación ni cambio de modo. INF-87–92 sustituyen la propuesta no aprobada de 18 IDs.

**T14.8:** cuenta Gmail dedicada elegida por usuario para desarrollo/private, plugin `osumionline/plugin-email-smtp` (repositorio declara3.1.0, no instalación ni verificación de release), OConfig privado, smtp.gmail.com:587 STARTTLS, contraseña de aplicación con 2FA si disponible; mismo buzón posible, credenciales distintas por perfil si procede, no aislamiento de cuotas. Tests/CI/bench sin envío real; producción proveedor por decidir. MailService independiente, remitente explícito autorizado, enlaces fijos por entorno, envío post-commit, sin cola persistente ni originales de tokens en logs/Outbox, preservar T11. Validar SMTP real antes de private, latencia/errores/privacidad, no afirmar entrega ni compatibilidad efectiva. Cinco sugerencias SMTP-S01–05 separadas, conversación posterior antes de integración, ninguna publicada. OLog existente para app, Plesk y systemd/journald para infraestructura, incidencias y auditoría del juego en VoidAdmin, showLog local. DEBUG development, INFO private/prod, ERROR benchmark; no ALL ordinario, allowlist antes de escritura, no polling/heartbeats/secretos, rotación candidata10MiB y3 históricos (~40MiB nominal), retenciones T11 ordinaria30d y seguridad90d, no garantía temporal por tamaño. Comprobar concurrencia de rotación OLog (riesgo observado en código, no fallo reproducido ni nuevo OFW-S), sin logger nuevo. Sin motor adicional de alertas ni telemetría cliente.

**T14.9 rectificado por usuario:** proveedor del servidor ya realiza backups diarios y semanales y el usuario no tiene que gestionarlos. Se omite diseño/implementación de backups, sin tareas, programación, nuevos destinos, herramientas, retenciones, copias manuales adicionales ni requisitos de administración impuestos por este bloque. INF-105/106 únicamente; INF-107–114 de propuesta previa no aprobados ni asignados. No verificada cobertura, consistencia, cifrado, retención exacta, restaurabilidad ni RPO/RTO del proveedor; no afirmar garantía. Se mantiene la necesidad previamente aprobada de recuperar el estado del juego con seguridad (T11/T13/T14.6): T14.10 especificará recuperación y reconciliación de cierres/revocaciones/tokens consumidos, sin sustituir el sistema de copias ni reabrir automáticamente. No afirmar ya resuelto ese problema. Preservar cinco familias de secretos, semilla maestra, versiones y compromisos; no modificar políticas de privacidad.

Método vigente v0.46.0 intacto: Angular local, backend directamente en Plesk `/var/www/vhosts/osumi.es/apivoid.osumi.es`, usuario osumi, Atom/SFTP y Git, frontends GitHub Actions, backend único inicialmente, perfiles y cinco barreras destructivas. Pendientes: permisos efectivos, TLS/CORS, config, OPcache, CI, unidades systemd, pruebas reales, recuperación, Token Bucket y reloj, privacidad y validación operativa. T15 orden vertical, términos aceptación versionada y pendientes anteriores. Próxima pausa v0.48.0 tras T14.12, si se mantiene plan.

[T14](technical/infrastructure.md) · [Monitorización](technical/infrastructure/07-game-monitoring.md) · [Logs y correo](technical/infrastructure/08-logging-mail-alerts.md) · [Backups delegados](technical/infrastructure/09-backups.md) · [Sugerencias SMTP](technical/infrastructure/smtp-plugin-suggestions.md).

## Checkpoint v0.48.0 — cierre T14 (14/12/2026)

**Base de diseño v0.48.0 (checkpoint histórico):** GDD v0.33.4, TDD v0.48.0; diseño funcional 15/15, R01 9/9, fase C 388/388 (383 WebP +5 PNG), T01–T14 cerrados como diseño (14/15, 93,3 %), T13 12/12 y T14 12/12 (T14.9 delegado al proveedor). Siguiente T15 — Plan de implementación, fases e hitos. 130 decisiones INF aprobadas, no escenarios de prueba. 213 tablas, 2186 columnas, 378 REST (210 juego,168 admin),119 cálculos,5 acciones WS,58 acontecimientos públicos,3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,18 sugerencias OFW,5 WS (S01–04 publicadas, S05 aplazada),5 SMTP pendientes en registro independiente y una comprobación de concurrencia OLog (no nueva sugerencia OFW ni fallo reproducido). 288 escenarios T13 previstos, 0 ejecutados en aplicaciones;105 PERF y22 amenazas SEC independientes, puertas T11 0/5 verificadas. No nuevos DDL, tablas, columnas, endpoints, reglas, código, dependencias instaladas ni configuraciones de servidor. No reabrir R01 ni fase C. No iniciar implementación hasta aprobar T15.

**T14.10:** distinguir reinicio, rollback código y restauración datos. Recuperación excepcional con barrera técnica independiente del estado restaurado, CLI autorizado candidato recoverAfterRestore, preflight sin escritura, reanudable, sin reapertura automática. Revocar sesiones juego/admin, conexiones/tickets WS, tokens, invitaciones, enrollments y códigos de recuperación anteriores; comprobar vigencia de contraseñas/MFA/email antes de permitir acceso o emitir recuperación. Reconstruir presencia, rebootstrap sin replay. Evidencia protegida de cierres/retiradas/supresiones y revocaciones relevantes fuera del alcance de restauración, intención duradera previa y confirmación posterior, resultado incierto bloquea acceso afectado sin ejecutar cierre irreversible no demostrado. Si no se conoce lo ocurrido tras copia, no reapertura segura. Soporte físico, identidad estable y garantías de fallo pendientes antes de cuentas reales; no afirmar registro implementado ni que proveedor lo ofrece. Recuperar sólo operaciones persistidas, respetar fechas efectivas, reservas, versiones y semillas, no inventar acciones perdidas ni repetir efectos confirmados en estado recuperado. Reloj T06.9: 5s, advertencia500ms, discontinuidad2s, estabilidad60s; Token Bucket conversión conservadora sin regalar crédito ni reinterpretar unidades, fórmula física y pruebas pendientes. No duplicar backups.

**T14.11/12:** seguridad del servidor en Plesk/herramientas existentes, juego en ApiVoid/VoidAdmin; audit Composer/npm, GitHub y lockfiles, actualizaciones verificadas. Contener, investigar, corregir, validar y documentar incidentes; revocación selectiva, proteger evidencia y datos, no sanción/reparación/modo automático. Derechos manuales con canal protegido, retenciones T11 intactas, RGPD/LOPDGDD revisión aplicable por fase, no declaración de cumplimiento. Una sola cuenta Gmail dedicada para SMTP y contacto (incluida privacidad) durante landing/desarrollo/private; usuario aún no la ha creado ni confirmado dirección; no publicar ejemplo, no exigir noreply/privacy separados; producción cuentas/proveedor a decidir por usuario. Revisar identidad responsable, menores, bases, proveedores, cookies y textos legales antes de fases correspondientes. /terms y /privacy públicas en A0, sin backend/WS/DB/SW jugable, aceptación versionada pendiente T15. No módulo legal ni alertas/telemetría nuevos.

**Arquitectura vigente:** Angular local VSCode, backend en `/var/www/vhosts/osumi.es/apivoid.osumi.es`, usuario osumi, Atom/SFTP y Git en directorio, Composer/tests en servidor; frontends GitHub Actions. Una instalación backend inicialmente, sin apivoid-dev, releases/current PHP, otros usuarios o dominios extra obligatorios. Cinco perfiles y cinco barreras destructivas; development→private con separación de datos/claves/config; si se necesita coexistencia, decisión explícita y aislamiento. Landing void.osumi.es, juego private void-dev.osumi.es, API apivoid.osumi.es, admin voidadmin.osumi.es, showcase voidui.osumi.dev; dominios creados según usuario, DNS/TLS no verificados. Nginx/Plesk, FPM8.6 candidato, WSS loopback, monolito OFW9 compatible futura10, dos CLI (WS+Outbox y Worker), scheduler oneshot/timer, seis unidades systemd candidatas. Systemd257.13 running, PCNTL/POSIX/PDO MySQL CLI disponibles, diagnóstico pasivo no prueba de ejecución/delegación. Presupuesto incremental512–768MiB y2GiB, capacidad no demostrada. Plesk monitoriza servidor; VoidAdmin sólo juego. Backups diarios/semanales proveedor confirmados por usuario, sin sistema propio ni garantías verificadas de cobertura/restaurabilidad. No reintroducir monitor Python, timer extra, Prometheus/Grafana, Redis/broker, microservicios, Docker obligatorio, cola correo, telemetría o shell desde admin.

**Transferencia T15:** A0 landing primero, A1 hito vertical, A2 private5–10 usuarios autorizados (capacidad pendiente), A3 lanzamiento público decisión futura expresa, cinco puertas T11 superadas, capacidad/margen y revisión legal. Distribuir validaciones operativas por hito, no duplicar registro T13. Pendientes físicos: orden FK/DDL/índices/locks e identidades de efecto, AAD/RNG exactos, liquidación de compromisos al cierre, evidencia independiente de restauración, cuotas y reloj, compatibilidad plugin SMTP y rotación OLog, permisos Plesk/identidades reales, CORS/TLS, config, OPcache, CI, systemd, pruebas reales, revisión jurídica y contacto confirmado. Preservar todos los pendientes históricos de GDD, R01, T05/T06/T07/T08/T09 y T11–T13, sin resolver por inferencia. Código público y juego restringido hasta autorización. Usuario aplica cambios y commits; no modificar repositorio directamente.

[T14](technical/infrastructure.md) · [Recuperación](technical/infrastructure/10-restore-recovery.md) · [Seguridad operativa](technical/infrastructure/11-operational-security.md) · [Cierre T14](technical/infrastructure/12-operational-validation-closure.md) · [SMTP](technical/infrastructure/smtp-plugin-suggestions.md).

## Apéndice histórico — extractos anteriores a v0.48.1

Estos extractos se conservan para trazabilidad, no son pendientes ni decisiones vigentes. Los recuentos y siguientes pasos pertenecen a los checkpoints de origen. Consultar §1 y las fuentes de dominio.

### Extracto de líneas 11–11 del blob v0.48.0

> **Checkpoint vigente:** T01–T12 cerrados como diseño (12/15, 80 %); T10.1–11 aprobados (11/11); [T11.1–12 aprobados (12/12)](technical/security.md); [T12.1–10 aprobados (10/10)](technical/performance.md); siguiente T13 — Tests y simulaciones. 213 tablas, 2186 columnas, 378 endpoints REST (210 juego, 168 admin), 119 identificadores previos de cálculo, 5 acciones WS, 58 acontecimientos públicos, 3 controles internos, 32 tipos de notificaciones, 17 sugerencias OFW 10 y 5 mejoras plugin WebSocket. [T08](technical/frontend.md). Checkpoints y resúmenes anteriores son históricos; prevalece v0.37.0. Cinco proyectos principales (incl. Void Utils prevista), desarrollo público y juego restringido hasta v1 según decisión posterior T08; no aplicar como vigentes las cifras/indicaciones antiguas. [Cierre T10](technical/administration/11-validation-closure.md).

### Extracto de líneas 19–19 del blob v0.48.0

> - T03 cerrado: 12/12 partes aprobadas, 207 tablas, 2114 columnas de diseño, 119 reglas de cálculo (MIS/PRO/MSG/NOT completadas sin duplicar identificadores). [Índice y convenciones](technical/data-model.md), [fórmulas](technical/calculation-rules.md), [integridad](technical/schema-integrity.md), [migraciones](technical/database-migrations.md), [sugerencias OFW 10](technical/ofw-suggestions.md). Once diccionarios, PK y timestamps y comentarios obligatorios, tipos/DDL pendientes de prueba. T04.1–4 aprobadas: [T04.1 Arquitectura backend](technical/backend-architecture.md) · [T04.2 Servicios](technical/backend-services.md) · [T04.3 HTTP](technical/http-pipeline.md) · [T04.4 Contrato](technical/api-contract.md). 24 dominios, inyección por constructor, cinco ámbitos /api/v1, validación estricta, data/meta y error/meta, BIGINT/DECIMAL string, UTC ms, TINYINT(1) booleano, idempotencia 7 días configurable, 14 sugerencias OFW independientes. [T04.5 Catálogo de juego](technical/game-api.md): 5.1 autenticación/personaje/bootstrap (31), 5.2 universo/navegación (25), 5.3 naves/inventarios (29), 5.4 economía (43), 5.5 instalaciones (14), 5.6 combate (12), 5.7 NPC/misiones (20), 5.8 progresión (11), 5.9 social (23), 208 endpoints aprobados, 9/9. Cinco columnas nuevas desde v0.6.0: account_tokens.target_email, player_preferences.revision, direct_trades.state_revision, player_preferences.featured_mission_id y player_statistics.interstellar_travels. Escáner desde ubicación estacionaria, máximos de viaje interno, configuración de combate fijada al iniciar, sustitución atómica y repostaje entero. Repostaje comercial entero, emergencia fraccional, comercio directo 5 min y doble revisión, bazar 72h, renombrado remoto de bases, doble huida y supresión automática aprobados. Nombre público mínimo6 tras trim exterior, sin emojis, espacios interiores permitidos. Misiones, progresión y social consolidados; asistencia económica saldo total, reconciliación ciclo inicio, PAT-03 instancia comprada, viajes y saltos separados, mensajes Unicode y lectura monotónica, avisos ordinarios90d. [T04.6 Catálogo de VoidAdmin](technical/admin-api.md): 6.1 autenticación/colaboradores/panel (22), 6.2 cuentas/personajes/patrimonio (30), 6.3 universo/generación (24), 6.4 catálogos/reglas/equilibrio (17), 6.5 moderación (10), 6.6 operaciones/incidencias/correcciones (24), 6.7 estadísticas (14), 6.8 mantenimiento/comunicaciones/auditoría (21); 162 aprobados, 8/8; 370 rutas totales. Nuevos admin_tokens.target_email, game_rule_drafts (13 campos) y bazaar_listings.commission_rate. Borradores persistentes sustituyen cliente-only, publicación conjunta/atómica, rebase y restauración vía nuevo borrador; comisión inicial2% fijada en lote, no retroactiva. Inspección administrativa no reconcilia, accesos privados auditados, laboratorio sintético, sin suplantación ni explorador general de mensajes. Transiciones casco/escudo/combustible y locks T06, credenciales T11, UI T10. Moderación: evidencia protegida, sesiones sanctions_only y GET /auth/sanctions; revisión sanciones, exclusión ranking y revocación independiente. Correcciones: reintento seguro, conciliación y compensación tipada, sin progreso artificial; estadísticas horarias/diarias y ADM-09–12, cobertura y versiones; sistema: barrera de modo, anuncios, avisos individuales, tareas y auditoría. Nuevas account_sessions.scope y player_sanctions.revision, no tablas. [T04.7 OpenAPI y clientes Angular](technical/openapi-angular-clients.md) aprobado: JSON únicos en ApiVoid/public/openapi, no duplicarlos en frontends; swagger-to-angular 1.4.0 con --name y --preserve-http-errors, menor 2xx limita tipos, fixtures V01–03 revisados; commit/hash de procedencia, generados versionados. WS contrato y posible librería independiente T07. Exposición pública admin pendiente. **Siguiente: T05.4 — Estrellas, planetas, lunas y órbitas**. T05.1–T05.3 aprobadas; ver checkpoint de recuperación. No código hasta T15. T06 garantías de barrera, reclamaciones, recuperación, cortes estadísticos y transiciones; T07 eventos/presencia; T11 seguridad/retención; T12/T14 instrumentación, T13 pruebas. Mantener pendiente recuperación bloque16. No modificar reglas ni asumir pruebas completadas. No iniciar código hasta acordar diseño técnico y planificación. El usuario realiza commits y publicaciones. Mantener checkpoints.

### Extracto de líneas 43–43 del blob v0.48.0

> 15 de los 15 bloques funcionales de v1 aprobados; 100 % por número de bloques, no por esfuerzo de desarrollo ni por consolidación documental. Diseño técnico: 4/15 bloques aprobados (T01–T04, 26,7 %). T03 cerrado (12/12, 207 tablas vigentes tras T04.6.4); T04 cerrado (7/7 aprobadas, 100 %); T04.5.1–9 aprobadas (208 endpoints, 100 % de las nueve partes); T04.6.1–8 aprobadas (162 endpoints, 100 % de las ocho partes); siguiente T05 — Motor del universo y generación procedural. El historial anterior de esta guía conserva sus estados históricos.

### Extracto de líneas 69–73 del blob v0.48.0

> - Bloques 02/03/04: coordenadas natales definitivas, algoritmo de generación y garantías de expansión, condicionantes y parámetros astronómicos, categorías lunares asignadas revisables, reglas detalladas de cartografía, velocidades y redondeos, punto de entrada, condiciones de rescate y recuperación incluso sin créditos, combate durante acciones definido en bloque 11. Mantener los acuerdos actuales.
> - Bloque 05: estadísticas de los 36 modelos jugables, motores, depósitos y componentes no bélicos pendientes. No deducir prestaciones a partir del arte. Categorías de talleres, catálogo, horario de reset y visibilidad ya aprobados en bloque 12; equilibrio, algoritmo y concurrencia pendientes.
> - Bloques 06/07/08: compatibilidades, umbrales de tamaño, abundancia, redondeos y sorteo, asignación natal, estadísticas por modelo y equilibrio pendientes. Abastecimiento de emergencia definido funcionalmente en bloque 12; cantidades, autonomía y garantía con 500 cr pendientes. Detalles técnicos de inventario y concurrencia pendientes.
> - Bloque 10: catálogo de textos y nombres, equilibrio, excepciones de asistencia/reconciliación; carga de misión, cambio de nave y rescate ordinario con carga ya concretados en bloque 12. Bloque 11: balance, precisión, navegación, condiciones de rescate ordinario; tarifa externa de reparación aprobada en bloque 12. Bloque 12: rescate/combustible cuantitativo y equilibrio. Bloque 13: detección de conexión, nombres, límites/concurrencia, privacidad, conservación de evidencia y permisos administrativos pendientes de diseño técnico/bloque 16. Bloque 14: balance de umbrales, precisión de contadores/reservas, retroactividad con evidencia, corte/empates y exclusión de rankings, sanciones, privacidad y retención pendientes. Bloque 15 cerrado conceptualmente; arte de interfaz, parámetros de presentación y especificación técnica pendientes. Bloque 16 pendiente. No añadir fabricación ni refinado a v1.
> - Vestigios históricos: reglas aprobadas; 50 textos preparados para revisión editorial. No duplicados, comercio ni almacenamiento físico. La historia de los Nul permanece deliberadamente misteriosa.

## Checkpoint v0.49.0 — T15.1–3 (14/12/2026)

T15.1–3 aprobados (3/12, 25 %): metodología vertical, proyectos/dependencias y A0 landing. Siguiente T15.4 — Aceptación versionada de términos y documentación legal. No iniciar código hasta aprobar T15 completo. GDD v0.33.4 sin cambios; 213 tablas/2186 columnas/378 REST (210 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos, 32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG), 288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente; sin cambio de reglas, esquema, contratos, código, dependencias, infra ni arte. A0 pendiente de implementación/publicación; contacto y revisión legal pendientes. Preservar todos los pendientes previos de T05–T14 y R01; no reabrir diseño ni dar pruebas por superadas.

[Metodología](technical/implementation/01-methodology.md) · [Dependencias](technical/implementation/02-projects-dependencies.md) · [A0](technical/implementation/03-a0-landing.md). Continuar T15.4; conservar histórico y pendientes físicos. El registro de implementación separado se concretará en T15.12. La siguiente pausa ordinaria será tras T15.6, v0.50.0 candidata.

## Checkpoint histórico v0.50.0 — T15.4–6 (14/12/2026)

T15.1–6 aprobados (6/12, 50 %); siguiente T15.7 — A1: Primera vertical jugable. T01–T14 cerrados (14/15, 93,3 %); GDD v0.33.4, R01 9/9, arte 388/388. T15.4 añade account_terms_acceptances (8 columnas), system_runtime_state.required_terms_version (+1) y POST /api/v1/auth/terms/accept (+1 REST juego), más ampliaciones de registro/status/SessionState/admin detalle. 214 tablas/2195 columnas/379 REST (211 juego,168 admin); 119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en apps),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente (no fallo demostrado). T15.5 migraciones/manifest/seed/fixtures/grafo por vertical; T15.6 FT-01–10 y dependencias de cierre. No DDL, código, cambios de reglas funcionales, arte, pruebas reales ni despliegue. Mantener todos los pendientes previos de T05–T14/R01 y T15.4 (invalidación provisional/reset, evidencia de activación CLI, revisión jurídica/retención); contacto Gmail por confirmar. A0 primero tras aprobar T15 completo, A1 alcance por definir, A2 private5–10 capacidad no demostrada, A3 decisión expresa futura. Usuario aplica commits, no modificación directa. Próxima pausa ordinaria tras T15.9, v0.51.0 candidata.

[Plan](technical/implementation-plan.md) · [Términos](technical/implementation/04-legal-terms.md) · [Modelo físico](technical/implementation/05-physical-schema.md) · [Fundamentos](technical/implementation/06-cross-cutting-foundations.md).

## Checkpoint v0.51.0 — T15.7–9 (14/12/2026)

T15.1–9 aprobados (9/12, 75 %); siguiente T15.10 — A2: Implantación y pruebas privadas. T01–T14 cerrados (14/15, 93,3 %); GDD v0.33.4, funcional15/15, R01 9/9, fase C 388/388. A0 landing primero tras T15 completo; A1 navegación intrasistema real, seis razas/natales, dotación completa, ocho misiones inicializadas/dos realizables, cuentas sintéticas y autenticación real, sin SMTP real, cinco proyectos y dos librerías WS integrados, VoidAdmin MFA/inspección/operación inicial. V01–12 después A1 y antes A2, expansión libre condicionada a Nul V09, recuperación antes de expansión y bloqueos antes de comercio, efectos progresivos desde origen, admin paralelo y operación T14. A2 private5–10 capacidad no demostrada ni continuidad de progreso garantizada; A3 decisión futura. Inventario sin cambios desde T15.4: 214 tablas/2195 columnas/379 REST (211 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,388 gráficos (383 WebP+5 PNG),288 T13 (0 ejecutados en apps),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y comprobación OLog pendiente (no fallo demostrado). No código, DDL, cambio de reglas/contratos/arte/infra, pruebas de aplicación ni despliegue. Mantener todos los pendientes previos T05–T14/R01, T15.4–6 (reset provisional términos, evidencia CLI, revisión jurídica/retención, contacto Gmail, FK/locks, RNG/AAD/canonicalización, cuotas/reloj, evidencia independiente restore, etc.). Usuario aplica cambios y commits, no modificación directa. Próxima pausa ordinaria tras T15.12, v0.52.0 candidata.

[A1](technical/implementation/07-a1-first-playable.md) · [V01–12](technical/implementation/08-development-verticals.md) · [Administración y operación](technical/implementation/09-administration-operations.md).

## Checkpoint de cierre v0.52.0 — T15.10–12 (14/12/2026)

GDD v0.33.4 sin cambio funcional; TDD v0.52.0. Funcional 15/15 (bloque 09 fuera de v1), R01 9/9, arte 388/388 (383 WebP + 5 PNG), técnico T01–15 15/15, T15 12/12. Diseño aprobado; implementación nueva no iniciada. Siguiente A0.1, inicialización Angular de Void. A0 0/9 tareas; 214 tablas/2195 columnas/379 REST (211 juego,168 admin),119 cálculos,5 acciones WS/58 acontecimientos públicos/3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,288 T13 (0 ejecutados en aplicaciones),105 PERF,22 SEC,130 INF; puertas T11 0/5. 18 OFW,5 WS (4 publicadas,1 aplazada),5 SMTP y prueba concurrencia OLog pendiente (no fallo demostrado). No nuevo código, DDL, pruebas integradas, despliegue, arte ni cambio de reglas/inventario. Mantener todos los pendientes R01/T05–T14/T15, incluidos FK/locks, RNG/AAD/canonicalización, cuotas/reloj, evidencia independiente restore, aceptación provisional/evidencia CLI, revisión legal/contacto Gmail. Backups proveedor existentes. A2: private limpio 5–10 autorizados, admisión progresiva 1–2/5/10, correos autorizados privados más barrera infraestructura, restore seguro antes de reales; capacidad no demostrada. A3: decisión futura, dominio/servidor/correo por decidir, preferencia expresa por universo público nuevo y Osumi como entorno privado continuo de experimentación, sin decisión irreversible ni traslado de patrimonio. Código/documentación públicos, juego restringido hasta autorización. No reabrir R01 ni fase C. Usuario aplica cambios y commits; no modificación directa.

[A2](technical/implementation/10-a2-private-testing.md) · [A3](technical/implementation/11-a3-public-launch.md) · [Cierre](technical/implementation/12-final-audit-roadmap.md) · [Registro vivo](implementation/README.md) · [Pendientes](implementation/pending.md) · [Roadmap](implementation/roadmap.md) · [A0.1](implementation/milestones/a0.md).
