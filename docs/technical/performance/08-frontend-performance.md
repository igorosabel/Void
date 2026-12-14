# T12.8 — Rendimiento de Angular y recursos gráficos

**TDD v0.37.0 · aprobado como diseño.** [T08](../frontend.md) · [T09](../interface.md) · [T11](../security.md). Angular22 zoneless, Signals, SCSS, Void UI y Void Utils, SVG mapa/órbitas, WebP/PNG, CSS/WAAPI/rAF; no motor gráfico externo, SSR ni nueva dependencia. Preview landing no incluye código jugable; no confundir lazy con control de acceso. Cabina persistente, terminales lazy routes, @defer dentro de pantallas, precarga selectiva tras bootstrap y conexión, no descargar todo ni competir con peticiones esenciales. Evitar imports con efectos; medir tree shaking de librerías en consumidor compilado; Void Utils puro TS, independiente Angular/DOM/transporte.

## Budgets candidatos

JS+CSS inicial sin compresión: preview warning350/error500KiB; Void y VoidAdmin500/750KiB; anyComponentStyle8/16KiB. Registrar también comprimido y lazy chunks, verificar unidades efectivas del builder al implementar (ej. maximumWarning 500kb y maximumError 750kb, ajustar si unidad difiere). No reducir inicial desplazando todo a login. Signals especializadas T08, computed para derivados, effect sólo efectos, sin copias monolíticas, referencias inmutables y track por ID estable en @for, no $index para colecciones mutables. No cálculos pesados en templates. Objetivos 60FPS (~16,67ms), 30FPS (~33,33ms) móvil modesto, no exigir120. Sin render loop oculto o innecesario.

## Cartografía

SVG inicial, LOD general (puntos), regional (sistemas y enlaces), detalle (nombres/distancias/indicadores). Misma escala/coordenadas autorizadas, proyección exacta BigInt antes de convertir diferencias locales; culling conserva conexiones que cruzan viewport, ruta/selección y accesibilidad mediante listado/teclado/táctil. Candidato margen25% por lado, debounce200ms, hasta2 peticiones regionales en curso; cámara visual inmediata, rAF durante interacción si necesario, no HTTP por píxel. Mantener cobertura por región/consulta y distinguir incompleta/pendiente/vacía/error; paginar hasta completa, generaciones y revisiones, cancelar/descartar obsoletas, no filtrar búsqueda global a región accidentalmente, sin persistir mapa privado. Sintéticos 100/1k/10k/100k conocidos: medir visibles/DOM, tiempos, memoria y SQL, no montar todo ni declarar capacidad. Canvas/híbrido sólo tras culling/LOD si medición justifica, mantener renderer independiente de datos.

## Monitor orbital

Geometrías deterministas por semilla visual, versión, perfil y parámetros autorizados, misma identidad en LOD simplificado/detallado, conservar versión anterior. Generar al cargar, reutilizar formas tipadas SVG (no innerHTML arbitrario); mover grupos por transformación, IDs SVG únicos. Reloj común, posición por fecha absoluta, no integrar desplazamiento frame a frame. Contadores1Hz, combate10Hz según T08; órbita visible10Hz candidato, incrementar/interpolar si saltos; arrastre/zoom hasta frecuencia pantalla, animaciones rAF/CSS/WAAPI según necesidad, sin ticks gráficos ocultos, movimiento reducido. No simular tiempo suspendido ni alterar reglas. Web Workers aplazados hasta medir generación y coste transferencia/CSP.

## Imágenes, listados y animaciones

Inventario330 (325 WebP,5 PNG), no descargar todo. RGBA8 aproximación ancho×alto×4 bytes: 30 imágenes512²=30MiB,1024²=120MiB, no consumo real garantizado (GPU/cachés/copias). Variantes sólo necesarias: iconos64–128px, miniaturas128–256, tarjetas256–512, detalles512–1024, fondos según composición. No cinco variantes obligatorias; scripts existentes, contenido/hash y permisos original, sin inspección actual de dimensiones. Reservar dimensiones/aspect ratio, loading lazy y decoding async cuando proceda, srcset/sizes, prioridad alta selectiva para imagen principal landing (no lazy). Paginación de API distinta de virtualización DOM; CDK permitido sólo si aporta valor, mantener foco y accesibilidad. CSS variables iluminación, transform/opacidad preferentes, limitar filtros/brillos/desenfoque y will-change permanente, no sacrificar estética ni reduced motion.

## PWA y ciclo de vida

Prefetch shell e iconos esenciales; lazy chunks/idiomas/arte estático público adicional, controlar orden/patrones en ngsw-config.json y comprobar manifest ngsw.json generado (no prefetch indiscriminado). dataGroups:[], API privada y recursos protegidos excluidos, no-store, sin offline juego ni replay. Actualización controlada T08/T11, no PWA admin inicial. DestroyRef/takeUntilDestroyed cuando proceda, cancelar timers/rAF/observers, revokeObjectURL, liberar geometría y consultas obsoletas; conexión, cabina y reloj ciclo superior. Al cambiar identidad limpiar datos privados/descartar respuestas anteriores.

## Medición

DevTools Performance/Memory, Angular DevTools, Lighthouse, Safari Web Inspector, Playwright, CLI budgets. Landing referencias CWV LCP≤2,5s, INP≤200ms, CLS≤0,1 en P75 visitas reales; laboratorio no equivale a campo, sin tracking externo. Juego: cambio terminal cargado sin API150ms, feedback selección100ms, 60/30FPS según dispositivo, investigar tareas >50ms, sin crecimiento sostenido injustificado, cero bucles gráficos ocultos. No imponer MiB universal entre navegadores. Windows Chrome/Edge, iPhone Safari y PWA instalada, Android Chrome y tablet moderna según disponibilidad; no iOS9. Laboratorios T09 dev-only para map/visual generation, excluidos de builds preview/jugable. No compilación, medición dispositivos ni nuevos activos en diseño. Umbrales ajustables.
## Escenarios previstos (sin ejecutar)

| ID | Comprobación |
|---|---|
| UIPERF-01 | Tamaño de builds y chunks |
| UIPERF-02 | Tree shaking Void UI y Void Utils |
| UIPERF-03 | Carga diferida de terminales |
| UIPERF-04 | Actualizaciones aisladas de Signals |
| UIPERF-05 | Identidad estable de colecciones |
| UIPERF-06 | Rendimiento del mapa por volumen |
| UIPERF-07 | Culling y niveles de detalle |
| UIPERF-08 | Consultas regionales durante desplazamiento |
| UIPERF-09 | Generación procedural de geometrías |
| UIPERF-10 | Animación orbital y reloj común |
| UIPERF-11 | Imágenes y memoria decodificada |
| UIPERF-12 | Listados extensos y virtualización |
| UIPERF-13 | Animaciones y movimiento reducido |
| UIPERF-14 | Carga y actualización PWA |
| UIPERF-15 | Liberación de recursos tras navegación |
| UIPERF-16 | Sesiones prolongadas en dispositivos reales |

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.10](../testing/10-frontend-ui-pwa.md). T13.10: 36 UIVAL previstos; Vitest/TestBed/Playwright y dispositivos físicos, 108 cabinas×8 viewports×2 movimientos=1728 combinaciones teóricas, cobertura estructural completa en cambios visuales relevantes y capturas selectivas, WCAG AA objetivo, pseudolocalización dev-only, pruebas paquetes consumidores, mapa BigInt/LOD, órbita determinista/reloj, dos builds PWA, labs excluidos. Admin sin SW, preview sin juego, dispositivos modernos. PRNG visual/perfiles/escala, tolerancias, watchdog repetido/umbral de corrección y versiones mínimas pendientes; no pruebas Angular ni dispositivos ejecutadas.
