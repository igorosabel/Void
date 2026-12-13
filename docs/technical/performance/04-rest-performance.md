# T12.4 — Rendimiento de la API REST

**Aprobado · TDD v0.36.0.** [Índice T12](../performance.md) · [Servicios T04](../backend-services.md) · [Contrato](../api-contract.md) · [Sugerencias OFW](../ofw-suggestions.md).

## Base real del framework

Revisión estática [ODB](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/ODB.php), [ODBContainer](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/ODBContainer.php) y [OModel](https://github.com/osumionline/framework/blob/v9.12.1/src/ORM/OModel.php), y archivos de rama10.x-dev (OModel blob41d25c0f0579e18d1d446fc5a8f8c351a8767f59, ODBContainer57082e744a89ed472a8877dd0ef5f80135d785f6, ODB9d387241ae93f381a886ef0a7ccb4144465234d3). `ODB::getInstance()` devuelve PDO, contenedor reutiliza conexión por configuración, ERRMODE_EXCEPTION y EMULATE_PREPARES false en versión revisada. OModel `findOne`, `where`, `all`, `count`, `save`, `delete`; metadatos y resultados separados. No ejecución ni benchmark de hidratación.

ORM para recuperar/crear/editar entidad sencilla, catálogo y listas pequeñas acotadas. SQL especializado parametrizado mediante ODB::getInstance() para JOIN/proyecciones complejas, agregados, vencimientos, FOR UPDATE, actualización atómica y lotes históricos. Mantener servicios por dominio, consultas tipadas en `Infrastructure/Database/Query/{Universe,Ship,Social,Administration}` según T04, sin repositorio obligatorio por cada modelo ni ORM paralelo. Misma conexión PDO y frontera transaccional, probar identidad/rollback real y no reconectar dentro de transacción; toda mutación mantiene locks, reservas, auditoría, Outbox y autorización. Usar código inglés, variables PHP snake_case, métodos camelCase, tipos y DTO existentes. No alterar convención de DI.

## N+1, JOIN y proyecciones

Ejemplo conceptual hangar: 1 consulta naves + N modelos + N componentes =1+2N; N=10 ->21, agrupación naves/modelos/componentes ->3 (18 menos,85,7%), sin contar seguridad, cache hits ni otras consultas. Agrupar IDs únicos y ordenar resultados por identidad en PHP, respetar autorización y alcance en SQL. No JOIN universal: 10 componentes ×20 mercancías puede producir200 filas de una nave, medir cardinalidades, filas transferidas y coste; a veces varias consultas acotadas son mejores. IN con marcadores generados a partir de lista validada, vacío no ejecuta SQL, lotes candidatos100 IDs; no límite funcional nuevo. Tipos PDO adecuados al rango real y BIGINT/DECIMAL exactos, no convertir a float. Ejemplo ilustrativo:

```sql
SELECT un.id, un.x, un.y, psk.knowledge_level
FROM player_system_knowledge psk
JOIN universe_nodes un ON un.id=psk.node_id
WHERE psk.player_id=:player_id;
```

Obtener actor de contexto autorizado, acotar según contrato real, no generation_seed ni inferir visibilidad de otras entidades. Los modelos completos son útiles para modificar; en lecturas específicas evitar SELECT * y objetos innecesarios. `where/all` de versión revisada hacen SELECT *, fetchAll, almacenan filas y llaman a static::from por fila (cache hit vuelve a hidratar); proyección directa a salida tipada evita trabajo cuando se requiere sólo parte de campos. No arrays sin tipar dispersos ni serialización ORM cruda.

## Caché ORM y observabilidad

`protected static array $results_cache` en OModel, `clearResultsCache()` protegido; cambios directos PDO, otros procesos y rollback pueden dejar valores obsoletos. FPM, WS y worker no comparten memoria PHP. Ejemplo saldo10000 leído y cacheado, REST reduce7000, worker podría seguir leyendo10000. No usar para autorización, economía ni resolución autoritativa. S15 propone desactivar lectura/escritura de caché resultados global en ApiVoid, conservar metadatos, invalidación explícita y posible fresh por consulta, compatibilidad por defecto en OFW. Antes de validar mejora, SQL directo para lecturas mutables autoritativas; sin vendor edits/Reflection. S16 propone observador opcional del acceso SQL, instrumentar sólo ODB::query no cubre OModel ni PDO directo. Ver backlog, diseño API independiente.

Medir con hrtime(true) duración monotónica, contador de sentencias, tiempo SQL acumulado, memoria PHP y RSS por separado. Separar fases inclusivas/ exclusivas, no sumar SQL dos veces con autenticación. Tiempo SQL observado en PHP no equivale a CPU ni ejecución pura servidor. Conteo por ruta/servicio y contexto, éxitos/fallos y cobertura declarada; si no existe observer integral, contador parcial para SQL especializado. No log de parámetros ni texto privado, nombres de rutas estables, privacidad T11. Reutilizar RequestContext/RequestLogging middleware; no middleware nuevo. Mantener umbrales SQL100/500ms, transacción1000ms de T12.3 como diagnóstico, no cancelación.

| Familia | Presupuesto orientativo de SQL por petición |
|---|---:|
| Estado público ligero | 0–2 |
| Consulta individual autenticada | 3–8 |
| Lista ordinaria | 5–12 |
| Bootstrap | 10–25 |
| Comando transaccional | Según efectos e invariantes |
| Estadísticas admin | Según consulta/agregaciones |

Incluye controles de seguridad cuando proceden; no techo universal ni motivo para suprimir comprobaciones. Medir datos sintéticos, volumen, planes, duración y asignaciones; no estrés servidor compartido.

## Respuestas y cliente

Resumen de nave distinto de detalle, inventario o combate. Proyecciones explícitas autorizadas, DTO y exactitud contractual T04/T11. Objetivos de JSON sin compresión (no límites nuevos): estado público2KiB, resumen5KiB, lista paginada50KiB, bootstrap100KiB, región cartográfica250KiB. No truncar datos fuera de contrato. Compresión Nginx en contenidos públicos/JSON apropiados, excluir respuestas con secretos y revisar riesgos de combinar contenido controlado y secreto; T14 configuración efectiva. No gzip manual por componente. Para contratos sin total obligatorio, `limit+1` para hasMore/cursor, p.ej.51 para50; contar exacto si se exige, preservar orden, autorización y paginación30/100 general T04. Bootstrap y suscripciones según T07/T08, cargar terminales bajo demanda; no endpoint batch genérico, GraphQL ni nuevo API. 

## Escenarios RESTPERF — pendientes

| ID | Comprobación |
|---|---|
| RESTPERF-01 | Hidratación individual y colecciones |
| RESTPERF-02 | Detección N+1 |
| RESTPERF-03 | Recuperación agrupada |
| RESTPERF-04 | JOIN vs consultas separadas |
| RESTPERF-05 | Proyección SQL vs modelo completo |
| RESTPERF-06 | ORM y PDO misma transacción/rollback |
| RESTPERF-07 | Lecturas frescas tras modificaciones externas |
| RESTPERF-08 | Memoria ORM en procesos permanentes |
| RESTPERF-09 | Cobertura y coste instrumentación |
| RESTPERF-10 | Tamaño y serialización |
| RESTPERF-11 | Paginación sin contadores innecesarios |
| RESTPERF-12 | Bootstrap sin consultas redundantes |

Verificar resultados, autorización e integridad además de velocidad y escalado del número de consultas. No pruebas nuevas, tablas, columnas, endpoints ni dependencias. S15/S16 aprobadas como sugerencias OFW, no implementadas.
