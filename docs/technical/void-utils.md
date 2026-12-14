# Void Utils — Librería compartida de utilidades de Void Universe

**Decisión:** el usuario aprueba en T10.5 extraer el generador orbital/visual y otros elementos reutilizables a una librería independiente «Void Utils», diseñada para tree shaking. TDD v0.28.0. [Arquitectura](architecture.md) · [Tecnologías](technologies.md) · [T10.5](administration/05-universe.md) · [T09.6](interface/06-interstellar-map.md) · [T09.7](interface/07-orbital-monitor.md).

## Identidad y límites

Propuesta aceptada en el avance del bloque: paquete `@osumi/void-utils`, repositorio `osumionline/void-utils`, primera versión `0.1.0`, TypeScript, MIT, Vitest. No se ha creado ni publicado el repo/paquete; verificar disponibilidad y concretar toolchain/empaquetado al inicializar en T15. Cinco proyectos principales: Void y VoidAdmin consumen Void UI (Angular genérico) y Void Utils (utilidades de dominio/presentación puras); ApiVoid sigue siendo autoridad y motor. No dependencia Angular, RxJS, servicios REST, DTO de transporte, estado de sesión, DOM, renderer ni UI en Void Utils; interfaces puras de entrada/salida y adaptadores de cada consumidor. Void UI permanece genérica, no depende de Void Utils por conveniencia. No mover lógica autoritativa del servidor a TS ni crear motor de juego alternativo. Sin secretos, semilla maestra/privada de nodo, configuraciones privadas o datos administrativos en código distribuido.

## Módulos candidatos

| Módulo | Responsabilidad |
|---|---|
| celestial | Generador gráfico versionado de estrellas/planetas/lunas: geometría tipada, perfiles/primitivas visuales, subsemillas y LOD; no HTML ejecutable |
| orbital | Posiciones y proyecciones orbitales de presentación con instante explícito, sin timers ni reloj global |
| geometry | Vectores, distancias y transformaciones puras |
| cartography | Coordenadas BIGINT, ancla local, regiones, proyección/inversa y límites |
| random | PRNG determinista exclusivamente visual; no RNG privado de generación ni criptografía de seguridad |
| numbers | Utilidades exactas para strings BIGINT/DECIMAL según contratos, sin redondeo silencioso |
| time | Funciones puras de fechas, períodos y duraciones, sin timers ni autoridad temporal |

Candidatos, incorporar sólo reutilización real; no crear todos los directorios vacíos ni compromiso de incluirlos todos en v0.1.0. Primer uso concreto generador visual y orbital común. Mantener compatibilidad con visual_seed/version/parameters persistidos, perfil histórico, misma geometría/colores entre apps, no exigir raster idéntico. Mismo algoritmo y versiones, separar RNG por ámbito/LOD; no nombre/idioma/fecha/viewport como semilla. Render SVG Angular y IDs por instancia en consumidor. Previsualización temporal admin usa mismo cálculo con instante alternativo, no afecta estado ni tiempo servidor. Fórmulas orbitales compartidas por contrato con PHP, verificar con vectores cruzados; API decide viajes, costes y resultados. Proyección cartográfica exacta antes de pasar delta acotado a number. No compartir proyecciones de datos admin con cliente juego.

## Empaquetado y tree shaking

ESM, exports tipados explícitos, módulos acotados, sin efectos secundarios al importar ni inicializaciones globales, dependencias mínimas. `sideEffects: false` sólo tras comprobar que es veraz; no prometer que por sí solo elimina código. Propuesta de subpaths `@osumi/void-utils/celestial`, `/orbital`, `/cartography` y otros según necesidad, sin deep imports internos. Ejemplos de nombres candidatos `CelestialVisualGenerator`, `calculateOrbitalPosition`, `projectMapPosition`; no APIs definitivas. TS estricto, tipos explícitos, ESLint, código/docs inglés conforme ecosistema, Vitest. Versionado de paquete distinto de visual_version, preservar implementaciones históricas, no cambiar identidad de planetas previos al actualizar npm.

Pruebas previstas: unitarias/determinismo, vectores PHP/TS donde proceda, bigint/negativos/límites, mismo resultado entre consumidores, sin DOM/Angular, no side effects al importar, generación estable por LOD/idioma/tamaño, casos de órbitas/instantes, compatibilidad empaquetado. Construir fixtures consumidores con importaciones parciales, inspeccionar grafo/artefactos de producción y comparar tamaño/módulos incluidos para confirmar eliminación de no usados; presupuestos T12/T13/T15. No se ha compilado ni comprobado tree shaking todavía. Sin nueva dependencia instalada, sin cambios de esquema o API. T15 define hitos de creación, dependencia y publicación incremental junto a Void UI.

## Precisión T11.9 (v0.33.0)

PRNG exclusivamente visual con `visualSeed` autorizada y `visualVersion`, semilla independiente de 16 bytes persistida en materialización por ApiVoid (preservar fijas de objetos manuales). No derivar directamente de semilla privada de nodo, no incorporar claves ni RNG de acontecimientos, no authority económica. Misma geometría por versión/parámetros; no exigir raster idéntico. [Criptografía](security/09-cryptography-secrets.md).

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.10](testing/10-frontend-ui-pwa.md). T13.10: 36 UIVAL previstos; Vitest/TestBed/Playwright y dispositivos físicos, 108 cabinas×8 viewports×2 movimientos=1728 combinaciones teóricas, cobertura estructural completa en cambios visuales relevantes y capturas selectivas, WCAG AA objetivo, pseudolocalización dev-only, pruebas paquetes consumidores, mapa BigInt/LOD, órbita determinista/reloj, dos builds PWA, labs excluidos. Admin sin SW, preview sin juego, dispositivos modernos. PRNG visual/perfiles/escala, tolerancias, watchdog repetido/umbral de corrección y versiones mínimas pendientes; no pruebas Angular ni dispositivos ejecutadas.
