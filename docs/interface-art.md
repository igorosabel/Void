# Void Universe — Identidad gráfica y recursos de interfaz pendientes

**Plan aprobado · v0.32.0 · 8 de diciembre de 2026.** Complementa [interfaz y experiencia](interface-ux.md). No contiene arte generado ni nombres de archivo definitivos. El usuario aprobará cada diseño antes de publicarlo. Mantener el flujo habitual: documentación primero, propuesta de prompt, generación, validación, conversión y subida por el usuario.

## 1. Identidad corporativa neutral

| Recurso | Cantidad de entregables de referencia | Uso |
|---|---:|---|
| Logotipo horizontal | 1 | Cabecera y acceso |
| Símbolo independiente | 1 | Identidad del juego, base del icono y favicon |
| Versión monocromática | 1 | Documentos/fondos donde convenga |
| Icono de aplicación | 1 | PWA y acceso directo |
| Favicon | 1 | Pestañas y marcadores del navegador |

Una identidad coherente, independiente de las siete civilizaciones. Símbolo legible a tamaños reducidos, icono y favicon derivados del mismo. No confundir los símbolos orbitales provisionales de los wireframes con logotipo aprobado. Formatos, resoluciones, variantes claras/oscuras si necesarias, área segura, transparencia, nombres y rutas se concretan al diseñar; los cinco entregables no necesariamente son cinco ilustraciones diferentes ni limitan las variantes técnicas necesarias para PWA/favicon.

## 2. Cabeceras apaisadas de instalaciones

El usuario solicitó imágenes horizontales específicas para taller, hangar personal y base avanzada al validar las pantallas. Aprobadas 18, una por tipo y civilización jugable. Complementan, no sustituyen, las 48 imágenes cuadradas existentes. No estirar ni recortar automáticamente las cuadradas para hacer las nuevas. Misma identidad arquitectónica de [catálogo](installation-catalog.md); composición horizontal adecuada a cabecera, sin textos, cifras, interfaz ni marco integrado. El retrato del NPC se presenta aparte en la UI. Una imagen de taller por raza independientemente de categoría; una de hangar por raza independientemente de nivel; una de base por raza independientemente de nivel. No generar otras cabeceras por ahora; las demás instalaciones reutilizan su imagen cuadrada en una composición adecuada. El aspecto del marco exterior sigue determinado por la nave activa, no por el establecimiento.

| Civilización | Taller | Hangar | Base | Dirección visual |
|---|---|---|---|---|
| Humanos | Pendiente | Pendiente | Pendiente | Industrial modular, acero/grafito, azul, señalización de seguridad |
| Nexari | Pendiente | Pendiente | Pendiente | Precisión sintética, plata/grafito, geometría recta, automatización |
| Varkhan | Pendiente | Pendiente | Pendiente | Robusta, metal oscuro, cobre/bronce, ámbar |
| Aqualis | Pendiente | Pendiente | Pendiente | Curvas orgánicas, nácar/metal, turquesa; no entorno submarino obligatorio |
| Elyth | Pendiente | Pendiente | Pendiente | Ligera, refinada, marfil/plata, lavanda |
| Kryon | Pendiente | Pendiente | Pendiente | Mineral facetada, cristal tecnológico, dorado/ámbar |

Formato apaisado aprobado; proporción exacta, resolución, composición y rutas pendientes de propuesta gráfica (no imponer 16:9 sin validación). El catálogo actual se mantiene WebP. Verificar legibilidad del contenido al recortar/adaptar en móvil y escritorio. Reutilizar referencias de las imágenes ya aprobadas.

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

307 WebP existentes: 7 emblemas + 7 ilustraciones raciales + 36 avatares + 36 naves jugables + 5 Nul + 25 recursos + 108 NPC + 35 componentes de combate + 48 instalaciones. Sin recortes pendientes de esos recursos. Generador SVG de estrellas/planetas/lunas, mapa, órbitas, indicador de nave, marcos geométricos de seis fabricantes, iconos, efectos tácticos e insignias de logros se desarrollan como elementos reutilizables; no cuentan como nuevas ilustraciones individuales. No cabinas realistas, 36 interiores distintos, arte por nivel de hangar/base, 42 imágenes de logros ni 50 de vestigios. Sonido y música reservados a v2.

## 5. Próximo paso

Tras publicación de v0.32.0 por el usuario, comenzar identidad corporativa (primero concepto/logotipo y símbolo, validar antes de derivar icono/favicon/monocromo); después 18 cabeceras apaisadas. No generar nuevos componentes hasta cerrar su catálogo. Actualizar estado y rutas solo después de validación y publicación. Después bloque 16 Administración y equilibrio. No iniciar código.
