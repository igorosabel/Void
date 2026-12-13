# Evidencia de capacidades PHP CLI — Argon2id

**13 de diciembre de 2026 · T11.2/TDD v0.31.0.** Resultado aportado por el usuario tras ejecutar prueba individual mediante `/opt/plesk/php/8.6/bin/php` en Debian/Plesk. No es benchmark concurrente ni comprobación FPM. No se conserva hash generado ni contraseña de ejemplo.

| Propiedad | Resultado |
|---|---|
| PHP | 8.6.0 |
| Argon2id | AVAILABLE |
| memory_cost | 65536 KiB (64 MiB) |
| time_cost | 3 |
| threads | 1 |
| Generación | 72,53 ms |
| Verificación | 66,63 ms |
| password_verify | OK |
| intl / mbstring / pcre | OK / OK / OK |
| ICU | 76.1 |

`password_get_info()` confirmó algoritmo argon2id y los tres parámetros solicitados. Se mantiene la configuración inicial; tiempos inferiores al objetivo orientativo 100–350 ms no implican aumentar automáticamente el coste. Comprobar FPM, límites de memoria y concurrencia real junto a MariaDB, WS y worker en T12/T13. Versiones Unicode y vectores de normalización pendientes. No se ejecutó esta prueba en el entorno del asistente; evidencia del servidor aportada por mantenedor.
