# T12.5 — Estrategias de caché

**Aprobado · TDD v0.36.0.** [T12](../performance.md) · [T06 transacciones](../action-engine/04-transactions-causality.md) · [T11 navegador](../security/08-http-browser-security.md).

Principio: funcionamiento correcto con todas las cachés vacías. MariaDB autoridad, caché no reemplaza transacción, propiedad, locks ni validación. Capas: navegador recursos públicos versionados; Nginx/OPcache; memoria local de cada proceso; InnoDB buffer pool. Sin Redis, caché distribuida ni estado autoritativo alternativo inicialmente. Conservar metadatos ORM y configuración estable, desactivar resultados automáticos (S15); agregaciones persistentes ya diseñadas son derivadas reconstruibles, no nuevo almacén de verdad.

## Versiones y publicación

`game_rule_versions`, `game_rule_values`, `universe_generation_versions`, `system_runtime_state` ID1. Versiones publicadas inmutables, `catalog_snapshot` histórico, catálogos actuales fuente vigente. Claves conceptuales `rules-v1-12`, `generation-v1-4` (formato y versión). Separar entorno y formato; no reutilizar datos de otro entorno/restauración, limpiar cachés en recuperación/despliegue cuando proceda. No cachear puntero activo como autoridad. Leer versión aplicable bajo barrera global T06: compartida para admisión/resolución, exclusiva publicación/modo; reutilizar contexto ya obtenido sin consulta redundante. Si nueva versión activa13, proceso puede conservar12 para operación histórica pero no admitir con12 por obsolescencia. Mantener políticas específicas de parámetros fijados al contratar vs vigentes; no congelar todo arbitrariamente. No cambiar reglas/valores (ejemplo oral amigos120 era ficticio, aprobado100). No confundir versión de generación y reglas, ni asumir digest reproduce algoritmo. Cargar definición exacta validada, no publicar caché de borrador o transacción no confirmada. Conservar snapshots históricos y semillas privadas según T05/T06/T11; caché nunca exponerlas.

Catálogos candidatos: razas, tipos/modelos de nave, tipos/componentes, recursos, tipos estelares/cuerpos, definiciones misiones/logros. Versionar por publicación o revisión real; si información se edita independientemente, la versión de reglas no garantiza vigencia; consultar directamente al inicio y evaluar TTL corto si necesidad medida. Definición de capacidad ≠ carga actual; recurso ≠ yacimiento restante; mercancía ≠ stock; misión ≠ progreso; raza ≠ reputación. No duplicar catálogos en OConfig ni archivos editados manualmente. ngx-translate JSON estático por idioma/dominio (castellano inicial), diferido; traducciones de BD versionadas por idioma/revisión (`catalog-ships-v1-12-es`) sólo si versión refleja contenido. 

## Caché de memoria y cálculo

| Parámetro por proceso permanente | Candidato inicial |
|---|---:|
| Versiones reglas | Hasta3 |
| Versiones generación | Hasta3 |
| Catálogos/traducciones | Hasta16MiB conjuntamente |
| Presupuesto total explícito | 32MiB |

LRU candidato (evict menos recientemente usado) con límites de entradas y tamaño estimado, no reserva de memoria ni límite de RSS. Incluye cachés explícitas, no metadatos, objetos en uso ni resto del runtime; medir memoria real, estructuras PHP y overhead, evitar entrada demasiado grande o crecimiento sin límite. Entrada evictada se recarga desde BD, versión histórica persistente intacta. No introducir biblioteca sofisticada antes de necesidad. Reutilizar prestaciones de nave sólo dentro del contexto concreto de petición/resolución, con inputs/versión/modificadores válidos, no cache global por ID/revisión de nave (otras dependencias pueden cambiar). Limpiar tras cambios relevantes y final de ejecución; no mantener actor/entidades mutables en servicios permanentes.

Lecturas autoritativas para sesión, sanción, propiedad, saldo, reserva, conexión, audiencia WS, combate, modo y otros datos mutables. Una copia temporal puede reutilizarse en contexto correctamente protegido, nunca sustituir revalidación bajo lock ni derechos actuales. Si MariaDB no disponible, política T11, no autorización desde caché obsoleta.

## OCache de OFW

[OCache](https://github.com/osumionline/framework/blob/v9.12.1/src/Cache/OCache.php), [OCacheContainer](https://github.com/osumionline/framework/blob/v9.12.1/src/Cache/OCacheContainer.php) revisados estáticamente también en10.x-dev. Archivos .cache.json, expiresAt y valor Base64URL (no cifrado), default7d, reload explícito, loaded puede mantener valor después de expiry o cambio externo; file_put_contents no sustitución atómica por sí solo; listado de contenedor no refleja automáticamente cambios externos. S17 propone robustez, no bloqueante. No sincronizar procesos por OCache ni usar como mutex/cola/autoridad.

Candidato principalmente FPM: representaciones de catálogos y traducciones versionados, datos derivados públicos regenerables. TTL24h inicial para renovación/limpieza, no prueba de vigencia de mutable. No resultados SQL arbitrarios, PII, sesiones, permisos, tokens, secretos, semillas. Claves internas validadas, rutas no aportadas por cliente, fuera de public, permisos restringidos. Validar formato, tamaño, tipos, versión; archivo vencido/incompleto/corrupto o inaccesible -> miss y reconstruir desde fuente, sin fallo de negocio por fallo de caché. No confundir fallo de BD con miss; no usar información obsoleta como autoridad. Limpiar cachés tras restaurar/entorno incompatible, coordinar purga con escrituras, no cache files históricos como backups de usuarios. Medir ventaja antes de activar; no introducir cambios framework aquí. Referencia S17 en [backlog OFW](../ofw-suggestions.md).

## HTTP y Angular

Públicos con URL cambia con contenido (ej. /assets/ships/human-freighter-a83c21.webp ilustrativo): `Cache-Control: public, max-age=31536000, immutable` para JS/CSS/imágenes/fuentes versionadas. HTML/manifiestos/contratos no-cache/revalidación; privado REST y gráficos protegidos no-store y autorización. URL hash no concede permiso; no cache pública de respuesta dependiente de cookie. Angular estado en memoria con REST + eventos WS/invalidation/resync T07/T08, no polling general; deduplicar lectura en curso sólo mismo recurso/parámetros/identidad/generación, no comandos. Eliminar estado privado al cambiar identidad, evitar respuesta tardía de identidad anterior. Preferencias no sensibles locales, SW sólo recursos estáticos aprobados, no persistencia privada, no API privada cacheada, no juego/replay offline. 

## Métricas y servicios

`cacheHits`, `cacheMisses`, `cacheLoadDurationMs`, `cacheEvictions`, `cacheEntries`, `cacheEstimatedBytes`, `cacheLoadFailures`. Dimensiones limitadas por familia de caché, no IDs privados. Hit rate hits/(hits+misses) si denominador positivo; no extrapolar hit a eliminación de todas las consultas de autorización/versión. Medir frío/caliente, RAM y coste de carga. Candidatos `src/Services/Infrastructure/Cache/VersionedCacheService.php`, `CacheMetricsService.php`; dominio obtiene/valida definiciones, sin gran servicio universal que conozca reglas. Redis reevaluar sólo por necesidad medida (varios servidores, contención, caché compartida), no requisito de pruebas5–10; MariaDB autoridad incluso entonces.

## Escenarios CACHE — pendientes

| ID | Comprobación |
|---|---|
| CACHE-01 | Cachés vacías |
| CACHE-02 | Definiciones versionadas |
| CACHE-03 | Publicación concurrente |
| CACHE-04 | Operaciones con versión anterior |
| CACHE-05 | Coherencia entre procesos |
| CACHE-06 | LRU |
| CACHE-07 | Límites memoria |
| CACHE-08 | Archivos corruptos/reconstrucción |
| CACHE-09 | Ausencia de privado en OCache |
| CACHE-10 | Recursos HTTP versionados |
| CACHE-11 | Limpieza Angular al cambiar identidad |
| CACHE-12 | BD no disponible, sin autoridad obsoleta |

No pruebas ejecutadas. Sin nuevas tablas/columnas/API/dependencias. S17 aprobada posteriormente en T12.6, no implementada ni requisito de arranque.
