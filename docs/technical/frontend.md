# T08 — Arquitectura del frontend

**Checkpoint:** TDD v0.22.0 · 12 de diciembre de 2026. **Estado:** T08.1–5 aprobados (5/10); T01–T07 cerrados (7/15). Siguiente T08.6.

[Documento maestro](../technical-design.md) · [T02](technologies.md) · [T07](realtime.md) · [Política de desarrollo público](public-development.md) · [GDD interfaz](../interface-ux.md).

| Apartado | Estado |
|---|---|
| [T08.1 Arquitectura Angular](frontend/01-angular-architecture.md) | Aprobado |
| [T08.2 Organización de carpetas](frontend/02-project-structure.md) | Aprobado |
| [T08.3 Estado mediante Signals](frontend/03-state-management.md) | Aprobado |
| [T08.4 Integración REST y WS](frontend/04-transport-integration.md) | Aprobado |
| [T08.5 Rutas, guards y carga diferida](frontend/05-routing.md) | Aprobado |
| T08.6 Temporizadores, reloj y estado reactivo | Siguiente |
| T08.7 Internacionalización y preferencias | Pendiente |
| T08.8 Persistencia local y PWA | Pendiente |
| T08.9 Errores y ciclo de vida | Pendiente |
| T08.10 Validación conjunta y cierre | Pendiente |

209 tablas, 2149 columnas, 371 REST (208 juego, 163 admin), 119 cálculos previos, cinco acciones WS, 58 eventos, tres controles internos, 32 tipos de notificaciones, 14 sugerencias OFW10 y cinco mejoras plugin. Sin cambios de esquema ni endpoints, sin implementación ni compilación Angular. Distinción WalletSummary/WalletDetail en T08.3, sin ampliación de campos físicos. Nombres de archivos/clases/rutas y límites candidatos de implementación. Dependencias WS futuras aprobadas, no publicadas/verificadas aún en este checkpoint. T09 UI, landing y arte; T10 admin; T11 credenciales y seguridad; T12 coste; T13 integración; T14 despliegue; T15 plan (landing pública primer hito). Preservar pendientes anteriores de T05/T06/T07, rescate ordinario y GDD v0.33.0 parcial. Repositorios públicos, entorno jugable restringido hasta v1.
