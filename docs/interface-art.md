# Void Universe — Identidad gráfica y recursos de interfaz

**Fases A y B aprobadas y publicadas · v0.32.1 · 8 de diciembre de 2026.** Complementa [interfaz y experiencia](interface-ux.md). Fase C (equipo no bélico) pendiente. Mantener el flujo habitual: documentación primero, propuesta de prompt, generación, validación, conversión y subida por el usuario.

## 1. Identidad corporativa neutral

| Recurso | Archivo publicado en `docs/branding/` | Uso |
|---|---|---|
| Logotipo horizontal | `logo.png` | Cabecera y acceso |
| Símbolo independiente | `symbol.png` | Identidad del juego, base del icono y favicon |
| Versión monocromática | `logo-monochrome.png` | Documentos/fondos donde convenga |
| Icono de aplicación | `app-icon.png` | PWA y acceso directo |
| Favicon | `favicon.png` | Pestañas y marcadores del navegador |

Una identidad coherente, independiente de las siete civilizaciones. Símbolo legible a tamaños reducidos, icono y favicon derivados del mismo. No confundir los símbolos orbitales provisionales de los wireframes con logotipo aprobado. El usuario aprobó la segunda versión del logotipo: símbolo de sistema estelar (sol central, tres órbitas circulares segmentadas y planetas), texto VOID UNIVERSE geométrico en una línea, blanco/plata con acentos azul hielo. Logotipo y símbolo con fondo transparente previsto; versión monocromática blanca; icono cuadrado opaco azul casi negro con margen seguro; favicon de alto contraste simplificado. Los PNG son originales de diseño. Las variantes técnicas PWA (192/512 px, icono Apple y máscara cuando corresponda) y favicon ICO (16/32/48 px) se derivarán y comprobarán durante el desarrollo; no se han generado todavía. No se presupone identidad exacta píxel a píxel entre las variantes generadas.

## 2. Cabeceras apaisadas de instalaciones

El usuario solicitó imágenes horizontales específicas para taller, hangar personal y base avanzada al validar las pantallas. Aprobadas 18, una por tipo y civilización jugable. Complementan, no sustituyen, las 48 imágenes cuadradas existentes. No estirar ni recortar automáticamente las cuadradas para hacer las nuevas. Misma identidad arquitectónica de [catálogo](installation-catalog.md); composición horizontal adecuada a cabecera, sin textos, cifras, interfaz ni marco integrado. El retrato del NPC se presenta aparte en la UI. Una imagen de taller por raza independientemente de categoría; una de hangar por raza independientemente de nivel; una de base por raza independientemente de nivel. No generar otras cabeceras por ahora; las demás instalaciones reutilizan su imagen cuadrada en una composición adecuada. El aspecto del marco exterior sigue determinado por la nave activa, no por el establecimiento.

| Civilización | Taller | Hangar | Base | Dirección visual |
|---|---|---|---|---|
| Humanos | Publicado | Publicado | Publicado | Industrial modular, acero/grafito, azul, señalización de seguridad |
| Nexari | Publicado | Publicado | Publicado | Precisión sintética, plata/grafito, geometría recta, automatización |
| Varkhan | Publicado | Publicado | Publicado | Robusta, metal oscuro, cobre/bronce, ámbar |
| Aqualis | Publicado | Publicado | Publicado | Curvas orgánicas, nácar/metal, turquesa; no entorno submarino obligatorio |
| Elyth | Publicado | Publicado | Publicado | Ligera, refinada, marfil/plata, lavanda |
| Kryon | Publicado | Publicado | Publicado | Mineral facetada, cristal tecnológico, dorado/ámbar |

Tres lienzos de trabajo aprobados, de proporción general 3:2, dos columnas y tres filas, sin separadores; celdas apaisadas de proporción objetivo 9:4. Orden por filas Humanos/Nexari, Varkhan/Aqualis, Elyth/Kryon. El usuario los recortó, convirtió a WebP, renombró y publicó. Rutas: `docs/installations/<family>/<family>-banner-<race>.webp`, familias `workshop`, `hangar`, `outpost`; slugs `humans`, `nexari`, `varkhan`, `aqualis`, `elyth`, `kryon`. Taller interior con banco y componentes, hangar interior con nave ambiental (no representa necesariamente la activa), base exterior sobre terreno rocoso neutro con plataforma vacía y sin naves. Sin personajes ni servicios jugables nuevos. Comprobar dimensiones reales y adaptación responsive durante desarrollo.

## 3. Equipamiento no bélico

Pendiente hasta cerrar catálogo funcional/estadísticas de navegación y extracción. No fijar recuento final de ilustraciones aún.

| Familia | Variantes previstas en bloque 05 |
|---|---|
| Motor de pulso | Equilibrado, rápido, eficiente |
| Hipermotor | Equilibrado, rápido, eficiente, salto múltiple |
| Depósito Veltrio | Cinco categorías |
| Depósito Astralio | Cinco categorías |
| Almacenamiento | Cinco categorías |
| Extractor mineral | Cinco categorías |
| Extractor gaseoso | Cinco categorías |

Distribución de variantes de motores por categoría pendiente. Mantener compatibilidad universal y lenguaje gráfico de [componentes de combate](combat-components.md), sin variantes raciales. No asignar estadísticas por apariencia.

## 4. Reutilización y elementos vectoriales

325 WebP publicados: 18 cabeceras apaisadas y los 307 WebP anteriores: 7 emblemas + 7 ilustraciones raciales + 36 avatares + 36 naves jugables + 5 Nul + 25 recursos + 108 NPC + 35 componentes de combate + 48 instalaciones. Más cinco PNG de identidad corporativa: 330 recursos en total, sin recortes pendientes. Generador SVG de estrellas/planetas/lunas, mapa, órbitas, indicador de nave, marcos geométricos de seis fabricantes, iconos, efectos tácticos e insignias de logros se desarrollan como elementos reutilizables; no cuentan como nuevas ilustraciones individuales. No cabinas realistas, 36 interiores distintos, arte por nivel de hangar/base, 42 imágenes de logros ni 50 de vestigios. Sonido y música reservados a v2.

## 5. Verificación y próximo paso

Árbol de `main` verificado el 8 de diciembre de 2026: `80af178aa16dd71f36e1030cf48ea7a772afcde4`. 330 recursos publicados (325 WebP y 5 PNG), con las 18 cabeceras y los cinco PNG de identidad en las rutas acordadas y tamaños no nulos. Sin lienzos gráficos pendientes. Comprobación de rutas, extensiones y tamaños; no se han inspeccionado los binarios remotos, dimensiones ni transparencia.

Fases A y B cerradas. Siguiente bloque 16 — Administración y equilibrio. Fase C tras catálogo funcional definitivo. No iniciar código hasta acordar diseño y planificación.


## Consolidación R01.1–3 y T13 — v0.38.0

Fase C delimitada y aprobada [R01.2](consolidation/02-components.md): 58 WebP pendientes, doce familias (once ×5 + Relay III–V ×3), tecnología universal, estilo de combate. 330 publicados actuales; 388 proyección, no generado ni subido. Preparar prompts, geometrías, rutas y revisión en R01.8. No alterar arte publicado ni generar variantes por raza.
