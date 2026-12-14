# T10.3 — Dashboard de VoidAdmin

**Estado:** aprobado; TDD v0.27.0. [T10](../administration.md) · [T04.6.1](../admin-api/01-auth-collaborators-dashboard.md) · [Métricas T04.6.7](../admin-api/07-statistics-balance-analysis.md) · [Sistema T04.6.8](../admin-api/08-maintenance-system-audit.md).

## 1. Distribución

Cinco zonas: estado operativo, indicadores principales, asuntos que requieren atención, evolución del universo y salud de infraestructura. Priorizar problemas; escritorio permite más columnas, móvil apila tarjetas. Accesos a dominios especializados, no sustituir estadísticas, equilibrio, correcciones, mantenimiento o auditoría. Cabecera con identidad, entorno y usuario, refresco manual; versiones app y backend cuando conocidas. Datos de maquetas totalmente ficticios, no equilibrio ni benchmark.

Modo `normal/readonly/maintenance` independiente de salud real. Caída WS no cambia modo automáticamente; mostrar diagnóstico y acceso a Sistema. No interruptor de cambio de modo directo: preview/confirmación/motivo y políticas existentes. `resolution_suspended` independiente según T06, no confundir con modo ni añadir control no previsto.

## 2. Indicadores

| Área | Datos, según proyección disponible |
|---|---|
| Población | Cuentas, personajes, presencia efectiva; distinguir registrados, conectados y activos |
| Universo | Materializados, reservados no materializados, planetas/lunas; distinguir natales/procedurales cuando proceda |
| Economía | Masa monetaria (carteras conservadas incl. reservas), flujos de créditos generados/retirados, compensaciones diferenciadas |
| Actividad | Operaciones pendientes, combates activos si disponibles |
| Atención | Incidencias abiertas, operaciones requires_review, denuncias pendientes |

Fecha de observación por grupo, variación sólo con períodos comparables y cobertura suficiente. Distribución seis civilizaciones jugables con emblemas oficiales, recuento y porcentaje (sin Nul), enlace a lista filtrada conforme contrato; denominador cero no porcentaje ficticio. No considerar cuentas sin personaje como población racial. No deducir crecimiento por sumar estados. No consultar ni generar universo por observar dashboard. Atención enlaza a listas específicas, no sumar contadores solapados; «sin asuntos pendientes» únicamente si los tres ceros son conocidos y vigentes. Sin medidas automáticas.

## 3. Evolución histórica y economía

Gráficos: población, masa monetaria y flujos, expansión (nuevos sistemas materializados por día). Períodos 7/30 días propuestos para resumen económico; consultas de series con granularidad y límites T04.6.7 (168 puntos hora, 365 día iniciales), UTC y ciclo diario 03 UTC; eje temporal real, fecha/intervalo y cobertura visibles. Estado: última observación válida; flujo: hechos únicos agregados; no sumar estados, ni asumir dato ausente=0, ni interpolar como observación. Valores exactos del contrato strings (DECIMAL(38,9)/BIGINT según esquema), convertir sólo proyección gráfica aproximada y acotada, valor/tooltip/listado exactos según formato. Distinguir crecimiento monetario de inflación, separar compensaciones; no ajuste automático. No asumir simultaneidad de snapshots ni atribuir causalidad. Si una métrica no está instrumentada, mostrar no disponible, no inventar. Análisis detallado en T10.7.

## 4. Infraestructura y versiones

API REST, MariaDB, worker, WS, distribución Outbox y tareas periódicas: salud observada, tiempo y vigencia, versiones, proceso vivo vs listo vs trabajando. Heartbeat válido no basta para afirmar procesamiento correcto; retrasos, errores, lotes y tareas según diagnóstico existente. Estados detenido/vencido/desconocido/degradado según proyección autorizada. API/DB caída puede impedir consultar diagnóstico: monitor externo T14; no inferir que todos los servicios están caídos. No shell, reinicios ni reparación genérica desde panel. Enlaces a T10.10.

Mostrar versión activa de reglas y generación (para nuevas reservas), independiente de versiones VoidAdmin/ApiVoid. No activar versión anterior en dashboard: nuevo borrador/publicación conforme T04.6.4. No confundir versión de observación con contractual.

## 5. Refresco y estado

GET `/admin/dashboard` cada 30 s inicialmente, sólo terminal y pestaña visibles, actualización manual y opción pausar auto-refresco aprobada. Un coordinador de refresco por vista, single-flight por recurso, no setInterval por tarjeta, cancelar/inutilizar respuestas obsoletas al salir/cambiar sesión. Al recuperar visibilidad evaluar vigencia; no repetir peticiones innecesarias. Indicadores operativos/atención/runtime se refrescan según proyección; estadísticas agregadas proceden de `game_metric_snapshots/values` generadas cada hora, no recalcular en polling. Series al entrar/cambiar período/nueva instantánea pertinente, no todas cada 30s. Pausar panel no pausa servidor ni verificación de sesión/autorización. Si WS futuro invalida, REST suficiente y fuente de verdad.

Cero real, desconocido (—), stale con última observación y error de consulta diferenciados. Fallo parcial no inutiliza resto del panel; reintento por grupo, no mostrar todo verde con información caducada. Separar `operational.observedAt`, `statistics.snapshotId/observedAt`, `runtime.revision`, fecha de cada dominio; UI no sustituye reglas de frescura/umbrales T06/T14. `AdminDashboardState` propietario, `AdminRuntimeState` propietario de runtime, no duplicar; presentación recibe datos y emite intención. Sólo complementar si falta información en resumen, con GET `/admin/bootstrap`, `/admin/dashboard`, `/admin/metrics/series`, `/admin/metrics/breakdown`, `/admin/system/health`, `/admin/system/runtime` existentes. Bootstrap no descargar históricos. No nuevas rutas REST.

## 6. Gráficos Void UI

Aprobada incorporación incremental de `vui-line-chart` (series), `vui-bar-chart` (comparaciones), `vui-donut-chart` (distribuciones), `vui-sparkline` (tendencias compactas). SVG/HTML propios inicialmente sin librería gráfica externa; genéricos, no conocen créditos/personajes/reglas ni hacen peticiones. Datos/opciones tipados, temas, valores y unidades formateados por consumidor, leyendas y alternativa textual/tabular accesible, teclado/táctil cuando interacción, distinguir huecos de cero, no alterar precisión contractual. Gráfico de barras con base adecuada, series con escala/tiempo claros, no colores como único significado. API exacta de inputs/outputs, curvas, paletas, rendimiento y tests al implementar. No ampliar alcance obligatorio de v0.1.0 (cuatro componentes iniciales); añadir según necesidad real y actualizar plan independiente de `osumionline/void-ui` cuando se aborde esa librería. No publicación npm ni modificación de su repo en esta pausa.

## 7. Organización y validación

Candidatos `features/dashboard/pages/dashboard`, `components/{dashboard-service-mode,dashboard-summary,dashboard-attention,dashboard-population,dashboard-economy,dashboard-exploration,dashboard-health,dashboard-versions,dashboard-refresh}`, `services/dashboard-refresh.service.ts`, `interfaces/dashboard-view.interface.ts`. Tipado explícito, standalone, SCSS, i18n; no peticiones independientes por tarjeta. Probar universo sólo natal y cero jugadores, ausencia de métricas, porcentajes y grandes cantidades, series con huecos/errores/cobertura, fallo parcial, stale, modo y salud independientes, WS caído, polling visible/pausa/manual/single-flight, navegación/limpieza, respuestas antiguas, revocación, responsive/teclado/contraste. No pruebas reales ejecutadas. Sin nuevas tablas/columnas/endpoints. Próximo T10.4.

## Precisión vigente T14.7–9 — v0.47.0 (14/12/2026)

Rectificación T14.7: Dashboard salud específica del juego únicamente; REST/DB en cuanto dependencias de ApiVoid, no CPU/RAM/disco, API Plesk, monitor de host ni nuevo colector. Consultas existentes acotadas, 30s visible, stale/desconocido y sin efectos; Plesk/herramientas existentes para infraestructura. [T14.7](../infrastructure/07-game-monitoring.md).
