# Void Universe — Combate (bloque 11)

**Estado:** cerrado conceptualmente · v0.28.0 · 7 de diciembre de 2026. Valores iniciales configurables y sujetos a pruebas de equilibrio. [GDD](void-universe-gdd.md) · [Naves](ships-equipment.md) · [Economía](economy-trade.md) · [Catálogo gráfico de componentes](combat-components.md).

## 1. Fundamentos y estadísticas

Motor común PvE/PvP, uno contra uno, automático, sin pilotaje ni disparos manuales, experiencia, munición consumible, críticos, fallos, evasión o variación aleatoria de daño. Sin desgaste ni daños individuales de componentes. No se gasta combustible al disparar. Los sistemas natales y santuarios son seguros. Los jugadores desconectados no reciben nuevos ataques; los combates iniciados continúan en servidor.

- Ataque base del arma, capacidad máxima de escudo del generador, reducción porcentual de daño del blindaje y casco máximo inherente al modelo. Valores efectivos = base × multiplicador de modelo × multiplicador de raza; el casco máximo es propio del modelo. Blindaje limitado al 75 % efectivo. La raza es la del personaje, no la del fabricante.
- Varkhan ataque ×1,10; Aqualis ×0,90; Kryon escudo y porcentaje de blindaje ×1,10 (30 % pasa a 33 %, no 40 %). Nexari coste de reparación ×1,10, no duración. Humanos y Elyth sin modificador directo a estas estadísticas; sus ventajas/desventajas previamente acordadas se conservan. La velocidad efectiva de pulso incluye motor, modelo y raza y determina iniciativa y huida.
- Escudo absorbe primero; el blindaje reduce solo el daño que pasa al casco. No es una barra de vida adicional ni se desgasta. Casco persistente por nave, sin regeneración automática ni penalizaciones de prestaciones mientras sea positivo. A cero, derrota inmediata. Nuevas naves con casco y escudo completos, componentes I básicos y depósitos llenos. Cambiar nave no restaura daños.
- Escudo: regeneración pasiva fuera de combate, gratuita y sin acción principal, incluso viajando o desconectado. Espera de 60 s después del final; porcentaje por minuto de capacidad máxima efectiva según variante. Sin regeneración durante combate. Sustitución del generador conserva puntos absolutos hasta nuevo máximo y no elimina espera pendiente. Sin recarga manual ni reparación separada del escudo.
- Perfiles de clase de referencia (orden ataque/escudo/blindaje/casco, escala cualitativa 1–5): multipropósito 3/3/3/3, exploración 2/2/2/2, minería 2/3/4/4, gases 2/3/3/3, transporte 2/3/3/5, combate 5/5/5/4. No son multiplicadores. Las seis multipropósito iniciales equivalentes. Estadísticas numéricas de los 36 modelos pendientes; no inferirlas de ilustraciones.

## 2. Componentes de combate

Cinco categorías I–V; variantes universales sin restricciones raciales. 15 armas, 15 generadores, cinco blindajes. El diseño revisado por rondas **sustituye** los intervalos 6/4/9 s y los antiguos ataques 70 %/165 %: ahora todas las armas atacan una vez por turno.

| Categoría | Ataque base por turno | Escudo equilibrado | Escudo reforzado | Escudo regeneración rápida | Blindaje base |
|---|---:|---:|---:|---:|---:|
| I | 120 | 500 | 650 | 400 | 15 % |
| II | 180 | 750 | 975 | 600 | 25 % |
| III | 260 | 1.100 | 1.430 | 880 | 35 % |
| IV | 380 | 1.600 | 2.080 | 1.280 | 45 % |
| V | 540 | 2.300 | 2.990 | 1.840 | 55 % |

| Arma | Factor escudo | Factor casco antes de blindaje |
|---|---:|---:|
| Equilibrada | 1 | 1 |
| Rápida | 1,20 | 0,90 |
| Pesada | 0,90 | 1,20 |

Las descargas múltiples de la rápida son representación de un ataque agregado, no turnos extra. Tecnologías láser, plasma, partículas o proyectiles pueden diferenciar el arte, sin resistencias elementales ni efectos nuevos. El ataque base se convierte en daño efectivo una sola vez. Si A es ataque efectivo, S escudo actual, fS y fC factores del arma, B blindaje efectivo en fracción: absorción = min(S,A×fS); potencia restante = max(0,A−absorción/fS); daño bruto de casco = potencia restante×fC; daño al casco = daño bruto×(1−B), limitado a integridad actual. Si queda potencia positiva, mínimo de un punto de daño al casco; ejemplos de simulación redondean al entero más próximo. Convención final de precisión interna, redondeo de escudo y casco y empate de velocidad en precisión fija pendiente de diseño funcional. No aplicar el factor de casco a la potencia ya absorbida.

| Generador | Capacidad relativa | Regeneración por minuto | Espera |
|---|---:|---:|---:|
| Equilibrado | 100 % | 10 % | 60 s |
| Reforzado | 130 % | 7 % | 60 s |
| Regeneración rápida | 80 % | 15 % | 60 s |

Recuperación completa desde cero incluyendo espera: 11 min, aproximadamente 15 min 17 s y 7 min 40 s. Blindaje único por categoría, sin penalizaciones de peso, consumo o velocidad.

| Categoría | Armamento (cr.) | Generador (cr.) | Blindaje (cr.) |
|---|---:|---:|---:|
| I | 2.000 | 1.500 | 2.500 |
| II | 6.000 | 4.500 | 7.500 |
| III | 16.000 | 12.000 | 20.000 |
| IV | 40.000 | 30.000 | 50.000 |
| V | 100.000 | 75.000 | 125.000 |

Mismo precio base para variantes de mismo tipo y categoría; coeficientes/márgenes comerciales de bloque 08. Carga sin instalar: arma 16, generador 5, blindaje 30 unidades; instalados no ocupan bodega. Compatibilidad con comercio, bazar y almacenamiento ordinarios. Todas las naves nuevas llevan arma equilibrada I, escudo equilibrado I y blindaje I. Oferta base garantizada de los siete componentes I en talleres natales (stock finito y reposición nocturna, no disponibilidad infinita). Categoría máxima de taller y resto de existencias mantienen reglas anteriores. Comparar valores base/efectivos antes de comprar o instalar. Nombres comerciales definitivos pendientes; no hay fabricación en v1.

## 3. Motor automático por rondas (versión definitiva)

- Servidor crea registro e instantánea de estadísticas efectivas, nave, equipo, escudo y casco actuales; no cambiar equipo/nave ni reparar durante combate. Escudos y casco cambian por impactos. Iniciativa de mayor velocidad efectiva de motor de pulso (modelo×motor×raza); igualdad exacta: sorteo inicial 50/50. Atacante PvP no tiene prioridad por ser agresor.
- Turno de 3 s, ronda completa de 6 s, A ataca al segundo 3, B al segundo 6, A al 9, etc., siempre mismo orden. Máximo 20 rondas / 120 s. Derrota inmediata al casco cero, sin contraataque del derrotado. No hay disparos simultáneos ni derrota mutua. Al límite sin derrota ni huida, sin vencedor; daños persistentes, sin botín. El único azar en resolución ofensiva es el desempate de iniciativa.
- Combate ocupa la acción principal. Interrumpe acciones cancelables (extracción, exploración, recarga de emergencia, reparación); pierde progreso, libera reservas, sin resultados parciales. Viajes no cancelables protegen frente a nuevos ataques durante tránsito. Puede consultar pantallas informativas, no iniciar otra acción ni cambiar equipo. No debe permanecer en pantalla de combate. Servidor continúa aun si desconecta, incluidas huidas y resultados. Reconexión recupera estado o informe.
- Interfaz: modelo y nombre de nave, escudo/casco actuales y máximos propios y del enemigo, historial de ataques, ronda y tiempo; no exponer equipo, carga, combustible ni créditos del adversario PvP. Notificación global de combate y resultado, informe persistente.

### 3.1. Huida manual y automática

- Solicitud prepara motor de pulso: tiempo = 20 s / velocidad efectiva relativa al motor de pulso de referencia, limitado a 10–40 s. Durante preparación se omiten turnos propios, el contrario sigue atacando. Éxito garantizado si casco positivo al completar. No hay salto ni desplazamiento automático: misma ubicación dentro del sistema. Si coincide impacto con final de huida, primero impacto y derrota si casco cero; si sigue con vida, huida. A los 120 s se resuelve primero ataque programado, después huida que complete entonces, finalmente límite. Una huida incompleta al límite queda cancelada, sin consumo.
- Coste de Veltrio = 5 % de capacidad del depósito básico I, ajustado por eficiencia efectiva de pulso; no porcentaje del depósito instalado. Reservar al iniciar, consumir solo si completa; si derrota, cancelación o fin por otra causa liberar. Sin combustible suficiente no se inicia. Cantidad y redondeo exactos dependen del catálogo de navegación. Cancelar permite volver a atacar, sin conservar preparación ni anticipar turno. Si ambos huyen, termina al completar la primera secuencia. T04.5.6: si coinciden exactamente y ambos sobreviven al impacto prioritario, ambas huidas exitosas (mutual_flee), ambos consumen combustible y reciben protección, sin vencedor ni botín. Cancelación manual de preparación suprime reactivación automática durante el combate, permite nueva huida manual. No introducir disparos independientes.
- Configuración opcional por nave: combatir hasta el final (predeterminada), huir al agotarse escudo, huir al alcanzar casco ≤ umbral 10–90 % (pasos de 5 en maqueta), huir desde inicio. Evaluar cuando corresponda durante combate; T04.5.3: la configuración automática queda fijada al inicio del enfrentamiento, cambios persistentes aplican al siguiente y no sustituyen las acciones manuales. Sin combustible sigue luchando. Intervención manual para iniciar/cancelar. Sin habilidades activas adicionales.
- Huida exitosa: 120 s de protección frente a nuevos ataques PvP y Nul; se pierde al iniciar agresión voluntaria. No botín, pérdidas ni créditos por huida; conserva daños y paga Veltrio. Adversario recibe resultado «Adversario escapado», no victoria. Puede viajar o reparar si disponible. Protecciones generales PvP adicionales en §5.

## 4. PvE: Nul

Territorios permanentes, sin conquista, no jugables ni comercio/diplomacia Nul. Nivel fijo I–V asignado al generar sistema: 40/30/15/10/5 % respectivamente entre Nul (no porcentaje de todos los sistemas). Independiente de jugador, riqueza y recursos planetarios. No escalado; presencia territorial mantiene reglas del bloque 02. Un modelo enemigo por nivel; estadísticas inherentes, no equipo intercambiable. Velocidad relativa a referencia común de pulso.

| Nivel | Modelo | Ataque | Escudo | Casco | Blindaje | Velocidad | Arma | Valor económico ref. cr. |
|---|---|---:|---:|---:|---:|---:|---|---:|
| I | NL-01 Specter | 70 | 240 | 500 | 10 % | 1,10 | Equilibrada | 10.000 |
| II | NL-02 Stalker | 140 | 650 | 1.000 | 25 % | 1,20 | Rápida | 25.000 |
| III | NL-03 Ravager | 230 | 1.000 | 1.600 | 35 % | 0,95 | Pesada | 50.000 |
| IV | NL-04 Oblivion | 350 | 1.800 | 2.200 | 45 % | 0,80 | Equilibrada | 100.000 |
| V | NL-05 Extinction | 520 | 2.600 | 3.000 | 55 % | 1,00 | Pesada | 200.000 |

Mismo motor por rondas; Nul nunca huyen, no habilidades especiales ni refuerzos. Inician cada enfrentamiento con casco/escudo al 100 %. Valores iniciales para balance; Specter objetivo accesible a multipropósito básica sana, Extinction reto avanzado. No presuponer equilibrio validado sin estadísticas jugables.

### 4.1. Temporizadores

- Al llegar conectado: alerta 5 min; tras victoria: autorreparación 30 min; huida o sin vencedor: nueva alerta 5 min. La protección de 120 s de huida transcurre simultáneamente, no se suma. Derrota activa rescate automático. No atacar Nul voluntariamente ni forzar aparición/fin de reparación.
- Cada jugador tiene ciclo independiente, no enemigo compartido ni efecto sobre otros jugadores. Reentrada o reconexión antes de iniciar combate reinicia alerta completa de 5 min incluso durante autorreparación. Llegada offline: alerta al reconectar. Combate ya iniciado sigue offline; reconexión durante él no lo reinicia; victoria offline y posterior reconexión comienza alerta inicial. No modificar esta regla por posibles abusos sin aprobación expresa. Tránsito intermedio por salto múltiple sin parada no inicia temporizador.
- Consultas, escaneo, exploración, extracción y desplazamiento interno no detienen reloj. Si vence mientras viaja dentro, ataque pendiente al llegar sin plazo extra; si sale del sistema, descartar reloj y no interceptar en viaje. Si vence realizando acción cancelable, iniciar ataque e interrumpir. Si combate PvP, esperar elegibilidad y respetar protección de huida. Prioridad de intercepción Nul pendiente y elegible sobre nueva agresión PvP.
- Interfaz global muestra peligro, nivel, modelo y cuenta atrás, avisa si acción prevista dura más que tiempo restante sin impedirla. Registrar peligrosidad conocida en cartografía transferible junto con clase hostil, no revelar planetas, lunas ni recursos. No cambiar alcance de mapas: detalles de recursos solo por exploración o comunicación externa al objeto mapa.
- Misiones de combate mantienen objetivos I 1–2 Specter, II–V 1–3 del modelo correspondiente; victoria tras aceptar cuenta, huida/empate no. Sin reputación directa por combatir Nul; solo al entregar misión según bloque 10.

## 5. PvP

Permitido en sistemas ordinarios y Nul, no natales ni santuarios (visitantes también protegidos). Sin policía NPC, flotas, guerras, conquista, duelos consensuales sin reputación, captura de naves, seguros ni recompensas por criminales en v1.

### 5.1. Inicio y visibilidad

Ambos conectados, misma ubicación exacta (punto general de entrada, mismo planeta o misma luna), sin viajes ni combate, casco positivo, atacante disponible sin acción principal, objetivo sin protección y sin bloqueo temporal PvP de pareja (§5.3). El bloqueo social no impide ataques. No basta mismo sistema. No distinguir órbita/superficie. Objetivo puede estar en acción cancelable que se interrumpe al comenzar. Atacante cancela su acción previamente. Confirmación explícita de ataque con advertencia de reputación y desconocimiento de equipo/carga; sin consentimiento del defensor. Defensa automática según configuración de nave. Intercambio directo pendiente de ejecución se cancela al iniciar combate; transacciones ya ejecutadas no se revierten; bazar independiente.

Mostrar jugadores presentes conectados en ubicación: nombre, avatar, raza, modelo/nombre y clase de nave activa, actividad y estado de protección. No publicar créditos, reputación personal, carga, equipamiento, combustible ni puntos exactos de casco/escudo antes del combate. En combate sí escudo y casco actual/máximo e impactos. Notificación persistente de agresión e informe, sin obligar cambiar pantalla. Historial privado de fecha, ubicación, participantes, naves, agresor/defensor, duración, daños, resultados económicos y reputación (solo dirección/nivel visible).

### 5.2. Diplomacia

Al inicio efectivo, agresor pierde 10 puntos personales con raza atacada, 5 con aliada de la atacada, gana 5 con enemiga de la atacada; neutrales 0. Defensor sin cambio aunque gane. Aplica también al atacar propia raza, aunque agresor pierda o huya. Afinidades y límites de reputación de bloque 08 se conservan. Pérdidas en todas las agresiones; ganancia positiva solo una vez cada 24 h por pareja dirigida atacante→objetivo y máximo 10 puntos positivos PvP por civilización por 24 h (ventana móvil como interpretación funcional a verificar). Misiones independientes de límites PvP. Mostrar cambios previstos en dirección, no puntos. Sin reputación pirata adicional.

### 5.3. Protección y concurrencia

- Ambos participantes reciben protección general frente a PvP 120 s tras cualquier resultado, incluso sin vencedor. Si inician ataque voluntario, pierden protección. Huida exitosa tiene además protección de ambos tipos por 120 s. No extender protección general PvP a Nul salvo huida. Bloqueo bidireccional de la pareja de personajes durante 30 min tras cualquier resultado; persiste al cambiar nave, ubicación o sesión.
- No restricciones por antigüedad, nivel o valor de nave; protección de natales, santuarios, tránsito, offline, huida y bloqueos. Posible revisión en pruebas. Estado conectado gestionado por servidor; tiempo exacto de detección de desconexión pendiente, sin periodo artificial de ataque offline. Nunca dos combates simultáneos; Nul pendiente elegible prioritario. El rescate por derrota no admite nuevos ataques.

## 6. Resultados, pérdidas y botín

Victoria solo por casco adversario cero; huida propia/adversario escapado y límite sin vencedor no otorgan victoria. Todas las consecuencias al resolver, una sola vez, servidor autoridad, incluso offline. Daños se conservan en todo resultado. La derrota conserva nave, equipo instalado, combustible en depósitos, otras naves, almacén, cartografía y vestigios. No se pierde propiedad de nave. Sí pierde mercancías, créditos y carga especial como sigue. No deuda.

### 6.1. Mercancías

En PvP y PvE pierde 50 % de las unidades comerciales de bodega (minerales, gases, combustible de reserva, componentes sin instalar), no de volumen ni de valor. Selección aleatoria uniforme sin reemplazo, si total impar sortear redondeo superior/inferior con igual probabilidad. Componente una pieza indivisible, no dividirlo ni protegerlo por favoritos. Carga especial de misión excluida del sorteo y destruida íntegramente si derrota. En PvP vencedor sea agresor o defensor recupera las mercancías efectivamente perdidas hasta capacidad libre; sin creación adicional. Orden interno de incorporación de inventario origen, parciales de apilables, saltar piezas indivisibles que no caben. Exceso destruido, no almacén, restos flotantes, reclamación ni selección. En derrota PvE las mercancías perdidas se destruyen. Botín Nul generado solo en victoria.

| Nul | Lote principal garantizado | Lote adicional | Probabilidad | Valor base min–max (cr., antes de límites de bodega) |
|---|---|---|---:|---:|
| Specter | 20–40 poco comunes | 3–6 raros | 25 % | 700–2.760 |
| Stalker | 12–24 raros | 2–4 muy raros | 25 % | 1.440–6.440 |
| Ravager | 8–15 muy raros | 1–2 excepcionales | 15 % | 3.600–17.750 |
| Oblivion | 15–25 muy raros | 2–4 excepcionales | 35 % | 6.750–32.250 |
| Extinction | 25–40 muy raros | 3–6 excepcionales | 100 % | 17.250–50.000 |

Un tipo de mineral/gas por lote, uniforme entre los cinco recursos de rareza; cantidad entera uniforme en intervalo. Lote principal antes de adicional, recuperación automática hasta capacidad y destrucción del exceso. Excepcionales: Krysalita, Asterita, Eterión, Umbracita, Nihilium equiprobables. Probabilidad de lote de alguno de los dos exclusivos: III 6 %, IV 14 %, V 40 % (antes de límite de bodega); I–II 0 %. Amplía obtención original de exclusivos a botín dentro de Nul, además de extracción; no garantiza presencia planetaria, no componentes ni planos Nul, no aumenta catálogo. Valores de recursos según bloque 08.

### 6.2. Créditos (decisión final que sustituye «no pérdida ni recompensa directa»)

En toda derrota de jugador: sortear porcentaje entero uniforme 10–50 inclusive, aplicar al precio base de catálogo de nave nueva del modelo derrotado (incluye valor de sus diez componentes iniciales, no mejoras posteriores; no valor estructural solo, ni precio real de compra, estado, inventario o patrimonio). Pérdida = min(saldo disponible al resolver, floor(valor base×porcentaje/100)). Saldo disponible excluye importes retenidos/reservados en otras operaciones. Sin deuda ni saldo negativo. A modo de referencia, multipropósito 50.000 → 5.000–25.000; exploración 120.000 → 12.000–60.000; minería/gases 180.000 → 18.000–90.000; transporte 300.000 → 30.000–150.000; combate 400.000 → 40.000–200.000, siempre limitado por saldo. Modelos pueden variar en precio.

- PvP: transferir íntegramente pérdida al vencedor sin importar capacidad de carga, agresor o defensor. No crear créditos.
- Derrota PvE: destruir créditos perdidos. Victoria PvE: generar recompensa con sorteo entero uniforme 10–50 % del valor de referencia Nul de §4; I 1.000–5.000, II 2.500–12.500, III 5.000–25.000, IV 10.000–50.000, V 20.000–100.000. Sin saldo enemigo ni limitación de bodega. Suma a botín y misiones independientes; valores configurables, comprobar inflación y rentabilidad.
- Huida y límite sin vencedor: sin transferencia ni generación de créditos, sin pérdida de mercancías; solo daño, consumo si huida propia completada y reputación de agresor aplicada al iniciar.

### 6.3. Rescate y misiones

Derrota: nave inutilizada casco cero; resolver pérdidas y botín, activar rescate automático gratuito no cancelable de 60 min, acción principal persistente offline, inmune a ataques. Sin viaje, comercio, extracción ni combate durante rescate. Tras finalizar traslado personaje y nave activa al propio planeta natal, conserva carga restante y combustible; restaurar gratis casco al 10 % máximo solo para derrota, no rescate ordinario por falta de combustible. Escudo regenera normalmente y con parámetros actuales estará completo al llegar. Puede reparar, cambiar nave en hangar o viajar si tiene combustible. No créditos ni combustible gratuitos por rescate. Asistencia económica 500 cr./10 min si saldo <500 y abastecimiento de emergencia natal ya aprobados, sin bloqueo diplomático. Verificar que cantidades y coste de combustible permitan movilidad mínima con 500 cr.; no está demostrado hasta catálogo de motores/depósitos. Condiciones de rescate ordinario siguen pendientes.

Carga especial de transporte: conserva en victoria/huida/sin vencedor; derrota destruye toda carga de misiones portadas, marca encargo fracasado, libera espacio, sin penalización diplomática adicional ni apropiación por vencedor. Otras misiones conservan progreso y plazo. Integración bloque 12/T04.5.5: cambio de nave conserva carga en portadora, rescate ordinario conserva carga, no descarte directo ni venta de portadora con carga especial.

## 7. Reparación ordinaria

Taller presencial de planeta/luna para nave activa, o hangar personal en planeta natal. Completa o parcial; coste base = 10 % del valor estructural del modelo (sin componentes) × fracción de casco a reparar; Nexari ×1,10; redondear importe final hacia arriba en simulación. Ejemplo estructura 28.000, del 10 al 100 % cuesta 2.520 cr. base y dura 9 min. Duración = 600 s × fracción reparada, mínimo 60 s por operación; sin operación si daño a reparar cero. Hangar precio base + modificador racial, sin restricción diplomática. Tratamiento comercial externo y hostilidad aprobados en bloque 12; véase integración al final.

Acción principal cancelable, persiste offline, reservar créditos al iniciar, consumir al finalizar con reparación íntegra contratada; no recuperación progresiva. Cancelar o ser atacado libera créditos y pierde progreso. No regeneración estructural en espacio, materiales consumibles, módulos de autorreparación ni reparación de escudo separada.

## 8. Historial, atomicidad y pruebas

Informes privados de combate PvE/PvP: fecha/ubicación, participantes, modelos, quién agrede, iniciativa, turnos y eventos, duración, estados finales, daños, resultado, botín generado/recuperado/destruido, pérdidas de mercancías y créditos, recompensas, misión, rescate, protección y temporizador Nul. Mostrar importe real y referencia económica como tal; no exponer saldo total del adversario ni puntos privados de reputación. Notificaciones globales e informe al reconectar. Resolución única y atómica de impactos, término, reservas, transferencias, pérdidas, botín, misión y temporizadores; evitar duplicados, saldo negativo y acciones concurrentes. Bloque 14 aprueba estadísticas privadas separadas PvE/PvP, seis logros de Nul y ranking de Nul derrotados (participación activada por defecto, exclusión voluntaria); no logros ni rankings PvP. Véanse [progresión](progression.md) y [catálogo de logros](achievement-catalog.md). Colusión y abuso económico a revisar en balance/administración (incluidos reinicios de alerta Nul y créditos retenidos, sin modificar acuerdos unilateralmente).

## 9. Estado y continuación

Seis partes aprobadas, incluida revisión completa de rondas y ampliación final de créditos. 35/35 diseños de combate aprobados, siete familias de cinco, siete láminas aprobadas; 35/35 individuales WebP publicados, véase [catálogo](combat-components.md) (estado v0.29.1). Bloques 12–15 cerrados conceptualmente; siguiente fase gráfica de interfaz y bloque 16. No iniciar código. Pendientes: valores definitivos de los 36 modelos, motores/depósitos y resto de componentes, pruebas de balance y economía, precisión y concurrencia, coste y precisión de huida, equilibrio de talleres y recuperación de movilidad, interfaz y administración. No confundir cierre conceptual con especificación técnica ni validar equilibrio mediante ejemplos ilustrativos.

## Integración del bloque 12 (v0.29.0)

[Instalaciones](installations.md) fija reparación pública: coste base × coeficiente fijo 0,80–1,20 × (1−M) × modificador Nexari, sin margen adicional, hostilidad bloquea; hangar sin bloqueo y puede reparar inactivas presentes con acción principal única. Construcción/ampliación de base se cancela si ataque, libera reservas; base privada no atacable ni saqueable, no protege nave, no destino de rescate. Almacenes privados y otras naves quedan protegidos; rescate ordinario conserva carga de misión; abastecimiento de emergencia natal mínimo viable hasta 500 cr, autonomía pendiente.

## 10. Integración social (v0.30.0)

Véase [social.md](social.md). Amistad o bloqueo social no alteran las reglas de PvP, protección, reputación, botín ni temporizadores Nul. El bloqueo bidireccional de 30 min tras combate es distinto del bloqueo social. No intervención de terceros ni combate cooperativo; las acciones sociales básicas no consumen acción principal. Las suspensiones administrativas cierran sesiones y siguen reglas offline, incluidos combates ya iniciados. Presencia y datos visibles siguen §5.1; no radar remoto de jugadores.

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta cabina normal/alerta/combate, monitor táctico común, efectos visuales de eventos servidor, turnos e historial, confirmación PvP, huida y cuatro protocolos, informes y rescate. Sin cambios de reglas, ni sonido en v1 (reservado a v2).

## Precisión técnica T06.6–7C (v0.18.0)

[T06.7A](technical/action-engine/07a-combat-start.md), [T06.7B](technical/action-engine/07b-combat-turns.md) y [T06.7C](technical/action-engine/07c-combat-outcomes.md) precisan admisión, snapshots, iniciativa, ventana diplomática de 24h por autorizado, daños a seis decimales, precedencias, huidas, presencia Nul, muestreo uniforme, pérdidas y rescate. Conservan reglas y catálogo funcional. [Referencias matemáticas](technical/action-engine/validation/README.md), no prueba de producción.


## Consolidación R01.1–3 y T13 — v0.38.0

Se preservan los 35 componentes y cinco Nul recuperados. [Perfiles jugables/raza](consolidation/01-ships-races.md), [componentes](consolidation/02-components.md). [R01.3](consolidation/03-navigation-recovery.md) fija referencias versionadas velocidad0,20, consumo1,50, depósito120; relativa velocidad/0,20 y huida 6×consumo/1,50 ceil micro. Siete escenarios contra Specter reproducidos ([referencia](consolidation/validation/README.md)), no certificado balance II–V. Rescate ordinario no es derrota, política nueva aprobada en R01.3.
