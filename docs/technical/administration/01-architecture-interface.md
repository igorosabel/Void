# T10.1 — Arquitectura e interfaz de VoidAdmin

**Estado:** aprobado; consolidado en TDD v0.27.0. [T10](../administration.md) · [T02](../technologies.md) · [T04.6](../admin-api.md) · [T08](../frontend.md) · [T09](../interface.md).

## 1. Aplicación independiente

Repositorio `igorosabel/VoidAdmin`, `https://voidadmin.osumi.es`; ApiVoid como backend y autoridad, MariaDB no accesible directamente desde frontend. Void y VoidAdmin consumen `@osumi/void-ui` sin compartir credenciales, sesión, stores ni conexión jugable. REST administrativo suficiente incluso si WS caído o juego readonly/maintenance, sujeto a disponibilidad de API/DB y políticas de cada acción. WS opcional para invalidación futura, no requisito de acceso ni presencia. No PWA/SW ni SSR inicialmente. No confundir modo configurado con salud técnica.

Toolchain acordada T02: Angular22, TS6, Node26.15.0, SCSS, ESLint, standalone, Signals/RxJS, ngx-translate, tipado explícito incluso valores evidentes, inject() en constructor según convención, Lucide, Vitest/TestBed, Playwright. Angular CDK permitido; sin NgRx, PrimeNG, librerías externas de diseño ni motor gráfico. Verificar versiones al implementar. Cliente propio generado desde contrato administrativo previsto `https://apivoid.osumi.es/openapi/openapi-admin.json`, swagger-to-angular 1.4.0, `--name admin-api --preserve-http-errors` conforme T04.7. Sin duplicado JSON manual ni DTO alternativos; acceso al contrato pendiente T11. No afirmar URL operativa todavía.

## 2. Identidad y layout

**Tema exclusivamente oscuro**, elección expresa del usuario: no tema claro, selector ni detección automática del tema del dispositivo. Void UI permanece genérica y multitema. Apariencia administrativa sobria, sin cabina ni identidades raciales. Logo aprobado posteriormente en T10.2: [SVG exacto](assets/void-admin-logo.svg), V blanca `#e2e7ed`, triángulo invertido `#3689d9`, viewBox 0 0 100 85, usar en acceso, cabecera, menú compacto y adaptar favicon al tamaño; no generar raster innecesario. Texto VoidAdmin y subtítulo de boceto «Universe Management» separados del símbolo; no fijar traducción/tagline como requisito funcional. Arte de diseño, no archivo instalado en VoidAdmin. Tokens, contraste funcional, foco, movimiento reducido y tipografía conforme T09; paleta administrativa final por concretar en implementación.

Cabecera global (identidad, entorno, estado, usuario), menú lateral plegable, migas de pan y acciones de pantalla, RouterOutlet central, barra técnica inferior. Sin barra de actividad de jugador. Escritorio prioritario; responsive con menú desplegable y tarjetas/vistas adaptadas al ancho, operaciones esenciales en móvil y adaptación de tareas complejas sin cambiar permisos. Safe areas, teclado, foco, etiquetas accesibles, evitar pérdida de filtros y estado al cambiar ancho. No duplicar árbol Angular por dispositivo.

## 3. Menú y entorno

| Grupo | Opciones |
|---|---|
| General | Panel general |
| Universo | Jugadores, cartografía, generación procedural |
| Contenidos | Catálogos, reglas y versiones, equilibrio y simulaciones, estadísticas |
| Operaciones | Moderación, operaciones, incidencias, correcciones |
| Administración | Sistema y mantenimiento, comunicaciones, auditoría, colaboradores (sólo OWNER), configuración |

Dos roles aprobados, sin editor dinámico de permisos. Ocultar opción no autoriza ni protege; backend comprueba cada petición. Entorno local/pruebas/producción independiente, identificador permanente contrastado con backend bootstrap; sin selector para cambiar API/DB. Propuesta de señalización desarrollo azul, pruebas ámbar, producción rojo con texto, no sólo color. Una configuración de despliegue por entorno; medidas de seguridad y topología T11/T14.

## 4. Tablas y formularios

`vui-table` genérico recibe columnas/datos y emite eventos de orden, selección/paginación/filtros según contrato futuro; consumidor conoce API, no tabla MariaDB ni negocio. Local para colecciones pequeñas, paginación/orden/búsqueda remota para grandes conforme endpoints; no descargar 100000 jugadores, ni inferir total si cursor no lo aporta. Mantener contexto al volver de ficha; filtros no sensibles en ruta si procede, no PII/secretos/evidencia en URL. Estados loading/ready/refreshing/stale/error/vacío/desconocido, cero real distinto de ausente. Responsive, teclado, accesibilidad y acciones por contexto. No inventar columnas/filtros sin API.

Formularios tipados reutilizables: valor actual/propuesto, validación y consecuencias, motivo/revisión/idempotencia cuando contrato exige, confirmación proporcional. Diferenciar edición ordinaria, acción sensible, corrección compensatoria y publicación de reglas. Preview no muta; no aceptar silenciosamente términos distintos, bloquear doble envío, reconciliar resultado incierto sin retry ciego. Auditoría en backend. Ejemplo de frecuencia de panel en maqueta no implica endpoint nuevo.

## 5. Estado, código y límites

Estados candidatos `AdminSessionState`, `AdminRuntimeState`, `AdminPreferencesState`, `AdminDashboardState`, `AdminDraftState`; preferencias sin tema. Un propietario por representación, Signals privados/escritura controlada y públicos sólo lectura, revisión exacta y generaciones de sesión/consulta; no cargar universo completo al iniciar. Mantener borradores persistentes en servidor; cliente sólo contexto/revisión, no duplicar fuente de verdad. Core no depende de admin/features; servicios de coordinación en dominio o composición, cliente REST generado separado. Preferencias visuales locales no sensibles; sin persistencia de datos administrativos privados por defecto. Errores normalizados, limpieza al revocar/salir/cambiar cuenta, cancelar consultas obsoletas sin cancelar transacción del servidor. Refresco del panel 30s sólo visible según T10.3.

Estructura candidata `src/app/{core/{api,auth,config,errors,guards,interceptors,logging},shared/{components,directives,interfaces,pipes,utils},admin/{state,services,policies,ui},layouts/{auth-layout,admin-layout},features/{auth,dashboard,players,universe,generation,catalogs,rules,balance,statistics,moderation,operations,incidents,economy,integrity,corrections,system,communications,tasks,audit,collaborators,settings}}`, `app.config.ts`, `app.routes.ts`; `src/styles/{foundations,themes,animations,accessibility,utilities}`, `public/{assets,i18n}`. Lazy loading por dominio; construir incrementalmente, nombres candidatos, no copiar frontend de Void ni mover lógica de negocio a librería.

No phpMyAdmin, SQL arbitrario, SSH, despliegue, suplantación de jugador, edición de movimientos históricos o resultados de combate. Operaciones de negocio explícitas según T04.6, validadas, transaccionales y auditadas. Sin cambios de API/esquema/implementación. Próximo T10.2.

## Precisión T10.5 (v0.28.0)

Void y VoidAdmin compartirán además [Void Utils](../void-utils.md), librería TypeScript independiente de Angular, inicialmente generador visual/orbital, geometría y utilidades puras según necesidades reales. Void UI permanece genérica. ApiVoid es autoridad; no compartir secretos, DTO admin ni estado. Cinco proyectos principales, quinto repo/paquete aún no creado. T15 define hitos de implementación.

## Consolidación T10.11 (v0.30.0)

Menú consolidado añade inspección económica e integridad en Operaciones y tareas periódicas en Administración; Outbox/procesos dentro de Sistema y mantenimiento. Véase [cierre T10](11-validation-closure.md). Nombres candidatos; mismos permisos en móvil/escritorio. Laboratorios /dev/components, /dev/dashboard, /dev/forms, /dev/diagnostics con fixtures sintéticos, excluidos de compilación producción. No implementación.
