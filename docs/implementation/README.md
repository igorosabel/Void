# Void Universe — Registro de implementación

**Inicio · 14/12/2026 · GDD v0.33.4 / TDD v0.52.0.**
Diseño aprobado e implementación en desarrollo.
Void y ApiVoid 0.1.0 de desarrollo; A0 completado en el alcance operativo de la landing pública (9/9 tareas; A0.5.C con reserva jurídica expresa del titular). Primera publicación el 21/12/2026, Void 0.1.0, operación privada confirmada 8. A1 en desarrollo (1/12): A1.1 completada (7/7);
A1.2 en desarrollo (3/8), pausa temporal tras D.2.1 hasta
OFW 10, sin habilitar acceso jugable.
No confundir código legacy o bibliotecas publicadas
con funcionalidades de v1 validadas.

[Continuidad](../continuity.md) · [GDD](../void-universe-gdd.md) · [TDD](../technical-design.md) · [T15](../technical/implementation-plan.md) · [Roadmap vivo](roadmap.md) · [Pendientes](pending.md) · [A0](milestones/a0.md) · [A1](milestones/a1.md) · [Registro T13](../technical/testing/validation-registry.md).

## Estado actual

A0 completado en el alcance operativo de la landing pública (9/9 tareas; A0.5.C con reserva jurídica expresa del titular). Primera publicación el 21/12/2026, Void 0.1.0, operación privada confirmada 8. A1 en desarrollo (1/12): A1.1 completada (7/7);
A1.2 en desarrollo (3/8), pausa temporal tras D.2.1 hasta
OFW 10, sin habilitar acceso jugable.

**Checkpoint vigente A1.2.D.2.1 — 22/12/2026.**

Fundamentos de persistencia y barreras de aislamiento completados.
Banco ORM sobre MariaDB real en desarrollo.

Incompatibilidades OFW-S01 y OFW-S05 reproducidas.
Pausa temporal aprobada por el titular hasta la publicación
e integración de OFW 10.

[Checkpoint de pausa y procedimiento de reanudación](a1-2-ofw10-pause.md).

**Checkpoint histórico A1.1 — 22/12/2026.** [Ficha A1](milestones/a1.md) · [Evidencia backend](https://github.com/igorosabel/ApiVoid/blob/127a22693f20ef5430365763da764585edf0f581/docs/validation/a1.1-initialization.md). Inicialización ApiVoid validada (OConfig, perfiles, CLI/HTTP cerrado, reloj, locks, OLog 9.12.2 y CI sin despliegue). Commit validado `3ba340a81dfb9594f52e2b83dff749a7d182f2f5`, CI [51021201750](https://github.com/igorosabel/ApiVoid/actions/runs/51021201750) success, 83 tests/3057 aserciones, 21 peticiones HTTP, 1056/1056 registros OLog. Sin BD nueva ni API jugable; FPM y permisos efectivos pendientes. No modificar la release pública A0.

Estado público desde 21/12/2026: operación privada 8 confirmada; vhost público autorizado sólo para el candidato indicado en docs/implementation/publication-decision-a0.md. No ejecutar activación, rollback, confirmación ni retención privada con acceso público activo. Restaurar preview-nginx.conf y verificar 401 antes de cualquier cambio de release. No modificar publicationAuthorized en manifiestos, recibos o journal. Mantener no-store y CSP/HSTS; no servir el pool retenido privado en modo público. Publicación posterior requiere autorización independiente por candidato.

[Registro de la decisión de publicación](publication-decision-a0.md). Los estados anteriores se mantienen como evidencia histórica.

**Checkpoint histórico A0.8.E.5:**

A0.8.E completada en su alcance técnico privado el 20/12/2026 (E.1–5); autorización pública pendiente por A0.5.C. Operación real confirmada ID 6, manifest `16a06938f382bac585dabe441a4a693770d808798d1f346ca21a37b0235d6fa9`, pending null, publicationAuthorized false. 452/452 comprobaciones HTTP reales antes de regenerar Plesk (salida aportada), y repetición satisfactoria tras regeneración específica del dominio confirmada por el operador. Directivas sincronizadas en `755f3ed36c0cd3ce6841bcd3e0f5f1ef2e1a99d9`, únicamente reordenación, SHA-256 normalizado `205dfe0ecdcb1dd980402129909b03a09131718eef5e7769cb004b677e6bebb1`; CI 45 ([50678194784](https://github.com/igorosabel/Void/actions/runs/50678194784)) superada. El operador confirma certificado/hostname/cadena, TLS 1.2 y 1.3 permitidos, 1.0 y 1.1 rechazados, revisión de renovación y DNS, gate legal rechazado como se esperaba, candidato histórico sin ediciones publicadas y 6/6 rutas anónimas 401. No se aportaron nuevas fechas/huella del certificado, NS concretos ni hashes posteriores de configuración generada; no estimarlos. No se ha forzado ni observado una renovación efectiva. A0.8: 5/5 técnicas, 4/5 completamente cerradas; A0: 8/9 técnicas, 6/9 completamente cerradas. Siguiente A0.9 — validación conjunta de la preview privada; publicación y primera release pública bloqueadas por A0.5.C.

**Checkpoint histórico D.6.5:**

A0.8.D.6 completada técnicamente el 20/12/2026: auditoría de integridad, estado, permisos, credenciales, manual operativo y cobertura de pruebas. CI 42 ([50658446147](https://github.com/igorosabel/Void/actions/runs/50658446147)) superada; logs acreditan 380 pruebas de despliegue en 19 suites, 18 legales, 14 de gate, 16 de paquete, 18 Vitest, 107 E2E desarrollo (3 CSP omitidas en esa modalidad) y 110 E2E sobre compilado (incluidas las tres CSP), npm audit 0 vulnerabilidades. El operador confirma integridad de 15 archivos instalados, estado mixto, plan de retención sin eliminación, 43 comprobaciones de permisos/acceso, 14 restricciones SSH, claves y credenciales, y ausencia de preparación del candidato transferido (ruta real-<manifest> corregida). Release histórica privada confirmada; candidato runner en cuarentena con procedencia registrada, sin nueva activación. No se aportaron IDs finales de operaciones reales, recuentos de bundles/elegibles ni logs administrativos desglosados; no estimarlos. A0.8.D cerrada (6/6); A0.8 4/5; A0 6/9. Siguiente A0.8.E — validación del entorno en modo privado; autorización pública bloqueada por A0.5.C.

[Manual operativo privado](../../deploy/plesk/preview-operations.md). Comprobador HTTP real fijado al histórico: adaptar antes de nueva activación. No aplicar retención destructiva ni autorizar publicación.

**Checkpoint histórico D.5.5.7:**

A0.8.D.5.5 completada el 20/12/2026: transferencia manualmente aprobada desde GitHub Actions con candidato CI explícito, entorno `preview-transfer`, clave SSH dedicada restringida y host key fijada. CI 41 ([ejecución 50654923398](https://github.com/igorosabel/Void/actions/runs/50654923398)) superada: 380 pruebas de despliegue en 19 suites. Se verificaron los modos verify, probe y transfer, rechazo de aprobación y rechazo de hash incorrecto. El operador confirma importación a cuarentena y procedencia registrada del nuevo candidato; sin preparación, materialización ni activación. La release histórica Angular confirmada permanece activa, sin operación pendiente; acceso anónimo 401. A0.5.C mantiene Basic Auth, noindex/no-store y `publicationAuthorized=false`. No hay activación automática. D.1–5 cerradas (5/6 de D); A0.8 3/5; A0 6/9. Siguiente D.6 — Pruebas y cierre documental.

**Checkpoint histórico D.5.4.9:**

A0.8.D.5.1–4 completadas técnicamente hasta D.5.4.9 (20/12/2026): candidato histórico CI con procedencia GitHub/Sigstore verificada, recepción manual restringida, preparación y materialización real, activación provisional, rollback a A y reactivación confirmada de Angular. El operador confirma estado final sin transacción pendiente, HTTPS anónimo y autenticado, inventario/bytes, rutas, Gzip JS/CSS, navegador y aislamiento privado; no se aportaron logs finales desglosados ni identificadores exactos de las dos operaciones reales. CI 34 y 35 superadas; 339 pruebas de despliegue en 17 suites acreditadas por logs de Ubuntu CI 35. A0.5.C mantiene bloqueo público; no secretos de despliegue en Actions ni activación automática. A0.8 sigue 3/5; A0 sigue 6/9; D.1–4 cerradas (4/6), D.5 en curso. Siguiente D.5.5 — revisar transferencia desde runner y controles de aprobación.

A0.5 cerrada técnicamente (cierre jurídico C pendiente). A0.6 completada; A0.7.A completada: npm ci y audit (0 vulnerabilidades según log), lint, tipos, 18 Vitest, build preview, 80 E2E confirmados por logs; 18 Python legales previas. Pillow 13.0.0 adoptada tras comparación aislada aprobada; 40 WebP intactos. Sin logs desglosados de la regresión posterior. A0.7.B completada técnicamente: 14 auditorías axe sin infracciones; dos resultados inconclusos por degradados investigados y cubiertos con contraste específico; teclado y reduced motion verificados, 94 E2E previstas, usuario confirma validación final; sin confirmación separada de zoom manual ni conformidad WCAG completa. A0.7.C completada: Lighthouse 13.8.0 (dev, pin exacto y lock) sobre artefacto estático, precarga local de Inter/Orbitron y del logo sólo en index.html de landing (app-shell.html para otras rutas), 14 variantes WebP adicionales sin cambiar los 41 derivados previos ni los 17 originales. Candidato final 100/100 en las seis ejecuciones; mediana 1.458/533 ms LCP, 34/0 ms TBT, CLS 0 y 743.445/978.110 B (móvil/escritorio). Auditoría automatizada posterior: 96/100, LCP 1.679/402 ms, TBT 187/0 ms, CLS 0, mismos bytes; todos los objetivos superados. Medición local Windows, no campo ni producción; Lighthouse informativo, sin gate CI por puntuación. Usuario confirma publicación tras validación solicitada; sin logs desglosados de última ronda. A0.7.D completada técnicamente: 107 E2E Chromium sobre artefacto (log de 107/107 en 1,5 min anterior a la corrección final; usuario confirma nueva validación íntegra), inventario cerrado, integridad de recursos, precargas, HTTP local GET/HEAD, privacidad y aislamiento público. `python scripts/validate-preview.py` compila y ejecuta inventario, bundles, SEO/HTTP y toda la suite E2E; comprobación separada de `npm run validate`. Estadísticas `browser-stats.json` y licencias de terceros fuera de `browser/`; no se publican. 18 Vitest y 18 Python legales previamente validadas, 143 pruebas distintas previstas. Sin nueva dependencia, cambio funcional ni despliegue. A0.7.E completada técnicamente el 17/12/2026: usuario confirma regresión y prueba manual en navegador satisfactorias. Lighthouse local móvil/escritorio: rendimiento 100/100, LCP 1.433,007/530,017 ms, TBT 34,5/0 ms, CLS 0/0; todos los objetivos OK. No se aportaron logs desglosados de la última regresión, audit, gate legal ni checklist específico de zoom; no acreditar verificaciones independientes ni entorno desplegado. A0.8.A completada el 17/12/2026: CI verificada en GitHub Actions [ejecución 2](https://github.com/igorosabel/Void/actions/runs/50163739805), commit `4d18ca2463d5f9afa5e49ce52bce5daffcab0eb2`. Jobs Windows (regeneración gráfica exacta) y Ubuntu 24.04 (validación completa) superados; npm audit 0 vulnerabilidades, 18 Vitest, 18 Python legales y 107 E2E en cada modalidad, 250 ejecuciones/143 casos distintos. Informes E2E separados, retención 14 días. Sin despliegue, gate de publicación, rama protegida ni validación HTTP real acreditados. A0.8.B completada técnicamente el 17/12/2026: paquete candidato reproducible (ZIP y manifiesto SHA-256), historial legal contrastado con Git y gate de publicación separado. [CI 6](https://github.com/igorosabel/Void/actions/runs/50174701787), commit `b4b82ab4347f3cf8465164882e51234fe8655017`: ambos jobs OK, 0 vulnerabilidades npm, 18 Vitest, 18 Python legales, 16 de paquete, 14 de publicación y 107 E2E por modalidad (173 casos distintos, 280 ejecuciones). Candidato limpio de 71 archivos (6.161.365 B), SHA-256 ZIP `3f35f6247116fc47109f8b257e492e4ea1f46593ef77a4d3881152915b76514f`; retención 30 días. Gate real bloqueado por cero ediciones legales publicadas; éxito positivo sólo en fixtures sintéticos. Sin despliegue, autorización, baseline de release confiable ni protección de rama acreditados. A0.8.C completada técnicamente el 19/12/2026: alojamiento Nginx sin proxy/PHP, TLS 1.2/1.3 verificado y TLS 1.0/1.1 rechazado, autenticación Basic temporal, routing y 404 reales, MIME, HSTS 6 meses sin includeSubDomains, CSP efectiva, no-store/noindex y Gzip selectivo. Usuario confirma 102 pruebas de routing, 5 grupos de compresión, 111 resultados de validación consolidada y retirada de los 17 archivos sintéticos fuera de public/. [CI](https://github.com/igorosabel/Void/actions/runs/50406523754) del commit `96b1cb02dc48e1cea6d7bf84b8f13ab9c5256beb` superada: 107 E2E de desarrollo (3 omitidas), 110 de artefacto con CSP, 18 Vitest, 18 legales, 16 de paquete y 14 de publicación; 176 casos distintos, 283 ejecuciones superadas, audit 0. Configuración y herramientas consolidadas en `891fd7e32b4f17eeca597b8191d4ffb6f47791b9`; [CI de consolidación](https://github.com/igorosabel/Void/actions/runs/50409130734) superada. Sin artefacto real desplegado, sin autorización de publicación ni baseline de release. A0.8.D.1 completada el 19/12/2026: estructura de releases independiente, recepción en `/var/spool/void-preview-deploy/incoming` y estado administrativo en `/var/lib/void-preview-deploy/`, todos en ZFS (dispositivo 78). Prueba sintética A→B→A mediante enlace simbólico root y sustitución atómica: 32/32; permisos efectivos nginx/osumi: 24/24. `public/` restaurado vacío (osumi:psaserv 750), directorios permanentes creados sin release; HTTPS externo 401 con Basic Auth, no-store, noindex y cabeceras de seguridad. No credencial automatizada, activador real, artefacto Angular desplegado ni autorización de publicación. A0.8 sigue 3/5; A0 sigue 6/9. Siguiente A0.8.D.2; mantener gate legal A0.5.C. A0.8.D.2 completada el 19/12/2026: usuario de sistema exclusivo `void-deploy` (UID 986, GID 983, sin grupos adicionales, contraseña bloqueada), home y authorized_keys administrados por root, entrada SSH forzada limitada a `probe`; spool root:void-deploy 0710 e incoming void-deploy:void-deploy 0700. 30/30 permisos, 3/3 pruebas locales, configuración SSH global/root/osumi sin diferencias en los contextos comprobados, 14/14 restricciones efectivas y recarga correcta. Clave ED25519 dedicada instalada con restrict y command; clave privada fuera de Git, sin passphrase para futura automatización, todavía no en GitHub. Host ED25519 verificado desde sesión administrativa de confianza y known_hosts local; TCP 22 a void.osumi.es confirmado; 8/8 pruebas SSH Windows (incluida denegación SFTP con 126 y stderr vacío admisible). Sin recepción real, activación ni publicación; A0.5.C mantiene bloqueo público. A0.8 sigue 3/5; A0 sigue 6/9. Siguiente A0.8.D.3. A0.8.D.3 completada técnicamente el 19/12/2026: protocolo binario acotado, receptor SSH `upload-v1`, emisor con host verificado, importación administrativa con SHA-256 independientes y cuarentena privada. Usuario confirma 23 pruebas de transporte, 21 de recepción, 16 del emisor, 19 de cuarentena y 13 vectores negativos locales/13 por SSH real; regresión SSH 8/8. Recepción sintética positiva y duplicado rechazado; paquete y recibo íntegros tras pruebas, incoming/public/releases vacíos, HTTP anónimo 401. Sin artefacto Angular desplegado, sin procedencia CI verificada ni autorización de publicación, sin secretos en GitHub. A0.8 sigue 3/5; A0 sigue 6/9; D.1–3 completadas (3/6 de D). Siguiente A0.8.D.4 — Activación, rollback y retención; A0.5.C mantiene bloqueo público. A0.8.D.4 completada técnicamente el 20/12/2026: preparación privada y revalidación de releases, activación con journal y confirmación explícita, recuperación/rollback, pool de bundles versionados y retención planificada. El operador confirma 117 pruebas unitarias (23 preparación, 19 activación, 22 recuperación, 16 bundles, 16 retención, 8 fixtures y 13 HTTP), 750 comprobaciones HTTP sobre fixtures sintéticos (120 + 126 + 4 × 126), regresión SSH 8/8 y retención sin candidatos elegibles. Operaciones 1 A confirmada, 2 B confirmada, 3 A revertida a B, 4 A confirmada; A activa, sin transacción pendiente, siete bundles retenidos, tres releases sintéticas conservadas y directorio public original preservado. Basic Auth, noindex/no-store y A0.5.C siguen activos. Sin artefacto Angular desplegado, sin procedencia CI verificada ni autorización de publicación, sin secretos en GitHub. A0.8 sigue 3/5; A0 sigue 6/9; D.1–4 completadas (4/6 de D). Siguiente A0.8.D.5 — Integración con GitHub Actions. Revisión jurídica A0.5.C mantiene bloqueo publicación. Contacto y revisión jurídica pendientes. Validación HTTP real confirmada en D.5; indexación pública y rendimiento desplegado pendientes.

Actualización de implementación 16/12/2026: [plugin-email-smtp v4.0.0](https://github.com/osumionline/plugin-email-smtp/releases/tag/v4.0.0), tag verificado `686ce26ad3d4d49b578aecb0bcefd99cb47ff552`. SMTP-S01–05 publicados: timeouts por operación (no deadline global), resultados/logs saneados y códigos estables, HTML/texto y alternativa, traducción/fallback, remitente explícito/configurado/general. PHP >=8.5, PHPMailer ^7.5, OFW ^9.12.1 en require-dev; compatibilidad PHP 8.5/8.6 declarada y OFW10 pendiente. Usuario confirma publicación en Packagist y smoke test correctos; 109 pruebas del plugin (95 unitarias, 14 integración) según registro de desarrollo independiente. No son pruebas de Void. Versión candidata ^4.0 para ApiVoid al integrar correo; revisar guía de migración, Composer/lock, configuración privada y entrega SMTP real autorizada antes de flujos reales. No instalada ni validada en ApiVoid; contacto Gmail pendiente, sin correo real en CI ni envío en A0.
6/9 tareas A0 completamente cerradas; ocho con trabajo técnico terminado (A0.5.C y A0.8.E autorización pública pendientes). Preview Angular privada confirmada; A0.9 siguiente.
Primera release Angular A0 confirmada en modo privado; candidato histórico `cdf0ccc86436e5f42426c15cf9546f7f4da2e7a5`. Sin autorización de publicación ni baseline legal pública.

288 escenarios T13 diseñados, todavía sin resultados
formales de implementación registrados en T13.
0/5 puertas T11 verificadas.

A1/V01–12/A2/A3 pendientes de implementación; A3 además
condicionado a decisión futura.

Último checkpoint de código:
`09dea7c4d20f06f7f2e98af0519574bee3511c72` (transferencia aprobada; CI 41 y CI 42 success, 380 pruebas de despliegue en 19 suites).
Último checkpoint de configuración: `755f3ed36c0cd3ce6841bcd3e0f5f1ef2e1a99d9` (orden Nginx alineado con servidor, CI 45 success).
Checkpoint operativo documental: `7a73ff15f34f16606d31c7059334b3ea8ac1f830` (manual privado).
Checkpoint previo: `3cdf3eb46332c1fe563e68d448626e612cec976f` (regresión HTTP offline; CI 35 success, 339 pruebas de despliegue).
CI acreditada anterior: `3be5eb3be3f39efbbdc57513735d3da332b74090` (CI 34 success).
Checkpoint editorial anterior:
`d0871b1a75903fcedb1cae9f817ca76f33ab3254`.

## Uso

Estados de implementación: Pendiente, Preparada, En desarrollo, En validación, Bloqueada, Completada. Separados de estados T13 y de aprobación de diseño. [Metodología](../technical/implementation/01-methodology.md) y [cierre T15](../technical/implementation/12-final-audit-roadmap.md). Cada ficha registra alcance/dependencias, repos/rutas, cambios, criterios aplicables, resultados (incluidas fallidas/no concluyentes), versión/commit exactos, pendientes y siguiente tarea. No declarar completo sin DoD y evidencia; P0/P1 aplicables bloquean. Justificar no aplicabilidad. Manifest por hito y regresiones según T13.11/12; conservar historia y revisar evidencia al cambiar código/reglas/entorno. Evidencia saneada, sin secretos ni datos reales. No duplicar contratos/reglas.

`milestones/` fichas A0–A3 cuando comiencen; `verticals/` fichas V01–12 cuando comiencen; `validation/` manifiestos/evidencia cuando existan (no crear directorios vacíos ni resultados simulados). `roadmap.md` estados, `pending.md` índice de dependencias con fuente y límite; `../continuity.md` checkpoint y siguiente tarea. El usuario aplica y publica cambios; asistente revisa GitHub y entrega instrucciones, no modifica repos directamente. Actualizar estado al confirmar trabajo real, no al proponerlo.

## Actualizaciones documentales

Acuerdo del usuario durante A0.2.A (14/12/2026): después de cada
apartado de implementación, el usuario aplica el código, ejecuta las
pruebas y publica los cambios; el asistente revisa el commit publicado
y prepara un script Python que actualiza los registros y las referencias
vigentes que correspondan. No pedir al usuario que edite manualmente
los documentos uno por uno como procedimiento habitual.

Los scripts deben ofrecer preflight `--check`, ser idempotentes, detectar
conflictos y preservar los cambios locales, fuentes de diseño, versiones
históricas y evidencias. No modificar código, dependencias, recursos
originales ni repositorios remotos en una actualización documental.
El usuario ejecuta, revisa el diff, realiza el commit y lo publica.
Los scripts pueden entregarse como un archivo Python independiente;
no es necesario incorporarlos al repositorio ni generar ZIP salvo
que el tamaño o los archivos adicionales lo justifiquen.

## Convenciones generales de desarrollo

### Compatibilidad de rutas

Los nombres de archivos y directorios deben ser compatibles con Windows y
Linux. Evitar nombres de dispositivos reservados (NUL, CON, PRN, AUX, COM1,
LPT1 y equivalentes), incluso con extensiones, así como nombres que sólo se
diferencien por mayúsculas/minúsculas. Los recursos de la raza Nul utilizan
`_nul` en el sistema de archivos, tanto en originales como derivados. El
nombre visible de la civilización sigue siendo Nul. No desactivar las
protecciones de Git para NTFS. Acuerdo tras la incidencia de A0.2.C.

### Archivos de componentes Angular

Acuerdo expreso del usuario durante A0.3.B (15/12/2026). Todos los
componentes Angular propios deben tener tres archivos independientes
con el mismo nombre base: `.ts`, `.html` y `.scss`. Utilizar
`templateUrl` y `styleUrl` (o `styleUrls` cuando corresponda); no
utilizar `template` ni `styles` inline en `@Component`. Incluso si
no necesita estilos propios, conservar un archivo SCSS vacío.
Los archivos `.spec.ts` se añaden según las pruebas aplicables.
Aplicable a Void, VoidAdmin, Void UI y cualquier biblioteca propia
que incluya componentes Angular. No modificar código generado ni
de terceros para imponer esta convención.

`NotFound` y `App` adaptados en A0.3.C. `LegalPlaceholder` eliminado
en A0.5.B; su excepción temporal queda cerrada. No introducir nuevos
componentes inline, aunque sean pequeños o provisionales. Revisar esta
convención en cada revisión de código. No añadir una regla ESLint
personalizada en este apartado.

### TypeScript

Acuerdos expresos del usuario, 14/12/2026, durante A0.1.

- Tipado explícito incluso cuando el tipo es inferible.
- Tipos de parámetros, propiedades, variables y retornos
  explícitos, incluidos callbacks y funciones privadas.
- Código, identificadores y comentarios técnicos en inglés.
- Si un archivo exporta un único elemento, utilizar
  export default.
- Si exporta varios elementos, utilizar exclusivamente
  exportaciones nombradas, sin export default.
- Los archivos sin exportaciones permanecen sin ellas.
- Aplicable a componentes, servicios, interfaces, tipos,
  enumeraciones, funciones, constantes y demás elementos.
- Las importaciones deben corresponder al tipo de
  exportación del archivo.
- Aplicar estas convenciones a Void, VoidAdmin, Void UI,
  Void Utils y bibliotecas TypeScript propias.
- No modificar contratos de exportación de código generado
  automáticamente ni de terceros.

### Imports y alias

Void utiliza @app/* como alias de ./src/app/*.

Utilizarlo para las importaciones internas de la aplicación.
Introducir otros alias sólo cuando exista una necesidad real.
Cada proyecto o biblioteca mantiene sus propios alias
compatibles con su compilación y distribución.

### Formato y herramientas

Prettier en VSCode, configuración del repositorio,
100 caracteres por línea y comillas simples en TypeScript.

No imponer manualmente un orden de imports incompatible
con el formateo automático del entorno del usuario.

Las nuevas convenciones de exportación y alias se comprobarán
en las revisiones de código. No se introduce por ahora
una regla ESLint personalizada para ellas.
