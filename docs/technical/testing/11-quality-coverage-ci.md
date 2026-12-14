# T13.11 — Calidad de código, cobertura y GitHub Actions

**Aprobado · TDD v0.43.0.** [T02](../technologies.md) · [Entornos T13.2](02-environments-fixtures.md) · [Registro](validation-registry.md). 16 QAVAL previstos. No código, dependencias ni workflows modificados. Validar local, integración por push/PR, conjunta por hito, publicación deliberada. Cinco proyectos principales, no sexto repo CI; bibliotecas auxiliares releases independientes. Experiencia revisada: swagger-to-angular1.4.0 package.json build/prepack/Vitest/lint/coverage; plugin-websocket2.1.0 composer test y workflow PHP8.5/8.6 OFW9.12.1, HEAD 09f634e4286939602be742e9c7fcfe2a96b6e72a ejecución push success según GitHub; no prueba de Void. YAML swagger no localizado, package.json Void UI raíz no disponible; no afirmar estado de workflows no vistos.

## Estilo y análisis

Código inglés, PHP4 espacios/snake_case variables, TS2/camelCase, clases PascalCase, constantes UPPER_SNAKE_CASE; PHP strict_types y tipos atributos/parámetros/retorno, PHPDoc métodos, JSDoc API pública/lógica relevante, SQL comentarios castellano. EditorConfig y finales de línea deterministas; Prettier no obligatorio CI (preferencias editor personales). PHP lint, composer validate/audit, PHPUnit, migraciones y validación contratos. PHPStan candidato evaluar con dominio OFW, no dependencia obligatoria ni reescritura OFW. Angular strictTemplates y AOT (tsc no sustituye), TS strict/noImplicitAny/noImplicitReturns/noUncheckedIndexedAccess/noImplicitOverride/strictNullChecks/strictPropertyInitialization, exactOptionalPropertyTypes sujeto compatibilidad, tipos explícitos, unknown+narrowing; ESLint plano angular-eslint/typescript-eslint, no-inferrable-types desactivada, reglas promesas/no unused/unsafe/any/retornos, excepciones justificadas. Generados no editar; lint diferenciado permitido, compilación estricta/contrato obligatorios; corregir generador o adaptador. No añadir regla propia sin necesidad. OFW10 compatible según aclaración usuario, migraciones si necesarias, sin reescritura anticipada.

## Cobertura

Objetivos orientativos iniciales, no umbrales arbitrarios desde primer commit:

| Dominio | Líneas | Ramas |
|---|---:|---:|
| Motores puros | 95% | 90% |
| Economía/reservas/seguridad | 90% | 85% |
| Void Utils | 95% | 90% |
| Void UI | 85% | 80% |
| Estado/servicios frontend | 85% | 80% |
| Código ordinario | 80% | 75% |

Fijar umbrales efectivos por módulo tras medir primera implementación representativa; reducciones relevantes justificadas. Instrumentación/capacidades por herramienta: cobertura líneas no equivale ramas (PHPUnit requiere driver apropiado para ramas, evaluar Xdebug en ejecución separada; no asumir PCOV mide ramas), templates/externos/generados documentar exclusiones y mantener compilación/contrato. No falsear pruebas para porcentajes. Ejemplo 100 líneas críticas 0% y 1000 ordinarias100% =90,91% global; P0 no compensable. 100% trazabilidad 119 reglas (prueba o estimación explícita),22 SEC,378 REST al completar,5 WS acciones y58 eventos. Evidencia por aplicabilidad, no sumar cobertura histórica. Mutation testing filosofía de mutaciones fronteras (>= vs >), no herramientas obligatorias.

## Comandos aprobados

| ApiVoid | Responsabilidad |
|---|---|
| composer lint | Sintaxis PHP propia |
| composer test | Unitarias |
| composer test:integration | MariaDB, ORM, servicios |
| composer test:contract | REST/WS |
| composer test:concurrency | Carreras y recuperación controlada |
| composer test:coverage | Cobertura suites seleccionadas |
| composer test:all | Ordinarias, no simulación extensa/benchmark/restauración |
| composer check | Validación habitual, reutilizable CI |

TypeScript: `npm run lint`, `npm run typecheck`, `npm test` una ejecución, `npm run test:watch`, `npm run test:integration`, `npm run test:coverage`, `npm run test:e2e` cuando aplica, `npm run build`, `npm run check`. No Playwright obligatorio Utils; scripts exactos al inicializar, no comandos ficticios vacíos. `npm run check:i18n` candidato T08.7. Suites colocalizadas, directorios T13.2 progresivos. No SQLite ni mocks como sustituto real. Fallos propagan exit no cero, no skip como éxito.

## CI por proyecto

Push/PR/workflow_dispatch independientes. ApiVoid PHP8.6/Composer2, composer.lock/install, lint/validate/unitarias, MariaDB12.3.3 temporal (verificar imagen/instalación exacta; no fingir equivalente), OConfig Config_test.json sintético completo generado por workflow, no env como configuración de app, barreras destructivas T13.2 y no acceso OVH, migraciones/fixtures, integración/contratos/diagnóstico. Void/VoidAdmin Node26.15.0 y npm ci, lint/typecheck/Vitest/AOT, cliente generado/proveniencia, artefactos; Void preview sin juego/SW, development labs, production y PWA prueba; Admin sin SW. Void UI build partial Angular, package tarball consumidor real, showcase separado, compatibilidad según peers. Void Utils ESM/pureza/exports/vectores/consumo parcial, sin browser innecesario. Bibliotecas genéricas pueden hacer matrices con composer update/resoluciones explícitas; apps reproducen lockfiles, no update ordinario. Node/PHP/acciones versiones comprobar al inicializar, no afirmar instalaciones. Actualizaciones seguridad prioritarias, auditar npm/Composer sin auto mayores ni auto-fix ciego; vulnerabilidades revisar exposición y riesgo, bloqueos de release T13.12.

Permisos mínimos contents:read por defecto, acciones externas SHA completo revisado, no secretos productivos CI ordinario, no runner externo no confiable en OVH, separar validación/publicación, PR no confiable sin credenciales de despliegue (no ejecutar su código en contexto privilegiado), entradas de GitHub no interpolar como shell, revisar artefactos. Cache clave OS/tool/version/lock hash, verificar instalación, no cache secretos; no promover outputs PR no confiable a despliegue. Artefactos JUnit XML, cobertura HTML/estructurada, Playwright report/trazas saneadas, simulación JSON/CSV/MD, builds/tarball con SHA. Retención inicial14d CI ordinaria/30d validación conjunta, evidencia relevante en docs sin datos privados; no dependencia exclusiva de artefactos expirables.

## Ejecución y publicación

Push/PR lint/tipos/unitarias/integración ordinaria/build/contratos aplicables; hitos/release E2E conjunto según disponibilidad y alcance, suites largas manuales (sin programación masiva inicial), benchmarks/dispositivos/restauración según criterio y alcance; si cambio crítico ejecutar pruebas pertinentes aunque manuales. Suites pesadas aisladas, no stress OVH. Flaky: conservar fallo inicial, clasificar infra/test/implementación, repetir controlado; Playwright CI hasta1 retry diagnóstico, P0/P1 inestable no verificado, skips con motivo/alcance/condición, no pasar por reintento. Hitos: manifiesto exacto commits ApiVoid/Void/VoidAdmin, versiones/libs/lock hashes, contratos game/admin OpenAPI y AsyncAPI hash bytes, migraciones/seeds/reglas/entorno, evidencias; ApiVoid coordina técnico conjunto, Void documentación. No sincronizar SemVer artificialmente.

Release npm/Packagist decisión usuario; lint/tests/build, metadata/version/README/changelog, npm pack --dry-run y tarball consumidor/exports/tipos/assets/compatibilidad, no publicar por push. CI separado de CD autorizado entorno/SHA/artefacto validado, no reconstrucción arbitraria, post-check/rollback T14 (revertir código no implica revertir DDL), no despliegue implementado. Main integrada, feature/fix cuando convenga, cambios pequeños/documentales directos, sin GitFlow obligatorio; usuario aplica, prueba, commit/push/release, revisar resultados y docs antes de avanzar. T13.12 criterios finales y E2E, T14 infra, T15 plan. QAVAL-01–16. [Referencia v0.43.0](validation-v043/README.md) IDs y aritmética; no CI ejecutado de las aplicaciones.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

[Cierre T13.12](12-joint-validation-closure.md). T13.12: 28 E2E previstos; pila real y manifiesto por versión, contextos independientes, reloj test aislado, invariantes y autorización además de UI. A0 landing, A1 hito vertical, A2 privado5–10 (capacidad no probada), A3 lanzamiento v1 con cinco puertas T11 superadas (actualmente0/5), revisión legal, capacidad y margen medidos. Definición de terminado 8 condiciones aplicables, P0 bloqueante, P1 bloqueante para alcance, no concluir skip/flaky ni trasladar evidencia automáticamente. 105 PERF preservados, no SLA ni estrés servidor compartido; conservar referencias históricas. T14 infraestructura, operación, secretos, restore reconciliado y privacidad; T15 plan vertical, orden físico FK/locks, contratos y pendientes, aceptación términos versionada y landing primero.

## Precisión vigente T14.4–6 — v0.46.0 (14/12/2026)

[T14.6](../infrastructure/06-deployment-migrations-rollback.md). Usuario confirma publicación frontend automática GitHub Actions tras push autorizado y validación. CI/artefacto validado y CD separados, permisos mínimos y credencial específica/restringida por destino, host SSH verificado, no PR no confiable/CI runner OVH, serializar publicación. Landing preview A0 primero, luego private Void/VoidAdmin y showcase. Transferir assets/verificar/activar entrada y PWA coherentes, conservar activo+2 y recursos antiguos7d candidatos según espacio, post-check y rollback compatible. PHP edición directa en Plesk y commit/push allí, cambios con jugadores controlados, no workflow backend obligatorio. No nuevos workflows ejecutados ni evidencia de pruebas.
