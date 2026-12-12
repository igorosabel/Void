# T09.9 — Animaciones y feedback visual

**Estado:** aprobado; consolidado en TDD v0.26.0. [T09](../interface.md) · [Tokens](01-design-tokens.md) · [Cabina](03-cockpit.md) · [Componentes](08-game-components.md) · [T08](../frontend.md) · [GDD interfaz](../../interface-ux.md).

## 1. Política y tecnología

Cinco familias: interacción (botón/foco/selección), transición (panel/terminal/diálogo), ambiental (iluminación), informativa (indicadores/progreso) y acontecimientos (combate, descubrimiento, logros). Feedback informativo y personalidad, no retrasar acciones, ocultar datos ni exigir animaciones para jugar. CSS transitions y animations, Web Animations API para secuencias controladas, requestAnimationFrame sólo cuando necesario (p. ej. órbitas/desplazamiento); sin librería gráfica ni dependencia adicional. Priorizar transform/opacity, evitar layout continuo y will-change indiscriminado. No animación ambiental permanente innecesaria.

| Token candidato | Duración | Uso |
|---|---:|---|
| `--void-motion-fast` | 100 ms | Interacción pequeña |
| `--void-motion-normal` | 180 ms | Selección y panel |
| `--void-motion-slow` | 300 ms | Diálogo y transición amplia |

Curvas comunes propuestas y aprobadas como base de diseño: entrada `cubic-bezier(0.16, 1, 0.3, 1)`, salida `cubic-bezier(0.7, 0, 0.84, 0)`, transición `cubic-bezier(0.4, 0, 0.2, 1)`. Centralizar tokens y duraciones especiales; Void UI conserva contrato genérico, Void consume/adapta. Nombres de custom properties candidatos, no API final. Ajustar efectos durante validación sin cambiar reglas ni tiempos del juego.

## 2. Cabina e indicadores

Prioridad exclusivamente visual: combate activo (rojo) > amenaza/alerta activa (ámbar) > normal (paleta de nave). Afectar marco e iluminación, conservar geometría fabricante, software del personaje, paleta del indicador de posición y colores semánticos (escudo azul, etc.). No confundir prioridad visual con resolución de servidor ni ocultar alertas coexistentes. Sin destellos, sacudidas ni cambios bruscos de luminosidad. Mantener textos y controles legibles y operables.

Valores numéricos confirmados se aplican inmediatamente; se puede interpolar sólo barra gráfica y destacar pérdida reciente, sin cambiar valor real ni bloquear interacción. Créditos exactos inmediatamente, no contadores que interpolen el saldo; indicar ingreso/gasto como feedback separado si autorizado. Capacidad de extracción oculta sigue indeterminada; no animaciones, porcentajes o segmentos que revelen reserva. Escudo usa reglas y reloj de T08, no resultados inventados.

## 3. Escáner

Barrido expansivo decorativo de unos 600 ms, originado en ubicación real/proyección correspondiente. El escaneo sigue siendo gratuito e instantáneo; aplicar resultado autorizado sin esperar efecto, permitir selección inmediata. Las señales nuevas pueden destacarse visualmente sin ocultar datos confirmados ni sugerir alcance físico nuevo. Sin nuevas conexiones: mensaje y sin repetir efecto innecesario. Movimiento reducido: aparición directa. No anticipar datos, recompensas ni generar nodos desde animación.

## 4. Monitor táctico

Reutilizar ilustraciones oficiales de naves, efectos SVG/CSS superpuestos (no motor gráfico, no sprites nuevos obligatorios). Monitor común PvP/PvE con datos y registro autorizados; no simular disparos, física, daño, maniobras, equipo privado ni turnos cliente. Efectos ilustrativos, no propiedades de armamento.

| Efecto | Duración inicial orientativa |
|---|---:|
| Trayectoria visual del disparo | 180 ms |
| Onda de escudo | 300 ms |
| Impacto en casco | 300 ms |
| Agotamiento del escudo | 500 ms |
| Número de daño | 800 ms |
| Preparación de huida | Según operación real |

Mostrar impacto sin daño y desbordamiento escudo/casco según acontecimiento confirmado; no atribuir daños no comunicados. Al recibir acontecimiento válido: aplicar estado según T07/T08, actualizar valores y registro, luego efecto opcional. No esperar final de animación, no alterar intervalo/turnos/resultado, no simular llegada/huida. Si falta coherencia, resincronizar antes de presentar un resultado. Deducción de duplicados por identidad/revisión según T07; no reproducir efectos de eventos antiguos/replay/bootstrap, aunque sí recuperar registro y estado. En otro terminal no montar monitor invisible; mostrar alerta correspondiente. No reenviar acción por efecto.

## 5. Reconocimiento y avisos

Presentaciones especiales no bloqueantes: primer descubrimiento (identidad/recompensa confirmada), logro obtenido, vestigio recuperado (datos autorizados). No reclamar recompensa manualmente, no premiar dos veces, no mostrar texto bloqueado. Diferenciar aviso breve, notificación persistente y alerta crítica; conservar reglas de 32 notificaciones, historial y mensajes separados. No crear categorías/eventos nuevos por animación.

| Aviso | Duración inicial |
|---|---:|
| Información | 4 s |
| Éxito | 4 s |
| Advertencia ordinaria | 6 s |
| Error ordinario | 8 s |
| Alerta crítica | Sin caducidad visual automática mientras situación exista |

Máximo simultáneo 3 escritorio, 2 móvil; agrupar acontecimientos ordinarios simultáneos (p. ej. extracción + logros) con acceso a detalles. Agrupación sólo presentación, no pérdida de notificación/registro. No acumular toasts históricos al reconectar. Preferencia de avisos breves respeta reglas del GDD, no desactivar alertas críticas ni comunicación necesaria de errores en formulario. Escritorio parte superior derecha del contenido, móvil debajo de cabecera y safe areas; no tapar navegación, actividad, alertas, foco o acciones importantes. Pausar caducidad en interacción/foco; cierre manual de avisos ordinarios. `CriticalAlertsComponent` persistente por situación, no toast temporal. Los errores se presentan conforme T08, sin tratar rechazo de negocio como desconexión.

## 6. Conexión, accesibilidad y ciclo de vida

Conectado, conexión perdida (últimos datos autorizados marcados), reconectando y sincronizando reflejan estados existentes T07/T08; WebSocket abierto no basta para habilitar acciones. No inventar estados de negocio, no conceder éxito antes de confirmación, no reintentar comandos a ciegas. Revocación o cambio sesión retiran información. Preferencia efectiva de movimiento reducido = preferencia de usuario OR `prefers-reduced-motion`; reaccionar a cambios, sin modificar tiempos ni órbitas del servidor. Transiciones inmediatas o mínimas, sin barridos, efectos estáticos, actualización orbital discreta, alertas siempre visibles. Lectores de pantalla: avisar acontecimientos relevantes y cambios de estado, no cada segundo ni fotograma; foco no robado por toast. Listados alternativos operables. Sonido y música quedan para v2: sin motores, disparos, música ni avisos sonoros v1.

## 7. Arquitectura candidata

`src/styles/animations/{_motion-tokens.scss,_transitions.scss,_keyframes.scss,_reduced-motion.scss}`; `core/motion/motion-preferences.service.ts` política genérica sin importar game; `game/feedback/{game-feedback.service.ts,game-feedback.interface.ts,effects/}` con scan-effect, shield-impact, hull-impact, shield-break, discovery-effect, achievement-effect y variantes necesarias. `GameFeedbackService` sólo presentación de acontecimientos confirmados, no segundo bus WS ni store de juego; componentes de efectos no calculan negocio. Void UI avisos/transiciones genéricos, juego contexto, layout actividad y alertas. Cancelar efectos/rAF/observadores al ocultar monitor, salir de terminal o invalidar sesión, sin cancelar operaciones/combate ni vigilancia. No crear ciclos gráficos ocultos, conservar estado real al volver. Nombres y duraciones son diseño inicial, bocetos ilustrativos, no implementación, métricas ni pruebas de navegador. [Validación](10-validation-closure.md).
