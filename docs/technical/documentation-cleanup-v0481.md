# Saneamiento documental previo a T15 — v0.48.1

14/12/2026. Base: TDD v0.48.0, GDD v0.33.4; árbol GitHub `main` consultado `4271811817074739377973c1f8d15e69b3322382`. Esta revisión armoniza referencias activas con acuerdos ya aprobados. No reabre R01, no reaudita reglas ni crea implementación. No es una nueva aprobación de T15: [índice propuesto](implementation-plan.md), 0/12. Se conserva GDD v0.33.4 porque no cambian reglas ni recursos.

## Correcciones

| Área | Contradicción o referencia obsoleta | Corrección |
|---|---|---|
| Entrada y reanudación | README enlazaba v0.44.0 y T14 siguiente; continuidad §1 indicaba v0.37.0/T13, §2 indicaba 4/15/T05; TDD §7 indicaba T11; GDD indicaba T13.6. | Un punto vigente: TDD v0.48.1, T01–14 14/15, T15 pendiente. |
| Arte y vestigios | Fase C pendiente en introducción TDD y continuidad; inventario 330 en T01; vestigios pendientes en índices. | Fase C cerrada, total 388; verificación 330 histórica; revisión editorial de 50 aprobada R01.8. |
| Recuperación | Bloque 16 y T09.1–5 seguían descritos como recuperación abierta en algunos resúmenes. | R01 9/9 cerrado, reconstrucción ratificada (no recuperación literal); mantener pendientes físicos/reales. |
| Recuentos | TDD tabla T03 decía 209 vigentes; progress antiguo 9/15; guía de continuidad mezclaba recuentos de T03/T04 como vigentes. | 213/2186/378, 14/15; conservar los datos antiguos como históricos. |
| Dependencias | Cuatro proyectos, `^2.0` en TDD, texto de plugin 2.0.0 y consumidor externo en T02. | Cinco proyectos principales; plugin 2.1.0 publicado, `^2.1` previsto, evidencia 2.0.0 histórica; Outbox integrado en WS. Bibliotecas auxiliares no presumidas publicadas. |
| Publicación y operación | Desarrollo privado en continuidad, publicación v1 automática en TDD, tres dominios en T01, SMTP/entornos aún por decidir en resúmenes antiguos. | Código/documentación públicos, juego restringido hasta decisión expresa A3; cinco dominios iniciales, una instalación backend, Gmail dedicado (contacto sin confirmar), Plesk servidor, VoidAdmin juego, T14 prevalente. Referencias de copia previa alineadas con T14.9 (proveedor; sin copias propias obligatorias) y T14.10 (recuperación segura). |
| Checkpoints de bloque | Encabezados antiguos indicaban el siguiente bloque de entonces. | Identificar como cierres históricos o enlazar a continuidad, sin alterar sus pruebas o decisiones originales. |

## Fuentes de las correcciones

- [Checkpoint T14](infrastructure/12-operational-validation-closure.md) y [continuidad](../continuity.md) para estado y metodología, 130 INF, límites operativos y pendientes.
- [Cierre T13](testing/12-joint-validation-closure.md) para A0–A3, 288 escenarios y definición de terminado; [T11](security/12-validation-closure.md) para cinco puertas y 22 SEC; [T12](performance.md) para 105 PERF.
- [R01.9](../consolidation/12-final-audit.md), [R01.7](../consolidation/08-interface-design.md), [R01.8](../consolidation/10-content-missions.md), [fase C](../consolidation/11-equipment-art-phase-c.md), [catálogo de vestigios](../lore/fragments.md) para cierres funcionales, editoriales y gráficos.
- [Plugin 2.1.0](websocket-v2.1.0.md), [Void Utils](void-utils.md), [desarrollo público](public-development.md), [T14.5](infrastructure/05-configuration-secrets-storage.md), [T14.8](infrastructure/08-logging-mail-alerts.md) y [T14.12](infrastructure/12-operational-validation-closure.md) para dependencias, dominios y operación.

## Alcance y límites

Se corrigen documentos de entrada y resúmenes afectados; se conservan los checkpoints especializados y el historial de Git. Los términos «siguiente» o «vigente» en un checkpoint fechado se entienden en su versión de origen. La guía de continuidad conserva un apéndice de extractos anteriores sustituidos en sus secciones activas. No se ha auditado exhaustivamente cada tabla, JSON, fórmula, ruta, enlace, binario o repositorio auxiliar; no se afirma que no pueda existir otra referencia obsoleta. No se han ejecutado pruebas del juego ni verificado capacidad, permisos, TLS, restauración o correo. No se modifican reglas, catálogos, tablas, columnas, contratos, identificadores, dependencias instaladas ni configuración del servidor. Backups delegados al proveedor; reconciliación de restauración sigue pendiente. Los pendientes reales permanecen en los documentos de origen y se asignarán en T15.

## Estado tras aplicar

GDD v0.33.4, TDD v0.48.1; diseño técnico 14/15, T15 0/12. Funcional 15/15, R01 9/9, fase C 388/388, T13/T14 12/12, 213 tablas,2186 columnas,378 REST,119 cálculos,5 acciones WS,58 eventos públicos,3 controles internos,32 notificaciones,41 naves,93 componentes,25 recursos,16 modificadores,288 T13 (0 ejecutados),105 PERF,22 SEC,130 INF, cinco puertas 0/5. Siguiente: confirmar índice, T15.1; A0 sólo al cerrar T15. No modificación directa de GitHub por esta revisión.
