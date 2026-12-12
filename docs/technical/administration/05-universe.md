# T10.5 — Gestión del universo

**Estado:** aprobado; TDD v0.28.0, incluida decisión expresa de Void Utils. [T10](../administration.md) · [24 endpoints T04.6.3](../admin-api/03-universe-generation.md) · [T05](../universe-generation.md) · [Mapa](../interface/06-interstellar-map.md) · [Monitor orbital](../interface/07-orbital-monitor.md) · [Void Utils](../void-utils.md).

## 1. Alcance y mapa

Seis secciones: cartografía universal, sistemas, cuerpos celestes, recursos naturales, instalaciones/NPC, generación procedural. 21 GET, 2 PUT renombrado auditado, 1 POST simulación aislada, existentes. Toda lectura observacional, incluso si hay operaciones o reposición vencidas; nunca materializar/reservar, generar conocimiento, conceder premios, establecer enlaces ni corregir por consultar. No controles de viaje/escaneo ni editor arbitrario de universo.

Mapa global de nodos materializados y reservas persistidas, no universo potencial infinito ni conocimiento personal. Capas: natales, ordinarios, santuarios, Nul (dificultad autorizada), nodos reservados (rombo discontinuo), conexiones establecidas (continuas) y reservadas (discontinuas), frontera de expansión sólo con evidencia disponible, etiquetas/códigos y cuadrícula. Filtros raza/tipo/versión y reservas según contrato; no fronteras políticas poligonales, radar de naves ni inferir propiedades futuras de reservas. Símbolos y texto además de color. Si se ocultan extremos reservados, no presentar arcos incompletos como conexiones establecidas. Selección, detalle y listado alternativo, búsqueda global por nombre/código mediante listado, centrar en coordenadas; compare personal en T10.4 con proyecciones separadas. Posición de personaje última confirmada, tránsito explícito.

Geometría T09.6/T05: SVG inicial, escala uniforme, X derecha/Y arriba, al, código S#X#Y inmutable, BigInt antes de convertir deltas locales acotados, sin desbordamientos ni claves number. Pan/zoom, niveles de detalle, carga viewport+margen y caché de sesión regional por cobertura/filtros, recortar arcos que atraviesan región, cancelar obsoletas, no tratar respuesta limitada/error como vacío. Mapa admin parámetros minX/maxX/minY/maxY, includeReservedNodes/includeReservedConnections, systemType/raceId/generationVersionId. No inventar paginación del mapa si contrato no la da; límites/partición/caché/renderer T12. SVG/Canvas híbrido sólo por mediciones. Preferir resumen o región acotada al alejarse, no descargar todo el universo.

## 2. Natales y diagnóstico topológico

| Natal | Civilización | X | Y |
|---|---|---:|---:|
| Sol | Humanos | 0 | 0 |
| Axiom | Nexari | 400 | 0 |
| Kharos | Varkhan | 680 | 460 |
| Thalassa | Aqualis | 480 | 800 |
| Aetheris | Elyth | -60 | 800 |
| Litharis | Kryon | -260 | 460 |

Diseño inicial 153 nodos y 153 conexiones totales; 6 materializados, 147 reservados. Circuito de 147 nodos/conexiones y seis corredores exteriores protegidos, consultar T05.2; no deducir coordenadas intermedias no recuperadas. Son cifras de diseño, no base desplegada. Separación mínima10 al entre todos los nodos, conexiones10–30 al inclusive; una fila bidireccional, sin bucles propios ni duplicados, cruces geométricos no son enlaces. Grado establecido ≤ comprometido (establecido+reservado) ≤ objetivo ≤3 cuando objetivo asignado; protección de corredores adicional, grado libre no garantiza expansión. Diagnósticos desde backend/integridad, no deducir salud global de una región. Mostrar fecha/cobertura y discrepancias (distancias, duplicados, grado, separación, etc.) si disponibles; no barrido completo por petición ni nuevas acciones de reparación. Pendiente recuperar algoritmo/orden de circuito, protecciones y RNG completo de T05 antes de implementación/seed.

## 3. Fichas y monitor orbital

Nodo reservado: coordenadas, código, estado, versión asignada, grado y conexiones disponibles, system nullable; no inventar tipo, cuerpos, recursos o nombre futuro. Sistema materializado: nombre, código, coordenadas, tipo/afiliación/dificultad, origen, descubridor/fecha cuando corresponda, versión/revisión, objetos estelares, planetas/lunas, instalaciones y conexiones; enlaces a personajes filtrados por ubicación con tránsito separado. Estrellas sólo informativas, no destinos ni fuentes de recursos/daño. Natales protegidos y datos de catálogo editorial. 

Monitor con tres niveles sistema/planeta/luna, migas de pan, selección/listado alternativo, detalle lateral/escritorio e inferior/móvil. Mismo generador visual versionado y geometría aprobada T09.7 para Void y VoidAdmin; módulo compartido Void Utils, no Void UI. Datos visuales autorizados persistidos; misma identidad, no exigir raster idéntico. Escala radial comprimida separada de física, tamaño visual no afecta cálculo real. Tiempo actual estimado desde servidor y **previsualización temporal** de un instante elegido con reloj de presentación separado; mostrar modo e instante, volver al actual, no mutar reloj global, estado, órbitas ni viajes. Un loop sólo visible, reducir movimiento, cancelar al salir. No replicar motor de universo en TS. Parámetros concretos del generador visual pendientes de implementación.

Cuerpo: categoría, propiedades físicas pertinentes (radio, gravedad, temperatura, presión, agua/radiación/toxicidad), atmósfera, órbita persistida, visual seed/version/params, explorador inicial/fecha, recursos, instalaciones y referencias a bases; no exploración personal requerida para admin. Lunas bajo padre, no lunas de lunas; sistemas sin planetas válidos. Listado de exploraciones por personaje/fecha/procedencia/operación, distinguir concesión natal y personal, descubridor sistema vs explorador cuerpo. Composición atmosférica representada mediante vui-donut-chart y tabla accesible, no equivale a reserva gaseosa extraíble ni multiplicador directo.

## 4. Recursos, instalaciones y NPC

Recursos por cuerpo: tipo, rareza, abundancia, máxima/restante/comprometida/disponible, última reposición, diagnóstico de ciclo vencido, no ejecutar reset. Si comprometido>restante mostrar diferencia negativa como anomalía (sin clamp de dato; barra acotada con aviso). Ejemplo 10000 máxima, 7400 restante, 2400 comprometida, 5000 disponible; diferencia máxima−restante es déficit respecto a máxima, no prueba por sí sola de extracción histórica. Reservas con estado/fechas/operación/personaje, enlazar compromiso natural y bodega por operationId, auditar accesos protegidos. No liberar reservas ni conceder recursos arbitrariamente; procedimientos T10.9.

Instalaciones públicas: filtros tipo/sistema/cuerpo/raza/categoría taller/generación; ficha ubicación, arquitectura y afiliación distintas, servicios, NPC, referencias a stock/transacciones según contratos. Bases privadas T10.4. Sólo sólidos, no Nul, reglas natales/procedurales existentes. NPC identidad/nombre/rol/civilización/retrato/personalidad/origen/revisión; duplicidad de nombre permitida, pool nuevo no renombra existentes. Verificar compatibilidad según motor; no CRUD de instancias. Catálogos y cambios de disponibilidad T10.6.

## 5. Renombrado

Dos PUT existentes: sistema/cuerpo, `{name,expectedRevision,reason}`, Idempotency-Key, validadores del backend; máximo100 caracteres, sistema único global, cuerpo único en sistema, patrones automáticos reservados. Formulario muestra identidad inmutable, antes/después, motivo y consecuencias. Natales protegidos del procedimiento ordinario. Preservar código, coordenadas, conexiones, autoría, derechos, contenido/visual/versión; no cascada ni transferencia de descubridor. Auditoría y Outbox atómicos, revalidar concurrencia. No crear/eliminar sistema, mover nodos, editar conexiones/afiliación/tipo/cuerpos, editar recursos/instalaciones; correcciones técnicas excepcionales T10.9 según contrato.

## 6. Versiones y Generation Lab

Versiones de reglas vs generación vs visuales distintas. Lista/ficha procedural: id, algoritmo/version, rulesVersionId, publicación/autor, configuración inmutable, digest, uso materializados/reservados, activo; status con dependencias históricas, última integridad e incidencias. Nuevas reservas usan activa, anteriores conservan asignada, materializados no se regeneran. Mantener algoritmo/config histórica disponible, error explícito si falta. Nunca enviar semilla maestra o semilla privada de nodo ni siquiera a frontend admin; semilla visual es distinta. Publicar por T10.6, no activar puntero desde aquí.

Generation Lab administrativo (distinto de labs frontend T09): POST existente `{generationVersionId,simulationType,sampleSize,seed}` con `stellar_content`, `resources_installations`, `topology`. Semilla sintética, mismo motor ApiVoid, estado aislado reproducible, algoritmo/config/estado inicial/semilla registrados según contrato; no reservar coordenadas reales, generar personajes, premios, recursos, cambios de versión ni persistir todos los resultados. No código/config no reconocidos. Ejecución síncrona acotada; límites de tiempo/memoria/tamaño/concurrencia T12/T13, masivas mediante OFW tasks no productivas. Formulario, progreso de petición/resultado/error, datos de escenario; no afirmar cancelación de servidor al cerrar UI. Mostrar nominal vs observado, denominadores, muestra, diferencia en puntos porcentuales, cobertura, validaciones y muestra acotada inspeccionable en monitor orbital. Nominal objetos 75/20/5, grados1/2/3 15/45/40 sujetos a restricciones; cifras de muestras en bocetos inventadas. Pruebas finitas no demuestran expansión indefinida. No guardar nuevo histórico de simulaciones sin contrato.

## 7. Organización y validación

Candidatos `features/universe/{pages,components,services}`: mapa, node-list/detail, connection-detail, system-list/detail, body-list/detail, resource-detail, installation-list/detail, npc-list/detail; toolbar, layers, legend, topology-diagnostics, orbital-monitor, properties, atmosphere, reserve/reservations, system/body-rename; admin-universe-query/viewport. `features/generation/{pages,components,services}`: status, versions/detail, lab; version-card, simulation-form, distribution, validation-results, sample-viewer; generation-simulation. Cliente REST generado; algoritmos presentación compartidos en Void Utils, UI genérica en Void UI, controles dominio en consumidor. Nombres candidatos. 

Validar mapa vacío y parcial, reservas no materializadas, conectividad/distancias y límites BIGINT, lectura sin reset ni cambios, órbitas preview vs reloj, identidad visual compartida, rename protegido/concurrente/rollback, versión anterior no regenerada, error algoritmo ausente, simulación determinista y aislada, acceso sensible auditado, limpieza de consultas/loops. No se han ejecutado pruebas del motor o navegador. Sin nuevos endpoints, esquema o reglas.
