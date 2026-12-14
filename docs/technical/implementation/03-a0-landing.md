# T15.3 — A0: Landing pública

**Aprobado por el usuario · TDD v0.49.0 · 14/12/2026.** [Plan T15](../implementation-plan.md) · [T09.4](../interface/04-landing.md) · [R01.7: textos](../../consolidation/09-landing-copy.md) · [R01: diseño visual](../../consolidation/08-interface-design.md). No implementación hasta aprobar T15 completo. A0 no publicado ni validado.

## Objetivo y alcance

https://void.osumi.es, escaparate profesional y presentación pública de videojuego persistente procedural compartido. Angular22 estático, sin ApiVoid/MariaDB/WS, sin registro/login jugable, sin PWA/SW, sin Void UI/Utils ni librerías cliente pendientes. No inicializar transportes, incluir módulos jugables o copiar docs completos. Reutilizar home al lanzamiento A3 con CTA de acceso sólo tras autorización. Preview independiente del futuro build jugable privado https://void-dev.osumi.es. No basta ocultar botón: comprobar exclusión real en artefacto. Sin SSR/Node permanente, sin nuevo servicio.

| Orden | Sección y ancla |
|---|---|
| 1 | hero — «El universo está por descubrir.» Subtítulo aprobado, Próximamente como estado no botón inerte. |
| 2 | history — La Gran Ruptura, «Toda conexión tiene una historia.» |
| 3 | pillars — Recursos, Comercio, Exploración, Combate. |
| 4 | civilizations — Humanos, Nexari, Varkhan, Aqualis, Elyth, Kryon. |
| 5 | nul-threat — Nul, amenaza no jugable; no causalidad definitiva ni conquista. |
| 6 | ecosystem — «Un universo construido desde el código.» Enlaces reales. |
| 7 | status — «Cada jugador escribe su propia historia. Entre todos construyen el universo.» |

Usar textos ES aprobados de R01.7 sin rediseñar lore, conservar exploración procedural en universo compartido, experiencias distintas sin mundos por cuenta. GitHub Void, ApiVoid, VoidAdmin, Void UI, OFW, plugin-websocket y swagger-to-angular; otros paquetes/contratos sólo si realmente disponibles y verificados, no URLs inventadas. Sin porcentajes públicos, fecha/promesa de lanzamiento ni funcionalidades presentadas como operativas; sin llamadas GitHub dinámicas. Cabecera y pie con navegación y contacto/términos/privacidad. Anclas directas, historial navegador y regreso a home. Tres rutas `/`, `/terms`, `/privacy`; no login ni registro. Gestionar rutas desconocidas sin confundir recursos 404 con navegación SPA.

## Diseño y gráficos

Tema oscuro neutral, estilo cinematográfico coherente, azul hielo/blanco/plata, Nul diferenciado; máximo1280px, fondos ancho completo, pilares4/2/1 y civilizaciones3/2/1 según espacio, puntos de ruptura por composición. Jerarquía, transiciones discretas, sin vídeo/música/3D/animación permanente, reduced motion. Esquemas del chat no arte final. No generar nuevos originales; usar oficiales.

| Fuente original | Uso |
|---|---|
| docs/branding/logo.png | Logotipo horizontal |
| docs/branding/symbol.png | Símbolo |
| docs/branding/favicon.png | Derivados favicon |
| docs/races/{humans,nexari,varkhan,aqualis,elyth,kryon}/images/civilization.webp | Tarjetas de seis razas |
| docs/races/{humans,nexari,varkhan,aqualis,elyth,kryon}/images/emblem.webp | Emblemas |
| docs/races/_nul/images/civilization.webp y emblem.webp | Amenaza Nul |

Rutas y tamaños revisados, no dimensiones/binarios/transparencia. Siete ilustraciones ~16.5 MB decimales (16,522,752 bytes), favicon original ~1.55 MB; no servir originales grandes directamente. Generar variantes optimizadas según uso con script Python reproducible, conservar originales, comprobar composición/calidad/dimensiones y hashes; public/assets/landing sólo seleccionadas, tamaños responsive, srcset/sizes, reserva espacio, lazy/async salvo imagen principal prioritaria. Favicon ICO 16/32/48 u opciones equivalentes verificadas, no PWA iconos obligatorios A0. Posible uso de nave aprobada o composición social de arte existente. No producir nuevo arte ni cambiar inventario388.

## Estructura inicial candidata

```text
Void/
  docs/                        # conservar originales y diseño
  public/
    assets/landing/
    i18n/es/
    favicon.ico
    robots.txt
    sitemap.xml
  src/
    app/features/public/home/  # siete componentes de sección
    app/features/public/legal/
    styles/
    index.html
    main.ts
  .github/workflows/
  angular.json
  package.json
  package-lock.json
  README.md
  cortar_lienzos.py
  png_a_webp.py
```

Inicializar sin sobrescribir docs/scripts, standalone SCSS TypeScript explícito ESLint inglés en código. ngx-translate desde inicio, ES único comprometido, sin selector de idiomas inexistentes. Claves public.home.{hero,history,pillars,civilizations,nulThreat,ecosystem,status}, public.footer, public.legal. Cambio de idioma cuando segunda traducción completa; no textos de templates sin i18n. No crear guards, servicios ni estados de juego prematuros. Build preview separado, futuro jugable/PWA según perfiles T08/T14. Títulos/descripción/canonical/idioma/Open Graph/imagen social/robots/sitemap; comprobar indexabilidad y compartir real, no prometer posición ni prerender no validado. Privado no indexable, robots no acceso.

## Legal y publicación

/terms y /privacy públicas, tema/idioma/fecha/vigencia/versión y contacto confirmado. A0 información aplicable al sitio de presentación, no aceptación de participación por visita. T15.4 aceptación versionada para juego, distinta de privacidad y consentimiento. Sin newsletter, formularios, lista espera, analítica externa, píxeles o publicidad. Determinar avisos/consentimiento según uso real y normativa; no declarar conformidad legal sin revisión. Gmail único dedicado todavía sin dirección, no ejemplo público; puede desarrollarse sin ella, no publicar hasta confirmar contacto y revisión legal aplicable (responsable/derechos/licencias/proveedores y datos reales). No SMTP en A0.

GitHub Actions T13.11/T14.6: push autorizado, npm ci, lint/typecheck/test, build preview, validar artefacto, despliegue Plesk, post-check; no desplegar PR ni CI fallida, permisos mínimos, secretos restringidos, host key verificada, sin llave general/root, serializar y preservar anterior, no borrar chunks antes de activar. Sin compilar en OVH habitualmente. Nginx/Plesk sólo artefacto, HTTPS y rutas directas, MIME y 404 recursos, caché coherente, CSP específica preview sin API/WS/SW, cabeceras T11/T14. No tocar otros vhosts. Validar DNS/TLS/host/config y rollback al implementar; usuario confirma dominios creados, no comprobación efectiva. Habilitar CD sólo tras validar contenido/config/publicación. No nuevo servicio backup.

## Rendimiento y accesibilidad

T12.8 JS+CSS inicial sin compresión 350 KiB warning/500 KiB error, estilos componente8/16 KiB, medir imágenes y chunks aparte, unidades builder comprobar. CWV P75 real LCP≤2.5s, INP≤200ms, CLS≤0.1; laboratorio no campo, no tracking externo. WCAG AA objetivo: contraste, teclado, foco, semántica, alt, zoom, reduced motion, responsive. Lighthouse, DevTools, Playwright y navegador/dispositivo físico según disponibilidad; registrar alcance y evidencia, no certificar por test automatizado. Verificar seguridad, ausencia peticiones API/WS, registro SW y código exclusivamente jugable. Sin resultados todavía.

## Tareas A0 (no nuevos niveles ni casos T13)

| ID | Tarea |
|---|---|
| A0.1 | Angular, dependencias/config/README. |
| A0.2 | Identidad, estilos, imágenes optimizadas/favicon. |
| A0.3 | Estructura, navegación/i18n. |
| A0.4 | Siete secciones. |
| A0.5 | Páginas legales/contacto. |
| A0.6 | SEO y presentación. |
| A0.7 | Pruebas, accesibilidad/rendimiento. |
| A0.8 | Actions, Plesk y publicación. |
| A0.9 | Validación conjunta, primera release y cierre. |

## Criterios de aceptación (0 ejecutados)

- [ ] Siete secciones implementadas.
- [ ] Textos/arte aprobados.
- [ ] Ordenador/móvil correctos.
- [ ] Enlaces a repositorios correctos.
- [ ] Términos y privacidad accesibles.
- [ ] Información legal/contacto confirmados.
- [ ] Sin llamadas backend ni WS.
- [ ] Sin SW jugable.
- [ ] Build excluye módulos privados.
- [ ] Pruebas/presupuestos aplicables superados.
- [ ] HTTPS/seguridad/rutas directas verificadas.
- [ ] GitHub Actions despliega correctamente.
- [ ] Versión y evidencias documentadas.

Aplicar DoD T13.12, manifiesto del artefacto y rollback T14; P0/P1 bloqueantes aplicables, criterios no aplicables justificados. No duplicar 288 T13/105 PERF/22 SEC/130 INF. No contar aprobación de plan como release ni pruebas superadas. A0 primera versión pública de presentación, no lanzamiento v1 ni acceso jugable. Siguiente T15.4 antes de implementación.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

[T15.4](04-legal-terms.md) aprobado: originales legales versionados estáticos, /terms y /privacy y consulta histórica por versión; A0 sin aceptar participación ni API. Contacto y revisión legal aplicable pendientes; no adelantar código de juego.
