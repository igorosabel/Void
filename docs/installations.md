# Bloque 12 — Instalaciones, bases y construcción

**Estado:** cerrado conceptualmente · GDD v0.29.1 · 7 de diciembre de 2026. Generación, recorte y publicación gráfica completados.

[Índice](README.md) · [GDD](void-universe-gdd.md) · [Catálogo gráfico](installation-catalog.md) · [Economía](economy-trade.md) · [Inventarios](inventory-storage.md) · [Combate](combat.md)

Las cinco partes del bloque han sido aprobadas. Los parámetros económicos y de generación son valores iniciales configurables, sujetos a equilibrio. No se inicia código. Este documento concreta y, donde se indique, sustituye propuestas pendientes de bloques anteriores.

## 1. Instalaciones públicas y distribución

Cinco servicios procedurales: centro comercial (minerales y gases), astillero (compra de naves), taller (componentes, equipamiento, reparaciones y venta de naves), centro de abastecimiento (Veltrio y Astralio), centro de misiones (encargos e información). El sexto servicio, bazar universal, solo tiene acceso desde los seis planetas natales y es un único mercado compartido. Dos instalaciones privadas: hangar natal y base avanzada. No hay estaciones espaciales jugables ni instalaciones de superficie en gigantes gaseosos/helados. Nul no tienen instalaciones públicas operativas.

| Cuerpo elegible | Probabilidad de sorteo positivo |
|---|---:|
| Planeta natal | 100 %, seis servicios garantizados |
| Otros cuerpos sólidos natales | 10 % |
| Planetas sólidos y lunas de sistemas convencionales | 10 % |
| Planetas sólidos y lunas de santuarios | 15 % |
| Cuerpos Nul, gigantes gaseosos/helados | 0 % |

Estas probabilidades sustituyen expresamente la propuesta inicial de 30/45 %. Planetas y lunas sólidos tienen igual probabilidad, sin modificadores por tamaño, gravedad, temperatura, toxicidad, radiación o agua. Se barajan los cuerpos candidatos antes de sortear para no privilegiar posiciones orbitales. Cada resultado positivo sortea 1/2/3/4/5 instalaciones con probabilidades 60/25/10/4/1 %. Selección ponderada sin repetir tipos: comercio 30, abastecimiento 25, taller 20, misiones 15, astillero 10. Aplicar límite restante y candidatos elegibles; no forzar un servicio. Máximo cinco públicas por sistema procedural, una de cada tipo en todo el sistema. Se admiten sistemas completamente deshabitados. Sistemas natales: seis garantizadas en planeta natal, hasta tres adicionales fuera de él sin otro centro comercial ni bazar; no duplicar tipo dentro de un cuerpo. El máximo procedural no limita las privadas. El objetivo es que las rutas comerciales requieran explorar distintos sistemas, no arbitraje local entre mercados NPC de recursos.

La ubicación, tipo, afiliación, categoría del taller, identidad NPC, arquitectura, coeficientes y catálogo base se fijan en generación y permanecen. No comprar, conquistar, destruir ni ampliar instalaciones públicas por jugadores en v1. Identificador estable; denominación visible «tipo de instalación de [nombre del cuerpo]», actualizada al renombrar el cuerpo sin alterar referencias ni historial.

Completar exploración personal revela todas las instalaciones de un cuerpo, sin búsqueda adicional ni recompensa independiente. Se registran en mapa personal y buscador por tipo (incluida categoría de taller cuando conocida); no se incluyen en cartografía transferible. Stock actual no visible remotamente; se mantienen registros económicos de referencia según bloque 08. Acceso presencial, instantáneo, gratuito, desde la ficha del cuerpo, sin viaje superficial ni acción principal propia. No añade inmunidad PvP. Afiliación del sistema; santuarios neutrales, sin bloqueo ni modificadores diplomáticos, conservan modificador racial propio. Arquitectura racial del sistema salvo neutral (véase catálogo); componentes universales, no fabricantes raciales obligatorios.

NPC responsable: mercader, vendedor de naves, ingeniero, proveedor, agente de misiones, respectivamente; bazar sin NPC. Informador en centro de misiones, garantizado en los seis planetas natales y probabilidad 50 % en centros procedurales. Identidad persistente y función independiente. En neutral, raza del NPC independiente de arquitectura y afiliación.

## 2. Talleres, catálogos y servicios

Solo los talleres tienen categorías tecnológicas I–V; los demás servicios varían por oferta/precio o misiones. El hangar tiene niveles de capacidad, no categoría tecnológica. Talleres natales I, procedurales con categoría permanente independiente del progreso del jugador.

| Taller | Probabilidad procedural | Productos distintos en base | Unidades por producto |
|---|---:|---:|---:|
| I | 50 % | 3–8 | 2–5 |
| II | 25 % | 5–12 | 2–4 |
| III | 15 % | 8–16 | 1–3 |
| IV | 8 % | 10–20 | 1–2 |
| V | 2 % | 12–25 | 1–2 |

Cada combinación tipo/variante/categoría es un producto distinto. Seleccionar categorías permitidas hasta la máxima del taller con pesos I–V 40/25/18/12/5, normalizados entre candidatos disponibles; garantizar al menos un producto de categoría máxima en catálogo base. Selección de productos sin repetición. No se garantiza cada tipo ni especialización. Catálogo base persistente y reseteo íntegro nocturno, no reroll diario. Natal: todos los productos I existentes, cinco unidades de cada uno (hasta 19 variantes según definición final del hipermotor: pulso 3, hiper hasta 4, dos depósitos, almacenamiento, dos extractores, arma 3, escudo 3, blindaje 1). Se mantiene oferta de los siete componentes I de combate. No son existencias infinitas.

La categoría limita **solo catálogo base**. Se pueden vender a cualquier taller componentes de cualquier categoría; entran en stock actual, son recomprables y los excedentes/no habituales desaparecen al reset. Los talleres pueden instalar cualquier categoría, reparar cualquier nave y comprar naves propias, sin requisito de nivel. Instalación/retirada/sustitución gratuita e instantánea con comprobación de piezas, capacidades y espacio de retirada; no perder automáticamente piezas. La tecnología de componentes es universal. Coeficientes, precios base y márgenes de bienes según bloque 08.

Reparación pública: coste base B = 0,10 × valor de estructura del modelo (sin equipo) × fracción de casco reparada. Coeficiente fijo del taller R en [0,80,1,20], independiente de categoría. Precio = ceil(B × R × (1 − M) × N), M modificador comercial habitual racial/diplomático del bloque 08, N=1,10 para personaje Nexari, 1 para resto. No aplicar margen de bienes 1,20. Hangar privado: ceil(B × N), sin R ni M. Duración en ambos = max(60 s, 600 s × fracción), no iniciar si reparación cero. Acción cancelable, créditos reservados y consumidos al completar, sin reparación parcial por cancelación; combate interrumpe. Hostilidad bloquea reparación pública, no privada. Reparación escudo no existe (regeneración pasiva).

## 3. Astilleros y centros comerciales

Astilleros procedurales: 1–6 modelos distintos, 1–3 ejemplares por modelo en base; selección sin reemplazo, peso inicial 70 % fabricante de civilización del sistema y 30 % otros fabricantes, redistribuir al agotarse candidatos; clases con pesos iguales. En santuarios seis fabricantes equiprobables. Astilleros natales garantizan los seis modelos propios. No venden Nul, no requisitos de experiencia ni reputación adicional por clase. Naves nuevas con diez componentes I y depósitos llenos. Mantener precios, transporte, capacidad de propiedad, compra y cambio de nave del bloque 05/08.

Venta de naves propias en talleres (no astilleros): V = 0,50 × (valor estructural × integridad actual del casco + suma de valores base de componentes instalados). Aplicar coeficiente por modelo C entre 0,80 y 1,20 y factor comercial de venta (1 + M), sin margen adicional 0,80. Redondeo monetario hacia abajo conforme a bloque 08; no valorar combustible en depósitos. Naves usadas desaparecen, no entran en stock. Mantener recuperación de carga, mínimo de una nave, exclusión de carga de misión y traslado natal al vender activa. Validación económica y aritmética exacta pendientes de diseño funcional/técnico.

Centros comerciales: mantener catálogo base 1–8 recursos y coeficientes por disponibilidad, ponderación local y cantidades por rareza de bloque 08 (común 1.000–4.000; poco común 500–2.000; raro 200–800; muy raro 50–200; excepcional 10–40). Compran los 25 recursos aunque no los vendan habitualmente; exclusivos Nul nunca en catálogo base. Sin precios dinámicos por stock. Una única instalación comercial de recursos por sistema (incluidos natales).

## 4. Abastecimiento ordinario y de emergencia

Ambos combustibles garantizados en catálogo base de **todos** los centros. Veltrio 5 cr/u, Astralio 20 cr/u. Coeficientes independientes 0,50–2,00, márgenes y modificadores del bloque 08. Natal: 10.000 Veltrio y 5.000 Astralio en base; procedural: 5.000–20.000 y 2.500–10.000 respectivamente (50–200 % de referencia). Stock compartido finito; repostar directo al depósito y comprar reservas de bodega comparten stock/precio. Vender reservas sí; vaciar depósitos a mercancía no. Sin extracción/fabricación de combustible.

Servicio de emergencia solo en propio planeta natal, sin restricción diplomática ni dependencia del stock ordinario. Disponible si combustible insuficiente para una ruta básica viable de recuperación; entrega instantánea directamente a depósitos, no mercancía. Cantidad mínima que permita ir a un cuerpo donde extraer y retornar para vender, o ruta equivalente viable. Coste conjunto = min(500 cr, ceil(valor base de unidades necesarias)), sin márgenes/modificadores. No llenar grandes depósitos gratuitamente. No sustituye rescate ni recarga solar. Mantener asistencia económica 500 cr/10 min si saldo inferior a 500. T04.5.4 admite fracciones en este servicio especial. Las capacidades/consumos, determinación de ruta viable (incluidos depósitos, reservas, hostilidad natal y reconciliación), repetibilidad, prevención de abusos y garantía cuantitativa con 500 cr siguen pendientes; no afirmar demostrada la viabilidad. El rescate ordinario no repara ni reposta; derrota restaura casco al 10 % según bloque 11.

## 5. Diplomacia, reposición y acciones públicas

Hostilidad (E ≤ −60 según bloque 08): denegar compra/venta de recursos, naves, componentes y combustible ordinario (incluida venta de reserva), instalación/retirada y reparación pública, aceptación de misiones ordinarias. Permitir consulta de instalaciones, informador, entrega de misión ya aceptada y reconciliación. Hangar, bazar, asistencia económica y combustible de emergencia propios sin bloqueo. Servicios neutrales sin restricciones diplomáticas.

Reposición diaria a las **03:00 UTC**: centro comercial, taller, astillero, abastecimiento restauran completamente su stock base; no cambiar categoría, catálogo base, coeficientes ni NPC. Misiones nuevo ciclo personal con generación diferida al consultar; aceptadas no se alteran. Bazar, hangar y base no afectados. Implementación de reset y concurrencia pendiente. No inferir cambio de horario de otras mecánicas no discutidas.

Consulta de catálogos/precios/NPC/misiones durante trabajos en ubicación compatible no ocupa acción principal. Operaciones de compra/venta, equipamiento, repostaje y reparación requieren disponibilidad, con excepción ya aprobada de comercio/repostaje comercial durante recarga de emergencia. Repostaje desde reserva conserva requisito de estar disponible. Misiones mantienen reglas propias; durante combate, rescate o viaje solo pantallas informativas compatibles, no comercio. No protección adicional por visitar instalaciones.

## 6. Hangar personal

Único por personaje, gratuito nivel 1 desde registro, seguro y permanente en planeta natal propio, no trasladable ni vendible. Sin NPC ni inventario comercial, mantenimiento, deterioro o restricciones diplomáticas. Mantener diez niveles, capacidades, costes y materiales íntegros de [inventarios §3](inventory-storage.md#3-hangar-natal-niveles-y-ampliaciones). Nave activa cuenta para propiedad incluso lejos; naves almacenadas conservan su propio estado. Ampliaciones presenciales, secuenciales, instantáneas, irreversibles; créditos y materiales exclusivamente del almacén natal, sin modificadores, sin tiempo de obra. No ampliar si falta algún requisito. No perder patrimonio por derrota, hostilidad o inactividad; acciones y plazos temporales sí continúan.

Consulta remota de colección, componentes, daños, combustible, bodegas y almacén; renombrar naves remotamente. Cambio de nave activa presencial instantáneo y gratuito estando disponible, sin transferencia automática de estado, carga, combustible ni configuración de huida. Mantener excepciones de compraventa de naves aprobadas, no convocar naves remotas. Transferencias gratuitas instantáneas bidireccionales entre almacén y naves presentes o entre dos naves presentes, sin activar destino; requieren disponibilidad. Permitir usar bodegas de naves inactivas como almacenamiento adicional independiente. Ejemplo nominal: nivel 10, almacén 20.000 + diez transportes con módulo V (2.000 cada uno antes de variaciones raciales/modelo) = 40.000 si todas presentes.

Equipar cualquier nave presente sin activarla: pieza de almacén o bodega de cualquier nave presente; retirada a almacén o bodega presente con espacio. Comprobar capacidades finales y mantener los diez huecos ocupados; no intercambio directo de piezas instaladas entre dos naves. Instalación gratuita instantánea sin límite de categoría por nivel. Reparar activa o inactiva presente sin activarla, misma fórmula de hangar de §2, acción principal única (no viajar ni reparar varias a la vez), cancelable, persiste offline. Repostar cualquier nave presente desde reservas propias (almacén o bodegas presentes), gratis instantáneo y sin conversión inversa de depósitos. No producir combustible. Todas las modificaciones físicas ordinarias requieren presencia y disponibilidad.

Carga de misión: se permite almacenar nave portadora y cambiar activa, incluso con carga especial, que permanece vinculada a nave original; debe retomarse esa nave para entregar. No transferir, vender ni descartar carga especial ni vender nave portadora hasta completar/abandonar/caducar. Al abandonar/caducar desaparece aunque nave esté inactiva. Rescate ordinario conserva carga; derrota destruye la de nave derrotada y fracasa misión según bloque 11. No afectar otras naves almacenadas.

Interfaz aprobada conceptualmente ([bloque 15](interface-ux.md)): resumen, naves, almacén, taller, ampliar. Mostrar capacidad, reservas, créditos, requisitos/carencias y pérdidas antes de confirmar. Una ilustración interior por civilización, común a diez niveles.

## 7. Bases avanzadas privadas

Mecánica aprobada para v1, no instalaciones públicas. Una base avanzada por personaje inicialmente, máximo configurable. Centros logísticos, sin producción ni propiedad territorial. Construibles presencialmente en planetas sólidos o lunas de sistemas convencionales y santuarios, después de explorar personalmente cuerpo; no exige descubrimiento original. No sistemas natales/Nul, gigantes gaseosos/helados ni espacio abierto. Sin restricciones diplomáticas al construir/acceder, arquitectura de civilización propietaria, no cambia afiliación del sistema. Varias personas pueden construir en mismo cuerpo sin parcelas ni exclusión, impuestos o monopolio de recursos. Base no añade ni ocupa plaza del límite de instalaciones públicas.

| Nivel | Nombre | Capacidad | Créditos de construcción/ampliación | Duración |
|---|---|---:|---:|---:|
| I | Puesto avanzado | 500 | 50.000 | 10 min |
| II | Base logística | 1.500 | 100.000 | 20 min |
| III | Centro logístico avanzado | 3.000 | 250.000 | 30 min |

| Material | I | II | III |
|---|---:|---:|---:|
| Hierro | 100 | — | — |
| Aluminio | 50 | 200 | — |
| Silicio | 25 | — | — |
| Titanio | — | 100 | 500 |
| Níquel | — | 50 | — |
| Cobalto | — | — | 250 |
| Oxígeno | — | 50 | — |
| Plata | — | — | 100 |
| Oro | — | — | 25 |
| Helio | — | — | 100 |
| Total unidades | 175 | 400 | 975 |

Costes acumulados de créditos 400.000. Valor base ilustrativo materiales 3.100/15.250/92.750, total 111.100; inversión equivalente 511.100, no cotización real de mercado. Materiales I caben en multipropósito con almacenamiento II nominal; los de ampliación caben en nivel anterior. Sin exclusivos Nul, fabricación ni intermedios. Misma funcionalidad en todos los niveles, solo cambia capacidad.

Construir: estar disponible en cuerpo elegible explorado, sin base existente y con créditos y todos los recursos en bodega activa. Reservar requisitos y plaza de base al iniciar; al completar consumir y crear. Ampliación secuencial presencial, materiales exclusivamente en almacén de esa base. Una acción principal, persiste offline, cancelable sin avance parcial. Cancelar o ataque libera reservas, no consumo; si derrota posterior, carga de nave sujeta a pérdidas ordinarias, almacén de base protegido. No activar servicio antes de finalizar. Sin colas ni trabajadores. Costes definitivos al completar; validar concurrencia/idempotencia en diseño técnico.

Servicios: almacén independiente de nave y hangar, consulta remota, transferencias presenciales gratuitas instantáneas con nave activa disponible, repostaje desde reservas propias, ampliación. Sin guardar/cambiar naves, equipamiento, reparaciones, mercado, bazar, suministro de emergencia, fabricación, extracción automática, energía/combustible generado, comercio/transporte automático o ingresos pasivos. Extracción ordinaria requiere nave y acción personal como antes. No transferencia remota ni entre almacenes sin transportar con nave. Comercio NPC/PvP y bazar solo desde bodega activa incluso en mismo cuerpo que base; mantener reglas existentes de custodia y venta automática de naves.

Base privada, nombre personalizable no globalmente único, renombrado remoto permitido (incluso en ampliación, que conserva el nombre nuevo), ubicación/nivel/inventario no visibles a otros jugadores ni transferidos por cartografía. Sin acceso compartido ni almacenes colectivos v1. No atacable, saqueable, destruible por terceros; no da inmunidad a nave en convencional, santuario seguro por reglas de sistema. Rescate siempre a planeta natal, no a base. No mantenimiento/deterioro/inactividad penalizada. Desmantelar solo presencial, disponible, almacén vacío, confirmación explícita: gratuito instantáneo irreversible sin reembolso, permite construir nueva base en otra ubicación. No traslado de instalación ni mercancías. Una ilustración por civilización, común a tres niveles.

## 8. Integración, administración e historial

Construcción/ampliaciones consumen créditos/materiales, bases no crean recursos ni dinero. Potencian logística de minería/gases/transporte y expediciones, no sustituyen servicios públicos ni hangar natal. Parámetros configurables: generación, tipos, límites, categorías, stocks y coeficientes, precios, horarios, niveles y capacidad, requisitos, duración y máximo de bases. Cambios de generación solo afectan nuevas instalaciones; parámetros generales pueden afectar existentes, sin pérdida automática de propiedad o inventario. Si administración baja capacidad por debajo de contenido, conservarlo, permitir retirada y bloquear nuevas entradas que excedan límite hasta recuperar espacio. No confundir con sustitución voluntaria de módulos, que sigue denegada si contenido no cabe. Aplicación detallada de cambios de límite/acciones en curso pendiente bloque 16/técnico.

Registrar construcción, ampliación, desmantelamiento, ampliación hangar, transferencias, equipamiento, reparaciones, repostaje, cambio de nave y demás movimientos/transacciones ya aprobados. Historial personal y administrativo, no cada consulta de pantalla. Validaciones en servidor, reserva y resolución única, no duplicación; retención/atomicidad pendientes. Acciones temporales: construir 10 min, ampliar 20/30, reparar 1–10, asistencia económica 10, reconciliación 10, asistencia ordinaria 5–45; todas cancelables y persistentes offline según reglas de acción global. Operaciones restantes instantáneas.

## 9. Cierre y siguientes pasos

Cinco partes aprobadas; 48/48 imágenes WebP publicadas en [catálogo](installation-catalog.md) (ocho lienzos de seis aprobados y retirados tras el recorte). En el cierre gráfico v0.29.1 se verificaron 307 WebP. Estado gráfico actualizado en [catálogo](installation-catalog.md). Pendientes: estadísticas de navegación y autonomía, rescate ordinario, equilibrio de precios/abundancia y reparación, algoritmo exacto de selección y concurrencia, detalles de interfaz, revisión de vestigios y resto de equipamiento no ilustrado. Las decisiones no aprobadas no se convierten en reglas. Bloques 13–15 cerrados; siguiente bloque 16 Administración y equilibrio.

## Integración social (v0.30.0)

[Interacción social](social.md) confirma que hangares y bases son privados, también frente a amigos. No permisos compartidos, consulta de almacenes ajenos, depósito o retirada de mercancías, repostaje de reservas ajenas, gestión de naves o rescate a base de otro. Ayuda mediante comercio directo permitido bajo sus reglas, sin ventajas por amistad. No bases de organizaciones en v1.

## Integración con progresión (bloque 14)

Ampliaciones y base son progresión patrimonial sin XP; no modificar capacidades, costes, materiales ni reglas secuenciales. Estado y contadores privados de hangar, base, construcciones y reparaciones; logros de primera base y hangar 10 permanentes. [Progresión](progression.md) y [logros](achievement-catalog.md).

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta terminal Locales/Conocidas/Hangar/Base, NPC y servicios reutilizables, gestión de naves, almacén y ampliaciones. [Plan gráfico](interface-art.md): 18 cabeceras apaisadas adicionales aprobadas y publicadas en v0.32.1 para talleres, hangares y bases, una por raza/tipo, sin sustituir imágenes cuadradas ni multiplicar por nivel. Ninguna nueva instalación ni operación remota.

## Precisión técnica T05.4–T05.6C (v0.14.0)

[T05.6](technical/universe-generation/06-playable-content.md) concreta barajado Fisher-Yates, límites y selección sin reemplazo, arquitectura/NPC y catálogos base; conserva probabilidades y reglas funcionales. No nuevos servicios ni reset de identidad.

## Precisión técnica T05.6D–E (v0.15.0)

[Natales](technical/universe-generation/06e-homeworlds.md): seis servicios en cada origen y dos adicionales (abastecimiento lunar y taller II), 48 instalaciones, un bazar compartido con seis accesos. Mantener prohibición de bases privadas en natales. Recuperación cuantitativa pendiente.

## Precisión técnica T05.7–8 (v0.16.0)

[T05.8](technical/universe-generation/08-validation.md): 2748 centros de abastecimiento en muestra de 7273 sistemas no Nul; no garantiza ruta real. Déficits mínimos de suministro de emergencia calculados por servidor, no selección libre; T06 precisa elegibilidad, repetibilidad y retorno. No modificar reservas/servicios ni prohibición de bases en natales.


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.2](consolidation/02-components.md): taller natal I 18 modelos ×5 = 90 unidades (540 seis talleres); Relay solo III–V, conservar selectores de secundarios, pesos, reset y stock finito. [R01.3](consolidation/03-navigation-recovery.md) precisa suministro de emergencia, rutas y déficit, tarifa min500, sin stock/diplomacia, directamente depósitos, no compra libre. Liveness y revalidación R01.4/6, no prometer recuperación inmediata ante agotamiento.
