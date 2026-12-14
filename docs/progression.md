# Void Universe — Progresión y objetivos (bloque 14)

**Estado:** cuatro partes aprobadas · GDD v0.31.0 · 8 de diciembre de 2026. Diseño conceptual cerrado; no es una especificación técnica ni una validación de equilibrio.

## 1. Progresión natural y especialización

Sin nivel, XP, árbol de habilidades, atributos personales progresivos, profesiones seleccionables, puntuación global ni desbloqueos por antigüedad. Seis dimensiones descriptivas, no niveles independientes: económica (créditos y comercio), tecnológica (naves y componentes), exploratoria (visitas, cartografía y descubrimientos), patrimonial (hangares, flota personal y base), diplomática (reputación, acceso y condiciones comerciales), histórica (vestigios). Las prestaciones dependen de la nave, equipamiento y modificadores raciales aprobados; cambiar de nave cambia sus prestaciones. Especialización libre: exploración, minería, gases, comercio, combate o uso polivalente. Todas las razas pueden desempeñar todas las actividades; no nuevas restricciones.

Compra e instalación directa de categorías superiores sin adquirir las inferiores; respetar disponibilidad, precio, condiciones de acceso y reglas de [naves](ships-equipment.md), [economía](economy-trade.md) e [instalaciones](installations.md). Las ampliaciones de hangar y base siguen siendo secuenciales según sus reglas. No alterar precios ni introducir progresión por tiempo. Inicio: 5.000 créditos, multipropósito racial equivalente, diez componentes I, depósitos llenos, hangar 1 con una plaza y 200 unidades de almacén, inventarios vacíos, sin base. Ocho misiones opcionales de iniciación sin caducidad, 5.000 créditos totales, como tutorial integrado; no modo tutorial separado ni campaña obligatoria. Véase [misiones](npcs-missions.md).

Corto plazo: primera extracción, exploración, venta y mejora. Medio: especialización, otra nave, talleres avanzados, rutas, base. Largo: flota personal, hangar ampliado, equipo V, Nul difíciles, vestigios. Son ejemplos, no fases oficiales ni plazos. Pueden perderse créditos, mercancías, reservas, componentes no instalados y reputación según reglas existentes; venta voluntaria de naves/equipo y desmantelamiento de base conforme a sus reglas. Cartografía, exploraciones, vestigios y ampliaciones irreversibles de hangar se conservan. No desgaste por inactividad, reinicios, rachas, recompensa de conexión, pases de temporada ni objetivos diarios obligatorios. Los plazos reales de misiones/bazar y renovaciones de mercados siguen vigentes.

## 2. Estadísticas e historial personal

Ficha privada del propietario: antigüedad desde creación del personaje, resumen de misiones, visitas, vestigios, naves y hangar. Sin tiempo de juego, número de sesiones, rachas ni puntuación combinada. Reutilizar estado actual, contadores acumulados e historiales existentes; actualizar en la operación válida completada, incluso offline, exactamente una vez, sin recalcular todo el historial en cada consulta. Las cifras de ejemplos de interfaz no son parámetros de balance.

### 2.1. Navegación y exploración

| Contador | Definición |
|---|---|
| Sistemas conocidos | Sistemas presentes en la cartografía personal; incluye mapas adquiridos |
| Sistemas visitados | Sistemas diferentes en los que se ha llegado físicamente; natal de partida conocido; su contabilización inicial como visita debe precisarse |
| Sistemas descubiertos | Primeras llegadas globales que otorgan autoría de descubrimiento; no por mapa comprado |
| Sistemas Nul visitados | Sistemas Nul distintos visitados personalmente |
| Planetas/lunas explorados | Cuerpos distintos cuya exploración personal se ha completado, por separado; natal preexplorado no cuenta como acción realizada |
| Planetas/lunas descubiertos | Primeras exploraciones globales válidas por tipo de cuerpo |
| Instalaciones localizadas | Instalaciones distintas localizadas personalmente |
| Viajes interestelares completados | Operaciones de viaje completadas, incluso si recorren varias conexiones |
| Saltos interestelares completados | Conexiones recorridas dentro de viajes completados; sin visitas intermedias nuevas |
| Viajes dentro de sistemas | Viajes internos completados, incluidas visitas repetidas |
| Distancia interestelar recorrida | Suma de distancias efectivas de saltos completados, en al |
| Distancia interna recorrida | Suma de distancias de viajes internos completados, en UA |

No sumar una visita repetida como sistema distinto; no contabilizar compra de mapa como visita, descubrimiento ni exploración. El planeta natal preexplorado no es descubrimiento ni exploración realizada por el personaje. Instalaciones natales conocidas no cuentan como localizadas personalmente. Natal cuenta como un sistema visitado inicial, ninguno fuera de él; viajes y saltos comienzan a cero. Distinguir rescates o traslados instantáneos de saltos de motor; concretar detalles de registro de rutas y casos especiales en diseño técnico sin alterar navegación.

### 2.2. Extracción

Unidades totales de minerales y gases (separadas), número de acciones minerales y gaseosas completadas, unidades acumuladas por cada uno de los 15 minerales y 10 gases. Solo cantidades efectivamente obtenidas por extracción propia completada; excluir cancelaciones, compra, regalos, botín y reservas. Catálogos ampliables.

### 2.3. Economía

Saldo actual, créditos ingresados acumulados, gastados/perdidos acumulados, ventas y compras NPC, intercambios directos, ventas y compras en bazar, créditos obtenidos por misiones, descubrimientos y combate, y créditos perdidos en combate. Registrar operaciones económicas definitivas, no intentos o reservas; reservar/liberar créditos no es gasto/ingreso. Saldo inicial se distingue de ingresos posteriores. No valorar patrimonio completo ni crear puntuación económica pública. Reconciliación contable y desglose exacto de tipos de operación pendientes de diseño técnico.

### 2.4. Combate

Contadores separados PvE y PvP: combates finalizados, victorias, derrotas, huidas propias, sin vencedor; PvP incluye adversario escapado como resultado distinto de victoria y separación agresor/defensor. Porcentaje de victorias sobre combates finalizados del tipo. Nul derrotados por cada modelo Specter, Stalker, Ravager, Oblivion y Extinction. Actualizar al finalizar, también desconectado; no contabilizar huida ajena como victoria. No modificar resultados, botín, reputación ni protección de [combate](combat.md).

### 2.5. Misiones

Ordinarias completadas, abandonadas, caducadas y fallidas; completadas por categoría (ocho) y dificultad (I–V). Completar significa entregar y conceder recompensa, no solo satisfacer objetivos. Ocho misiones de iniciación con contador independiente; no sumar al de ordinarias. Resumen de reputación y archivo de vestigios reutilizando datos existentes; colección histórica con seis por civilización (siete) y ocho comunes, total 50 inicial, ampliable. No duplicar registros diplomáticos.

### 2.6. Patrimonio y tecnología

Estado actual: naves poseídas, nivel del hangar (también máximo por irreversibilidad), existencia de base. Contadores acumulados: naves compradas/vendidas, modelos distintos poseídos alguna vez (incluida inicial), modelos de componente instalados alguna vez (primera instalación por modelo, no cada repetición), bases construidas, reparaciones completadas y unidades de Veltrio/Astralio consumidas por separado. Una misma pieza instalada/retirada repetidamente no es una nueva mejora. No valoración monetaria total de bienes.

### 2.7. Récords personales

Permanentes, sin premios: mayor saldo alcanzado, mayor extracción mineral individual, mayor extracción gaseosa individual, mayor recompensa de misión, salto interestelar individual más largo y máximo número de naves poseídas simultáneamente. Datos privados. El saldo récord incluye reservas; recompensa récord incluye compensación de suministro, salto récord es una conexión individual. No usar reservas liberadas como ingresos.

### 2.8. Historial y retención

Historial personal de actividad a partir de los registros existentes: últimos 30 acontecimientos inicialmente, paginación anterior y filtro por categoría. Fecha/hora, tipo y resultado; no muro, comentarios ni acceso de otros jugadores. Ejemplos: viaje, extracción, vestigio, descubrimiento, misión, combate, venta. Estadísticas acumuladas, récords, descubrimientos, exploraciones y vestigios permanentes; historial ordinario visible durante 90 días. La depuración del historial no modifica contadores ni logros ni elimina registros que deban conservarse para auditoría económica/administrativa, evidencias de denuncias u obligaciones de conservación. Definir retención, permisos y auditoría en bloque 16 y fase técnica. Retención de mensajes conforme a [social](social.md), independiente del historial de juego.

Estadísticas detalladas, patrimonio, récords e historial privados, sin configuración individual por indicador. Excepciones delimitadas en §§3–5: reconocimiento elegido, seis clasificaciones con opción general de exclusión y autoría histórica de descubrimientos. Sin gráficas temporales de evolución del saldo, estadísticas diarias/semanales/mensuales, comparación con amigos, mapas de calor, CSV ni informes avanzados en v1.

## 3. Logros y reconocimientos

[Catálogo de 42 logros](achievement-catalog.md), siete categorías de seis. Automáticos, sin aceptación, caducidad, repetición ni premios económicos/ventajas. Disponibles para todas las razas, sin logros PvP. Todos visibles desde el principio; mostrar requisito, progreso, estado y fecha de desbloqueo. Permanentes incluso si se pierde patrimonio o reputación; no retirarlos por ampliar catálogo o cambiar umbrales, salvo correcciones administrativas justificadas por errores/trampas (bloque 16). Sin puntos, nivel de prestigio, logros secretos, estacionales, diarios, colectivos, por antigüedad o invitaciones.

Definición configurable con identidad estable, nombre, descripción, categoría, icono, condición y umbral. Comprobar logros pertinentes tras eventos válidos, exactamente una concesión por personaje y logro; varios pueden desbloquearse con la misma operación (incluso offline). Notificación general persistente, sin interrupción de acción. Los nuevos logros se conceden retroactivamente cuando existan datos suficientes, sin reset de contadores. Los requisitos sobre los catálogos originales de recursos/vestigios conservan esos conjuntos fijos aun si crecen; no confundir con el total dinámico de la colección. Concesión retroactiva solo con evidencia suficiente, fecha real de concesión, hito histórico separado si conocido; evaluación masiva controlada, no cada consulta.

Reconocimiento destacado opcional: un único nombre de logro desbloqueado en perfil público, por defecto ninguno; elección/cambio/retirada gratis. No catálogo independiente de títulos, lista pública de logros ni puntuación de poder. Mostrar un logro patrimonial revela voluntariamente el hito histórico, nunca saldo actual. Iconos vectoriales reutilizables con color por categoría y plantilla común; diseño definitivo en bloque 15, sin nuevas ilustraciones.

## 4. Colecciones y objetivos personales

Sin victoria final, modo obligatorio ni progresión infinita artificial. Objetivos libres y simultáneos: explorar, comerciar, coleccionar modelos, combatir Nul, encontrar vestigios, construir patrimonio. Catálogo v1 finito: 36 modelos jugables, equipamiento I–V, hangar 1–10, base 1–3, 50 vestigios y 42 logros. Es válido completar los objetivos; el universo sigue creciendo por exploración.

Colección privada de naves: 36 modelos jugables agrupados por civilización, marcar desde primera propiedad (incluida inicial), conservar tras venta, sin necesidad de poseer simultáneamente ni recompensa adicional. No incluir cinco modelos Nul no jugables. Colección privada de extracción: 25 recursos (15 minerales y 10 gases), todos visibles desde el inicio; marcar al extraer personalmente al menos una unidad. Reutilizar contadores, ilustraciones e información de catálogo; no objetos nuevos. Se amplían con catálogos futuros; conservar historial. La colección de vestigios conserva su propio archivo.

## 5. Clasificaciones públicas

Seis rankings de estadísticas acumuladas, sin fórmulas adicionales:

| Clasificación | Criterio descendente |
|---|---|
| Descubridores | Sistemas descubiertos por primera vez |
| Exploradores | Planetas explorados personalmente |
| Mineros | Unidades de minerales extraídas |
| Recolectores | Unidades de gases extraídas |
| Combatientes | Naves Nul derrotadas |
| Aventureros | Misiones ordinarias completadas |

Primeros 100 de cada ranking con valor positivo, actualización diaria a las 03:00 UTC mediante proceso independiente del reset comercial, histórico acumulado sin reinicios. Empates comparten posición, orden estable por identificador interno (no mostrarlo). Sin clasificación por raza, semanal/mensual, temporada, recompensas ni ranking general. No clasificaciones de riqueza, patrimonio, potencia, PvP, amigos, horas o logros.

**Decisión final del usuario: participación activada por defecto**, no desactivada como en la propuesta inicial. Una única opción de privacidad para activar/desactivar gratis cuando se quiera, sin pérdida de estadísticas ni progreso. Informar claramente al jugador de la exposición de nombre, avatar, civilización y valores de las seis estadísticas cuando figure en clasificaciones; no publicar otras estadísticas ni ubicación/actividad. Al desactivar, ocultación pública inmediata aunque la siguiente actualización sea al día siguiente. Reincorporación al activar en próximo cálculo diario, no restaurar entrada anterior. No revelar identificadores internos ni conservar una ficha pública histórica de participantes excluidos. Excluir sin recalcular/rellenar hasta siguiente ciclo, máximo100 filas aun con empates, orden estable interno; suspensión temporal/permanente y cambio de nombre requerido excluyen inmediatamente; advertencia y restricción social no excluyen. Conservar preferencia y estadísticas; reincorporación próximo ciclo tras terminar todas las medidas impeditivas si elegible (T04.6.5); requisitos de privacidad pendientes. Los aspectos legales y de información al usuario se revisarán antes de publicar el juego, sin dar por validado cumplimiento normativo.

## 6. Autoría histórica

Mostrar nombre público vigente del descubridor y fecha en la ficha de sistema o cuerpo celeste cuando el jugador tenga acceso a su información. Identidad permanente, independiente de cambios de nombre y participación en rankings. Sin buscador de descubrimientos por jugador ni registro global que revele regiones desconocidas. No desbloquear datos cartográficos, alterar derecho de renombrado, recompensas o propiedad. Primer descubridor del sistema y primer explorador global de un cuerpo son distintos; los sistemas/cuerpos natales mantienen sus reglas de autoría. Véanse [universo](universe.md) y [cuerpos celestes](celestial-bodies.md).

## 7. Alcance y evolución

No eventos especiales, campañas temporales, objetivos colectivos o temporadas en v1. Ideas anotadas en [future-versions.md](future-versions.md). Principio de preservar progreso y universo persistente en ampliaciones, estudiar impactos en catálogos, economía, bienes y generación individualmente. No comprometer categoría VI, nuevas razas ni otros contenidos. Sin arte nuevo: 307 ilustraciones existentes; colecciones reutilizan naves/recursos, rankings avatares, logros iconos vectoriales. Interfaz conceptual aprobada en [bloque 15](interface-ux.md). Pendientes: equilibrio de umbrales y ritmos, correcciones administrativas, privacidad, seguridad y retención (bloque 16), concurrencia e implementación. No iniciar código.

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta terminal Personaje, diplomacia, estadísticas, insignias, archivo histórico, colecciones, rankings y «Registro de a bordo». No cambia logros, recompensas, retención ni privacidad. Rankings activados por defecto, exclusión inmediata. No nuevas ilustraciones.

## Precisiones aprobadas T04.5.8

Un viaje múltiple suma un viaje y N conexiones; distancia suma pasos, récord paso máximo; rescate/traslado instantáneo excluidos. Operación NPC confirmada cuenta una vez (bienes/componentes/naves, repostaje ordinario compra); transporte accesorio no segunda compra. Bazar ingreso neto, saldo inicial no ingreso, reservas no gasto; correcciones auditadas con clasificación propia. Huida mutua: una huida propia a cada participante, sin duplicar escape adversario. PAT-03 compra de otra nave individual aunque mismo modelo inicial. Vestigios no encontrados ocultan texto, título, raza y era; los originales permanecen conjunto fijo para logro. Rankings positivos únicamente, conservar último snapshot válido ante fallo, sin recalcular posiciones al excluir; privacidad inmediata. Reconocimiento destacado y misión destacada usan preferencias y sincronización entre dispositivos. [Contratos](technical/game-api/08-progression.md).

## Precisiones aprobadas T04.6.5–7 (TDD v0.11.0)

Compensaciones administrativas no cuentan como extracción, ingreso comercial, repostaje, combate o misión ni generan récord artificial. Recuperación original legítima registra progreso una sola vez. Reconstruir estadísticas únicamente con evidencia suficiente, no inferir ausencia histórica=0. Reconocer hito omitido si acreditado. Logros legítimos permanentes, rectificación solo error/fraude, limpiar destacado al revocar; restauración justificada de la fila única e historial de auditoría, no reconcesión automática de logro fraudulento. [Correcciones](technical/admin-api/06-operations-incidents-corrections.md). Estadísticas internas separadas de progreso y rankings, sin exposición pública adicional. [Estadísticas](technical/admin-api/07-statistics-balance-analysis.md).


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[R01.8](consolidation/10-content-missions.md) ratifica 42 logros y seis clasificaciones, colecciones y condiciones históricas fijas; insignia vectorial y colores. Iniciación [JSON](catalogs/mission-generation.json) 5000CR, sin XP ni huecos. No recompensas de logros.
