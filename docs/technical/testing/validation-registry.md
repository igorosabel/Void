# Registro de validación T13

**TDD 0.42.0.** 172 escenarios aprobados/previstos. ID transversal, no método ni cobertura de líneas. Estados previsto/preparado/bloqueado/superado/fallido/no concluyente; evidencia por versión y entorno; 0 ejecutados sobre las aplicaciones. Prioridades P0/P1/P2/P3 T13.1, afinar al implementar. Referencias R01/T05–08 independientes, no sumar a 105 PERF ni SEC/SES/HTTPSEC. Skip no superado.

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
| WSINT-01 | Conformidad AsyncAPI 3.1.0 | T13.6 | Aprobado / previsto |
| WSINT-02 | Cobertura de las cinco acciones WS | T13.6 | Aprobado / previsto |
| WSINT-03 | Cobertura de los 58 acontecimientos y manejadores | T13.6 | Aprobado / previsto |
| WSINT-04 | Generación reproducible y validadores runtime | T13.6 | Aprobado / previsto |
| WSINT-05 | Correlación de respuestas y errores | T13.6 | Aprobado / previsto |
| WSINT-06 | JSON estricto y tipos originales | T13.6 | Aprobado / previsto |
| WSINT-07 | Límites, timeouts y peticiones pendientes | T13.6 | Aprobado / previsto |
| WSINT-08 | Admisión, consumo único y expiración de tickets | T13.6 | Aprobado / previsto |
| WSINT-09 | Vinculación REST/WS y prueba de posesión | T13.6 | Aprobado / previsto |
| WSINT-10 | Conexiones provisionales, fallos y revocación | T13.6 | Aprobado / previsto |
| WSINT-11 | Heartbeats y fronteras de vigencia | T13.6 | Aprobado / previsto |
| WSINT-12 | Presencia agregada y múltiples dispositivos | T13.6 | Aprobado / previsto |
| WSINT-13 | Transiciones, modos y consecuencias funcionales | T13.6 | Aprobado / previsto |
| WSINT-14 | Suscripciones y reconciliación de canales | T13.6 | Aprobado / previsto |
| WSINT-15 | Autorización contextual de acontecimientos | T13.6 | Aprobado / previsto |
| WSINT-16 | Atomicidad de estado, Outbox y destinos | T13.6 | Aprobado / previsto |
| WSINT-17 | Identidad, unicidad y UUID público | T13.6 | Aprobado / previsto |
| WSINT-18 | Resultados detallados y envíos parciales | T13.6 | Aprobado / previsto |
| WSINT-19 | Claims, leases y fencing | T13.6 | Aprobado / previsto |
| WSINT-20 | Reintentos, expiración y presupuesto | T13.6 | Aprobado / previsto |
| WSINT-21 | Caída general y recuperación de infraestructura | T13.6 | Aprobado / previsto |
| WSINT-22 | Controles internos y convergencia | T13.6 | Aprobado / previsto |
| WSINT-23 | Prioridades y presupuesto cooperativo | T13.6 | Aprobado / previsto |
| WSINT-24 | Revisión administrativa y retención Outbox | T13.6 | Aprobado / previsto |
| WSINT-25 | Reconexión, backoff y generaciones locales | T13.6 | Aprobado / previsto |
| WSINT-26 | Bootstrap, buffers y sincronización | T13.6 | Aprobado / previsto |
| WSINT-27 | Revisiones exactas, duplicados y desorden | T13.6 | Aprobado / previsto |
| WSINT-28 | Invalidaciones y consultas concurrentes | T13.6 | Aprobado / previsto |
| WSINT-29 | Recuperación de historiales y pérdida silenciosa | T13.6 | Aprobado / previsto |
| WSINT-30 | Interrupciones de transporte y consumidores lentos | T13.6 | Aprobado / previsto |
| CONC-01 | Coordinación determinista de procesos independientes | T13.7 | Aprobado / previsto |
| CONC-02 | Jerarquía de bloqueos y claves ordenadas | T13.7 | Aprobado / previsto |
| CONC-03 | Reconstrucción del LockPlan | T13.7 | Aprobado / previsto |
| CONC-04 | Barrera global compartida y exclusiva | T13.7 | Aprobado / previsto |
| CONC-05 | Exclusión nominal y generación topológica | T13.7 | Aprobado / previsto |
| CONC-06 | Compra concurrente de última unidad | T13.7 | Aprobado / previsto |
| CONC-07 | Reservas naturales simultáneas | T13.7 | Aprobado / previsto |
| CONC-08 | Reservas de mercancías y capacidad | T13.7 | Aprobado / previsto |
| CONC-09 | Créditos comprometidos y compras concurrentes | T13.7 | Aprobado / previsto |
| CONC-10 | Reservas de combustible y huida | T13.7 | Aprobado / previsto |
| CONC-11 | Plazas de construcción y límites patrimoniales | T13.7 | Aprobado / previsto |
| CONC-12 | Transferencias cruzadas de inventario | T13.7 | Aprobado / previsto |
| CONC-13 | Comercio directo y aceptación concurrente | T13.7 | Aprobado / previsto |
| CONC-14 | Pujas, compras y custodia del bazar | T13.7 | Aprobado / previsto |
| CONC-15 | Doble contratación de acción principal | T13.7 | Aprobado / previsto |
| CONC-16 | Primera llegada y descubrimiento de sistema | T13.7 | Aprobado / previsto |
| CONC-17 | Primera exploración de cuerpo celeste | T13.7 | Aprobado / previsto |
| CONC-18 | Reposición y extracción en frontera temporal | T13.7 | Aprobado / previsto |
| CONC-19 | Caducidades y mutaciones simultáneas | T13.7 | Aprobado / previsto |
| CONC-20 | Admisión de combate y presencia | T13.7 | Aprobado / previsto |
| CONC-21 | Turnos, impactos, huidas y resultados únicos | T13.7 | Aprobado / previsto |
| CONC-22 | Precursores, dependencias y prioridades causales | T13.7 | Aprobado / previsto |
| CONC-23 | Deadlocks, timeouts y revalidación | T13.7 | Aprobado / previsto |
| CONC-24 | Idempotencia concurrente e invariantes persistentes | T13.7 | Aprobado / previsto |
| REC-01 | Interrupción anterior al claim | T13.7 | Aprobado / previsto |
| REC-02 | Claim abandonado y recuperación del lease | T13.7 | Aprobado / previsto |
| REC-03 | Fallo durante una transacción de resolución | T13.7 | Aprobado / previsto |
| REC-04 | Interrupción posterior al COMMIT | T13.7 | Aprobado / previsto |
| REC-05 | COMMIT de resultado desconocido | T13.7 | Aprobado / previsto |
| REC-06 | Fencing y rechazo de ejecutores antiguos | T13.7 | Aprobado / previsto |
| REC-07 | Presupuestos de reintentos por paso | T13.7 | Aprobado / previsto |
| REC-08 | Caída general y recuperación de MariaDB | T13.7 | Aprobado / previsto |
| REC-09 | Turnos atrasados y RNG histórico | T13.7 | Aprobado / previsto |
| REC-10 | Reposiciones parciales y ciclos omitidos | T13.7 | Aprobado / previsto |
| REC-11 | Vencimientos externos y presencia | T13.7 | Aprobado / previsto |
| REC-12 | Anomalías temporales y suspensión | T13.7 | Aprobado / previsto |
| REC-13 | Recuperación administrativa y compensaciones | T13.7 | Aprobado / previsto |
| REC-14 | Reinicios, mantenimiento y transiciones versionadas | T13.7 | Aprobado / previsto |
| SIM-01 | Reproducción de las referencias históricas | T13.8 | Aprobado / previsto |
| SIM-02 | Determinismo de semillas y decisiones | T13.8 | Aprobado / previsto |
| SIM-03 | Coexistencia de versiones procedurales | T13.8 | Aprobado / previsto |
| SIM-04 | Topología inicial y seis corredores | T13.8 | Aprobado / previsto |
| SIM-05 | Expansión integrada de regiones | T13.8 | Aprobado / previsto |
| SIM-06 | Invariantes geométricos y conectividad | T13.8 | Aprobado / previsto |
| SIM-07 | Candidatos opcionales y agotamiento | T13.8 | Aprobado / previsto |
| SIM-08 | Distribución de afiliaciones y santuarios | T13.8 | Aprobado / previsto |
| SIM-09 | Frecuencia y dificultad de sistemas Nul | T13.8 | Aprobado / previsto |
| SIM-10 | Estrellas, planetas, lunas y propiedades físicas | T13.8 | Aprobado / previsto |
| SIM-11 | Atmósferas, esterilidad y recursos | T13.8 | Aprobado / previsto |
| SIM-12 | Abundancia y distribución espacial | T13.8 | Aprobado / previsto |
| SIM-13 | Instalaciones y accesibilidad comercial | T13.8 | Aprobado / previsto |
| SIM-14 | Talleres, mercados y astilleros | T13.8 | Aprobado / previsto |
| SIM-15 | NPC y distribución de contenido editorial | T13.8 | Aprobado / previsto |
| SIM-16 | Validación estadística del RNG | T13.8 | Aprobado / previsto |
| SIM-17 | Progresión individual de los cinco perfiles | T13.8 | Aprobado / previsto |
| SIM-18 | Comparación de las seis civilizaciones | T13.8 | Aprobado / previsto |
| SIM-19 | Primera mejora y segunda nave | T13.8 | Aprobado / previsto |
| SIM-20 | Economía poblada y competencia | T13.8 | Aprobado / previsto |
| SIM-21 | Emisión, retirada y conservación monetaria | T13.8 | Aprobado / previsto |
| SIM-22 | Rentabilidad comercial y arbitraje | T13.8 | Aprobado / previsto |
| SIM-23 | Reposición, agotamiento y escasez | T13.8 | Aprobado / previsto |
| SIM-24 | Autonomía y rutas combinadas | T13.8 | Aprobado / previsto |
| SIM-25 | Recuperación desde situaciones extremas | T13.8 | Aprobado / previsto |
| SIM-26 | Sostenibilidad y abuso de mecanismos de emergencia | T13.8 | Aprobado / previsto |
| SIM-27 | Elegibilidad y ponderaciones de misiones | T13.8 | Aprobado / previsto |
| SIM-28 | Catálogos reducidos y objetivos diferentes | T13.8 | Aprobado / previsto |
| SIM-29 | Rentabilidad y progresión mediante misiones | T13.8 | Aprobado / previsto |
| SIM-30 | Vestigios y colecciones a largo plazo | T13.8 | Aprobado / previsto |
| SIM-31 | Equilibrio de combate y coste de recuperación | T13.8 | Aprobado / previsto |
| SIM-32 | Comparación de versiones e informes de equilibrio | T13.8 | Aprobado / previsto |

Evidencia futura: proyecto, test/fixture, precondición, esperado, prioridad, fase, SHA, entorno, versiones, fecha y resultado, con motivo si no concluyente; enlazar informes no duplicar. R01.3 lista pruebas de recuperación a clasificar en R01.9/T13.4–12, no asignar IDs sin revisar. T13.12 criterios de aceptación; no declarar éxito por skip.
