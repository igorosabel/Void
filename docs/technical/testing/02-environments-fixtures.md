# T13.2 — Entornos, herramientas, fixtures y datos de prueba

**Aprobado · TDD 0.38.0.** [T13](../testing.md) · [Registro](validation-registry.md) · [Tecnologías](../technologies.md) · [OFW-S18](../ofw-suggestions.md).

## Entornos y protección

Cinco perfiles development/test/benchmark/private/production (no cinco servidores; CI test temporal). Bases candidatas void_dev/void_test/void_bench/void_private/void_prod, nombres Plesk definitivos T14. Private con personas/datos reales protegidos aunque eventualmente se reinicie; avisar posible reset, no decidir continuidad del universo privado. Separar DB credenciales/usuarios, config OFW, WS puertos/procesos, worker, 5 familias claves, correo, cache, logs, tmp, cookies/orígenes PWA. Argon2id locks privados estables por entorno, no unlink, tener en cuenta memoria física agregada (no auth intensa paralela en servidor compartido). Test/benchmark procesos bajo demanda, preflight y límites T12. T14 define dominios/permisos reales.

OConfig, no variables de entorno de aplicación. `src/Config/Config.json` común sin credenciales reales, `Config_development.json`, `_test`, `_benchmark`, `_private`, `_production` candidatos, credenciales/secretos fuera de Git. OFW v9.12.1 OConfig carga común y overlay nombrado si existe; falta overlay puede caer a común. ODB::getInstance() usa PDO del core, verificar compartir tx en integración, no asumir. Cargar perfil explícito completo antes de inicialización core, no cambiar después de conexión/servicios/cache. Bootstrap exacto en esqueleto.

Barreras destructivas, todas obligatorias: (1) solo test/benchmark; (2) archivo específico existe y es completo; (3) tuple host/usuario/BD autorizada; (4) verificar conexión efectiva SELECT DATABASE(), usuario y servidor según caso; (5) permisos MariaDB mínimos sin acceso private/prod, no root ordinary suite, no --force bypass. Usuario app vs migraciones separados como propuesta (app sin DDL; T14 permisos). Reset privado operación separada autorizada con backup. OFW-S18 propuesta aceptada para backlog: modo estricto opcional de archivo de entorno requerido; no dependencia ni sustituto de barreras.

## Herramientas, estructura y comandos candidatos

ApiVoid PHP8.6, OFW9 inicial, PHPUnit ^13.4, Composer2, MariaDB12.3.3 real, Python biblioteca estándar para referencias y procesos. `database/{migrations,seeds,fixtures}`, `tests/Unit/<Domain>`, `tests/Integration/{Database,Service,API,Concurrency,Realtime}`, `tests/Fixtures` auxiliares PHP (no duplicar datos SQL/JSON), `tests/Support/{Clock,Random,Database,Process}`, `tests/bootstrap.php`, phpunit.xml, benchmarks T12. Crear según necesidad. `composer test` unitarias; `test:integration`, `test:contract`, `test:concurrency`, `test:all` ordinarias, `test:coverage`; simulaciones largas y benchmarks separados. Finalizar scripts T13.11.

Angular22, TS6, Node26.15.0, Vitest/Angular, jsdom y Playwright. `.spec.ts` colocalizados; `tests/{integration,fixtures,support}`, `e2e`, benchmarks y playwright.config.ts si aplica. `npm test` una ejecución, `test:watch`, `test:integration`, `test:e2e`, `test:coverage`, lint/build candidatos. Vitest Node para pureza (Void Utils); jsdom implementa DOM sin layout/render real; Playwright Test automatiza Chromium/Firefox/WebKit, recorridos, foco real, overlays, navegación, red, dispositivos emulados. Vitest Browser Mode candidato especialmente Void UI y componentes complejos (puede usar Playwright como proveedor de navegador); elegir T13.10, no repetir toda suite en tres modos, no instalar dependencia extra automáticamente. WebKit emulado no equivale iPhone físico; PWA suspensión/instalación/táctil/memoria en dispositivos reales. Codegen y Trace Viewer útiles, no reemplazan aserciones. No Playwright para Utils por uniformidad.

## Datos de prueba

Seeds oficiales por código estable, no ID numérico. Fixtures sintéticos declarativos independientes; pequeños factories propios sin dependencia. Setup directo salvo cuando creación es objeto bajo prueba; no reimplementar reglas en factories. Sin datos reales, backups productivos ni secretos. Seis familias candidatas, no seis BD permanentes:

| Familia | Contenido |
|---|---|
| U0 | Base vacía previa a migraciones |
| U1 | Catálogos/natales sin jugadores; sintético hasta catálogo completo |
| U2 | Topología reducida funcional natal/ordinario/mercado/santuario/Nul, respeta restricciones |
| U3 | Conflictos de concurrencia y reservas |
| U4 | Históricos/versiones/retención/caducidad |
| U5 | Volumen ajustable, historial independiente de usuarios simultáneos |

Unitarias sin BD; transacciones rollback para persistencia simple si compatible; servicios con tx propia, commits, multiproceso y DDL reales no envolver en rollback exterior. Migraciones schema dedicado; E2E escenarios aislados, benchmark versión fija. Serializar suites con BD común, paralelo solo esquemas/instancias separados. FK activas, no reconstruir 213 tablas por caso. Limpiar procesos/tmp aun al fallar (registro). Probar rollback ORM/PDO y estado entre procesos, no SQLite como sustituto.

## Reloj, RNG, dependencias

T06.1 ClockInterface/SystemClock/TestClock, UTC ms, DATETIME(3), ISO 3 decimales, truncar reloj, ceil duración ms mínimo1000 para temporales, due >= y cancelación estrictamente anterior, reloj bajo locks, ciclo03 UTC sin DST. Avanzar una hora 3600000 ms no ejecuta resolutor por sí solo; completed_at efectivo y resolved_at real distintos. Duraciones técnicas hrtime monotónico; virtual no prueba rendimiento. Multiproceso candidato fichero de control test atómico/barriers, T13.7. No API/WS ni acceso del cliente al reloj/RNG de test. Tiempo real también para transporte, auth y restart.

Separar RNG procedural T05 (raíz HMAC32/seed nodo16, uint32 BE rechazo), privado T06 (raíz32, seed evento32, palabra63 y rechazo, scopes/counters/versiones, no reroll), visual seed16 y CSPRNG, simulación. No semilla global ni fake de random_bytes; vectores claves sintéticas y casos conocidos aislados, probar crypto real; registrar semilla, versión, inputs, iteración y fallo. Conservar vectores y paquetes anteriores. No secretos en informes.

Correo capture local sin SMTP real ordinario; validar destino/idioma/contenido/link/caducidad/postcommit, no registrar token secreto. Prueba SMTP controlada T14. Mocks aislados, integración MariaDB/OFW/WS reales; Angular HTTP mock unit, real integración; resolutor/worker real cuando corresponda. Datos límites: cero saldo/carga llena, 9007199254740993 string, coordenadas negativas, 02:59:59.999/03 UTC, Unicode equivalente, expiración, versión histórica, casco mínimo, destino desconocido, mapas disjuntos y ausencia de datos privados.

Evidencia SHA/dirty/lockfiles/versiones/config/fixture/semilla/UTC/recursos; métricas T12, JSON/CSV/Markdown, no PII/secretos. Backup real/restauración aparte con acceso restringido T14, no CI. Doce TESTENV previstos en registro. Ninguno ejecutado en ApiVoid.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.11](11-quality-coverage-ci.md). T13.11: 16 QAVAL previstos; comandos composer lint/test/test:integration/test:contract/test:concurrency/test:coverage/test:all/check y npm lint/typecheck/test/watch/integration/coverage/e2e/build/check según proyecto. Cobertura orientativa líneas/ramas: motores puros/Utils95/90, economía/reservas/seguridad90/85, UI/estado/servicios85/80, ordinario80/75; umbrales tras medición, P0 no compensable. CI independiente reproducible lockfiles, PHP8.6/MariaDB12.3.3, Node26.15.0, permisos mínimos/SHA acciones, sin secretos/runner OVH, artefactos14/30d, flaky P0/P1 no superado, manifiesto conjunto, release y CD deliberados; PHPStan/mutation testing candidatos. T14 despliegue/rollback, T15 plan.

## Precisión vigente T14.1–3 — v0.45.0 (14/12/2026)

[T14](../infrastructure.md). Cinco perfiles intactos; dev local, test local/CI, benchmark temporal autorizado, private único OVH. Nombres de BD lógicos previos, grants app/migrate separados aprobados como diseño, T14.5 físicos. Barreras destructivas intactas, no fixtures privados ni reloj test. Juego private usa void-dev.osumi.es, API apivoid.osumi.es, admin voidadmin.osumi.es; landing independiente. No segunda instalación permanente servidor.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.5](../infrastructure/05-configuration-secrets-storage.md). Rectificación usuario: Angular local, backend PHP remoto editado en carpeta destino Plesk con Git, test/bench temporal aislado o CI, mismo backend físico development y luego private con transición explícita y estado/claves/BD separados. Segunda instalación sólo si necesaria para simultaneidad, no dominio adicional obligatorio. Cinco barreras destructivas intactas, grants reales, no fixture/test clock en private, no credenciales de otro perfil. Si mismo UID no aislamiento efectivo de escritura, revisar permisos y riesgo. OConfig sin env de aplicación y overlay exacto, comprobar merge/ruta externa, OFW-S18 existente. HTTPS local candidato same-site/Strict, no autorizar origen local automáticamente private/prod. No pruebas intensivas en OVH con probadores.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

Gmail para development/private mediante OEmailSMTP, test/CI y benchmark sin correo real, captura/simulación; pruebas SMTP reales controladas aparte. No compartir estado de juego/secretos de perfiles, buzón Gmail común posible y cuotas no aisladas. Proveedor backups diarios/semanales sin sistema propio, recuperación segura T14.10. [T14.8](../infrastructure/08-logging-mail-alerts.md) · [T14.9](../infrastructure/09-backups.md).
