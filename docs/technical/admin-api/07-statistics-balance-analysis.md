# T04.6.7 — Estadísticas internas y análisis de equilibrio

**Aprobado · TDD v0.11.0 · 11 de diciembre de 2026.** 14 endpoints ADMIN de consulta. [Índice](../admin-api.md) · [Administración](../data-model/12-administration.md) · [Cálculos](../calculation-rules.md). Diseño, no implementación.

## Catálogo

| Método | Ruta | Componente | Servicio |
|---|---|---|---|
| GET | `/admin/metrics/catalog` | GetMetricCatalogComponent | AdminMetricQueryService |
| GET | `/admin/metrics/snapshots` | GetMetricSnapshotsComponent | AdminMetricQueryService |
| GET | `/admin/metrics/snapshots/:snapshotId` | GetMetricSnapshotComponent | AdminMetricQueryService |
| GET | `/admin/metrics/series` | GetMetricSeriesComponent | AdminMetricQueryService |
| GET | `/admin/metrics/breakdown` | GetMetricBreakdownComponent | AdminMetricQueryService |
| GET | `/admin/statistics/population` | GetPopulationStatisticsComponent | PopulationMetricsService |
| GET | `/admin/statistics/economy` | GetEconomyStatisticsComponent | EconomyMetricsService |
| GET | `/admin/statistics/trade` | GetTradeStatisticsComponent | TradeMetricsService |
| GET | `/admin/statistics/exploration` | GetExplorationStatisticsComponent | ExplorationMetricsService |
| GET | `/admin/statistics/extraction` | GetExtractionStatisticsComponent | ExtractionMetricsService |
| GET | `/admin/statistics/ships` | GetShipStatisticsComponent | ShipMetricsService |
| GET | `/admin/statistics/combat` | GetCombatStatisticsComponent | CombatMetricsService |
| GET | `/admin/statistics/missions` | GetMissionStatisticsComponent | MissionMetricsService |
| GET | `/admin/statistics/rules-comparison` | CompareRulesStatisticsComponent | RuleBalanceAnalysisService |

Prefijo /api/v1, 200 consulta, sin cambio de parámetros ni efectos jugables. Observar→detectar→borrador→simular→publicar→evaluar, siempre decisión humana. No séptimo ranking público ni ajuste automático.

## Recopilación y contrato común

Reutilizar game_metric_snapshots/values, no fuente de verdad de juego. generateGameStatistics cada hora, agrupaciones diarias ciclo [03:00 UTC,03:00 siguiente). Distinguir estado observado, flujo y distribución. GameMetricRegistry PHP: código, unidad, clase, dimensiones y combinaciones explícitas, fuente, agregación, frecuencia, requisitos cobertura. DECIMAL(38,9) exacto como string, no redondear para persistir; gráfico aproximado identificado. dimension_key canónica, no producto cartesiano de todas dimensiones ni dimensión por personaje. Paneles inicializan indicadores, series/breakdown amplían.

Series ejemplo metricCode=economy.credits.total, from/to UTC, granularity=daily. Filtros dimensiones y agrupaciones admitidos, no SQL arbitrario. Respuesta incluye valor/unidad/puntos/observedAt/cobertura/snapshot origen, distinguir cero real, ausente, parcial; no interpolar faltante como dato real. Máximo inicial 168 puntos hora (7 días), 365 día; desgloses paginados. Error explícito en exceso, sin truncado silencioso. Retención por decidir T12/T14. Publicar instantánea completa solo tras recopilación prevista correcta; permitir recuperar flujos con evidencia histórica, no inventar observación de presencia antigua. observedAt por dominio si lotes en tiempos distintos, no simultaneidad falsa. rules_version_id observación no equivale a versión contractual: agrupar hechos por versión real cuando conocida, no inferir por fecha. Efectivo vs confirmado y efectos tardíos requieren corte/reconciliación T06/T12, no duplicar ni perder hechos. Mantener numeradores/denominadores en métricas complementarias, no duplicar tablas.

## Paneles y fuentes

| Panel | Indicadores y reglas |
|---|---|
| population | Cuentas registradas/verificadas, personajes, raza, nuevos, presencia efectiva, actividad jugable verificable, suspensión vigente. Diferenciar registrado/conectado/activo; no contar heartbeat/reintento/corrección. Atribuir inicio voluntario vs resolución automática según definición, no inferir actividad humana offline. Deduplicar individuos por intervalo, no sumar horas. player_activity_events proyección parcial. Retención D1/D7/D30, duración sesiones y máximo real concurrencia requieren instrumentación T07/T12. |
| economy | Masa monetaria todas carteras conservadas (incl. inactivos/suspendidos/cerrados), saldo reservado incluido, emisión y retirada por causa del libro credit_movements, transferencias neto0 ADM-04; correcciones separadas. Mediana, percentiles, créditos/personaje y emisión/personaje activo, concentración top10%; explicitar población, no confundir crecimiento monetario con inflación de precios. |
| trade | npc_transactions compras/ventas, cantidades/importes, stocks observados, direct_trades liquidados, bazaar_listings/sales publicaciones/ventas/caducidad/comisiones. Volumen no emisión. Precio ponderado por cantidad ADM-09; NPC compra y venta separadas, bazar bruto/neto distintos; sin precio ficticio para trueque mixto. |
| exploration | Nodos reservados vs materializados, descubrimientos primeros, planetas/lunas generados vs exploraciones personales, instalaciones conocidas, conexiones, distancias, visitas vs cartografía adquirida. Separar seis natales editoriales de procedurales. Viajes/saltos, motor efectivo snapshot, distancia interna UA vs interestelar al, duración contractual, Veltrio/Astralio, rescates separados, recargas solares. |
| extraction | extraction_operations/operations: cantidad entregada, extractor contractual, duración, completadas/canceladas, vestigios; excluir compras/botín/correcciones. Rendimiento por hora de extracción ADM-11, no tiempo real de juego ni ingreso garantizado. body_resources reserva máxima/restante y comprometida por separado; ponderar disponibilidad por capacidades totales, no promedio porcentajes. Reposición exacta/agotamientos entre observaciones necesitan capturar hechos al ocurrir, no reconstruir del último reset. |
| ships | Propiedad vigente, activa seleccionada y participación real; modelo, clase, fabricante, raza, tecnología, adquisiciones/instalados/almacenados. Equipamiento actual no histórico: atribuir rendimiento con snapshots de navegación/extracción/combate, no arma instalada hoy. |
| combat | Encuentros únicos vs participaciones (PvP no doble global), iniciados/resueltos, victoria/derrota/huida/empate diferenciados, quién huye/mutua/límite rondas, daño casco/escudo, turnos/duración, créditos/botín/pérdidas. combat_participants/equipment_snapshots/turns/results y libros; tasa principal victorias entre todos resueltos, decisivos aparte. Matriz racial fila vs columna incluye muestra, equipo/estado/iniciativa como condicionantes; cinco niveles Nul separados. Beneficio neto solo costes relacionados acreditados, no toda reparación posterior. Alertas Nul reiniciadas no reconstruibles de ciclo actual, instrumentación pendiente, no cambiar reglas. |
| missions | Ordinarias/iniciación/especiales, ofertas generadas/aceptadas, completadas/abandonadas/caducadas/fallidas, tiempo/premios, categoría/dificultad. Oferta no aceptada no fracaso; resoluciones del periodo vs cohorte aceptada (activas sin resultado). Logros vigentes (42 originales), ocho iniciación, vestigios (50), colecciones modelos/componentes, concesiones retroactivas/rectificaciones. Probabilidad 1% comparar solo extracciones elegibles con vestigios pendientes, no todas. |

## Comparaciones de equilibrio

rules-comparison: versión anterior/posterior, intervalos, métrica y dimensiones; comparar fechas antes/después y versión contractual por separado. Resultados, muestra, cobertura, diferencias absolutas/relativas (32→42% = +10 puntos porcentuales, +31,25% relativo). No demostrar causalidad por coincidencia temporal; controlar población, equipo y actividad. Advertencia inicial configurable para muestra <30, no test de significación. Si versión histórica no acreditada, no atribuir por proximidad; snapshots comercio instantáneo deben identificar versión efectiva, verificar disponibilidad en implementación.

## Agregaciones y cálculos

Flujos sumar hechos únicos; estados última observación válida; precio y tasas dividir sumas numerador/denominador; personas únicas deduplicar intervalo; percentiles/mediana desde muestra adecuada, no promediar percentiles diarios; máximo observado no máximo real. No disponible si denominador0. Nuevos ADM-09 precio ponderado (5400/130=41,53846...); ADM-10 proporción 100×resultado/elegibles; ADM-11 3600×sum cantidades/sum segundos (40u/120s=1200u/h); ADM-12 100×moneda grupo/total, top10% ceil(0,10×población) orden saldo descendente, desempate estable id. Aritmética exacta, valores presentación no modifican datos. 119 reglas acumuladas.

## Integración y pendientes

Routes AdminStatistics, Service/Statistics MetricSnapshotService, MetricCollectionService, AdminMetricQueryService, servicios de tabla anterior; Domain/Statistics GameMetricRegistry, MetricAggregationPolicy, MetricDimensionRegistry, MetricCoverageValidator. Diferente de StatisticsService progreso individual. Usar métricas precalculadas, lotes/coherencia, límites T12. Infraestructura: operation_attempts, operations, system_incidents, scheduled_task_runs, service_instances; latencias HTTP/WS requieren instrumentar, no fila por petición/heartbeat. T04.6.8 supervisión. Sin tablas/columnas nuevas por ahora; instrumentación adicional para retención, sesiones, regeneración/agotes, alertas Nul, elegibilidad y cortes/versiones históricos T06/T07/T12/T14, no afirmar métricas disponibles sin evidencia.

Errores candidatos METRIC_NOT_SUPPORTED/METRIC_SNAPSHOT_NOT_FOUND 404; METRIC_DIMENSION_NOT_SUPPORTED, METRIC_GRANULARITY_INVALID, METRIC_AGGREGATION_NOT_SUPPORTED, METRIC_PERIOD_INVALID, METRIC_QUERY_LIMIT_EXCEEDED, METRIC_COMPARISON_INVALID 422. Sin observaciones válidas 200 no disponible.

Pruebas: repetición recopilación/fallo parcial, cero vs ausente, masa monetaria y transferencia/compensación/comisión, media ponderada, trueque mixto, personas distintas, propiedad vigente, snapshots históricos, PvP único vs participantes, huida diferenciada, ofertas no aceptadas/activas, denominador cero, versión contractual, hechos tardíos, acceso solo admin. No ejecutadas. Maquetas anteriores ficticias, no datos ni semillas.
