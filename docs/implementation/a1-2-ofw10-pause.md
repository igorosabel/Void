# Checkpoint de pausa — A1.2.D.2.1

**Fecha: 22/12/2026. Decisión aprobada por el titular.**

GDD v0.33.4 · TDD v0.52.0 · Void/ApiVoid 0.1.0.

## Estado de implementación

- Diseño funcional: 15/15.
- Diseño técnico: 15/15.
- Consolidación R01: 9/9.
- Producción gráfica: 388/388.
- Plan T15: 12/12.
- A0: completado, 9/9.
- A1: en desarrollo, 1/12.
- A1.1: completado, 7/7.
- A1.2: en desarrollo, 3/8.
- A1.2.C: completado, 5/5.
- A1.2.D: en desarrollo, 1/6.
- A1.2.D.2.1: diagnóstico completado.
- A1.2.D.2.2: pendiente de reanudación.

## Avance de A1.2

| Apartado                                               | Estado        |
| ------------------------------------------------------ | ------------- |
| A — Inventario MariaDB y decisiones                    | Completado    |
| B — Bases de datos, usuarios, permisos y configuración | Completado    |
| C — Conexiones y barreras de aislamiento               | Completado    |
| D — Banco de validación ORM sobre MariaDB real         | En pausa, 1/6 |
| E — Fundamentos transaccionales y concurrencia         | Pendiente     |
| F — Ejecutor de migraciones y verificación de esquema  | Pendiente     |
| G — Grafo, esquema inicial y seeds                     | Pendiente     |
| H — Integración, validación y documentación            | Pendiente     |

Las bases void_dev y void_test están provisionadas con cuatro
cuentas locales separadas y privilegios mínimos.

La configuración privada, conexión nativa ODB, identidad efectiva,
privilegios, cinco barreras destructivas y exclusión mutua sobre
el esquema test están implementadas y validadas.

No existen todavía migraciones SQL de aplicación ejecutadas ni
tablas definitivas del videojuego.

El banco ORM ha ejecutado DDL exclusivamente sobre una tabla
auxiliar desechable del esquema test.

## Evidencia

- Diagnóstico ApiVoid: `b1e47a91620da582c145327b260e4e08463e3453`.
- [Registro técnico del checkpoint](https://github.com/igorosabel/ApiVoid/blob/main/docs/validation/a1.2-ofw10-checkpoint.md).
- [Cierre de las barreras de aislamiento](https://github.com/igorosabel/ApiVoid/commit/629c10c442972b8819ed5bb9e1d9710183ac1e02).
- [Validación del esquema ORM auxiliar](https://github.com/igorosabel/ApiVoid/commit/e8f29e47271b3b9ced9be82b7bc2c7bffb7803af).
- PHPUnit: 299 tests, 161 unitarios y 138 de integración.
- PHP CLI 8.6.1.
- MariaDB 12.3.3.
- OFW 9.12.2.

El titular confirma las pruebas reales. Las pruebas ordinarias de
CI no acreditan acceso a MariaDB privada.

## Incompatibilidades reproducidas

### OFW-S05

El modelo sintético OrmBankRecord sobrescribe getTableName()
para resolver la tabla plural orm_bank_records.

INSERT, UPDATE y DELETE funcionan correctamente.

findOne(), where(), all(), count() y count() con condiciones
intentan resolver la tabla singular orm_bank_record.

Los cinco métodos devuelven SQLSTATE 42S02 y código MariaDB 1146.

Compatibilidad observada de lectura: 0/5.

### OFW-S01

Los timestamps automáticos de OFW conservan únicamente segundos.

Valor observado en PHP: 2026-12-22 16:28:44.

Valor observado en MariaDB DATETIME(3):
2026-12-22 16:28:44.000.

El requisito de precisión de milisegundos sigue pendiente.

Ambas incompatibilidades estaban identificadas previamente en
el registro de sugerencias del framework.

No constituyen nuevos requisitos de diseño del videojuego.

## Decisión

El titular decide pausar temporalmente Void Universe y retomar
el desarrollo independiente de Osumi Framework 10.

La rama 10.x-dev inspeccionada en este checkpoint tiene la
referencia `f29369d1ab2c3032c2801755b9d95e1bf92ab67a`.

La revisión estática confirma que las dos incompatibilidades
siguen presentes en esa referencia.

Se revisarán las 18 sugerencias existentes junto con el roadmap
propio del framework, manteniendo su alcance generalista y la
retrocompatibilidad de las aplicaciones existentes.

No se establece automáticamente que las 18 sugerencias deban
publicarse en una misma versión.

No se modificarán vendor ni las convenciones del diseño para
eludir las incompatibilidades.

## Condiciones para reanudar

1. OFW 10 publicado y disponible realmente mediante Composer.
2. Release, dependencias, cambios y migraciones revisados.
3. Actualización controlada y reproducible de ApiVoid.
4. Regresión completa de configuración, HTTP, CLI, OLog,
   almacenamiento, aislamiento y persistencia.
5. Validación de las cuatro cuentas MariaDB reales.
6. Verificación de las cinco barreras y exclusión mutua.
7. Reejecución del banco ORM.
8. Resolución efectiva del mapeo plural y aceptación CRUD
   estricta, sin considerar compatibles los errores conocidos.
9. Continuación de A1.2.D.2.2.

Las restantes capacidades OFW se verificarán antes de sus
consumidores correspondientes.

No asumir compatibilidad por el mero hecho de publicar OFW 10.

## Preservación del estado durante la pausa

- ApiVoid sigue suspendido en Plesk.
- La landing pública continúa activa e independiente.
- No ejecutar nuevos despliegues ni operaciones de release.
- Se mantienen los perfiles privados y credenciales provisionadas.
- El selector principal sigue siendo development.
- No provisionar benchmark, private o production.
- No crear modelos físicos definitivos ni migraciones de aplicación.
- No habilitar registro público, cuentas reales o gameplay.
- No modificar servicios globales del servidor compartido.
- No reabrir diseño funcional, técnico o jurídico de la landing.

Los 214 diseños de tablas, 2195 columnas y 379 contratos REST
permanecen sin cambios.

A1.2 sigue abierto. Su cierre documental definitivo corresponde
a A1.2.H.

## Referencias

- [Ficha del hito A1](milestones/a1.md)
- [Hoja de ruta](roadmap.md)
- [Pendientes de implementación](pending.md)
- [Sugerencias OFW-S01–18](../technical/ofw-suggestions.md)
- [Continuidad general](../continuity.md)
- [ApiVoid](https://github.com/igorosabel/ApiVoid)
- [Osumi Framework](https://github.com/osumionline/framework)
