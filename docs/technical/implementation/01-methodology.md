# T15.1 — Estrategia de implementación y metodología

**Aprobado por el usuario · TDD v0.49.0 · 14/12/2026.** [Plan T15](../implementation-plan.md) · [T13.12](../testing/12-joint-validation-closure.md) · [Continuidad](../../continuity.md). Diseño de metodología, no implementación.

## Organización y ciclo

Desarrollo por verticales funcionales completas, no todas las tablas, luego todos los endpoints y luego todas las pantallas. Hito (A0–A3), vertical (funcionalidad integrada) y tarea (unidad pequeña verificable). Una vertical puede abarcar varias conversaciones; sin tamaño artificial ni fechas comprometidas. El orden definitivo se concreta en T15.7–12.

| Paso | Resultado aplicable |
|---|---|
| 1. Diseño | Alcance, fuentes GDD/TDD/catálogos/contratos/fórmulas, dependencias, pendientes y criterios. |
| 2. Persistencia | Migraciones, modelos OFW, restricciones, datos iniciales, integridad. |
| 3. Negocio | Servicios, cálculos, transacciones, motores y unitarias. |
| 4. Comunicación | REST/WS, contratos canónicos y clientes generados. |
| 5. Bibliotecas | Componentes Void UI y utilidades Void Utils necesarios. |
| 6. Interfaz | Void y VoidAdmin cuando corresponda, estado, traducciones y errores. |
| 7. Validación | Integración real y pruebas de concurrencia, seguridad, recuperación, UX según riesgo. |
| 8. Cierre | Evidencia, versiones, incidencias, actualización documental y estado. |

Orden adaptable (pruebas desde el principio, tareas paralelas independientes); justificar no aplicabilidad. A0 no necesita persistencia, PHP ni WS. Ejemplo posterior extracción: reserva y persistencia, reglas y resolución temporal, REST/eventos, interfaz e invariantes juntos. Construir fundamentos compartidos antes de su primer consumidor real, con contratos coherentes para futuros consumidores: transacciones, reloj, autenticación, errores, motor temporal y Outbox. No duplicar código ni construir mecanismos hipotéticos completos por adelantado. T15.6 concretará dependencias y precisiones.

VoidAdmin crece en paralelo: consulta de cuentas/personajes, inspección de sistemas/cuerpos, operaciones de navegación, yacimientos/reservas, movimientos económicos, enfrentamientos, misiones. Alcance exacto por vertical y permisos/auditoría aprobados; no editor arbitrario de base de datos. Plesk monitoriza servidor; VoidAdmin, juego.

## Estados y definición de terminado

| Estado de vertical | Significado |
|---|---|
| Pendiente | Diseño disponible; implementación no iniciada. |
| Preparada | Alcance, dependencias y criterios identificados. |
| En desarrollo | Implementación iniciada e incompleta. |
| En validación | Implementación disponible, comprobaciones pendientes. |
| Bloqueada | Dependencia o incidencia impide avanzar; registrar motivo y condición de desbloqueo. |
| Completada | Criterios aplicables satisfechos con evidencia. |

Independiente de estados de pruebas T13 y de aprobación de diseño. Revalidar si cambios en reglas, contratos, dependencias o entorno invalidan evidencias; preservar historial, no mantener aceptación vigente por inercia. No sumar registros ni contar diseño como implementación.

Ocho condiciones T13.12: comportamiento aprobado; persistencia/migraciones; contratos/clientes; unitarias/integración; autorización/invariantes; UI/errores; lint/tipado/build; documentación/evidencias. Añadir E2E, rendimiento, accesibilidad, recuperación/seguridad según riesgo. Justificar no aplicabilidad. P0 bloqueante, P1 bloquea alcance; P2 evaluar y documentar, P3 mejora aplazable. No declarar superado skip/flaky P0/P1. Excepciones no críticas según T13.12; ningún fallo de integridad compensado por rendimiento/cobertura. Manifiestos con commits, lockfiles, versiones, hashes de contratos, migraciones, reglas, catálogos y configuración no sensible cuando aplicables.

## Forma de trabajo

Asistente revisa GitHub, prepara cambios exactos, rutas, explicaciones, pruebas y revisa resultados publicados. Usuario aplica, ejecuta, comprueba, commit/push y publica. No modificar repositorios ni servidor directamente. Angular local VSCode/ng serve; backend PHP en carpeta Plesk de ApiVoid con Atom/SFTP y herramientas CLI; MariaDB aislada según perfil. Archivos pequeños/medianos completos o cambios exactos en conversación; grandes/múltiples mediante ZIP/script validado. No acumular tareas dependientes sobre un fallo no resuelto; resolver o bloquear explícitamente.

Distinguir error de código (corregir según diseño), precisión técnica (resolver/documentar antes de afectar implementación), cambio de diseño (alternativas y aprobación expresa), limitación genérica (registro independiente OFW/plugins/paquetes; valorar mejora, alternativa válida o aplazamiento). Nunca cambiar regla funcional silenciosamente. No mantener workarounds permanentes sin decisión.

Versiones independientes GDD, TDD, Void, ApiVoid, VoidAdmin, Void UI, Void Utils y paquetes auxiliares. No incrementar todos por una tarea; hitos conjuntos identifican combinación exacta. Documentación de implementación separada: propuesta aprobada como estructura inicial `docs/implementation/README.md`, `roadmap.md`, `milestones/`, `verticals/`, `validation/`; concretar registro en T15.12, crear al iniciar desarrollo. Referencias a fuentes, no duplicar reglas/contratos. Checkpoints periódicos con commit verificado, tareas, resultados, pendientes, decisiones y siguiente tarea exacta. Actualizar referencias vigentes de documentos maestros, preservar historia. ZIP + Python `--check`, validación previa, integridad, idempotencia, usuario revisa/aplica/publica. No depender de conversaciones antiguas.
