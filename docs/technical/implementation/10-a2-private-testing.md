# T15.10 — A2: Implantación y pruebas privadas

**Aprobado como plan · TDD v0.52.0 · 14/12/2026.** [T15](../implementation-plan.md) · [V01–12](08-development-verticals.md) · [Operación](09-administration-operations.md). No implantado ni validado en aplicaciones.

## Entrada y entorno

A1 y V01–12 completos con dependencias, integridad, seguridad, privacidad, ciclo completo de cuenta, correo real, VoidAdmin, recuperación y pruebas P0/P1 aplicables superadas antes de admitir personas reales. Equilibrio aún evaluable durante A2. A2 no es beta pública ni sustituye pruebas sintéticas. Objetivo 5–10 participantes autorizados, no capacidad garantizada ni equivalencia con concurrencia. Informar y proteger datos desde el primer participante.

Servidor OVH/Debian/Plesk existente: void.osumi.es landing independiente, void-dev.osumi.es juego private, apivoid.osumi.es REST/WSS y contratos públicos selectivos, voidadmin.osumi.es admin restringido, voidui.osumi.dev showcase. No nueva instalación ni dominio obligatorio. [T14.1](../infrastructure/01-physical-environments.md), [T14.3](../infrastructure/03-web-services.md), [T14.5](../infrastructure/05-configuration-secrets-storage.md), [T14.6](../infrastructure/06-deployment-migrations-rollback.md). DNS/TLS/FPM/permisos reales pendientes. Mantener cinco perfiles y cinco barreras destructivas. Cerrar acceso, drenar y detener escritores; conservar development, seleccionar private localmente, nueva BD/credenciales/claves/semilla maestra, separar configuración, logs, tmp, locks, caches, sesiones, estado y permisos. Sin fixtures, TestClock, datos sintéticos ni origen local autorizado automáticamente en private. Verificar identidad efectiva y riesgo de UID compartido; no suponer aislamiento por chmod. Crear esquema con migraciones y manifest, seeds oficiales, seis natales/topología comprometida, admin inicial CLI/MFA, arranque REST/WS/Outbox/worker/scheduler, validación previa a acceso real. No copia de partida dev, no regenerar indiscriminadamente claves de un universo existente.

## Admisión

Doble barrera: infraestructura Nginx allowlist IP como primera opción condicionada (IP dinámica/móvil; evaluar VPN/proxy autenticado compatible si no viable), lista admin independiente, aplicar también REST y handshake WS, excepciones públicas exactas. ApiVoid autorización real. Lista privada pequeña de correos autorizados en OConfig fuera de Git, exclusiva de private, usando normalización vigente; comprobar en servidor, respuesta pública genérica para no revelar lista. No tabla, códigos, endpoint ni invitaciones jugables nuevos. Control de admisión por perfil, no sólo UI, no abrir registro general. Implementar y probar flujos y cambios de lista, sin conceder efectos a solicitudes no autorizadas; no confundir retirada de autorización de alta con revocación/cierre de cuenta existentes, que siguen sus procedimientos. Registrar/aceptar términos/versiones, correo verificado, login, crear personaje con dotación normal, iniciación. No contraseña universal ni regalos o ayudas especiales a probadores. SMTP-S01–05 y Gmail confirmado, entrega controlada y cuotas, no correo real CI.

Informar antes de participación: voluntaria, versión de pruebas, errores/mantenimiento, cambios de equilibrio, posible no continuidad del progreso, privacidad y derechos/cierre. No prometer conservar ni destruir partida. Preferencia posterior expresa T15.11: si lanzamiento con dominio/servidor propios, universo público nuevo y Osumi como laboratorio privado de nuevas funcionalidades; aún no decisión irreversible ni instrucción de reset. [T15.11](11-a3-public-launch.md).

Apertura progresiva: 1–2 participantes (alta/primera experiencia), hasta 5 (interacciones), hasta 10 sólo si evidencia y margen lo permiten. No por tiempo transcurrido. Revalidar en cada incremento, detener o reducir alcance ante P0/P1 o presión de recursos. Cuenta registrada, actividad y concurrencia no equivalentes.

## Validación y operación

[T13.12](../testing/12-joint-validation-closure.md), [T12](../performance.md), [T14.10](../infrastructure/10-restore-recovery.md). Cargas sintéticas aisladas 0/1/5/10 prioritarias, warmup/nominal/ráfaga/estabilidad y recuperación, no estrés host compartido ni benchmarks intensivos con probadores. Medir P50/P95/P99/max/n, carga ofrecida/admitida/completada, CPU/RAM/disco/DB, WS loop lag, worker vencimientos/Outbox backlog, estabilidad navegador y recursos. P95 objetivo ms: público50, autenticada ligera100, WS ligera100, lectura200, comando300, login sin correo500, admin compleja1000; preservar demás 105 PERF. No SLA. Margen orientativo floor(0.7*C), C sostenible conjunto demostrado con mezcla representativa; no extrapolar ni saturar. No prometer 10 concurrentes sin prueba. Sin crecimiento injustificado ni backlog sostenido; REST+WS y recuperación efectiva.

Con usuarios reales no editar código incompatible bajo tráfico. Mantener única instalación con ventanas controladas al principio; frontend Actions y artefactos compatibles, PHP validado, migraciones mantenimiento/drenaje/parada, publicación reglas versionadas con compromisos conservados. Segunda instalación sólo por necesidad demostrada y decisión explícita, aislamiento efectivo. Plesk servidor, VoidAdmin juego. No nuevo backup, monitor, daemon ni telemetría externa. Proveedor actual backups diarios/semanales. Restaurar en aislamiento antes de cuentas reales; barrera y evidencia independiente T14.10 fuera del alcance restaurado, identidad estable, intención/confirmación, reconciliar cierres/revocaciones/supresiones/credenciales/términos, sin reapertura automática; si evidencia insuficiente, bloquear acceso. Soporte físico pendiente y bloqueante, no afirmar garantía. Probar rollback compatible y procedimientos de incidente.

Feedback directo por canal acordado, sin sistema nuevo ni grabación sesiones. Clasificar fallo, UX, equilibrio, sugerencia; reproducibilidad y versión, GitHub Issues sólo saneados sin datos personales ni información privada. Observar aprendizaje, economía, autonomía, especialización, exploración, combate, comunidad; no muestra representativa. Estadísticas existentes de actividad, viajes, rescates, extracción, emisión/retirada, patrimonio, misiones, combate y estabilidad; contrastar simulaciones con observación. Balance Lab, borradores, validación y publicación autorizada, no ajuste automático, preservar versiones/compromisos. P0 contener inmediatamente, P1 priorizar y bloquear alcance, P2/P3 evaluar; corrección auditada, no edición SQL arbitraria. Probar ordenador/tablet/móvil, Safari/Chrome y dispositivos iOS/Android, PWA, suspensión, orientación, pérdida/red y actualizaciones; sin apps nativas.

## Tareas

| ID | Trabajo |
|---|---|
| A2.1 | Auditoría previa A1/V01–12 |
| A2.2 | Seguridad, privacidad y términos |
| A2.3 | Infraestructura, capacidad, permisos |
| A2.4 | Ensayo aislado restore y recuperación |
| A2.5 | Implantar universo private limpio |
| A2.6 | Correo y registro restringido |
| A2.7 | Incorporar participantes progresivamente |
| A2.8 | Observar jugabilidad y equilibrio |
| A2.9 | Correcciones, publicación y regresiones |
| A2.10 | Evaluación conjunta y cierre |

## Aceptación y salida

- [ ] Universo separado de dev/fixtures.
- [ ] Registro/verificación/términos/recuperación reales.
- [ ] Acceso restringido, administración MFA.
- [ ] Seguridad/privacidad aplicables verificadas.
- [ ] Restore seguro ensayado antes de reales.
- [ ] Capacidad y margen medidos para carga admitida.
- [ ] REST/WS/worker/Outbox estables.
- [ ] Recorridos v1 representativos y dispositivos reales.
- [ ] Economía, autonomía y equilibrio evaluados.
- [ ] Sin P0/P1 aplicables; feedback analizado.
- [ ] Versiones, resultados y riesgos residuales documentados.

Duración por resultados, no plazo arbitrario. Decisión expresa: continuar hacia A3, prolongar A2 o mantener privado. No apertura automática. Sin cambios de inventario ni pruebas ejecutadas en aplicaciones; 288 T13 previstos, 105 PERF, 22 SEC, 130 INF, puertas 0/5 en cierre diseño.
