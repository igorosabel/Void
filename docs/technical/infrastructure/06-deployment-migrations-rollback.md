# T14.6 — Despliegues, migraciones y rollback

**Aprobado · TDD v0.46.0 · 14/12/2026.** [T14](../infrastructure.md) · [Configuración](05-configuration-secrets-storage.md) · [Migraciones](../database-migrations.md) · [T13.11 CI](../testing/11-quality-coverage-ci.md) · [T13.12 aceptación](../testing/12-joint-validation-closure.md). Diseño no implementación, workflow ni despliegue ejecutado.

## Método definitivo del usuario

ApiVoid en `/var/www/vhosts/osumi.es/apivoid.osumi.es`, repo Git en el mismo directorio, usuario `osumi` de Plesk, edición Atom/ftp-remote-edit vía SFTP, terminal SSH para Composer, PHPUnit, migraciones y Git. Document root `public/`; fuera de HTTP `.git`, `.github`, src/{Config,Model,Services,Routes,Tasks}, database/{migrations,seeds,fixtures}, tests, vendor, composer.json/lock y of; estructura candidata consistente OFW, no cambiar convenciones T04. Código/secretos/estado según T14.5. Angular local ng serve contra API remota, frontends compilados y publicados automáticamente por GitHub Actions tras push autorizado y validación. No backend releases/current obligatorio, ni segundo backend o apivoid-dev obligatorio. Mismo directorio cambia de development a private mediante transición controlada, no compartir DB/secretos/fixtures; separación futura si necesita desarrollo simultáneo. Producción y dominio público por decidir; no afirmar seguridad de mismo UID. No tocar otras aplicaciones.

| Fase | Método |
|---|---|
| Desarrollo | Edición directa, datos desechables, pruebas aisladas y commit/push después de validar; no mantenimiento por cada línea si no probadores |
| Private | Versiones identificables, datos reales, cambios sensibles sólo en ventana controlada, barrera técnica y recuperación segura según T14.9/10; si se necesita editar en paralelo, entorno aparte |
| Production | Preferir versiones preparadas/validadas antes de activar, revisar aislamiento, capacidad y puertas T11; sin decisión infraestructura pública |

Flujo de trabajo: acordar bloque, proporcionar cambios exactos, editar, migrar development cuando corresponda, lint/tests, validar desde Angular local, revisar diff y commit/push, comprobar antes de avanzar. Main integrada, ramas opcionales para cambios amplios; sin GitFlow obligatorio. No editar repo desde ChatGPT, usuario aplica. Mantener progreso privado separado de fixtures, no decidir traslado a v1.

## Procesos y versiones

FPM carga por petición, sujeto a OPcache efectivo; PHP CLI permanece con clases/config cargadas, guardar por SFTP no actualiza procesos. Reiniciar selectivamente WS/worker al modificar acciones WS/motores/servicios/config/dependencias afectados; para cambios compartidos reiniciar ambos, comprobar tasks y OPcache (sin reiniciar global FPM/Plesk). Cambios incompatibles requieren drenar REST y detener ejecutores afectados ANTES de modificar, incluidos timer y task. `systemctl restart void-game-worker` o `void-websocket.service void-game-worker.service` sólo tras procedimiento apropiado; script versionado `scripts/restart-runtime.sh` candidato no credenciales; sudo de operador limitado a unidades/comandos precisos cuando se implemente, nunca ejecutar script editable como root ni conceder administración general. No reset de reloj, idempotencia o estado. OFW9→10 compatible según usuario, migraciones propias framework si necesarias, no reescribir anticipadamente; comprobar Composer/plugin y regresión, separar migraciones SQL de ApiVoid.

Identidades independientes: GDD/TDD, SemVer app, commit Git exacto, build frontend creciente por aplicación, API, protocolo WS, esquema y reglas/catálogos. Manifiesto T13.11 exacto por publicación/hito: commits/lockfiles/versiones herramientas y dependencias, hashes contratos OpenAPI/AsyncAPI, migraciones/seed/reglas, perfil/config no sensible, evidencia y artefacto. Build metadata candidato application/version/build/commit/builtAt (sin secretos ni datos reales, no timestamp o hash como sustituto contador creciente; controlar reruns y monotonicidad). No confundir números de versiones ni forzar SemVer sincronizado. Antes de declarar publicación, árbol coherente y cambios no confirmados preservados; en private identificar exactamente código y dependencias activos, no afirmar que HEAD identifica árbol sucio.

## GitHub Actions para frontends

| Repo / aplicación | Build | Destino |
|---|---|---|
| Void | preview A0 | void.osumi.es |
| Void | private | void-dev.osumi.es |
| VoidAdmin | private | voidadmin.osumi.es |
| Void UI | showcase | voidui.osumi.dev |

Habilitar destinos según fase, landing A0 primero e independiente de backend/DB/WS/SW jugable y libs pendientes; /terms /privacy. Workflows ci.yml/deploy.yml candidatos, push rama autorizada y controles T13.11, PR valida sin desplegar ni acceder credenciales, no ejecutar código no confiable con permisos. Node26.15.0, npm ci, lint/typecheck/tests/AOT build perfil, artefacto SHA/hash y promoción validada (no reconstruir arbitrariamente), transferencia y post-check. No runner CI en OVH. Serializar por destino con concurrency y protección del lado servidor si otras vías de publicación; no cancelar transferencia a mitad de activación sin recuperación. No desplegar si falla CI. [GitHub Actions environments](https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment) · [concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency). Mantener permisos mínimos, acciones externas fijadas a SHA revisado, no exponer secretos a PR.

Secrets/config candidatos DEPLOY_HOST/PORT/USER/SSH_KEY/KNOWN_HOSTS, host key verificada fuera del workflow, sin desactivar host checking; directorio destino no sensible. Credencial específica automatización y restringida al frontend destino (cuenta limitada o mecanismo equivalente comprobado); no llave SSH ordinaria del usuario osumi con acceso a toda suscripción; no usar root, no credenciales MariaDB/ApiVoid en job frontend. Plesk/ACL/SSH viabilidad a comprobar al implementar, no configuración aplicada. No publicar secretos en YAML/logs/artefactos. Usuario conserva acceso humano habitual.

## Activación frontend y retención

Transferir primero a staging/temporales o subir assets versionados sin sobrescribir URL inmutable, verificar integridad/disponibilidad completa y activar archivos de entrada mediante reemplazo atómico en mismo FS. Publicar HTML/manifiesto ngsw sólo tras disponibilidad de todos recursos referenciados; controlar coherencia de archivos no versionados, ngsw.json, ngsw-worker y navegación/rollback. Reemplazo individual no equivale a transacción multiarchivo; si no se puede garantizar coherencia, usar publicación por versión o ventana controlada. Validar build PWA real y compatibilidad cliente abierto; no SW en landing/admin/desarrollo ordinario. Post-check HTTPS/rutas/assets/MIME/hash/build/compatibilidad/errores; conservar anterior si fallo antes de activar, recuperación controlada si posterior. No rsync --delete indiscriminado ni eliminar chunks antiguos primero, no confundir SPA fallback con 404 de recursos. Cache según T14.3/T11.8. No compilar en OVH habitualmente.

Conservar artefacto activo y dos anteriores como objetivo inicial sujeto a espacio; recursos antiguos del frontend ventana candidata7d, según referencias/compatibilidad/espacio, no garantía clientes antiguos indefinidos. Medir tamaño real (tres builds de50MiB ->150MiB por app, sin deduplicar), presupuesto incremental disco2GiB y umbrales T14.2, preflight incluye staging y rollback. No borrar referencias necesarias; políticas logs/backups T14.8/9 distintas de retención de artefactos. Si se reduce retención, evaluar impacto y mantener ruta de recuperación; no auto borrado de datos reales por presión. Recursos gráficos oficiales en rutas acordadas; no duplicar todo en cada build.

## Migraciones SQL

213 tablas de diseño actual, sin DDL ejecutado. `database/migrations/` SQL versionado con secuencia estable, `seeds/` oficiales y `fixtures/` sintéticos separados. T15 grafo físico FK/índices/orden y locks antes de implementar cada dominio. No OFW build/generate para recrear BD desde modelos. Registro existente `schema_migrations`, código/hash SHA256/estado/fechas/versión/duración, ejecución exclusiva por esquema, preflight perfil y permisos de migración, conexión real, compatibilidad del código, recuperación segura en cambios sensibles con datos reales según T14.9/10, sin imponer copias propias adicionales. Validar instalación desde vacío y actualización incremental; no editar migración aplicada, nueva correctiva. Seeds no sobrescriben indiscriminadamente catálogos administrados, no publicar reglas por DDL; separar esquema, catálogo, reglas y fixtures. No deshabilitar permanentemente FK ni bypass destructivos T13.2.

DDL MariaDB puede confirmar implícitamente: `START TRANSACTION; ALTER TABLE ... ADD COLUMN ...;` otra instrucción falla, ROLLBACK no elimina necesariamente primera. Atomicidad individual no transacción de archivo entero. [MariaDB implicit commits](https://mariadb.com/kb/en/sql-statements-that-cause-an-implicit-commit/). Si fallo parcial: detener, conservar diagnóstico saneado, inspeccionar esquema y registro real (incluido commit incierto), no marcar completed ni rerun ciego, plan correctivo autorizado. No inversión genérica de SQL ni confiar en IF NOT EXISTS para ocultar diferencias. Expand-and-contract cuando datos persistentes: añadir estructura compatible, migrar/backfill con consistencia y versiones, cambiar lectores/escritores, verificar clientes y rollback, retirar anterior sólo cuando ya no necesaria. No añadir columnas reales en este diseño.

## Cambios con jugadores y recuperación

1. Identificar versión actual, alcance, evidencia y preflight espacio/dependencias/compatibilidad, preservar trabajo no confirmado.
2. Cerrar admisión mediante modo funcional y barrera técnica que impida peticiones incompatibles, incluida API admin, sin confundir maintenance con detener ejecutores. Drenar peticiones/transacciones y parar WS/worker/timer/task según alcance; asegurar que no quedan escritores ni arranque automático durante cambios incompatibles. Mantener tiempo efectivo y contratos, no congelar universo.
3. Verificar las condiciones de recuperación aplicables antes de cambios sensibles. Copias delegadas al proveedor T14.9, sin nueva copia manual obligatoria ni garantías asumidas; reconciliación y reapertura segura T14.10.
4. Aplicar código identificado, composer install desde lock (no update ordinario), validar plataforma/OPcache y ejecutar migraciones autorizadas; no mezclar con fixtures. Si falla, conservar barrera y diagnosticar estado parcial.
5. Validar esquema, invariantes, config, código, compatibilidad, pruebas pertinentes; arrancar servicios en orden, comprobar readiness y reconciliar claims/ciclos/Outbox/estado de seguridad. No asumir readiness de systemctl active.
6. Reapertura explícita tras comprobar barreras/compatibilidad/estado y permisos; no forzar modo normal tras restore. Cliente resync según T08/T11. No reiniciar servicios compartidos.

| Recuperación | Política |
|---|---|
| Frontend | Recuperar artefacto validado compatible, no compilar con deps arbitrarias |
| Backend | git revert/commit correctivo o recuperar versión identificada sin destruir trabajo; instalar lock anterior y reiniciar selectivamente si esquema compatible |
| Esquema | Preferir correctiva que preserve datos, evaluar código anterior compatible; no inversa SQL automática |
| Datos | Último recurso, restauración explícita consistente y reconciliada T14.10; no automática tras fallo |

No automatizar git reset --hard/clean, no eliminar trabajo local ni secretos. Si esquema incompatible y no correctiva segura, mantener barrera hasta restauración autorizada. Restaurar DB anterior puede perder operaciones y resucitar cuentas cerradas/revocaciones/tokens consumidos; no reabrir sin evidencia independiente reconciliada. No asumir rollback código = rollback datos. No ejecutar ahora.

## Compatibilidad y publicación coordinada

Mantener minimumGameClientBuild, recommendedGameClientBuild, minimumAdminClientBuild, X-Void-Client-Build T11 (cliente no atestado). Compatible: recomendada; incompatible/seguridad: obligatoria, no nuevas acciones desde cliente incompatible, conservar compromisos y política de recuperación. Rollback de artefacto exacto sólo si sigue admitido y no viola compatibilidad/seguridad; si build anterior queda por debajo de mínimo, publicar build de recuperación nuevo con contenido compatible desde fuentes/lock validados, identificador creciente; no editar artefacto firmado/hash ni reducir automáticamente mínimos. Verificar reglas de Service Worker, cache y no replay de mutación incierta. No confundir actualización con logout.

Orden habitual si compatible: publicar sólo librerías requeridas con release deliberada, ApiVoid esquema/contratos compatibles, Void/VoidAdmin, validar conjunto y activar; no coordinar innecesariamente cambios independientes. Incompatible: ventana y manifiesto conjunto; no abrir hasta comprobar todos. Landing independiente A0. Mantener 288 T13/105 PERF/22 SEC sin inflar; no nuevas tablas/columnas/endpoints/acciones/dependencias ni sugerencias OFW/plugin. INF-71–86 aprobadas, rectificaciones previas 01/04/23/53–57/61–62 preservan ID. Pendientes: permisos efectivos Plesk, selección config externa y OPcache, credenciales restringidas, puertos/TLS/CORS, scripts/CI/activación y restore probado, evidencia real y puertas T11 0/5. T14.7 siguiente monitorización.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

T14.9 delegado expresamente: proveedor realiza backups diarios/semanales; no añadir procedimiento propio de copias ni tareas adicionales al usuario. Las referencias previas a copias antes de cambios no implican implementar/programar otro sistema ni imponer nuevas copias manuales por T14.9; conservar barreras de despliegue, compatibilidad y recuperación segura T14.10. No afirmar que las copias existentes hayan sido verificadas. [T14.9](09-backups.md).

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.5](../implementation/05-physical-schema.md) especifica migrador/seed/schemaCheck candidatos, manifiestos por hito, exclusión y recuperación parcial. 214 tablas/2195 columnas de diseño. T15.4 versión términos activada sólo maintenance con evidencia/restore; no reabrir por puntero restaurado sin reconciliar. Directorios OFW `src/Service` y `src/Task` singular conforme T04.1/T15.6 (prevalece sobre plural en esquemas anteriores). Backups proveedor sin cambios.
