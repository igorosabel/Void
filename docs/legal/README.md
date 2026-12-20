# Documentación legal — fuente editorial

A0.5.A · [Diseño T15.4](../technical/implementation/04-legal-terms.md).
Los JSON de este directorio son la fuente editorial única, independiente de
las traducciones de interfaz y de las versiones de las aplicaciones/GDD/TDD.

## Estado editorial A0.5.C

Los dos archivos `terms/1.0/es.json` y `privacy/1.0/es.json` contienen
los textos simplificados propuestos para la landing, con 6 y 8 secciones
respectivamente, aceptados editorialmente por el titular.
El operador autoriza expresamente su exportación al candidato
privado el 2026-12-20. Estado **published**, versión 1.0,
con fechas de edición y vigencia 2026-12-20.
No constituyen condiciones de participación del videojuego ni
una revisión jurídica definitiva. La fecha de apertura pública
de la web se registrará por separado.

Titular y contacto confirmados por el usuario, que autoriza su
incorporación a los originales. Cuenta Gmail operativa según prueba
confirmada por el operador. Proyecto personal no comercial, sin
monetización, publicidad ni venta de datos declaradas.

Alojamiento Berein en Madrid; copias diarias y semanales, local y remota
en Francia. El operador confirma rotación Plesk por tamaño de 10240 KB,
diez archivos como máximo y compresión. No inferir plazo fijo ni
retención global de todos los registros procesados. Pendientes las
condiciones aplicables de los proveedores, conservación efectiva,
valoración de bases jurídicas y autorización final de publicación.

El catálogo selecciona las primeras ediciones 1.0 en español.
Los derivados se generan exclusivamente mediante el generador legal.
La autorización editorial de exportación no autoriza el acceso
público al sitio web. El cierre jurídico sigue pendiente.

Antes de publicar, completar los marcadores con información real y revisada:
identificación del titular/responsable y contacto, obligaciones aplicables,
proveedores de alojamiento/correo, logs, conservación, copias existentes,
transferencias, bases y derechos, licencias, seguridad y almacenamiento
real del navegador. Consultar [pendientes](../implementation/pending.md)
y [ficha A0](../implementation/milestones/a0.md). No introducir datos
personales en el repositorio público sin decisión expresa. No implementar
un banner salvo que lo exija el uso efectivo; verificar A0.7–8.
Autorizar publicación y fechas expresamente después de revisión aplicable,
calcular SHA-256 y generar los derivados según el procedimiento inferior.
No declarar cumplimiento por pasar el gate técnico.

## Esquema 1

- Ruta: `docs/legal/{terms,privacy}/<version>/<language>.json`.
- `schemaVersion`: 1 (entero); `document`: `terms` o `privacy`; `version`:
  identificador de 1–32 caracteres, comienza con dígito y admite dígitos,
  minúsculas ASCII, puntos, guiones y guiones bajos; sin puntos dobles ni
  punto final. No se requiere SemVer. `language`: código en minúsculas,
  máximo 16 caracteres, con subtags separados por guiones; evitar nombres
  reservados de Windows. ES es el idioma base obligatorio.
- `status`: `draft` durante edición; `published` sólo tras decisión expresa
  de publicación y revisión aplicable. Esta etiqueta autoriza exportación,
  no demuestra que un despliegue haya ocurrido.
- `publishedAt`, `effectiveAt`: fechas ISO `YYYY-MM-DD` reales, o null en
  borrador. Una edición exportada debe tener ambas fechas y vigencia no
  anterior a publicación. Los punteros se eligen expresamente; el generador
  no activa ediciones automáticamente por fecha ni orden de versión.
- `title`: texto; `sections`: array ordenado de objetos con `heading` y
  `blocks`. Bloques admitidos: `{"type":"paragraph","text":"..."}` y
  `{"type":"list","items":["...","..."]}`. Una edición exportada requiere
  al menos una sección y un bloque por sección, con textos no vacíos.
  No se admite un bloque HTML ni Markdown ejecutable. El consumidor debe
  renderizar mediante interpolación/elementos seguros, nunca `innerHTML`.
- UTF-8 sin BOM, finales LF. Git preserva LF mediante `.gitattributes`.
  Hash calculado sobre bytes exactos, incluidos espacios y LF final.

## Catálogo editorial y manifiesto derivado

`catalog.json` contiene `schemaVersion: 1` y `documents` con `terms` y
`privacy`. Cada entrada contiene `currentVersion` (string o null) y
`versions` (array). Ejemplo esquemático de entrada, **no copiar como dato
real**: `{"version":"1.0","languages":{"es":"<SHA-256 real en minúsculas>"}}`.
El generador sólo lee/exporta las ediciones explícitamente enumeradas en
el catálogo, con status published y hash coincidente. No escanea borradores
para publicarlos. Cada versión enumerada debe incluir español; se pueden
incorporar traducciones equivalentes más adelante, sin cambiar los bytes
previos. La equivalencia editorial de traducciones exige revisión humana.

`public/legal/manifest.json` mantiene los punteros y las ediciones por
idioma, con `url`, `sha256`, `bytes`, `publishedAt` y `effectiveAt`.
Los documentos autorizados se copian byte a byte a
`public/legal/{terms,privacy}/<version>/<language>.json`. El manifiesto es
la única lista de ediciones disponibles para la interfaz. La ruta de
consulta será `/terms` o `/privacy` con `?version=...` para históricos;
A0.5.B implementa la consulta Angular y verificación de longitud y
SHA-256 de los bytes antes de renderizar. Requiere HTTPS o contexto local
seguro; la selección inicial es ES y no hay fallback silencioso ante una
versión inexistente. A0.5.D añade listado de ediciones autorizadas, vigente
primero, restantes por fecha de publicación, foco al cambiar versión y
pruebas de historial e integridad individual. El manifiesto no es una firma digital ni valida por sí
solo la aceptación contractual; ApiVoid tendrá su copia autoritativa en
la fase correspondiente.

## Generación y comprobación

Desde la raíz del repositorio, Python 3.10+ sin dependencias:

```powershell
python scripts/generate-legal-documents.py
python scripts/generate-legal-documents.py --check
python scripts/test-legal-documents.py
```

En Linux, sustituir `python` por `python3`. El generador permite `--root` para
pruebas aisladas. `--check` no escribe nada; detecta archivos ausentes,
obsoletos, inesperados, hashes incorrectos y ediciones modificadas. El modo
normal no sobrescribe ediciones existentes ni retira historia del
manifiesto previo; sólo añade las ediciones nuevas y actualiza el manifiesto
mediante reemplazo atómico. No ejecutar dos generadores simultáneamente.
Desde A0.8.B la CI comprueba la inmutabilidad de las ediciones publicadas frente
al commit base de Git. Esto no sustituye la revisión ni la comprobación frente a
una última release realmente desplegada y registrada de forma fiable: un
operador con acceso al repositorio puede alterar también catálogo e historial.
La integración de esa referencia confiable en el mecanismo de publicación
sigue pendiente. No modificar a mano los archivos derivados.

Antes de la publicación pública, además de contacto, responsable y revisión
jurídica aplicable confirmados, ejecutar:

```powershell
python scripts/generate-legal-documents.py --check --require-published
```

Este control técnico exige versiones vigentes de ambos documentos con
ediciones ES, fechas de publicación no futuras y vigencia actual según la
fecha local del entorno. **Debe fallar inicialmente**. No acredita por sí
solo la suficiencia de los textos ni autoriza despliegue. Su incorporación
obligatoria al mecanismo de despliegue sigue pendiente de A0.8.D–E. Desde
A0.8.B, `scripts/check-preview-publication.py --publication --package-dir ...`
integra el gate legal, procedencia e integridad del candidato y exige una base
explícita de release anterior o `--first-release` (no autorización por sí sola).
La CI ordinaria ejecuta --check, las 18 pruebas legales y el control del
historial Git sin exigir ediciones publicadas; no ejecuta el modo publicación.
El gate --require-published sigue siendo obligatorio antes de publicar.
No añadir una dependencia Python a `npm start` o `npm run validate`.

Para preparar una edición tras revisión y autorización: completar el original,
indicar las fechas reales y estado published, calcular su SHA-256 sin
reserializar (`Get-FileHash -Algorithm SHA256 <archivo>` en PowerShell;
`sha256sum <archivo>` en Linux), convertir el hash a minúsculas e incorporarlo
al catálogo. Elegir `currentVersion` expresamente si debe ser vigente.
Generar, comprobar, revisar diff y conservar en Git original, catálogo,
manifiesto y copias exactas. Cualquier modificación posterior del contenido
publicado requiere una versión nueva; CSS y traducciones de interfaz no
modifican la edición. No editar ediciones publicadas para corregirlas.

Las pruebas sólo usan fixtures sintéticas en directorios temporales; no
introducen ediciones falsas en la fuente editorial ni en public.
