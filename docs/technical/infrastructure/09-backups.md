# T14.9 — Copias de seguridad (delegado al proveedor)

**Cerrado por decisión expresa del usuario · TDD v0.47.0 · 14/12/2026.** [T14](../infrastructure.md) · [T14.10 aprobado](10-restore-recovery.md) · [T11.11](../security/11-privacy-retention.md).

El proveedor que presta servicio con el servidor ya tiene copias de seguridad diarias y semanales implementadas. El usuario confirma que no debe encargarse de ellas y solicita omitir este apartado. No desarrollar ni administrar otro sistema, ni crear cron/timers, scripts, backups adicionales obligatorios, destinos, rotaciones, interfaz o endpoints de backup. No cambiar configuración global MariaDB/binlog ni imponer una frecuencia, política RPO/RTO, inventario de copias o tareas adicionales al usuario en T14.9. La propuesta anterior de requisitos detallados de copias no se aprueba como nuevo alcance.

Se registra la dependencia existente, no una verificación técnica del proveedor. No se han comprobado alcance exacto de datos/archivos/secretos, consistencia, cifrado, aislamiento, disponibilidad, retención exacta ni capacidad de recuperación. No afirmar un RPO garantizado sólo por frecuencia diaria. Los repositorios de código y lockfiles siguen siendo fuentes reconstruibles conforme T14.6, no copias de partidas. Las políticas anteriores de privacidad, protección de secretos y estado persistente no se eliminan por delegar backups.

Separar infraestructura de copia (proveedor, fuera de alcance) de recuperación del videojuego (T14.10): si se restaura un estado anterior, mantener barrera de reapertura y reconciliar cuentas cerradas, revocaciones, credenciales y efectos conforme T11/T06/T13/T14.6. Preservar necesidad de semillas/claves/versiones compatibles, no afirmar restauración segura ya resuelta. No crear registro ni ejecutar restauración en T14.9. El diseño de recuperación y sus comprobaciones se aprobó en [T14.10](10-restore-recovery.md), no implica sustituir o duplicar las copias del proveedor.

INF-105 y INF-106 vigentes. INF-107–114 fueron propuestas no aprobadas, no se incorporan al registro ni reservan IDs. T14.9 cerrado (delegado), siguiente T14.10. Sin cambios de servidor, código, esquema, contratos o dependencias.

## Precisión vigente T14.10–12 — v0.48.0 (14/12/2026)

T14.10 aprobado: [recuperación y reconciliación](10-restore-recovery.md), sin nuevo sistema de copias, sin garantías verificadas de proveedor. INF-107–114 se asignan a recuperación, no a propuestas descartadas de backups. Evidencia independiente y barrera ante restore pendientes de implementación; no reabrir automáticamente.
