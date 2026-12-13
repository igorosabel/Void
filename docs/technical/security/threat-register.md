# Registro de amenazas de seguridad (SEC)

**T11.1 aprobado · TDD v0.31.0.** [Arquitectura y metodología](01-architecture-threat-model.md). Prioridad inicial de diseño, no estimación probabilística ni auditoría. Estado inicial: identificada; controles en diseño o ya diseñados en bloques enlazados, ninguno verificado como integración de Void Universe. Ampliar controles, pruebas, estado y riesgo residual en apartados posteriores; no reutilizar IDs.

| ID | Amenaza | Prioridad | Control / bloque |
|---|---|---|---|
| SEC-001 | Robo o compromiso de cuentas | Alta | T11.2–5 |
| SEC-002 | Reutilización de credenciales robadas | Alta | T11.4–6 |
| SEC-003 | Acceso a entidades de otros jugadores | Crítica | T11.7 |
| SEC-004 | Escalada de privilegios administrativos | Crítica | T11.5/7 |
| SEC-005 | Manipulación de solicitudes y DTO | Alta | T11.8 |
| SEC-006 | Repetición de operaciones económicas | Crítica | T06/T11.10 |
| SEC-007 | Duplicación concurrente de bienes | Crítica | T06/T13 |
| SEC-008 | Descubrimiento no autorizado del universo | Alta | T11.7 |
| SEC-009 | Distribución WS a destinatarios indebidos | Alta | T11.6–7 |
| SEC-010 | Predicción de resultados aleatorios privados | Alta | T11.9 |
| SEC-011 | Inyección de código o consultas | Crítica | T11.8 |
| SEC-012 | Ataques contra sesiones desde el navegador | Alta | T11.4/8 |
| SEC-013 | Saturación de REST y WebSocket | Alta | T11.10/T12 |
| SEC-014 | Automatización abusiva y colusión | Alta | T11.10 |
| SEC-015 | Filtración de secretos en Git o logs | Crítica | T11.9/11 |
| SEC-016 | Exposición de información personal | Alta | T11.11 |
| SEC-017 | Abuso de facultades administrativas | Crítica | T11.5/7/11 |
| SEC-018 | Dependencias o artefactos comprometidos | Alta | T11.9/T14 |
| SEC-019 | Persistencia privada indebida en frontend | Alta | T11.8/11 |
| SEC-020 | Acceso tras revocación o suspensión | Alta | T11.4/6/7 |
| SEC-021 | Acceso indebido al entorno de desarrollo | Alta | T11.8/T14 |
| SEC-022 | Manipulación o pérdida de auditoría | Alta | T11.11/T14 |

Total 22 (7 críticas, 15 altas). Ciclo: identificada, diseñada, implementada, verificada. Riesgo residual aceptado requiere decisión, justificación, límites y condición de revisión. T11.2 aporta políticas de credenciales/normalización a SEC-001/004/005/015/016; T11.3 aporta tokens, verificación, recuperación y revocación a SEC-001/002/012/015/016/020. La integración, límites y pruebas quedan pendientes; no afirmar cierre de amenazas completas.
