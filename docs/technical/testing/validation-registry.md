# Registro de validación T13

**TDD 0.41.0.** 72 escenarios aprobados/previstos. ID transversal, no método ni cobertura de líneas. Estados previsto/preparado/bloqueado/superado/fallido/no concluyente; evidencia por versión y entorno; 0 ejecutados sobre las aplicaciones. Prioridades P0/P1/P2/P3 T13.1, afinar al implementar. Referencias R01/T05–08 independientes, no sumar a 105 PERF ni SEC/SES/HTTPSEC. Skip no superado.

| ID | Escenario / esperado | Fase y fuente | Estado diseño / evidencia |
|---|---|---|---|
| TESTENV-01 | Unitarias puras no conectan DB | T13.2/11 | Aprobado / previsto |
| TESTENV-02 | Falta/perfil test inválido: abortar bootstrap | T13.2/4 | Aprobado / previsto |
| TESTENV-03 | Entorno/tuple no autorizado: negar operación destructiva | T13.2/4 | Aprobado / previsto |
| TESTENV-04 | Grants test no acceden private/prod | T13.2/4/14 | Aprobado / previsto |
| TESTENV-05 | Verificar conexión efectiva: destino erróneo aborta | T13.2/4 | Aprobado / previsto |
| TESTENV-06 | Fixture reconstruible con misma versión/semilla | T13.2/4 | Aprobado / previsto |
| TESTENV-07 | Orden de tests no altera resultados | T13.2/11 | Aprobado / previsto |
| TESTENV-08 | Limpieza procesos/tmp aun tras fallo | T13.2/7 | Aprobado / previsto |
| TESTENV-09 | Clock UTC y avance exacto, vencimiento/reconciliación | T13.2/7 | Aprobado / previsto |
| TESTENV-10 | RNG sintético reproducible, separado del real | T13.2/8 | Aprobado / previsto |
| TESTENV-11 | No envío correo real en suites ordinarias | T13.2/9 | Aprobado / previsto |
| TESTENV-12 | Reloj/RNG/fixtures test inaccesibles en jugable | T13.2/9 | Aprobado / previsto |
| UNIT-01 | Trazabilidad a reglas vigentes | T13.3/R01.9 | Aprobado / previsto |
| UNIT-02 | Ejemplos numéricos independientes | T13.3 | Aprobado / previsto |
| UNIT-03 | Fronteras inclusivas/exclusivas | T13.3 | Aprobado / previsto |
| UNIT-04 | Entrada inválida y error específico | T13.3 | Aprobado / previsto |
| UNIT-05 | Redondeo contractual sin prematuro | T13.3 | Aprobado / previsto |
| UNIT-06 | Aritmética decimal exacta | T13.3 | Aprobado / previsto |
| UNIT-07 | BIGINT/overflow intermedio | T13.3 | Aprobado / previsto |
| UNIT-08 | Geometría y tolerancia justificada | T13.3 | Aprobado / previsto |
| UNIT-09 | Invariantes inventario/capacidad | T13.3 | Aprobado / previsto |
| UNIT-10 | Invariantes créditos/movimientos | T13.3 | Aprobado / previsto |
| UNIT-11 | Propiedades temporales y vencimientos | T13.3 | Aprobado / previsto |
| UNIT-12 | Vectores RNG procedural exactos | T13.3/T05 | Aprobado / previsto |
| UNIT-13 | Vectores RNG privado exactos | T13.3/T06 | Aprobado / previsto |
| UNIT-14 | Python/PHP diferencial | T13.3 | Aprobado / previsto |
| UNIT-15 | PHP/TS compartido legítimamente | T13.3 | Aprobado / previsto |
| UNIT-16 | Regresión histórica de versiones | T13.3 | Aprobado / previsto |
| DBINT-01 | Estructura física, tablas y columnas esperadas | T13.4 | Aprobado / previsto |
| DBINT-02 | PK, timestamps y comentarios obligatorios | T13.4 | Aprobado / previsto |
| DBINT-03 | Tipos, nulabilidad, precisión y round-trip | T13.4 | Aprobado / previsto |
| DBINT-04 | Unicode, collation e identidades exactas | T13.4 | Aprobado / previsto |
| DBINT-05 | Autoload y mapeo de modelos OFW | T13.4 | Aprobado / previsto |
| DBINT-06 | PK especiales y operaciones ORM | T13.4 | Aprobado / previsto |
| DBINT-07 | FK simples, compuestas y políticas de borrado | T13.4 | Aprobado / previsto |
| DBINT-08 | Restricciones CHECK y entradas inválidas | T13.4 | Aprobado / previsto |
| DBINT-09 | Unicidad condicional y columnas generadas | T13.4 | Aprobado / previsto |
| DBINT-10 | ORM y PDO comparten transacción | T13.4 | Aprobado / previsto |
| DBINT-11 | Commit, rollback e inyección de fallos | T13.4 | Aprobado / previsto |
| DBINT-12 | Aislamiento y visibilidad entre conexiones | T13.4 | Aprobado / previsto |
| DBINT-13 | Bloqueos básicos y protección de filas padre | T13.4 | Aprobado / previsto |
| DBINT-14 | Instalación desde base de datos vacía | T13.4 | Aprobado / previsto |
| DBINT-15 | Actualización incremental y conservación de datos | T13.4 | Aprobado / previsto |
| DBINT-16 | SHA-256, exclusión y reejecución de migraciones | T13.4 | Aprobado / previsto |
| DBINT-17 | Detección de migraciones parcialmente aplicadas | T13.4 | Aprobado / previsto |
| DBINT-18 | Seeds, referencias y protección de versiones | T13.4 | Aprobado / previsto |
| DBINT-19 | Índices obligatorios y coherencia de restricciones | T13.4 | Aprobado / previsto |
| DBINT-20 | Integridad persistente de históricos, movimientos y reservas | T13.4 | Aprobado / previsto |
| RESTINT-01 | Conformidad OpenAPI 3.0.3 | T13.5 | Aprobado / previsto |
| RESTINT-02 | Correspondencia bidireccional entre rutas y contratos | T13.5 | Aprobado / previsto |
| RESTINT-03 | Unicidad de operationId y parámetros | T13.5 | Aprobado / previsto |
| RESTINT-04 | Referencias, composición y esquemas discriminados | T13.5 | Aprobado / previsto |
| RESTINT-05 | Transporte, tamaño y Content-Type | T13.5 | Aprobado / previsto |
| RESTINT-06 | JSON estricto y propiedades duplicadas | T13.5 | Aprobado / previsto |
| RESTINT-07 | Separación de path, query, body y cabeceras | T13.5 | Aprobado / previsto |
| RESTINT-08 | DTO, campos desconocidos, NULL y ausencia | T13.5 | Aprobado / previsto |
| RESTINT-09 | BIGINT, DECIMAL, booleanos y fechas | T13.5 | Aprobado / previsto |
| RESTINT-10 | Envolturas satisfactorias y tipos de respuesta | T13.5 | Aprobado / previsto |
| RESTINT-11 | Códigos HTTP, respuestas vacías y binarias | T13.5 | Aprobado / previsto |
| RESTINT-12 | Errores estructurados y errores previos al componente | T13.5 | Aprobado / previsto |
| RESTINT-13 | Paginación, filtros, ordenación y cursores | T13.5 | Aprobado / previsto |
| RESTINT-14 | Proyecciones autorizadas y ausencia de campos internos | T13.5 | Aprobado / previsto |
| RESTINT-15 | Cobertura de políticas de acceso y middleware | T13.5 | Aprobado / previsto |
| RESTINT-16 | Cookies, ámbitos, contexto de sesión y cabeceras | T13.5 | Aprobado / previsto |
| RESTINT-17 | CORS y preflight contractual | T13.5 | Aprobado / previsto |
| RESTINT-18 | Idempotencia y recuperación de respuesta perdida | T13.5 | Aprobado / previsto |
| RESTINT-19 | Huella canónica y conflicto de intención | T13.5 | Aprobado / previsto |
| RESTINT-20 | Revisiones y confirmación de condiciones | T13.5 | Aprobado / previsto |
| RESTINT-21 | Generación reproducible de clientes Angular | T13.5 | Aprobado / previsto |
| RESTINT-22 | Compatibilidad TypeScript y respuestas 2xx | T13.5 | Aprobado / previsto |
| RESTINT-23 | Interceptores, errores de transporte y reintentos | T13.5 | Aprobado / previsto |
| RESTINT-24 | Compatibilidad de versiones y clientes anteriores | T13.5 | Aprobado / previsto |

Evidencia futura: proyecto, test/fixture, precondición, esperado, prioridad, fase, SHA, entorno, versiones, fecha y resultado, con motivo si no concluyente; enlazar informes no duplicar. R01.3 lista pruebas de recuperación a clasificar en R01.9/T13.4–12, no asignar IDs sin revisar. T13.12 criterios de aceptación; no declarar éxito por skip.
