# T09.4 — Landing page pública

**Estado:** aprobado; recuperación parcial con corrección expresa del usuario sobre generación procedural. [T09](../interface.md) · [Política pública](../public-development.md) · [T08](../frontend.md).

## Finalidad

Landing pública `https://void.osumi.es`, primer hito T15, presentación del juego y escaparate profesional del proyecto. Antes de funcionalidades jugables: no requiere ApiVoid, MariaDB, WebSocket ni inicialización de estado del juego. Preview independiente, inicialmente sin Service Worker según T08.8; no registro/login operativo ni fechas de lanzamiento no acordadas. Código y documentación públicos; acceso jugable restringido al autor y colaboradores autorizados hasta v1. Utilizar arte ya aprobado seleccionado explícitamente, no copiar `docs/` íntegro al sitio. La home se reutiliza en producción con CTA de acceso cuando proceda.

## Siete secciones

| Orden | Sección | Identificador de diseño recuperado |
|---|---|---|
| 1 | Presentación / hero | `hero` |
| 2 | Gran Ruptura | `history` |
| 3 | Cuatro pilares | `pillars` |
| 4 | Civilizaciones jugables | `civilizations` |
| 5 | Amenaza Nul | `nul-threat` |
| 6 | Ecosistema técnico y repositorios | `ecosystem` |
| 7 | Estado del desarrollo | `status` |

Ubicación Angular `features/public/home/`. Tema neutral de aplicación (no cabina racial), responsive. Logotipo oficial, narrativa introductoria sin spoilers, presentación visual de las seis civilizaciones jugables y Nul como amenaza no jugable; cuatro pilares recursos, comercio, exploración y combate. Estado «En desarrollo» y «Próximamente» sin prometer calendario. Enlaces a Void, ApiVoid, VoidAdmin, void-ui, librerías y contratos cuando estén realmente publicados; aplicar las reglas de [desarrollo público](../public-development.md). No afirmar que existen contratos operativos o repositorios aún pendientes. Enlaces de marca no dependen de un icono inexistente de Lucide.

## Textos recuperados

**Hero:** «El universo está por descubrir.»

**Exploración (corrección aprobada):**

> Adéntrate en un universo de generación procedural que crece a medida que los jugadores lo exploran. Descubre nuevos sistemas estelares, planetas y lunas, vive tu propia aventura y contribuye a reconstruir la cartografía del universo.

La corrección se incorpora al texto de exploración: enfatizar experiencias distintas de jugadores dentro del mismo universo persistente compartido, no mundos independientes ni universos nuevos por cuenta.

**Cierre:** «Cada jugador escribe su propia historia. Entre todos construyen el universo.»

## Pendientes editoriales

No se recuperaron íntegramente los textos de historia, restantes pilares, civilizaciones, Nul, ecosistema, estado, botones y pies de página ni composición visual exacta. La estructura y los textos anteriores conservan lo recuperado; no presentar una nueva redacción como texto aprobado. Completar/confirmar durante preparación de la landing, manteniendo el lore del GDD, internacionalización y accesibilidad. No se ha implementado, compilado ni publicado la landing.

## Entregables legales T11.11–12 (v0.34.0)
Incluir páginas públicas `/terms` (términos y condiciones) y `/privacy` (política de privacidad) en Void: sin login/backend/WS, tema oscuro, responsive, i18n, versión y fecha, enlaces pie landing/registro/preferencias. Términos cubren participación, cuentas, conducta, bots, colusión, sanciones, propiedad virtual, cierre y disponibilidad. Privacidad cubre datos, finalidades/bases, retención, cookies, proveedores, seguridad y derechos; no consentimiento universal. Landing debe tener información legal aplicable desde publicación. Textos revisados antes del registro público; T14 responsable/proveedores/menores/cookies/buzón candidato privacy@void.osumi.es, derechos/bloqueo/incidentes; T15 diseñar aceptación expresa de versión de términos y evidencia/persistencia/contrato, sin añadir esquema/rutas aún. Sin afirmar buzón, páginas o textos publicados. [Privacidad](../security/11-privacy-retention.md) · [Cierre](../security/12-validation-closure.md).


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

[Textos ES y siete secciones aprobados](../../consolidation/09-landing-copy.md); [R01.7](../../consolidation/08-interface-design.md). Próximamente estado, enlaces funcionales y arte existente. /terms /privacy y aceptación pendientes, primer hito T15.

## T15.3 — Plan de implementación aprobado (v0.49.0)

[Plan A0](../implementation/03-a0-landing.md), textos R01.7 aprobados en su fuente; los pendientes de recuperación anteriores son históricos, no reabrir textos ni arte. Originales intactos, derivados web, tema neutral, 1280px, pilares4/2/1 y razas3/2/1, ES inicial, tres rutas, SEO, preview separado, criterios y nueve tareas. Contacto/revisión legal y validación efectiva pendientes. Sin código ni publicación.
