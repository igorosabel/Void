# T05.6E — Sistemas natales y consolidación

T05.6E.1–6 aprobadas 11/12/2026; E.7 consolida sin modificar asignaciones. TDD v0.15.0. [T05](../universe-generation.md) · [Datos declarativos](homeworlds/README.md).

| Sistema | Raza | Planeta natal | Estrellas | Planetas | Lunas | Entrada X UA | Estéril |
|---|---|---|---:|---:|---:|---:|---|
| Sol | Humanos | Tierra | 1 | 8 | 12 | -30,559 | Deimos |
| Axiom | Nexari | Nexum | 2 | 5 | 8 | -15,724 | Mekra |
| Kharos | Varkhan | Varkara | 1 | 6 | 8 | -16,522 | Drax |
| Thalassa | Aqualis | Neridia | 1 | 6 | 9 | -18,524 | Naia |
| Aetheris | Elyth | Elyria | 1 | 7 | 9 | -22,512 | Nyxara |
| Litharis | Kryon | Krysal | 1 | 6 | 8 | -18,012 | Onyx |

Los seis JSON contienen las asignaciones manuales completas de nombres/categorías, radio, gravedad, temperatura, presión, agua, radiación, toxicidad, anillos, órbitas, atmósferas, yacimientos y abundancias, instalaciones, NPC y catálogos comerciales. Son datos de diseño, no importadores de producción. Catálogo funcional de nombres y categorías preservado; orden orbital por radio, incluyendo Encélado antes de Titán, sin cambiar nombres. Períodos ms calculados con T05.6A, fase expresada en grados exactos para convertir a radianes al implementar, época común UTC; todos los planetas sentido +1, luna retrógrada por sistema: Tritón/Lumek/Drax/Delphia/Nyxara/Rubaris. Entrada fija a izquierda de extensión máxima +0,50 UA. Coordenadas galácticas, tipo home y afiliación ya aprobados. Nombres natales inmutables para jugadores.

No se someten datos manuales a sorteos ni rangos estadísticos como si fueran resultados procedurales. Sol usa propiedades aproximadas reales y adaptaciones de juego (p.ej. temperatura de Venus/Marte/Ío, radios Fobos y Deimos, atmósferas ficticias sin CO₂); también existen asignaciones físicas manuales fuera de intervalos de perfiles en otros sistemas, conservadas como excepciones manuales, no cambios de los perfiles. Sí se exigen restricciones duras: padres válidos, órbitas positivas, atmósferas exactas, recursos compatibles, no Nul, no minerales en gigantes y ausencia de instalaciones en gigantes. La composición no implica extracción. No simular riesgos ambientales.

## Servicios y estado inicial

Seis servicios natales (comercio, astillero, taller I, abastecimiento, misiones, acceso al bazar universal compartido), más dos adicionales: abastecimiento lunar y taller II en otro planeta sólido. 48 instalaciones (incluyen seis accesos al único bazar), 48 NPC (36 identidades/retratos natales exclusivos y 12 identidades manuales adicionales que usan retratos reutilizables). Informador comparte centro de misiones, bazar sin NPC. Mantener catálogo de retratos/naves aprobado; correspondencia visual de dos retratos adicionales por raza pendiente. No producir misiones personales aquí. No bases privadas en sistemas natales. No combate natal, no recompensas de primer descubrimiento en los seis planetas de origen. Resto de cuerpos (86) sí elegibles, incluidos estériles. Registro: sistema natal conocido y planeta natal explorado, no premiar ni asignar primer explorador global al registrarse. No alterar otros mecanismos de conocimiento del GDD.

Todos comienzan con 5000 cr, multipropósito propia, diez componentes I comunes, depósitos llenos, carga y almacén vacíos, hangar nivel 1 con 200 unidades; no confundir con asistencia de 500 cr. Las capacidades efectivas de combustible y equipo quedan pendientes de su catálogo. No hay descuentos adicionales por raza en catálogos. Los modificadores del personaje se aplican al operar.

Cada mercado: 5 comunes ×2000, aluminio/oxígeno/metano ×1000, 13000 unidades; los 25 coeficientes explícitos 0,9000 si extraíble en origen, 1,1000 en otro cuerpo, 1,5000 ausente. Centros de abastecimiento: natal 10000/5000, coef 1; secundario 5000/2500, coef 1,1. Emergencia solo en propio planeta natal. Astillero: seis propios ×3, resto 30 stock cero, coef todos 1. Taller I: todos los componentes comerciables I ×5, coef todos 1, reparación y valoración 1. Taller II: motor pulso equilibrado I, depósito Veltrio I, almacenamiento I, escudo equilibrado I, extractor mineral II y gaseoso II, tres de cada, coef todos 1,05, reparación/valoración 1,05. Componentes no habituales stock cero, compra permitida según reglas. Los selectores de `common.json` son explícitos y se expandirán cuando exista catálogo definitivo de componentes, no inventar IDs ni cantidades extra. Taller no vende naves nuevas. Reposición diaria a base, sin resorteo.

## Recuentos derivados

| Sistema | Atmósferas | Mineral | Gas | Yacimientos | Capacidad | Valor base natal cr |
|---|---:|---:|---:|---:|---:|---:|
| Sol | 11 | 45 | 30 | 75 | 496553 | 742500 |
| Axiom | 8 | 46 | 21 | 67 | 386112 | 755000 |
| Kharos | 10 | 46 | 24 | 70 | 371924 | 747500 |
| Thalassa | 11 | 40 | 40 | 80 | 475866 | 735000 |
| Aetheris | 12 | 45 | 35 | 80 | 508374 | 755000 |
| Litharis | 9 | 48 | 22 | 70 | 388800 | 747500 |
| Total | 61 | 270 | 172 | 442 | 2627629 | — |

Cada origen tiene seis recursos comunes/poco comunes, ambos tipos y 47500 unidades. Valor base max/min diferencia 2,72% respecto al mínimo, no prueba de igualdad de ingresos. Cada sistema tiene 22/25 distintos, cinco comunes, dos excepcionales no Nul. Unión 23/25, 4 yacimientos de cada Krysalita/Asterita/Eterión. Las tres alianzas históricas cubren los tres recursos conjuntamente; no exclusividad racial. Seis cuerpos estériles. Capacidad natal conjunta 285000 unidades; stock comercial natal 78000. Las cantidades exactas son datos internos, no nuevos campos públicos de API.

## Recuperación y equilibrio pendientes

La recuperación mediante extracción en origen puede evitar viajes si hay reserva, capacidad, extractor y acceso a mercado. No garantiza recuperación en caso de agotamiento, hostilidad, daño o inventario bloqueado. Conservar asistencia de 500 cr/10 min con saldo inferior a 500 y abastecimiento de emergencia natal de mínimo viable hasta 500 cr, rescate/reconciliación según GDD. T05.8 deberá cuantificar extracción, créditos por minuto, autonomía real, rutas ida/vuelta para seis naves iniciales, diferencias de velocidades raciales, reputación y stock agotado. Varkara tiene extracción mineral difícil y modificador comercial Varkhan; Neridia mineral difícil y gas fácil; Kryon navegación lenta; Sol especialmente extenso. No modificar estadísticas ni asignaciones para compensar sin aprobación. Validación estática no certifica equilibrio ni garantía económica.

## Límites del checkpoint

No se generan las posiciones reservadas del circuito/corredores ni semilla maestra; quedan lagunas T05.1–3 de v0.13.0. Semillas visuales/versiones/parámetros gráficos T09; diálogos y catálogo de componentes pendientes. No DDL, no registros de MariaDB ni implementación hasta T15. T05.7 siguiente: materialización/persistencia/integración; T05.8 simulaciones y validación. 208 tablas, 2122 columnas, 370 endpoints, 119 IDs de cálculo previos conservados.


## Consolidación R01.1–3 y T13 — v0.38.0

[Catálogo R01.2](../../catalogs/components.json) resuelve 18 ofertas I×5 y diez componentes iniciales, depósitos120/80, seis selectores secundarios preservados. No modificar JSON históricos ni IDs físicos; mapeo explícito de selectores y datos a seeds T15. [Autonomía](../../consolidation/03-navigation-recovery.md); liveness y balance R01.4/5/6.
