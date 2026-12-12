# T09.6 — Mapa interestelar

**Estado:** aprobado el 12/12/2026; consolidado en TDD v0.25.0. [T09](../interface.md) · [GDD interfaz](../../interface-ux.md) · [Universo](../../universe.md) · [T05](../universe-generation.md) · [API](../game-api/02-universe-navigation.md) · [T08](../frontend.md).

## 1. Representación y geometría

Mapa 2D personal a escala espacial uniforme. SVG inicialmente, controles/paneles HTML/SCSS, sin D3, PixiJS, Three.js ni motor gráfico externo. Separar datos, geometría/proyección y render para permitir Canvas 2D o híbrido si las mediciones lo justifican. No cambiar escala ni topología real para facilitar selección. Coordenadas enteras firmadas: X derecha, Y arriba (invertir eje en pantalla), una unidad = 1 al, Sol (0,0), código permanente `S#X#Y`. Centrar inicialmente en ubicación propia, no origen universal para todas las razas. Conservar IDs y coordenadas al renombrar.

Los valores X/Y de API son cadenas exactas. Restar el origen local con BigInt antes de convertir diferencias acotadas a number para render; verificar rango/precisión y recortar antes de convertir diferencias enormes. Coordenadas de cámara pueden mantener ancla entera y desplazamiento fraccional local; no truncar ni usar number para claves globales. La escala visible en al corresponde a la transformación real. Distancia geométrica no equivale a distancia de ruta ni permite saltar sin conexión.

## 2. Símbolos y capas

| Conocimiento personal | Símbolo | Información autorizada |
|---|---|---|
| Detectado | Rombo discontinuo/interrogación | Coordenadas/código y conexiones conocidas; no nombre, afiliación, clasificación ni existencia materializada global |
| Cartografiado | Círculo vacío | Datos de sistema conocidos por cartografía; sin cuerpos ni visita personal |
| Visitado | Círculo lleno/halo | Datos de sistema y cuerpos conforme a conocimiento; recursos/instalaciones sólo tras exploración autorizada |

Color de afiliación cuando conocida, clasificación de seguridad con indicadores independientes (natal/santuario/ordinario/Nul, peligro Nul si conocido). Forma y texto además del color. Selección independiente de ubicación y conocimiento. No fronteras raciales rígidas, radar de jugadores, señales ajenas, coordenadas privadas ni información de nodos no conocidos. La textura estelar de fondo es decorativa, no sistemas reales.

Capas de atrás hacia delante: fondo y cuadrícula; conexiones conocidas; itinerario y viaje activo; sistemas conocidos; indicadores de seguridad; nombres/etiquetas; ubicación propia; selección e interacción. Reutilizar [indicador de posición de nave](07-orbital-monitor.md#indicador-de-posición-compartido) con paleta del modelo activo, geometría común y contorno contrastado. Viaje activo representa progreso, no navegación física ni llegada hasta confirmación.

## 3. Cámara, detalle e interacción

Tres niveles de detalle propuestos/aprobados como estrategia: general (distribución/puntos simplificados), regional (sistemas y conexiones), detalle (nombres, distancias, indicadores). Reducir colisiones/etiquetas al alejarse, mantener selección y ubicación legibles, tamaños de símbolos acotados en píxeles de pantalla y áreas táctiles adecuadas. Umbrales de zoom y límites gráficos se calibrarán en implementación. No modificar posiciones para desambiguar. Zoom con rueda/pinch y botones, arrastre ratón/táctil y alternativas de teclado/listado. Controles: +/−, centrar en nave, ampliar monitor, buscar por nombre o código/coordenadas personales, filtros conocimiento/civilización/tipo, mostrar nombres, rutas, escanear y leyenda, listado alternativo. Filtros atenúan sin perder arcos necesarios para interpretar rutas; consultas filtradas no sustituyen grafo base ni implican borrado de conocimiento. En escritorio ficha a la derecha; móvil ficha inferior desplegable (detalle de adaptación candidato); ampliar monitor conserva alertas y acción actual. Seleccionar o centrar no viaja.

## 4. Datos y sincronización

Usar GET `/api/v1/game/universe/map`, parámetros existentes `minX,maxX,minY,maxY,search,knowledgeLevel,raceId,systemType,cursor,limit`. Proyección `KnownUniverseMap` de conocimiento personal (nodes/connections con IDs y revisiones exactas; extremos conocidos de arcos que cruzan región). Consultar región visible con margen adicional, paginar hasta completar la cobertura; no asumir vacío por página incompleta. Conservar datos autorizados en memoria durante sesión, registrar cobertura por región/consulta y distinguir zona pendiente de carga, zona sin conocimiento y error. No persistir cartografía privada offline ni generar datos no recibidos. Invalidar/cancelar peticiones obsoletas, respetar generaciones sesión/conexión, revisión y dirty counters de T07/T08; no aplicar respuesta vieja sobre nueva ni interpretar un fallo como borrado. Limpieza al salir/cambiar cuenta, revocación según T08. No duplicar store de universo. Ajustar tamaño de región, margen, debounce, paginación, caché y límites en T12 con datos reales. Desplazamiento visual inmediato; carga de faltantes sin reiniciar mapa ni selección. Si una búsqueda/filtro es global sobre conocimiento personal no limitarla accidentalmente a la región cargada; usar API correspondiente.

## 5. Rutas y acciones

Usar contratos existentes de T04.5.2: consulta de nodo, ubicación, escáner, preview/guardar/eliminar itinerario, previsualizar/iniciar viaje. Escaneo gratuito e instantáneo desde ubicación real estacionaria si elegible; no escanear desde nodo seleccionado remotamente. Cero conexiones nuevas es resultado válido, sin regeneración. Mostrar opciones de menor número de conexiones (`fewest_connections`), menor distancia (`shortest_distance`) y evitar Nul conocidos (`avoidKnownNul`); advertir destino Nul conocido o seguridad desconocida, no prometer seguridad por evitar Nul. Mostrar distancia total, conexiones, pasos y advertencias devueltas por API. Si no hay ruta compatible, no elegir alternativa peligrosa silenciosamente. Ruta guardada única por personaje, persistencia servidor, modificación/retirada con identidad y revisión, desvío no elimina/recalcula automáticamente. Ruta no reserva ni inicia viaje; siguiente tramo manual, saltos múltiples según hipermotor y sistemas intermedios visitados personalmente. Angular representa resultado del backend, no autoridad sobre validez, consumo, duración ni llegada. Viaje según preview y confirmación de [T09.8](08-game-components.md), no cancelable; operación sigue offline. No endpoints nuevos.

## 6. Organización candidata

`features/universe/` con `components/{universe-map,universe-map-toolbar,universe-map-legend,universe-map-filters,universe-map-node,universe-map-connections,universe-map-route,universe-map-location,universe-node-details,universe-system-list,route-planner}`, `pages/universe/`, `services/{universe-map-viewport.service.ts,universe-map-data.service.ts,universe-map-projection.service.ts}`, `interfaces/{map-viewport.interface.ts,map-position.interface.ts,map-bounds.interface.ts,map-render-node.interface.ts}`. Viewport gestiona cámara/dimensiones; data coordina consultas con estado T08; projection geometría pura directa/inversa. Indicador compartido en game/ui, no duplicarlo. Nombres de diseño ajustables durante implementación, standalone, Signals, SCSS, tipado explícito e inject en constructor según T08. Sin dependencias del dominio en Void UI.

## 7. Validación prevista

Culling de elementos fuera de región visible (considerar arcos que atraviesan viewport), claves estables, rAF sólo si necesario durante interacción, sin animación permanente cuando oculto/inactivo, LOD y movimiento reducido. Pruebas sintéticas 100/1.000/10.000/100.000 sistemas conocidos (no estimaciones ni límites), medir elementos simultáneos, memoria, tiempos de interacción y consultas en móviles. Verificar signos, precisión con coordenadas grandes, proyección inversa, escalas, paneo/zoom, selección, filtros y rutas, revisión/orden de respuestas, paginación, carga y errores, seguridad de datos. Validar accesibilidad con listado/teclado/táctil. Cambiar a Canvas/híbrido sólo si resultados justifican. Bocetos interactivos eran ilustraciones, no catálogo ni resultados de benchmark; no se ha implementado o probado Angular.

## Reutilización aprobada T10.5 (v0.28.0)

Extraer geometría pura y proyección cartográfica compartida cuando proceda a [Void Utils](../void-utils.md), sin estado, peticiones, renderer ni autoridad de viaje. [Mapa administrativo](../administration/05-universe.md) usa proyección distinta de datos globales/reservas; no compartir DTO ni información privada con Void. Mantener escala uniforme y BigInt antes de convertir deltas locales.
