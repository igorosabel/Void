# T08.2 — Organización por funcionalidades

**Aprobado · TDD v0.22.0.** [Índice](../frontend.md). Estructura candidata, no archivos creados.

```text
Void/
  docs/                     # documentación y arte fuente, no copiar íntegro al build
  public/{assets,i18n,icons}/
  public/{favicon.ico,manifest.webmanifest}
  src/
    app/
      core/{auth,config,connection,errors,guards,i18n,interceptors,logging,storage,time,updates}/
      shared/{components,directives,pipes,models,utils}/
      services/{game-api,void-websocket}/
      layouts/{public-layout,onboarding-layout,game-layout}/
      game/{session,synchronization,player,universe,navigation,operations,ships,inventory,economy,installations,combat,missions,progression,communications}/
      features/
      app.component.ts
      app.config.ts
      app.routes.ts
    environments/
    styles/
    index.html
    main.ts
    styles.scss
  e2e/
  angular.json
  eslint.config.js
  package.json
  package-lock.json
  tsconfig.json
  README.md
```

`core` infraestructura transversal sin componentes; `services` exclusivamente código generado (game-api.service.ts y void-websocket/{service,models,events,validators,contract,manifest} con nombres T07.9). `game` servicios y estado que sobreviven terminales; `features` páginas, filtros, formularios, rutas, modelos y servicios de vista. `layouts` estructuras permanentes. Ejemplo game/economy/wallet.state.ts, wallet.service.ts, wallet.models.ts y specs. GameLayout contiene cockpit-header, cockpit-navigation, cockpit-frame, ship-status, activity-bar, critical-alerts; no resuelve negocio.

Features candidatos: public/{home,login,register,verify-email,recover-password,maintenance}; account; onboarding; universe; system; ship; inventory; installations/{local,known,workshop,commercial-center,shipyard,hangar,advanced-base}; bazaar; trade; combat; missions; progression; social/{friends,players,messages}; notifications; activity-log; settings; help. Rutas frontend no obligan a coincidir literalmente con nombres de carpetas; character puede componer progression/activity-log. Cada funcionalidad rutas independientes y carga diferida. Ejemplo features/bazaar/bazaar.routes.ts, pages/{bazaar-market,bazaar-listing-detail,bazaar-my-listings,bazaar-my-bids,bazaar-collections}, components/{listing-card,listing-filters,create-listing-dialog,place-bid-dialog,collection-dialog}, services/bazaar-search.service.ts y models/bazaar-filters.model.ts. Cada componente en su carpeta, .component.ts/.html/.scss/.spec.ts juntos. Sufijos explícitos .service.ts/.model.ts/.state.ts. Home contiene hero, game-pillars, civilizations, coming-soon y sección repositorios.

`shared` sólo reutilización real específica Void (race-emblem, resource-icon, credit-amount, ship-class-badge, reputation-indicator); genérico en void-ui; propio terminal en feature. No convertir shared en almacén indiscriminado. `src/styles/foundations` reset, typography, spacing, breakpoints; `themes/software` seis SCSS, `themes/cockpit` seis, `_neutral.scss`, accessibility, animations, utilities; @use/@forward y custom properties, estilos locales en componente. Publicar recursos aprobados para navegador, no secretos ni estado privado; código y docs públicos no equivalen a publicar universo real.

## Dependencias y DI

Features/layouts consumen game/core/shared; game consume core/servicios generados y utilidades/tipos inferiores (no UI); core no importa features ni estados de dominio para evitar ciclos, composición en game/session/synchronization/app config. Servicios generados no importan lógica Void. Coordinadores conocen estados, estados no conocen coordinador. ESLint restricciones de importación, evitar ciclos y comprobar también imports de tipos. Alias @core/*, @shared/*, @game/*, @api/* (services), @features/*, @layouts/*; imports relativos cortos en mismo ámbito; verificar con TS/Vitest/ESLint/build. Sesión HTTP, WS y reloj únicos por aplicación; cartera/nave/combate compartidos con reset explícito al cerrar sesión/cambiar cuenta, no redeclarar providers por ruta. Estado filtros/formularios local y cancelable. Limpieza privada independiente de destrucción de ruta. No generar archivos aún.

## Precisión T08.6–10 (v0.23.0)

[T08.6–9](../frontend.md) añaden core/time, core/i18n, core/storage, core/updates, core/lifecycle, core/errors y core/logging; componentes de coordinación de negocio en game/session/synchronization o composición, no imports core→game. DeadlineMonitor y UpdatePolicy pueden usar adaptador de dominio; nombres candidatos. showLog/clearLog globales sólo desarrollo. Mantener convención atributo privado nullable + inject en constructor y tipos explícitos.

## Precisión T09.1–5 (v0.24.0)

Ver [tokens](../interface/01-design-tokens.md), [cabina](../interface/03-cockpit.md), [landing](../interface/04-landing.md) y [responsive](../interface/05-responsive-layout.md). `src/styles/{foundations,themes,accessibility,animations,utilities}`, `layouts/game-layout/`, `features/public/home/`; `_breakpoints.scss`, `_responsive.scss`, `_safe-areas.scss`. Mantener estructura T08 y un único layout adaptable; no duplicar componentes por dispositivo. Detalles de rutas y archivos no recuperados pendientes.

## Precisión T09.6–8 (v0.25.0)

Estructuras candidatas en [mapa](../interface/06-interstellar-map.md), [monitor](../interface/07-orbital-monitor.md) y [componentes de dominio](../interface/08-game-components.md): features/universe, features/system (graphics puro, primitives y versions/v1), game/ui (recursos, indicadores, naves, inventario, operaciones, progresión, diplomacia, instalaciones). Indicador de posición único compartido. shared/core no dependen de game/features; layout conserva barra de actividad. Estado y servicios propietarios según T08. No crear carpetas de antemano ni duplicar Void UI; nombres ajustables al implementar.

## Precisión T09.9–10 (v0.26.0)

Estructuras candidatas: styles/animations (tokens/transiciones/keyframes/reduced-motion), core/motion (política genérica), game/feedback (coordinación de efectos confirmados, no segundo bus/store), layout alertas/actividad. Laboratorios /dev/cockpit, /dev/celestial, /dev/universe, /dev/components, /dev/feedback aislados del build público y sin cuenta/API; fixtures sintéticos. [Feedback](../interface/09-motion-feedback.md) y [cierre](../interface/10-validation-closure.md). Nombres ajustables al implementar. Core no depende de game/features.
