# Bloque 07 — Inventarios y almacenamiento

**Estado:** cerrado conceptualmente · GDD v0.27.0 · 7 de diciembre de 2026.

[Índice](README.md) · [GDD](void-universe-gdd.md) · [Naves y equipamiento](ships-equipment.md) · [Recursos y extracción](resources.md) · [Navegación](time-actions-navigation.md)

Todos los valores de este documento están aprobados como parámetros iniciales configurables, sujetos a pruebas y equilibrio; no constituyen estadísticas definitivas de los 36 modelos ni precios comerciales definitivos. No se inicia implementación.

## 1. Inventarios y mercancías

No existe inventario físico del personaje. Cada nave tiene su inventario independiente, activa o almacenada, y el hangar natal dispone de un almacén independiente. Créditos, cartografía y vestigios históricos pertenecen al personaje y no ocupan espacio. Los componentes instalados y el combustible en los depósitos tampoco ocupan carga.

Minerales, gases, reservas de Veltrio y Astralio y componentes sin instalar comparten una capacidad total expresada en unidades abstractas de almacenamiento, sin peso, volumen, casillas, límites por categoría ni límites artificiales de apilamiento. Cada unidad de mineral, gas o combustible de reserva ocupa una unidad de carga, con independencia de rareza. Las mercancías idénticas se agrupan automáticamente en una entrada, también los componentes del mismo modelo exacto (no se mezclan variantes distintas). Los componentes son indivisibles. No existe deterioro ni caducidad.

| Tipo de componente sin instalar | Ocupación por pieza |
|---|---:|
| Generador de escudo | 5 |
| Extractor gaseoso | 8 |
| Extractor mineral | 10 |
| Depósito de Veltrio | 12 |
| Depósito de Astralio | 14 |
| Armamento | 16 |
| Motor de pulso | 18 |
| Hipermotor | 20 |
| Módulo de almacenamiento | 25 |
| Blindaje | 30 |

La ocupación es igual para todas las categorías y variantes del mismo tipo. Es configurable por tipo. Los cambios de configuración no deben provocar pérdida de carga; el tratamiento de capacidades existentes se concretará en diseño técnico/administración.

## 2. Capacidad de las naves

| Categoría del módulo de almacenamiento | Capacidad base |
|---|---:|
| I | 100 |
| II | 200 |
| III | 350 |
| IV | 550 |
| V | 800 |

Todas las naves nuevas se entregan con módulo I (y los otros nueve componentes universales básicos). La capacidad nominal es la capacidad base del módulo multiplicada por el multiplicador del modelo. La clase fija una referencia de partida; diferencias moderadas de aproximadamente ±10 % entre modelos de una clase, excepto las seis multipropósito iniciales equivalentes. Los valores definitivos por modelo y la aplicación del modificador racial del personaje se concretarán con las demás estadísticas. Redondear la capacidad efectiva hacia abajo a unidades enteras.

| Clase | Multiplicador base | I | II | III | IV | V |
|---|---:|---:|---:|---:|---:|---:|
| Multipropósito | 1,00 | 100 | 200 | 350 | 550 | 800 |
| Exploración | 0,80 | 80 | 160 | 280 | 440 | 640 |
| Minería | 1,25 | 125 | 250 | 437 | 687 | 1.000 |
| Recolección de gases | 1,25 | 125 | 250 | 437 | 687 | 1.000 |
| Transporte | 2,50 | 250 | 500 | 875 | 1.375 | 2.000 |
| Combate | 0,75 | 75 | 150 | 262 | 412 | 600 |

Capacidades nominales sin modificadores raciales ni variaciones específicas de modelo. Los ejemplos de multiplicadores para Atlas, Matrix, Ghorvan, Pelagos, Celestium y Monolith no se han aprobado como estadísticas individuales definitivas.

Ninguna operación puede superar la capacidad disponible. El espacio comprometido por una extracción en curso no puede ocuparse con otras mercancías. No se permite reducir capacidad de carga o depósitos por debajo de su contenido (véase bloque 05); al sustituir componentes se comprueba la capacidad resultante y el espacio necesario para conservar la pieza retirada.

## 3. Hangar natal: niveles y ampliaciones

El hangar personal se obtiene gratuitamente al registrarse, es seguro, está en el planeta natal y funciona también como taller. La nave activa cuenta para el límite de propiedad; el resto permanece allí sin deteriorarse. La capacidad del almacén no incluye la carga de las naves ni las plazas de aparcamiento. Diez niveles iniciales, ampliables desde administración.

| Nivel | Naves en propiedad | Almacén (unidades) | Créditos de ampliación | Créditos acumulados | Recursos de ampliación |
|---:|---:|---:|---:|---:|---|
| 1 | 1 | 200 | 0 | 0 | Ninguno |
| 2 | 2 | 500 | 10.000 | 10.000 | Hierro 100, Cobre 50, Silicio 25 |
| 3 | 3 | 1.000 | 25.000 | 35.000 | Hierro 200, Aluminio 100, Oxígeno 50 |
| 4 | 4 | 2.000 | 50.000 | 85.000 | Hierro 350, Titanio 200, Níquel 100, Metano 100 |
| 5 | 5 | 3.500 | 100.000 | 185.000 | Hierro 500, Titanio 300, Cobalto 150, Helio 100 |
| 6 | 6 | 5.000 | 200.000 | 385.000 | Aluminio 750, Titanio 500, Litio 200, Argón 150 |
| 7 | 7 | 7.500 | 350.000 | 735.000 | Titanio 1.000, Níquel 750, Plata 250, Oro 100, Neón 100 |
| 8 | 8 | 10.000 | 600.000 | 1.335.000 | Titanio 1.500, Cobalto 1.000, Plata 500, Platino 150, Xenón 150 |
| 9 | 9 | 15.000 | 1.000.000 | 2.335.000 | Titanio 2.000, Cobalto 1.500, Oro 500, Iridio 200, Xenón 250, Krysalita 20 |
| 10 | 10 | 20.000 | 2.000.000 | 4.335.000 | Titanio 3.000, Cobalto 2.000, Platino 750, Iridio 400, Krysalita 50, Asterita 50, Eterión 50 |

Cada conjunto de materiales cabe en el almacén del nivel anterior. Los créditos son costes iniciales revisables durante el equilibrio económico; se conservan tras el bloque 08. No se requieren Umbracita ni Nihilium, evitando obligar a entrar en territorio Nul o comprar recursos exclusivos para alcanzar el nivel máximo.

Ampliación secuencial, presencial en el hangar natal, instantánea: comprobar nivel anterior, disponibilidad y créditos, y descontar recursos **exclusivamente del almacén personal del hangar**. Ningún inventario de nave, activa o inactiva, se consume automáticamente. Si es necesario, el jugador debe transferir los materiales antes de confirmar. Mostrar requisitos y carencias; no descontar parcialmente ni ampliar si no se cumplen todos. No hay tiempos de obra, trabajadores ni fabricación.

Una única ilustración del hangar por civilización jugable, independiente del nivel (seis ilustraciones WebP aprobadas y publicadas en el bloque 12; véase [catálogo](installation-catalog.md)). El nivel y las capacidades se expresan mediante la interfaz, no mediante 60 imágenes.

## 4. Transferencias

El inventario del almacén puede consultarse desde cualquier ubicación. Las transferencias ordinarias requieren presencia en el hangar natal; son gratuitas e instantáneas y bidireccionales entre almacén y cualquier nave propia allí, activa o inactiva. También se permiten transferencias directas entre dos naves presentes en el hangar, sin utilizar el almacén como intermediario ni activar la nave de destino. No hay transporte remoto ordinario de carga.

Seleccionar origen, destino, mercancía y cantidad entera; ofrecer controles de cantidad y máximo según existencias no comprometidas, ocupación por unidad y espacio disponible en destino. Los componentes se trasladan por piezas enteras. Permitir transferir toda la carga comercial únicamente si cabe íntegra en el destino; T04.5.3: si existen reservas impeditivas, no ejecutar parcialmente la modalidad all; carga especial excluida y confirmar cantidades/revisiones. No se permite superar capacidad ni ocupar reservas de otras acciones. El detalle de compatibilidad de operaciones con acciones simultáneas, más allá de las restricciones ya aprobadas, se concretará en diseño funcional/técnico.

## 5. Descarte voluntario

Gratuito, instantáneo, irreversible y siempre con confirmación. Se puede descartar una cantidad concreta o todas las unidades de una mercancía, con independencia de valor o rareza. Mostrar la pérdida y el espacio liberado. No genera objetos abandonados recuperables por nadie. Los componentes instalados no se descartan directamente: deben retirarse mediante las reglas de taller. Respetar restricciones de acceso a inventarios y reservas.

## 6. Repostaje desde reservas

Desde el inventario de la nave activa, en cualquier ubicación y sin acción principal en curso, se puede repostar gratuitamente e instantáneamente. Una unidad de Veltrio o Astralio de carga equivale a una unidad del depósito correspondiente; se descuenta de carga y libera espacio. No se supera la capacidad del depósito ni las existencias de reserva. Permitir elegir cantidad y llenar hasta el máximo disponible. No se permite vaciar depósitos para convertir combustible en mercancía: tampoco se puede comercializar combustible obtenido mediante la recarga solar de emergencia. T04.5.3: el repostaje desde mercancías utiliza unidades enteras completas, limitadas por existencias disponibles y floor(capacidad del depósito − cantidad actual), sin desperdiciar fracciones. T04.5.4: repostaje comercial directo también entero, emergencia natal fraccional; ECO-17 y ECO-15. Véase [contratos](technical/game-api/03-ships-inventory.md).

## 7. Recuperación automática al vender una nave

Se conserva la regla del bloque 05: venta desde cualquier taller, al menos una nave en propiedad; componentes instalados y combustible de depósitos se venden con la nave. La carga, incluida la reserva de combustible y piezas sin instalar, se transfiere automáticamente al almacén natal aunque la venta ocurra lejos. El exceso se pierde, sin selección manual de mercancías durante la venta.

El orden interno es el de incorporación de cada entrada de mercancía al inventario. La ordenación visual no lo modifica. Recorrer las entradas en ese orden, trasladar la cantidad entera máxima que quepa; si una pieza indivisible no cabe, saltarla y continuar con entradas posteriores más pequeñas. Se recuperan las unidades que quepan, no fracciones de componentes. La cantidad no recuperada se pierde. Mostrar antes de confirmar las cantidades recuperadas y perdidas, incluidos componentes. La operación final debe revalidar el resultado si cambia el espacio disponible. La gestión precisa del orden cuando una entrada desaparece y vuelve a crearse, y el control de concurrencia, se fijarán en diseño técnico sin alterar el principio aprobado.

Ejemplo: 80 unidades libres; carga en orden Hierro 50, Cobre 20, Oro 25, Hipermotor II 1 (20 unidades de espacio). Recuperar 50 hierro, 20 cobre, 10 oro; perder 15 oro y el hipermotor. Si queda espacio que no admite una pieza posterior, se puede aprovechar con mercancías posteriores de menor ocupación.

## 8. Interfaz, historial y seguridad

Cuadrícula de tarjetas con ilustraciones oficiales de recursos, cantidades, rareza/categoría, filtros (minerales, gases, combustibles, componentes) y ordenación (nombre, cantidad, categoría/rareza y ocupación). Detalle de mercancía y capacidad total, ocupada, reservada y libre; controles adaptados a móvil y ordenador. Los prototipos son ilustrativos, no fijan diseño definitivo ni iconos de componentes y combustibles.

Historial personal de movimientos: extracciones, compras, ventas, transferencias, descartes, repostajes y consumos de ampliación. Sin límite diario de operaciones de inventario. Toda mutación validada en servidor; consistencia de capacidades, propiedad y existencias, sin duplicaciones por peticiones simultáneas, cancelaciones o ventas. La resolución atómica, persistencia, retención del historial y permisos precisos se concretarán en diseño técnico. No se inicia código.

## 9. Siguiente bloque y pendientes

Bloque 07 cerrado. El [bloque 08](economy-trade.md) define comercio directo con carga de naves activas y bazar universal con custodia temporal de lotes retirados de la nave, recogidas presenciales y límite conjunto de diez lotes. La custodia es una excepción al almacenamiento ordinario, no un inventario del personaje. Precios, servicios y recuperación económica también se detallan allí. Las estadísticas concretas de los modelos, la interfaz final, las seis ilustraciones de hangar y los aspectos técnicos siguen en sus respectivos bloques. No se introduce fabricación ni refinado en v1.

## 10. Carga de misión (bloque 10)

Las misiones de transporte proporcionan carga especial identificada que ocupa espacio normal de la nave activa al aceptar. No puede venderse, comerciarse, publicarse en bazar, emplearse en ampliaciones, ni transferirse a otros inventarios. Se consume al entregar en destino y desaparece al abandonar o caducar. No vender la nave portadora sin completar o abandonar antes el encargo. El bloque 12 concreta que no se descarta directamente, se puede cambiar de nave conservando carga en original y rescate ordinario la conserva; la derrota destruye la carga y hace fracasar la misión según [combate](combat.md) sin permitir apropiación de esa carga. Véase [NPC y misiones](npcs-missions.md).

## Integración de combate (v0.28.0)

[Bloque 11](combat.md): derrota pierde 50 % de unidades comerciales (componentes sin instalar una pieza), selección uniforme sin reemplazo, impar redondeo sorteado. Vencedor PvP recupera hasta capacidad, orden de incorporación al inventario origen, parciales de apilables y salto de piezas indivisibles que no caben; exceso destruido. PvE pierde mercancías destruidas; botín principal antes de adicional. Sin almacenamiento extra ni recogida. Nave/equipo instalado, depósitos, otras naves, almacén, mapas y vestigios protegidos. Carga especial de transporte se destruye íntegramente en derrota, fuera del sorteo y del botín; misión fracasada sin penalización de reputación. Integración bloque 12 y T04.5.5: rescate ordinario conserva carga, cambio de nave conserva carga en portadora y no se descarta directamente. Pérdidas y botín resueltos una sola vez. Créditos separados de bodega.

## Integración del bloque 12 (v0.29.0)

[Instalaciones §6–8](installations.md) conserva tabla de hangar. Transferencias y modificaciones físicas presenciales estando disponible; equipamiento, reparación y repostaje de naves inactivas presentes sin activarlas. Nueva base privada de 500/1.500/3.000 unidades, inventario independiente, consulta remota, transferencias con activa presencial, reservas propias; no almacén compartido ni comercio directo desde almacenes. Construcción I desde bodega, ampliaciones desde almacén de base, reservas hasta completar. Carga de misión no transferible/descartable, puede permanecer en nave inactiva; rescate ordinario conserva, derrota destruye carga de nave derrotada. Cambios administrativos de capacidad no destruyen contenido existente; bloquear nuevas entradas que excedan límite, permitir retirar. No modifica prohibición de reducir módulos voluntariamente por debajo de contenido.

## Integración social (v0.30.0)

Amistades no conceden acceso a almacenes, naves ni combustible de terceros. Sin bienes colectivos en v1; regalos e intercambios únicamente mediante [comercio directo](economy-trade.md) bajo reglas de presencia, capacidad y bloqueo social. Los mensajes no transfieren bienes. Véase [social.md](social.md).

## Integración con progresión (bloque 14)

Historial ordinario de actividad de 90 días, contadores acumulados permanentes y registros de auditoría conservados según necesidades. Las operaciones de inventario no crean experiencia, puntuación ni recompensas adicionales; no publicar patrimonio. [Progresión](progression.md).

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta listado agrupado, filtros, selector común de cantidades, carga especial, capacidad y transferencias con dos inventarios sin drag obligatorio. No mostrar cantidades exactas o deducibles de reserva de extracción oculta; no cambiar validaciones, descarte ni recuperación.


## Consolidación R01.1–3 y T13 — v0.38.0

[Catálogos aprobados](consolidation/02-components.md) mantienen ocupaciones, 158 unidades un conjunto completo sin instalar, módulos I–V 100/200/350/550/800; capacidad efectiva según [R01.1](consolidation/01-ships-races.md), floor una sola vez. Depósitos no bodega, no afectados por carga/raza. No cambiar orden de recuperación ni reglas de reserva/transferencia.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.4](consolidation/04-economy-extraction.md): diez niveles y materiales intactos; las nueve ampliaciones caben en almacén anterior; total monetario 4335000. Suma correcta de materiales 7→8=3300 (no3450 mostrado en chat). No añadir tiempo construcción hangar. [R01.6](consolidation/06-engine-consistency.md): padre inventories protege entradas ausentes/espacio, reducción administrativa no destruye bienes ni compromisos legítimos, reemplazo voluntario incompatible rechaza.
