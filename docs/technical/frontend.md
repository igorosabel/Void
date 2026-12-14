# T08 — Arquitectura del frontend

**Checkpoint histórico de cierre:** TDD v0.23.0 · 12 de diciembre de 2026. **Estado:** T08.1–10 aprobados (10/10); T01–T08 cerrados (8/15, 53,3 %). Siguiente T09.1 — Sistema de diseño y tokens visuales.

> **Nota de vigencia v0.48.1:** Los checkpoints y recuentos de versiones anteriores se conservan como historia, no como punto actual de reanudación. Consultar [continuidad](../continuity.md) para el estado global vigente. T08 cerrado; T09.1–5 consolidados en R01.7.

[Documento maestro](../technical-design.md) · [T02](technologies.md) · [T07](realtime.md) · [Política de desarrollo público](public-development.md) · [GDD interfaz](../interface-ux.md).

| Apartado | Estado |
|---|---|
| [T08.1 Arquitectura Angular](frontend/01-angular-architecture.md) | Aprobado |
| [T08.2 Organización de carpetas](frontend/02-project-structure.md) | Aprobado |
| [T08.3 Estado mediante Signals](frontend/03-state-management.md) | Aprobado |
| [T08.4 Integración REST y WS](frontend/04-transport-integration.md) | Aprobado |
| [T08.5 Rutas, guards y carga diferida](frontend/05-routing.md) | Aprobado |
| [T08.6 Temporizadores, reloj y estado reactivo](frontend/06-time-and-timers.md) | Aprobado |
| [T08.7 Internacionalización y preferencias](frontend/07-internationalization.md) | Aprobado |
| [T08.8 Persistencia local y PWA](frontend/08-persistence-pwa.md) | Aprobado |
| [T08.9 Errores y ciclo de vida](frontend/09-errors-lifecycle.md) | Aprobado |
| [T08.10 Validación conjunta y cierre](frontend/10-validation-closure.md) | Aprobado |

209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, cinco acciones WS, 58 eventos, tres controles internos, 32 tipos de notificaciones, 14 sugerencias OFW10 y cinco mejoras plugin. Sin cambios de esquema ni endpoints, sin implementación ni compilación Angular. Distinción WalletSummary/WalletDetail en T08.3, sin ampliación de campos físicos. Nombres de archivos/clases/rutas y límites candidatos de implementación. Dependencias WS futuras aprobadas, no publicadas/verificadas aún en este checkpoint. T09 UI, landing y arte; T10 admin; T11 credenciales y seguridad; T12 coste; T13 integración; T14 despliegue; T15 plan (landing pública primer hito). Preservar pendientes anteriores de T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Repositorios públicos, entorno jugable restringido hasta v1.

Reloj estimado RTT/monotónico, ticker compartido, vigilancia temporal, escudo consolidado, ngx-translate y Accept-Language, preferencias concurrentes, PWA sin estado privado persistido, actualización controlada y ciclo de vida; showLog(), showLog('warn') y clearLog() DevTools desarrollo, buffer circular 200 y allowlist. Referencia Python reducida 42 comprobaciones, 384 combinaciones de comandos, 120 permutaciones cartera, 192 combinaciones PWA; no pruebas Angular ni producción. [Validación reproducible](frontend/validation/README.md). Sin implementación ni DDL. Pendientes: T09 interfaz, tokens y landing; T10 administración; T11 credenciales/seguridad; T12 rendimiento; T13 integración; T14 despliegue; T15 plan vertical y dependencias, landing primer hito. Preservar pendientes T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Pruebas reales de frontend y librerías pendientes.

## Continuación T09.1–5 (v0.24.0)

T08 permanece cerrado. [T09](interface.md) desarrolla tokens, Void UI, cabina, landing pública y layout responsive; siguiente T09.6. Mantener arquitectura única, estado y ciclo de vida de T08. Los checkpoints de T08 son históricos.

## Continuación T09.6–8 (v0.25.0)

T08 permanece cerrado. [Mapa](interface/06-interstellar-map.md), [monitor orbital](interface/07-orbital-monitor.md), [componentes](interface/08-game-components.md). SVG inicialmente, carga regional según T07/T08 y T12, reloj/ticker común, generador determinista versionado, indicador compartido por paleta de nave activa. No duplicar estado ni temporizadores, mantener autorización y revisiones. Siguiente T09.9; los checkpoints previos son históricos.

## Continuación T09 cerrado (v0.26.0)

T08 permanece cerrado. [T09.9](interface/09-motion-feedback.md): feedback sólo tras estado confirmado, deduplicación, replay sin efectos antiguos, movimiento reducido y limpieza. [T09.10](interface/10-validation-closure.md): laboratorios dev-only sin cuenta ni API, pruebas visuales, contraste y objetivos de rendimiento. Sin nuevos stores, estados de negocio ni timers por componente. T09 cerrado; siguiente T10. Checkpoints anteriores históricos.

## T11.4–6 — Credenciales frontend (v0.32.0)

[Sesiones](security/04-http-sessions.md) cookie HttpOnly gestionada navegador, interceptor withCredentials + X-Void-Client únicamente ApiVoid/ámbito. GET session bootstrap, refresh cookie transparente al abrir, cada24h activo y reanudación si procede; no almacenar secretos, no aviso ni límite absoluto jugador. BroadcastChannel señales sin credenciales, generación protege respuestas antiguas, no auto replay mutaciones. WS proof/ticket solo memoria, nueva prepare cada reconexión. [MFA admin](security/05-administrative-authentication.md), no PWA admin. Mantener política T08 no privado offline, showLog saneado. T13 pruebas reales y T14 orígenes dev.

## Precisión T11.7–9 (v0.33.0)

Guards y canExecute son UX, nunca autoridad; DTOs específicos por relación/conocimiento. Texto plano, CSP, no unsafe-eval/script inline, Trusted Types cuando compatible; no datos privados persistidos. Interceptor destino/ámbito exactos, X-Void-Client-Build, cookies gestionadas navegador, no replay. SW estáticos únicamente; actualización incompatible mediante build mínimo, sin confianza de seguridad en cabecera. [T11.7](security/07-authorization.md) · [T11.8](security/08-http-browser-security.md) · [T11.9](security/09-cryptography-secrets.md).


## Cierre T11.10–12 (v0.34.0)
429/Retry-After por acción, no reenvío automático mutaciones ni logout; reconexión 1,2,4,8,16,30s base+jitter, ticket nuevo, respetar espera superior. `X-Void-Expected-Session-Id` desde estado autenticado, nunca leer cookie; bootstrap sin ID previo, limpiar identidad previa y revalidar al discrepar, descartar resultados antiguos y no repetir mutación. Cierre cuenta irreversible en preferencias, contraseña y confirmación explícita, sin GAME; limpiar todo al éxito; scope restringido conserva tres rutas y canal privacidad externo. Páginas públicas `/terms` y `/privacy` con i18n/versión/fecha, enlaces landing/registro/preferencias; aceptación de términos versionada pendiente T15. [Cierre](security/12-validation-closure.md).

## Precisión T12.4–5 — v0.36.0

[REST](performance/04-rest-performance.md) y [caché](performance/05-cache-strategies.md): bootstrap conforme T07/T08 y terminales adicionales bajo demanda; compartir lecturas en curso sólo si recurso/parámetros/ámbito/generación de identidad coinciden, no comandos. Eventos y resincronización REST según contratos; no poll general de terminales, no degradar privacidad ni recuperar proyecciones obsoletas de otro actor. Traducciones estáticas por idioma/dominio, catálogos por versión/revisión realmente aplicable. Privado sólo memoria temporal y no-store, limpieza al cambiar identidad; PWA estática sin caché de API privada ni replay offline. Recursos públicos hash e immutable, protegidos siguen autorizados. No cambios de endpoints ni librerías.


## Precisión T12.8 — v0.37.0

[Rendimiento Angular](performance/08-frontend-performance.md): lazy de rutas y @defer, precarga selectiva después de bootstrap, budgets candidatos build inicial preview350/500KiB y Void/VoidAdmin500/750KiB (warning/error), estilos8/16KiB. Verificar tree shaking en consumidor, identidad estable @for, computed, no copias de estado. SVG con recorte/LOD, región margen25% por lado/debounce200ms/hasta2 peticiones candidatas, órbita visible10Hz inicial, ticker compartido, rAF sólo visible. Variantes de recursos si necesarias; SW prefetch sólo shell explícito, lazy otros estáticos autorizados, dataGroups vacíos, protegido excluido, comprobar ngsw.json. No cambios de contrato, seguridad ni dependencia. Medición móvil y laboratorios dev-only, no pruebas realizadas.

## Checkpoint v0.43.0 — T13.9–11 (14/12/2026)

[T13.10](testing/10-frontend-ui-pwa.md). T13.10: 36 UIVAL previstos; Vitest/TestBed/Playwright y dispositivos físicos, 108 cabinas×8 viewports×2 movimientos=1728 combinaciones teóricas, cobertura estructural completa en cambios visuales relevantes y capturas selectivas, WCAG AA objetivo, pseudolocalización dev-only, pruebas paquetes consumidores, mapa BigInt/LOD, órbita determinista/reloj, dos builds PWA, labs excluidos. Admin sin SW, preview sin juego, dispositivos modernos. PRNG visual/perfiles/escala, tolerancias, watchdog repetido/umbral de corrección y versiones mínimas pendientes; no pruebas Angular ni dispositivos ejecutadas. Discrepancia de X-Void-Expected-Session-Id con sesión autenticada del ámbito: HTTP 409 SESSION_CONTEXT_CHANGED antes de efectos/entrega, sin datos de nueva identidad; limpiar contexto anterior, invalidar generaciones, consultar sesión sin ID anterior; no replay ni logout de sesión nueva. Bootstrap/login/flujos sin sesión no requieren valor previo, excepciones explícitas, no bypass en comandos.

## Checkpoint v0.44.0 — cierre T13 (14/12/2026)

[T13.12](testing/12-joint-validation-closure.md). DeadlineMonitorService: primera consulta tras vencimiento +2s turno/operación/Nul, +5s misión/publicación visible, adaptar a perfil worker/outbox. Si pendiente, siguientes esperas 2/4/8/16/30s, luego30s mientras necesario; desde final de consulta, una equivalente en curso, respetar Retry-After, sustituir/retirar vigilancia por confirmación o pérdida de contexto. No polling permanente ni mutaciones al llegar a cero. Configurable, T12 mide; umbral de corrección reloj pendiente.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

T15.4 añade nextStep accept_terms y documentos legales versionados; prioridad suspended/rename_required, guard sólo UX, no acceso juego hasta aceptación; sesión normal permite cuenta/cierre, scopes intactos. [T15.6](implementation/06-cross-cutting-foundations.md) FT-09 progresivo desde A0, estructura T08/Signals/RxJS, no NgRx, showLog saneado. No código ni pruebas nuevas.
