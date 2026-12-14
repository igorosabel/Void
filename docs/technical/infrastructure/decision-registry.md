# Registro de decisiones de infraestructura (INF)

**TDD v0.46.0 · 14/12/2026 · 86 decisiones aprobadas como diseño.** [T14](../infrastructure.md). Los identificadores son decisiones operativas, no escenarios de validación. No sumar a SEC, PERF ni T13. Los valores candidatos requieren comprobación efectiva. Historial de aprobaciones y rectificaciones preservado.

| ID | Decisión vigente | Fuente |
|---|---|---|
| INF-01 | OVH actual para landing y backend único inicialmente; Angular local y PHP remoto en Plesk. | T14.1/T14.5–6 rectificados |
| INF-02 | Cinco perfiles development/test/benchmark/private/production. | T14.1/T13.2 |
| INF-03 | Landing independiente, A0, /terms y /privacy. | T14.1 |
| INF-04 | Separar landing, Angular local y juego privado; backend único cambia de perfil por fase, segundo sólo si necesario. | T14.1/T14.5–6 rectificados |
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
| INF-23 | Dominios acordados; apivoid.osumi.es backend único inicialmente, void-dev juego privado; apivoid-dev no obligatorio. Usuario confirma creación de los dominios de T14.3, sin validación DNS/TLS. | T14.3/T14.5–6 rectificados |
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
| INF-37 | Angular local y conexión HTTPS/WSS a backend remoto con integración segura. | T14.3/T14.5–6 rectificados |
| INF-38 | Configuración persistente por mecanismos soportados Plesk. | T14.3 |
| INF-39 | Dos CLI permanentes: WS con Outbox y Game Worker. | T14.4 |
| INF-40 | Supervisión systemd; gestor confirmado, permisos/delegación pendientes. | T14.4 |
| INF-41 | Agrupar ciclo de vida mediante void-runtime.target y recursos con void.slice. | T14.4 |
| INF-42 | Reinicio limitado ante fallos inesperados. | T14.4 |
| INF-43 | SIGTERM y parada en puntos seguros de ejecución. | T14.4 |
| INF-44 | Recuperación persistente independiente de terminación ordenada. | T14.4 |
| INF-45 | UUID nuevo por instancia, independiente del PID. | T14.4 |
| INF-46 | Un timer y planificador común de tasks OFW temporal. | T14.4 |
| INF-47 | Tareas periódicas acotadas y ejecución ordinaria serializada. | T14.4 |
| INF-48 | Calendario UTC y recuperación según semántica de tarea. | T14.4 |
| INF-49 | Mantenimiento funcional distinto de parada técnica. | T14.4 |
| INF-50 | Arranque automático sin eliminar barreras persistentes de seguridad. | T14.4 |
| INF-51 | Contabilización de recursos sin límites estrictos prematuros. | T14.4 |
| INF-52 | Motores y tests locales independientes de systemd/PCNTL; integración Linux. | T14.4 |
| INF-53 | Desarrollo híbrido: Angular local y PHP remoto en Plesk. | T14.5 rectificado/T14.6 |
| INF-54 | Separar datos/perfiles development y private, misma instalación en fases sucesivas; segunda instalación sólo si necesaria. | T14.5 rectificado/T14.6 |
| INF-55 | apivoid.osumi.es como único backend inicial; apivoid-dev sólo opción futura, no crear obligatoriamente. | T14.5 rectificado/T14.6 |
| INF-56 | Orígenes HTTPS locales candidatos compatibles con cookies Strict/Secure, CORS exacto. | T14.5 |
| INF-57 | Código editable en carpeta destino; estado persistente y secretos separados de archivos reemplazables, sin releases PHP obligatorios. | T14.5 rectificado/T14.6 |
| INF-58 | OConfig como fuente de configuración técnica, sin env de aplicación. | T14.5 |
| INF-59 | Selección explícita y validación estricta del perfil. | T14.5 |
| INF-60 | Secretos fuera de Git y public. | T14.5 |
| INF-61 | Identidades y permisos mínimos por responsabilidad; osumi editor, no nuevas cuentas obligatorias en desarrollo. | T14.5 rectificado/T14.6 |
| INF-62 | Código desplegado de sólo lectura como objetivo de aislamiento; si comparte UID osumi no se garantiza, revisar antes de pruebas y público. | T14.5 rectificado/T14.6 |
| INF-63 | Credenciales MariaDB por perfil y app/migraciones separadas. | T14.5 |
| INF-64 | Mantener cinco barreras de pruebas destructivas. | T14.5 |
| INF-65 | Cinco familias criptográficas independientes por entorno. | T14.5 |
| INF-66 | Inicialización controlada de secretos mediante CLI sin sobrescribir. | T14.5 |
| INF-67 | Rotación versionada y custodia de claves históricas. | T14.5 |
| INF-68 | Configuración Angular pública, sin secretos. | T14.5 |
| INF-69 | Almacenamiento mutable separado y recursos versionados. | T14.5 |
| INF-70 | Directorios de bloqueo estables compartidos por procesos autorizados. | T14.5 |
| INF-71 | ApiVoid desarrollado directamente en carpeta Plesk indicada por usuario. | T14.6 |
| INF-72 | Usuario osumi para edición y desarrollo remoto. | T14.6 |
| INF-73 | Repositorio Git en directorio ApiVoid. | T14.6 |
| INF-74 | Desarrollo directo y publicación controlada según fase. | T14.6 |
| INF-75 | Reinicio selectivo de procesos permanentes afectados por cambios. | T14.6 |
| INF-76 | Despliegue automático de frontends mediante GitHub Actions. | T14.6 |
| INF-77 | Publicación condicionada a validación satisfactoria. | T14.6 |
| INF-78 | Credenciales de publicación específicas y restringidas. | T14.6 |
| INF-79 | Serialización de despliegues por destino. | T14.6 |
| INF-80 | Transferencia ordenada y activación segura de builds. | T14.6 |
| INF-81 | Conservación acotada de artefactos y recursos anteriores. | T14.6 |
| INF-82 | Identificación independiente de commits, builds y versiones. | T14.6 |
| INF-83 | Migraciones SQL con verificación de integridad y recuperación parcial. | T14.6 |
| INF-84 | Migraciones progresivas compatibles cuando existan datos persistentes. | T14.6 |
| INF-85 | Rollback diferenciado de código, esquema y datos. | T14.6 |
| INF-86 | Publicaciones coordinadas según compatibilidad entre proyectos. | T14.6 |

No se han aplicado configuraciones ni ejecutado validaciones de ApiVoid. Referencias de diseño: [T14.1](01-physical-environments.md), [T14.2](02-server-resources.md), [T14.3](03-web-services.md). INF-01/04 conservan ID y se precisan tras confirmación expresa del usuario (no renumerar). INF-17 no declara systemd/delegación comprobados; Outbox integrado inicialmente en WS conforme T07/T12.7. INF-30 no declara lista IP viable ni instalada.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

INF-01/04/23 precisadas por decisión expresa posterior: Angular local, backend directamente en Plesk; no apivoid-dev obligatorio, un solo backend inicial. INF-53–70 incluyen rectificaciones 54/55/57/61/62, no se incorporan como obligatorias las propuestas descartadas de segunda instalación, releases PHP ni usuarios adicionales en desarrollo. La propuesta HTTPS local INF-56 queda candidata a comprobar. INF-39–52 aprobadas con evidencia pasiva systemd, INF-71–86 aprobadas. [T14.4](04-runtime-processes.md) · [T14.5](05-configuration-secrets-storage.md) · [T14.6](06-deployment-migrations-rollback.md). 86 IDs únicos, no tests ni evidencia de ejecución. La ruta/usuario Plesk son referencias de trabajo indicadas, no claves. El aislamiento de escritura no se puede afirmar si comparten UID. No se han aplicado configuraciones ni ejecutado despliegues.
