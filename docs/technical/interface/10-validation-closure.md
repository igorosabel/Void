# T09.10 — Validación conjunta y cierre

**Estado:** aprobado; T09 cerrado como diseño (10/10) en TDD v0.26.0. T01–T09 cerrados (9/15, 60 %). [T09](../interface.md) · [Tokens](01-design-tokens.md) · [Mapa](06-interstellar-map.md) · [Órbitas](07-orbital-monitor.md) · [Componentes](08-game-components.md) · [Feedback](09-motion-feedback.md).

## 1. Inventario y matriz visual

6 identidades de software × 6 fabricantes × 3 estados de iluminación = 108 combinaciones de cabina, no 108 plantillas. 11 categorías estelares, 12 planetarias y 10 lunares (reutilizan sólidas); 330 activos publicados según inventario previo (325 WebP y 5 PNG), dos monitores y un indicador compartido según paleta de nave activa. No nueva generación de arte ni inspección de binarios en este cierre. Ocho tamaños CSS: 320×568, 390×844, 844×390, 768×1024, 1024×768, 1280×720, 1920×1080, 2560×1440. Dos modos efectivos de movimiento; producto cartesiano 6×6×3×8×2=1728 combinaciones teóricas. Probar 108 identidades/estados de forma parametrizada, escenarios representativos de resoluciones en cambios normales, matriz exhaustiva cuando cambios gráficos importantes lo justifiquen; no afirmar 1728 pruebas realizadas. Validar umbrales, orientación, safe areas, teclado, zoom, texto largo y ampliado, foco y legibilidad; no duplicar layout ni estado. La matriz no incluye todos los estados posibles de datos/navegador.

## 2. Contraste calculado

Cálculo reproducible sobre colores opacos T09.1: convertir sRGB de 8 bits a [0,1], linealizar c/12.92 si c<=0.04045, en otro caso ((c+0.055)/1.055)^2.4; luminancia L=0.2126R+0.7152G+0.0722B; ratio (Lmayor+0.05)/(Lmenor+0.05). Valores redondeados a dos decimales (evaluar umbral con valores sin redondear).

| Color | #090e16 | #101823 | #151e2b | #1e2a3a |
|---|---:|---:|---:|---:|
| Texto principal #e2e7ed | 15.55 | 14.35 | 13.48 | 11.67 |
| Texto secundario #a1adbd | 8.50 | 7.84 | 7.37 | 6.38 |
| Éxito #53c69a | 9.13 | 8.42 | 7.91 | 6.85 |
| Advertencia #e7b65b | 10.35 | 9.55 | 8.97 | 7.77 |
| Error #ef7272 | 6.74 | 6.22 | 5.84 | 5.06 |
| Información #7eb5eb | 8.93 | 8.24 | 7.74 | 6.70 |
| Borde #2c3b4d | 1.69 | 1.56 | 1.47 | 1.27 |

Los seis colores de texto/estado superan 4.5:1 sobre las cuatro superficies opacas; el borde decorativo no alcanza 3:1. Mantener borde decorativo, definir tokens separados para borde funcional y foco visible; verificar contraste no textual con colores adyacentes cuando necesario para identificar control/estado y foco visible (3:1 objetivo de diseño). No fijar nuevos hex sin validar paletas y composición. WCAG AA objetivo, no certificación: comprobar transparencias, estados, temas raciales, tamaños, fondos de botones, foco y componentes reales. Cálculo de contraste realizado, no prueba de navegador.

## 3. Mapa interestelar

Pruebas geometría/proyección: signos y origen, coordenadas grandes >2^53 con diferencias locales exactas, inversión de Y, zoom/pan, escala, renombre preserva ID/posición, selección y cámara al cambiar tamaño, límites/recorte antes de convertir BigInt. Interacción: filtros atenúan, conexiones/ruta conservadas, búsqueda sobre conocimiento personal, listado/teclado/táctil y centrado. Datos: paginación y extremos de arcos, cobertura no cargada vs vacío, respuestas fuera de orden, cancelación/invalidez y revisiones, sesión/privacidad, no señales ni rutas no autorizadas, Nul detectado sin atributos secretos. Indicador único y cambio de paleta según nave activa. Escenarios sintéticos 100/1.000/10.000/100.000 sistemas conocidos; medir número visible, nodos SVG, tiempos, memoria y consultas, no asumir todo cargado/dibujado. SVG inicial; optimizar culling/LOD/consultas antes de considerar Canvas/híbrido si mediciones justifican.

## 4. Generador y monitor orbital

Fixtures por semilla, versión, perfil y parámetros para 11/12/10 categorías; pruebas puras comparan geometría/rasgos, no rasterización entre navegadores. Repetir con cambio de nombre/idioma/viewport, versiones nuevas conservan anteriores, consistencia de LOD, IDs SVG únicos por instancia, anillos según datos, ninguna inferencia de recursos ocultos. Seis natales de referencia (7 estrellas, 38 planetas, 54 lunas; 92 cuerpos) con mismo generador; casos 0/10 planetas, 0/5 lunas, 1/2/3 estrellas, radios extremos. No alterar catálogo ni exigir nuevas imágenes. Escala comprimida ordenada con separación y legibilidad, tamaño físico/visual independientes, selección inequívoca y listado, sin calcular viaje en píxeles.

Movimiento: período completo vuelve a posición inicial (tolerancia numérica), medio período opuesto, ambos sentidos, luna suma vector del padre, época/tiempo absoluto y suspensión/reanudación, cambio resolución conserva ángulo, movimiento reducido no altera tiempo, cero restante «Finalizando…» hasta servidor. Separar tests del modelo orbital y proyección; contrastar backend/cliente con fixtures T05/T08. Indicador representa ubicación confirmada o progreso ilustrativo, no presencia ajena ni llegada anticipada. No nueva fórmula orbital o algoritmo visual definitivo en cierre.

## 5. Componentes y feedback

Mercancías: cero, variantes, carga especial; capacidad: vacía/llena/reservada/excedida/oculta; combustible: enteros/decimales/capacidad insuficiente; créditos > rango entero seguro; comparadores: favorable/desfavorable/igual; cantidades: mínimo/máximo/cero/entrada inválida/disponibilidad cambiante; transferencias: reservas, capacidad, revisiones; confirmación: doble pulsación, pérdida respuesta y condiciones actualizadas; actividad: inicio/cancelación permitida/progreso/finalizando; misiones: progreso, vencimiento, pendiente entrega; diplomacia: sin puntos privados. Estados loading/ready/refreshing/stale/error/vacío/desconocido/restringido, no mutaciones optimistas ni filtraciones por UI, previews o errores. Revalidación real del backend T13.

Feedback: estado antes del efecto, duplicados y replay/resync sin repetir efectos históricos, prioridad iluminación sin ocultar alertas, máximos de avisos 3/2 y agrupación sin perder persistencia, no bloquear controles ni robar foco. Probar reducción movimiento (preferencia del dispositivo OR usuario), alertas críticas independientes de toasts, efectos detenidos al ocultar/destruir, actividad/combate sigue según servidor. No animaciones/audio v1 que introduzcan reglas nuevas. Confirmar desconexión y resincronización antes de habilitar mutaciones.

## 6. Accesibilidad y objetivos de rendimiento

WCAG AA como objetivo: teclado/foco/orden, etiquetas, iconos no sólo color, tacto (objetivo 44px), alternativas completas a arrastre/gestos y mapas/órbitas, texto ampliado y traducciones reactivas, lectores de pantalla sin anunciar cada fotograma/segundo, movimiento reducido y ausencia de destellos. Pruebas automatizadas y manuales, no garantía de conformidad.

Objetivos iniciales: 60 FPS cuando dispositivo permita (~16.67 ms/fotograma); 30 FPS en dispositivos modestos en interacción normal (~33.33 ms/fotograma). No garantías ni benchmarks. Sin render loops innecesarios en reposo u oculto, liberar recursos al navegar, sin crecimiento continuo injustificado de memoria. T12 fija cargas, hardware representativo, métricas, presupuestos CPU/memoria/tráfico/bundles y mediciones reales, no imponer límites sin datos. Medir sesiones prolongadas y dispositivos móviles, render/inputs y solicitudes. T13 pruebas de integración y accesibilidad; T14 entornos/builds.

## 7. Herramientas y laboratorios de desarrollo

Vitest para lógica/generadores, Angular TestBed para componentes, Playwright para E2E y regresión visual (congelar reloj, semillas, fuentes, viewport, animaciones, comparar por entorno/navegador), DevTools para profiling, dispositivos reales (especialmente móvil/WebKit), showcase Void UI para genéricos. Sin nuevas dependencias decididas aquí.

| Ruta candidata exclusiva de desarrollo | Finalidad |
|---|---|
| `/dev/cockpit` | Cockpit Lab: software, fabricante, iluminación y layout independientes |
| `/dev/celestial` | Celestial Lab: categoría, semilla, parámetros y LOD, generador compartido |
| `/dev/universe` | Mapas sintéticos de distintas escalas |
| `/dev/components` | Componentes del dominio y estados límite |
| `/dev/feedback` | Efectos y avisos con acontecimientos sintéticos |

Reutilizar componentes reales con fixtures sintéticos, sin cuenta, conexión ApiVoid, operaciones de juego ni datos privados. Aislar rutas y dependencias en compilación de desarrollo; no incluirlas en producción ni preview público (no sólo ocultar enlaces). Verificar ausencia en build público. No afectar arquitectura core/game, auth ni stores reales. Bocetos interactivos eran conceptos, generador/PRNG visual de muestra no es algoritmo normativo. Nombres/rutas candidatos, construir con necesidades reales.

## 8. Checklist de aceptación futura por funcionalidad

- [ ] Tokens y coherencia visual.
- [ ] Identidades raciales y estados de cabina aplicables.
- [ ] Móvil/escritorio y adaptación.
- [ ] Accesibilidad y teclado.
- [ ] Internacionalización y formatos exactos.
- [ ] Datos autorizados y confirmados.
- [ ] Errores/desconexiones y recuperación.
- [ ] Limpieza de recursos al salir.
- [ ] Pruebas automatizadas correspondientes.
- [ ] Validación visual y rendimiento.

## 9. Cierre y pendientes

T09.1–10 aprobados, 10/10; T09.1–5 conservan advertencia de recuperación documental parcial; T09.6–10 consolidados desde conversación vigente. Pendientes: detalles perdidos de 1–5, paletas/curvas y geometrías definitivas de fabricante y software, contraste funcional/foco, tokens exactos, PRNG/esquema visual y perfiles congelados, calibración escalas y LOD, arte equipamiento no bélico diferido, UX exacta de margen de viaje interno, pruebas de producción. T10 VoidAdmin, T11 autenticación/seguridad/privacidad, T12 rendimiento/caché/escalabilidad, T13 integración, T14 infraestructura, T15 plan vertical y landing como primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y cierre funcional v0.33.0 parcial. Sin DDL, código Angular, nuevos endpoints/tabla/columna, cambio funcional ni certificación. Siguiente T10 — Aplicación de administración; tras verificar commit v0.26.0, renovar conversación preventivamente y continuar desde docs/continuity.md. No repetir T09.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01.7 recupera T09.1–5. [Validación R01.7–9](../../consolidation/validation/r01-7-9/README.md) contrasta valores opacos y recuentos. 108×8×2=1728 combinaciones teóricas, no pruebas browser. Fase C arte pendiente; T13.10/T15 visual PRNG/LOD, contraste contextual, teclado, lector, PWA, rendimiento.
