# T14.10 — Restauración, recuperación y reconciliación de seguridad

**Aprobado · TDD v0.48.0 · 14/12/2026.** [T14](../infrastructure.md) · [T14.9 delegado](09-backups.md) · [T06.9](../action-engine/09-maintenance-recovery.md) · [T11.11](../security/11-privacy-retention.md) · [T13.9](../testing/09-security-privacy-abuse.md). Diseño no implementación.

## Alcance y barrera

Reinicio ordinario: recuperar trabajos mediante T06/T14.4. Rollback de código: validar esquema/config/dependencias y reiniciar afectados T14.6. Restore de DB anterior: recuperación excepcional. Proveedor restaura servidor/copias, no diseñar nuevo backup/restore de infraestructura, no herramientas de administración en VoidAdmin.

1. Mantener barrera técnica para REST, WS, Worker y tareas incompatibles, independiente del estado restaurado (una copia puede contener normal); no arrancar ordinariamente ni reabrir por reinicio Debian. Si la restauración alcanza también archivos/config, la barrera debe sobrevivir fuera de ese alcance o aplicarse antes de toda admisión. Mecanismo físico pendiente; no afirmar que un archivo en el mismo host basta.
2. Verificar perfil/destino real, esquema/migraciones, código, reloj, catálogos y versiones, semillas/claves necesarias; rechazar incompatibilidades sin fallback.
3. Reconciliar identidad, privacidad y credenciales; no abrir acceso hasta demostrar seguridad.
4. Recuperar compromisos, claims, commits inciertos, ciclos y Outbox mediante servicios existentes, validar invariantes, referencias y fechas efectivas.
5. Autorizar reapertura separadamente por operador; clientes nuevo login y bootstrap, sin replay de estado o comandos antiguos.

## Reconciliación de identidad y privacidad

| Elemento | Actuación tras restore anterior |
|---|---|
| Sesiones juego/admin | Revocar todas |
| WS, tickets y presencia | Invalidar anteriores, cerrar sockets antiguos, reconstruir presencia por nueva conexión |
| Tokens verificación/reset/cambio correo | Revocar todos |
| Invitaciones y enrollments MFA | Invalidar; reemisión autorizada |
| Recovery codes MFA | Invalidar y regenerar tras identidad verificada |
| Passwords, MFA confirmados, correo | Verificar continuidad; si incierta, bloquear acceso afectado y recuperación segura; no enviar enlaces a dirección antigua sin verificar titularidad |
| Cuenta cerrada/colaborador retired | No reactivar; reconciliar decisiones confirmadas y liquidación T11.11 |
| Datos suprimidos/revocaciones relevantes | Reconciliar antes de reapertura |

No tratar un token restaurado o código usado como válido. Invalidación WS debe impedir también reutilizar tickets firmados antiguos, no sólo conexiones; mecanismo concreto verificar con T11.6. Proteger último paso TOTP contra replay tras restauración. No inferir identidad por PID, ID numérico potencialmente reutilizado tras rollback, correo o nombre reutilizable; identidad estable y correspondencia pendiente antes de cuentas reales. No rebajar MFA ni recurrir a correo como único factor admin. Nuevas sesiones y bootstrap deben descartar contexto/caché/revisiones anteriores; no reutilizar comandos cliente. Las decisiones de cierre, supresión y revocación deben sobrevivir al tipo de restore.

## Evidencia independiente

Registro mínimo protegido de cierres/retiradas, supresiones, cambios/revocaciones de identidad/credencial y otras decisiones cuya reversión permitiría acceso indebido. No duplicar economía, mensajes ni operaciones, no secretos originales. Fuera del alcance de la restauración (incluido restore de host completo), o aprovechar evidencia independiente existente si satisface garantías. No elegir servicio nuevo ni imponer sistema de copias; soporte, identidad estable, acceso, conservación y comprobación de completitud pendientes T15/implementación antes de manejar cuentas reales. Intención duradera anterior al cambio y confirmación posterior; si resultado incierto, bloquear acceso afectado hasta resolver, no ejecutar automáticamente cierre irreversible que quizá nunca se confirmó. Probar caídas entre escrituras, reanudación, duplicados y ausencia de evidencia; no afirmar atomicidad entre sistemas. Si no se puede demostrar qué ocurrió después de la copia, mantener universo afectado cerrado; no reapertura automática. La invalidación global de tokens no sustituye reconciliar cierres o credenciales confirmadas.

## Estado jugable y tiempo

Operaciones contratadas persistidas en copia: recuperar según T06, reservas, reglas contratadas y semillas; no repetir efecto confirmado en estado restaurado ni ignorar commit incierto. Acciones posteriores a copia que no están en datos recuperables pueden haberse perdido; no inventarlas ni compensar automáticamente, no prometer recuperación completa. Mantener fechas efectivas, dependencias y reglas históricas, recuperar ciclos T06.8 y presencia/trades conforme T06/T07. Semilla maestra, algoritmos/catálogos históricos, reservas procedurales y semillas persistidas requeridas; si falta versión o clave, bloquear componente afectado, sin generar nueva semilla ni usar versión reciente silenciosamente.

Reloj T06.9: comparación UTC/monotónico cada5s, advertencia500ms, discontinuidad grave2s, estabilidad mínima60s previa a autorización; suspension independiente, no mover fechas. Token Bucket T11/T13: conservar crédito al cambiar T/B, convertir unidades conservadoramente y limitar máximo nuevo, no rellenar todos los buckets ni reinterpretar valores previos. Tras restore/anomalía grave no conceder crédito por intervalos no demostrados. Fórmula exacta, concurrencia, overflow y transición de clave pendientes de implementación/pruebas SECVAL-23/24; no alterar cuotas funcionales.

## Ejecución y evidencia

Task OFW candidata `php of recoverAfterRestore`, excepcional local CLI autorizado con perfil explícito, comprobación previa sin modificaciones, fases reanudables/idempotentes, diagnóstico saneado, recuperación separada de autorización de reapertura. No task periódica, no botón restore, no shell. Validar en entorno aislado las recuperaciones, identidad, credenciales, datos retirados, operaciones/Outbox y ausencia de secretos; no probar restaurando partidas activas. No se conoce cobertura ni restaurabilidad del proveedor. INF-107–114. No nuevas tablas/columnas/endpoints/dependencias; física del registro independiente no resuelta, no declarar gate superado.
