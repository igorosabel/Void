# Registro de validación T13 — inicial

**TDD 0.38.0.** ID de escenario transversal, no método individual ni métrica de cobertura. Estados: previsto/preparado/bloqueado/superado/fallido/no concluyente, con evidencia por versión y entorno; no se ha ejecutado ninguno contra ApiVoid ni otras aplicaciones. Prioridades P0/P1/P2/P3 según T13.1, propuesta de clasificación afinada al implementar. Las referencias R01 y T05–08 son independientes. No sumar a 105 perf ni a SEC. Se han comprobado prefijos existentes en los documentos revisados; si aparece una colisión antes de consolidar registro global, resolver conservando enlaces históricos. IDs UNIT son candidatos, no aprobados.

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
| UNIT-01 | Trazabilidad a reglas vigentes | T13.3/R01.9 | Propuesto / previsto |
| UNIT-02 | Ejemplos numéricos independientes | T13.3 | Propuesto / previsto |
| UNIT-03 | Fronteras inclusivas/exclusivas | T13.3 | Propuesto / previsto |
| UNIT-04 | Entrada inválida y error específico | T13.3 | Propuesto / previsto |
| UNIT-05 | Redondeo contractual sin prematuro | T13.3 | Propuesto / previsto |
| UNIT-06 | Aritmética decimal exacta | T13.3 | Propuesto / previsto |
| UNIT-07 | BIGINT/overflow intermedio | T13.3 | Propuesto / previsto |
| UNIT-08 | Geometría y tolerancia justificada | T13.3 | Propuesto / previsto |
| UNIT-09 | Invariantes inventario/capacidad | T13.3 | Propuesto / previsto |
| UNIT-10 | Invariantes créditos/movimientos | T13.3 | Propuesto / previsto |
| UNIT-11 | Propiedades temporales y vencimientos | T13.3 | Propuesto / previsto |
| UNIT-12 | Vectores RNG procedural exactos | T13.3/T05 | Propuesto / previsto |
| UNIT-13 | Vectores RNG privado exactos | T13.3/T06 | Propuesto / previsto |
| UNIT-14 | Python/PHP diferencial | T13.3 | Propuesto / previsto |
| UNIT-15 | PHP/TS compartido legítimamente | T13.3 | Propuesto / previsto |
| UNIT-16 | Regresión histórica de versiones | T13.3 | Propuesto / previsto |

Evidencia futura: proyecto, test/fixture, precondición, esperado, prioridad, fase, SHA, entorno, versiones, fecha y resultado, con motivo si no concluyente; enlazar informes no duplicar. R01.3 lista pruebas de recuperación a clasificar en R01.9/T13.4–12, no asignar IDs sin revisar. T13.12 criterios de aceptación; no declarar éxito por skip.
