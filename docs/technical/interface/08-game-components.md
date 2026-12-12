# T09.8 — Componentes específicos del juego

**Estado:** aprobado el 12/12/2026; consolidado en TDD v0.25.0. [T09](../interface.md) · [Void UI](02-ui-library.md) · [Responsive](05-responsive-layout.md) · [GDD interfaz](../../interface-ux.md) · [Estado T08](../frontend/03-state-management.md) · [API inventarios/naves](../game-api/03-ships-inventory.md) · [API navegación](../game-api/02-universe-navigation.md).

## 1. Capas y contratos

Tres niveles: (1) Void UI genérico (`@osumi/void-ui`: botones, diálogos, selectores, tablas, paneles, barras, etc. incorporados incrementalmente según necesidad; v0.1.0 conserva los cuatro componentes iniciales acordados); (2) componentes compartidos del dominio en Void (recursos, capacidad, combustible, naves, operaciones); (3) terminales especializados en Void que componen los anteriores, conectan estado y servicios. Componentes presentacionales reciben datos tipados/autorizados y emiten intención; no consultar API/realizar negocio por su cuenta. Servicios/estado T08 coordinan operaciones, no duplicar stores ni reglas. No mover modelos/reglas/estado del juego a Void UI. Standalone, SCSS, Signals, tipado explícito, inyección en constructor, traducciones reactivas. Construcción incremental junto con flujos reales, no todos los componentes antes de empezar el juego.

## 2. Recursos, mercancías y requisitos

`GoodsItemComponent` con tres composiciones: compacta (imagen/indicador y cantidad), fila (imagen, nombre, tipo/rareza según catálogo, cantidad y ocupación si procede), tarjeta detallada (más información autorizada, precio efectivo o referencia claramente diferenciada según contexto). Reutilizar las 25 ilustraciones de recursos y las imágenes de componentes publicadas; iconos provisionales de categorías sin arte definitivo durante desarrollo, no generar recursos nuevos en esta pausa. Mismo componente en inventario, mercado, bazar, recompensas, informes y requisitos, sin precios ni operaciones inferidos por él. Agrupar por modelo exacto de mercancía, sin mezclar variantes, no cuadrícula de casillas ni inventario físico de personaje. Carga de misión separada, no vendible/transferible/descartable. Disponibilidad sólo de cantidades no comprometidas, respetar presencia/contexto y autorización. Consultar inventario remoto permitido no equivale a operar remotamente.

## 3. Indicadores

Barras genéricas de Void UI; componentes de dominio casco, escudo, Veltrio, Astralio, carga y créditos. Cada magnitud mantiene identidad reconocible independientemente de raza/fabricante; ejemplos de color: casco verde, escudo azul, Veltrio turquesa, Astralio violeta, reserva de carga ámbar; valores hex exactos de estos ejemplos no son paleta aprobada definitiva. Mostrar valor y máximo/unidad cuando autorizados, forma/etiqueta además del color. Capacidad normal distingue ocupada, reservada y libre sin contar dos veces mercancía comprometida ya incluida en ocupación. Excedente administrativo: mostrarlo sin recortar contenido o autorizar entradas. Escudo usa referencia/regeneración del servidor según T08, no regeneración autoritativa cliente. Créditos muestran balance/compromisos/disponible del contrato WalletSummary/Detail cuando pertinente; no confundir cero con desconocido.

**Reserva oculta de extracción:** `hasHiddenReservations=true`, `reserved=null`, `available=null`; indicador indeterminado de ancho completo y texto «Capacidad pendiente de resolución», sin barra proporcional ni porcentaje, límites, cantidades o deducciones del resultado futuro. Máximo/ocupada sólo si API los autoriza sin revelar reserva. No convertir null a cero ni inferir capacidad libre de total−ocupado, ni sondear previews, errores o controles. Mostrar actualización al finalizar conforme a servidor. Esta condición afecta a todos los usos (cabecera, inventario, cantidad, previews, etc.), no sólo a una pantalla. No cambiar API.

## 4. Cantidades y exactitud

Control numérico genérico de Void UI más `QuantitySelectorComponent` del juego para contexto; campo editable, +/−, slider cuando adecuado, accesos rápidos 1/10/50%/máximo según contexto. Límites según cantidad disponible no reservada, capacidad por pieza, saldo, stock y requisitos autorizados; no inventar máximos en reserva oculta ni truncar silenciosamente una confirmación. Cuando máximo cero, no acción posible; no forzar mínimo1. Definir accesos para límites pequeños y no usar slider de enteros enormes si no preserva precisión. Mostrar cantidad, origen/destino, existencias/capacidad resultantes, precio unitario/total, saldo si aplica. Previsualización local orientativa sólo con datos autorizados, servidor calcula/revalida condiciones y cantidades. Enteros exactos para mercancía/piezas/créditos, BIGINT string y BigInt/aritmética exacta donde corresponda, decimales como strings y cálculo exacto (no usar number indiscriminadamente). Combustible en depósitos decimal; repostaje desde reservas/comercial sólo unidades enteras completas, emergencia según reglas fraccionarias existentes; reparación precisión del contrato. Formato locale sin alterar valor contractual, diferenciar borrador inválido de cero y parsear explícitamente. No calcular totales autoritativos en presentación. No introducir precios/consumos de los ejemplos como datos de equilibrio.

## 5. Comparadores y equipamiento

Comparador común actual/candidato para naves y componentes desde astillero/taller/hangar/inventario; arte, modelo, categoría/variante, prestaciones efectivas/desglose según respuesta de API, cambios numéricos con sentido favorable/desfavorable según significado (menor consumo mejora; neutral si igual o no comparable). No puntuación global ni nivel de poder. Diferenciar peso de pieza como carga de pieza instalada. Naves nuevas con equipo básico según reglas. Mostrar consecuencias de sustitución (capacidad, depósitos, prestación, destino pieza retirada, venta si procede), no pérdida automática ni reemplazo ilegal.

Diez tarjetas de equipamiento universal: motor de impulso, hipermotor, depósito Veltrio, depósito Astralio, módulo de carga, extractor mineral, extractor gas, generador de escudo, arma, blindaje. Mostrar tipo/categoría/variante/arte/estado instalado; ilustración de nave protagonista, nombre comercial distinto de editable, fabricante y clase. No superponer piezas en posiciones físicas particulares de los 36 modelos. Escritorio candidato cinco tarjetas a cada lado, móvil dos columnas debajo de nave cuando cabe, adaptar a ancho y texto. Usar arte publicado; iconos temporales para equipo no bélico diferido. Mantener catálogo y reglas existentes, no introducir nuevas categorías ni modificadores.

## 6. Transferencias

Dos inventarios seleccionables (origen/destino), dirección explícita e invertible, cantidad por artículo y capacidad resultante de ambos; múltiples mercancías o todo comercial cuando permitido. Sin drag-and-drop obligatorio. Revisar cantidades/disponibilidad al invertir o cambiar inventario; no trasladar selección inválida sin aviso. `mode=all` transfiere íntegramente lo autorizado en el preview, no parcialmente ni nuevas entradas sin consentimiento. Sin carga especial ni cantidades comprometidas. Mostrar carencia/espacio y motivo de rechazo. Reutilizar contratos de preview/confirmación y ambas revisiones, transacción backend, no inventar movimientos optimistas; sólo combinaciones físicas/presencia aprobadas. No modificar ubicación de naves ni contenido por cambio de activa.

## 7. Confirmaciones proporcionales

| Nivel | Presentación | Ejemplos |
|---|---|---|
| 0 | Directa sin confirmación adicional | Consultar, escanear, filtrar |
| 1 | Condiciones visibles y ejecución contextual | Comprar, vender mercancías, transferir |
| 2 | Confirmación explícita de condiciones y consecuencias | Viajar, sustituir equipamiento, construir |
| 3 | Consecuencia importante destacada e inequívoca | Descartar, vender nave, desmantelar base, ataque PvP, elección irreversible de raza |

Niveles son UX, no reglas nuevas de autorización. No duplicar diálogos ni obligar doble confirmación por defecto. Extracción muestra condiciones, no cantidad de resultado futuro. Usar preview existente donde definido y DTO propio con condiciones/revisiones/idempotencia; previsualización no muta ni reserva. Botón de ejecución ocupado/pending evita repetición, no declara éxito hasta respuesta confirmada; no reenvío ciego ante desconexión. Cambios de precio/capacidad/estado/revisión/reglas que invaliden lo aceptado requieren actualizar y volver a confirmar, no aceptar nuevos términos silenciosamente. Si resultado incierto, reconciliar por T08. Errores de negocio no equivalen a caída de conexión; mostrar motivos traducidos.

Viajes: origen/destino, distancia al/UA, duración, Veltrio/Astralio, disponible/consumo/restante, seguridad conocida y advertencia de no cancelación; destino detectado no revela peligro. Internos: mostrar máximos de combustible y duración explícitamente aceptados (`maximumFuel`, `maximumDurationMs`) según T04.5.2, por movimiento orbital; valores actualizados hasta inicio dentro de ambos máximos aceptados, fuera de ellos nuevo preview y confirmación. No tolerancia oculta ni fórmula/porcentaje de margen fijado en T09.8; UX exacta de selección de margen por cerrar al implementar sin alterar contrato. Backend fija consumo/duración al iniciar, no recalcular operación activa. Confirmación de descarte/venta nave/base/ataque/raza explica consecuencias autorizadas exactas, no minimizar pérdidas ni revelar datos privados. No crear endpoints nuevos.

## 8. Actividad global y otros componentes

`ActivityBarComponent` en layout, visible desde cualquier terminal: tipo/icono, destino/contexto autorizado, tiempo restante, progreso desde fechas absolutas y estado de operación activa con `ServerClockService`/`TimeTickerService`, no temporizador propio. Estados disponible, viaje, extracción, reparación, construcción y demás operaciones existentes, finalizando a cero sin conceder efectos; detalle accesible al pulsar y cancelar sólo cuando permitido, no botón de cancelación para viaje/irreversibles. Operación puede referirse a nave inactiva según reglas (no inferir disponibilidad de nave por icono). Alertas críticas de Nul/combate/rescate separadas y persistentes; detalle/feedback T09.9. No iniciar acción ni reclamar recompensas desde barra por defecto.

Otros componentes compartidos: misión (tipo/dificultad/objetivo, progreso real, plazo, recompensa; pendiente entrega distinto de completada); logro (insignia vectorial, requisito, progreso/obtención), diplomacia (emblema, relación y consecuencias conocidas, no puntos o barras privadas), instalación (arte, ubicación, servicios, disponibilidad, no stock remoto), cabecera NPC (arte/nombre/raza/profesión), vestigio (emblema, título autorizado, estado; bloqueado sin texto privado). Mantener reglas de misiones, comercio, instalaciones, logros, historia y comunicaciones de GDD; no nuevas ilustraciones/catálogos. No enviar información no autorizada para ocultarla por CSS.

## 9. Estados y accesibilidad

Derivar presentaciones de T08 `idle/loading/ready/refreshing/stale/error` y resultados autorizados: vacío real, información desconocida, operación restringida. No crear segundo sistema de estado. Carga inicial skeleton, vacío con explicación, refresco conserva datos autorizados, stale señaliza desactualización y bloquea mutaciones según T08, error ofrece reintentar donde apropiado, desconocido no equivale a vacío, restringido explica condiciones sin filtrar secretos. Revocación/cambio cuenta limpia datos, no conservarlos sólo como stale. Cero no es ausencia. No mostrar estados exitosos antes de confirmación. Iconos con texto/ARIA y foco, teclado y táctil, safe areas, movimiento reducido y traducciones dinámicas; no bloquear acciones legítimas sólo por maquetación.

## 10. Organización candidata

`src/app/game/ui/` para componentes de dominio compartidos:

- `resources/{goods-item,goods-quantity,goods-requirements}/`
- `indicators/{hull-indicator,shield-indicator,fuel-indicator,cargo-capacity,credits-display,ship-position-indicator}/`
- `ships/{ship-card,equipment-card,ship-comparison,equipment-comparison}/`
- `inventory/{inventory-list,quantity-selector,inventory-transfer}/`
- `operations/{operation-preview,operation-confirmation,operation-progress}/`
- `progression/{mission-card,achievement-badge,lore-fragment}/`
- `diplomacy/{race-emblem,diplomatic-status}/`
- `installations/{installation-card,npc-header}/`

`shared/components/` sin dependencia de dominio; `features/` para composición especializada; barra global en layout existente y componentes de operación compartidos sin duplicar. Los nombres son de diseño, no contratos de inputs/outputs ni estructura implementada. Seguir dependencias T08 (shared/core no importan game/features). No crear todos los archivos de antemano ni duplicar componentes de Void UI.

## 11. Validación prevista

Fixtures y pruebas parametrizadas con valores 0, null, muy grandes, decimales, reservas normales/ocultas, máximos cero, capacidad excedida, stock/cambios concurrentes, cambios de revisión y previews obsoletos, errores/desconexión/confirmación tardía; exactitud económica, semántica de comparación, transferencias íntegras, cantidad válida y accesibilidad. Probar seis identidades de software y seis fabricantes (36 combinaciones, 108 con estado de cabina), traducciones largas y tamaños T09.5, contraste y foco; no duplicar exhaustivamente pruebas de lógica por tema. No certificar WCAG ni rendimiento por bocetos. Sin implementación, cambios de esquema, API, catálogo o pruebas Angular ejecutadas. Siguiente T09.9 — Animaciones y feedback.
