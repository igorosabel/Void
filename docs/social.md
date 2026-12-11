# Void Universe — Interacción social (bloque 13)

**Estado:** cinco partes aprobadas · GDD v0.30.0 · 8 de diciembre de 2026. Diseño conceptual cerrado; no es una especificación técnica ni código.

## 1. Alcance y principios

Void Universe es un juego, no una red social. En v1, la colaboración será voluntaria y se apoyará en perfiles públicos básicos, presencia local, amistades, mensajes privados y herramientas mínimas de bloqueo y denuncia. Un jugador solitario puede disfrutar de los cuatro pilares sin pertenecer a grupos. No se desarrollan organizaciones, chat grupal/público, seguidores ni mecánicas colectivas. Las posibilidades futuras se conservan en [future-versions.md](future-versions.md), sin compromiso de versión o fecha. No hay nuevos recursos gráficos: se reutilizan los 307 diseños publicados.

## 2. Identidad, presencia y amistades

### 2.1. Identidad y perfil público

Un personaje por cuenta, nombre público único y modificable, raza irreversible, avatar elegible de su propia civilización, sin nivel ni experiencia de personaje. Identificador interno permanente e independiente del nombre, no visible en interfaz. Un cambio de nombre preserva amistades, mensajes, bloqueos e historiales; listas y conversaciones muestran automáticamente el nombre actual. El perfil público básico contiene nombre, avatar y civilización. No contiene organización en v1. El bloque 14 aprueba un único reconocimiento destacado elegido entre logros desbloqueados, opcional y por defecto ninguno; no lista pública de logros, puntuación global ni nivel artificial.

| Información | Perfil remoto | Misma ubicación | Amigo remoto |
|---|---|---|---|
| Nombre, avatar, civilización | Sí | Sí | Sí |
| Reconocimiento destacado elegido | Si se ha seleccionado | Si se ha seleccionado | Si se ha seleccionado |
| Estado de conexión | No | Sí | Sí |
| Nombre, modelo y clase de nave activa | No | Sí | No |
| Actividad actual y protección PvP | No | Sí | No |
| Ubicación exacta | No | Conocida | No |
| Créditos, carga, combustible, equipamiento instalado | No | No | No |
| Casco/escudo exactos antes del combate | No | No | No |
| Reputación diplomática personal | No | No | No |
| Naves en propiedad, nivel de hangar, ubicación de base | No | No | No |

La visibilidad específica de participantes durante un combate se mantiene conforme a [combat.md](combat.md). Correo y datos de acceso nunca son públicos. No hay listas públicas de amigos, actividad social ni bloqueados.

### 2.2. Búsqueda y presencia

Buscador accesible desde cualquier ubicación, por nombre público sin distinguir mayúsculas/minúsculas, coincidencia parcial por prefijo con mínimo tres caracteres; máximo 20 resultados, orden alfabético estable, sin listado global. No hay nombres válidos de menos de seis caracteres. Permite buscar desconectados. No buscar por ubicación, patrimonio o potencia; no listado global de conectados. Nombre público: mínimo seis tras trim exterior, sin emojis, espacios interiores permitidos, máximo32 según modelo, unicidad global sin distinguir mayúsculas/minúsculas (decisión expresa usuario al cerrar T04.5). T11 normalización Unicode, caracteres exactos y reutilización histórica pendientes.

Cada planeta, luna y punto general de entrada del sistema muestra los jugadores conectados físicamente allí (no desconectados ni en tránsito). No radar de personas ni recuentos en otros cuerpos del mismo sistema ni mapa global. La selección de un cuerpo en la interfaz no equivale a desplazarse. Desde la presencia local, consultar perfil, pedir amistad, enviar mensaje, proponer comercio o atacar si las reglas lo permiten. No se revela la ubicación remota por amistad o bloqueo.

Dos estados reales: conectado y desconectado, determinados por el servidor con el mismo criterio social y de elegibilidad PvP. No estados manuales de invisible, ausente u ocupado, ni hora de última conexión ni duración de sesión. El criterio técnico de detección de desconexión está pendiente; un combate iniciado continúa offline según reglas anteriores.

### 2.3. Amistad bilateral

Solicitud gratuita, desde cualquier lugar a cualquier personaje jugable, conectado o no, independientemente de raza y reputación. Aceptación bilateral; rechazar o cancelar mantiene sin amistad; las solicitudes cruzadas equivalen a consentimiento mutuo y se aceptan automáticamente si ambos tienen plaza. Sin duplicados. Si cualquiera ha alcanzado el límite no se completa la aceptación. No seguidores unilaterales.

| Parámetro inicial configurable | Valor |
|---|---:|
| Amigos máximos por personaje | 100 |
| Solicitudes enviadas pendientes | 20 |
| Solicitudes recibidas pendientes | 100 |
| Caducidad de solicitud | 7 días reales |
| Espera para repetir solicitud rechazada | 24 horas |

Lista privada: primero conectados, después desconectados, orden alfabético dentro de cada grupo; buscador propio y solicitudes entrantes/salientes separadas. Cualquiera puede eliminar la amistad inmediatamente, de forma bilateral, gratis y sin penalización ni notificación explícita. No se borran conversaciones y puede solicitarse de nuevo. Eliminar amistad no es bloquear.

Notificaciones persistentes de solicitud y aceptación, sin avisos de cada conexión/desconexión. Sin localización automática de amigos. No efectos sobre diplomacia, precio, acceso a servicios, recompensas, comisiones, daño, PvP, extracción, almacenamiento o acceso a bienes privados. Amigos pueden atacarse según reglas ordinarias.

## 3. Comunicación entre jugadores

### 3.1. Mensajes privados

Una sola conversación persistente por pareja de personajes, exclusivamente entre dos. Cualquier jugador puede contactar a cualquier otro (amigo o desconocido, conectado o desconectado), desde cualquier lugar, salvo bloqueo social o restricción administrativa aplicable. Sin solicitudes de conversación ni bandeja especial para desconocidos. Acceso desde perfil, lista de amigos o bandeja de mensajes. Texto plano y emojis de teclado, fecha/hora de envío, contador de no leídos. Conversaciones ordenadas por fecha del último mensaje; sin carpetas, etiquetas, fijado ni archivo. No imágenes, archivos, audio, formato enriquecido, reacciones, respuestas a mensajes concretos, edición ni borrado manual de mensajes enviados, indicador de escritura, confirmación de lectura al remitente ni previsualización de enlaces.

| Parámetro inicial configurable | Valor |
|---|---:|
| Longitud máxima por mensaje | 1.000 puntos de código Unicode |
| Mensajes enviados por minuto | 10 |
| Mensajes enviados por día | 500 |
| Carga inicial de historial | 30 mensajes |
| Retención ordinaria | 90 días |
| Coste | Gratuito |

Sin límite de conversaciones. Una tarea elimina mensajes anteriores a 90 días, con excepción de la evidencia conservada en denuncias. Sin correos ni push por mensajes, ni interrupción de la acción principal. Contador de mensajes no leídos separado de notificaciones generales, sin duplicar cada mensaje como aviso. La implementación temporal, paginación y sincronización se definirán en diseño técnico.

### 3.2. Compartir ubicación

Botón que inserta como texto en el campo de escritura los datos de ubicación actual: nombre público del sistema, denominación original derivada de sus coordenadas con patrón `S#{X}#{Y}` y cuerpo cuando corresponda. Ejemplo: «Estoy en el sistema Nueva Esperanza (S#37#84), planeta Aurora.» En un natal, «Sol (S#0#0)». No repetir el código si coincide con el nombre público; indicar luna o punto de entrada según contexto. Envío voluntario; referencia estática en el momento del envío, no seguimiento. No mensajes especiales, navegación automática ni mapas interactivos. No desbloquea sistemas, conexiones, cartografía ni detalles de cuerpos. No sustituye compra/intercambio de mapas. No permite compartir automáticamente la ubicación de terceros. Deshabilitar la inserción automática durante viaje interno, salto interestelar o rescate; se puede escribir normalmente. Precisión aprobada al cerrar T03.11, 10 de diciembre de 2026.

## 4. Agrupaciones y cooperación

La v1 no incluye organizaciones ni campo de pertenencia en perfil, emblemas personalizados, jerarquías, roles, invitaciones a grupos, chat global/local/racial/grupal, tablones de anuncios ni canales de organizaciones. No tesorerías, almacenes, bases, cartografía ni objetivos colectivos; no expediciones sincronizadas, flotas, guerras ni control territorial. No hay bonificaciones por grupos ni obligación de colaborar. Se conservan las ideas de organizaciones y ampliaciones en [future-versions.md](future-versions.md).

## 5. Privacidad y moderación

### 5.1. Bloqueo social

Unilateral, gratuito, desde perfil o conversación; no requiere consentimiento. Si cualquiera bloquea al otro, se impiden mensajes, solicitudes de amistad y comercio directo en ambas direcciones; se elimina amistad existente y se cancelan solicitudes pendientes. Si había intercambio directo en negociación sin ejecutar, se cancela y libera reservas; una transacción ejecutada no se revierte. No afecta al bazar universal, visibilidad física local, consulta de perfil ni reputación; no concede inmunidad PvP. Distinguir del bloqueo temporal de pareja por combate de 30 minutos, que sí afecta a elegibilidad PvP.

Lista privada de bloqueados en configuración; desbloqueo sin notificación, no restaura amistades ni solicitudes. Si la otra parte mantiene su propio bloqueo, las restricciones siguen vigentes. Conversaciones anteriores consultables hasta el límite ordinario de 90 días, también denunciables; no se permiten nuevos mensajes mientras exista bloqueo. Sin notificar bloqueo ni desbloqueo.

### 5.2. Denuncias

Denunciar un mensaje privado concreto o el perfil público de un jugador. Motivos: insultos/acoso, nombre inapropiado, spam/publicidad, trampas o aprovechamiento de errores, otros. Información adicional opcional, hasta 1.000 puntos de código Unicode; máximo cinco denuncias por día (configurable). Conservar copia del mensaje denunciado, remitente, destinatario y fecha, incluso al expirar el historial ordinario. La identidad del denunciante no se comunica al denunciado por el sistema.

Revisión manual desde administración, tres estados: pendiente (sin revisar), resuelta (considerada procedente, no implica sanción obligatoria), descartada (no procedente). Sin sanción automática por cantidad de denuncias. No sistema complejo de expedientes, votaciones, tribunales ni conversaciones de moderación. La conservación final de evidencias, permisos, seguridad y detalles de resolución se definen en bloque 16 y planificación técnica.

### 5.3. Sanciones administrativas

| Herramienta manual | Efecto |
|---|---|
| Advertencia | Notificación al jugador sobre su comportamiento |
| Restricción social temporal | Impide enviar mensajes y nuevas solicitudes de amistad durante un periodo; permite responder recibidas, leer, bloquear y denunciar |
| Suspensión temporal | Impide acceso al juego hasta fecha determinada |
| Suspensión permanente | Impide acceso indefinidamente |

Administrador puede levantar sanciones y exigir cambio de nombre inapropiado. Sin puntos disciplinarios ni escalado automático. Suspensión cierra todas las sesiones activas, conserva personaje y bienes (créditos, naves, inventarios, cartografía, hangares y bases), acciones ya iniciadas según reglas offline, combate en curso continúa, no nuevos ataques PvP; bazar ya iniciado funciona normalmente. No confiscación automática. Correcciones de abusos económicos se estudian en bloque 16.

### 5.4. Privacidad y seguridad

| Dato | Acceso |
|---|---|
| Nombre, avatar, civilización | Público entre jugadores |
| Reconocimiento destacado | Público solo si se elige |
| Seis estadísticas clasificatorias | Público en rankings si participa; activado por defecto, exclusión inmediata |
| Resto de estadísticas, récords e historial de juego | Propietario |
| Correo y datos de acceso | Privado |
| Amigos y bloqueados | Propietario |
| Conversaciones | Participantes |
| Denuncias | Denunciante y administración |
| Historial de sanciones | Administración y afectado |

Administradores acceden a evidencias necesarias para resolver denuncias; no vigilancia general de mensajes. Registrar accesos administrativos y sanciones. Todo texto de jugadores se representa como texto plano, sin ejecutar HTML/JavaScript. No moderación IA, filtros complejos, análisis de comportamiento, moderación comunitaria ni procedimientos complejos de apelación dentro del juego. Aspectos legales, retención de evidencia y procedimientos de revisión de sanciones fuera del juego pendientes de concretar; no afirmar cumplimiento legal por este diseño.

## 6. Integración con mecánicas anteriores

- Buscar, consultar, gestionar amigos, enviar mensajes, bloquear y denunciar no consumen acción principal ni detienen viaje, extracción, construcción, reparación, rescate o combate. Se mantienen restricciones administrativas y reglas de conexión.
- Negociar por mensaje es informal; no contratos vinculantes ni adjuntos de créditos, bienes, combustible, componentes o mapas. Para materializar acuerdo se exige comercio directo presencial con sus reglas y confirmaciones, o uso normal del bazar. Bloqueo social cancela intercambio pendiente; no revierte operaciones completadas. Regalos mediante comercio directo permitido, sin transferencias remotas.
- Expediciones informales: cada jugador realiza viajes, consumo, exploración, descubrimientos, recompensas, cartografía, extracción y vestigios individualmente. Sin seguir automáticamente a otro ni compartir desbloqueos. Mapas mediante comercio ya aprobado.
- PvP entre amigos o bloqueados sigue condiciones ordinarias; no combate cooperativo ni intervención de terceros, escudos compartidos, reparación remota o transferencia de combustible durante combate. Los enemigos y temporizadores Nul son individuales, incluso con amigos en el mismo sistema. No cambiar protecciones, reputación o botín aprobados.
- Hangares y bases privadas sin acceso de terceros: no consultar, depositar ni retirar bienes, utilizar reservas, gestionar naves ni destino de rescate ajeno. La ayuda con recursos o combustible se realiza por comercio ordinario (puede ser regalo) sujeto a restricciones.
- Sistema único de notificaciones generales persistentes con solicitudes/aceptaciones y avisos administrativos; contador independiente de no leídos. Interfaz conceptual aprobada en [bloque 15](interface-ux.md).

## 7. Estructura funcional y pendientes

Tres pantallas sociales conceptuales: Amigos (lista y solicitudes), Jugadores (buscador y perfiles), Mensajes (bandeja y conversación). Bloqueados en configuración; jugadores presentes en ubicación actual. Reutilizar avatares, emblemas y naves disponibles; sin nuevas ilustraciones. Los ejemplos de nombres, perfiles y pantallas de la discusión no forman parte del catálogo oficial.

Bloque 14 cerrado: [progresión](progression.md) define reconocimiento opcional, estadísticas privadas y seis rankings activados por defecto con exclusión voluntaria inmediata; la autoría histórica permanece independiente. Navegación/presentación aprobadas en bloque 15; quedan para bloque 16 gestión de denuncias, sanciones, auditoría, configuración y equilibrio. Pendientes técnicos: normalización de nombres, detección de sesiones y presencia, atomicidad de solicitudes/aceptaciones/bloqueos frente a intercambios, límites temporales y retención, permisos administrativos, privacidad y seguridad. No se ha decidido stack, número de servicios, modelos de datos, rutas ni transporte en tiempo real. Se contempla interfaz del juego, panel privado de administración y backend(s); solo reflexión preliminar, sin arquitectura aprobada. No iniciar código hasta cerrar diseño y planificación.

## Integración de interfaz (bloque 15)

[Interfaz](interface-ux.md) concreta Comunicaciones, amigos, perfiles, mensajes en dos columnas/escritorio y sucesivas/móvil, ubicación como texto, centro de notificaciones, privacidad, bloqueo/denuncia, acceso por correo verificado y creación de personaje. No cambia privacidad, presencia ni límites. Seguridad y retención en bloque 16 y diseño técnico.

## Precisiones aprobadas T04.5.9

Nombre de ejemplo válido «Sir Lancelot» (trim exterior, mínimo6, espacios interiores, sin emojis); mismo validador para creación/disponibilidad/cambio/corrección. Buscador mínimo3 permanece. Se puede solicitar amistad aun sin plaza, comprobar capacidad al aceptar. Conversación se materializa con primer envío, consulta no marca leído; lectura explícita monotónica por dispositivo propio, sin recibos ajenos; mensajes conservados entrantes después del cursor cuentan. Unicode puntos de código para mensajes y detalles denuncia (emoji permitido en texto social, no en nombre); frecuencia por remitente 10/60s móvil, 500 por ciclo 03:00 UTC; solo éxitos, replay no duplica. No revelar dirección inversa del bloqueo ni notificación explícita; cancelar negociación pendiente atómicamente. Denuncias propias consultables sin notas internas ni sanciones ajenas, evidencia capturada por servidor, no autodenuncia ni mensaje propio/ajeno. Restricción social no impide responder solicitudes recibidas. Notificaciones ordinarias90 días configurables por categoría, admin política específica; marcar todas hasta corte confirmado protegido de nuevos avisos, concurrencia T06. Resumen contadores separados; REST acciones, WS eventos. Ver [contratos](technical/game-api/09-social-communications.md). Seguridad, legalidad, retención de evidencia y concurrencia siguen pendientes.

## Precisiones aprobadas T04.6.5–8 (TDD v0.11.0)

[Moderación](technical/admin-api/05-moderation.md): acceso explícito justificado y auditado al mensaje denunciado o perfil capturado, no conversación completa; si falla auditoría no entregar. Resolución puede aplicar sanción atómica o ninguna, notificar al denunciante sin notas internas ni sanción ajena; rectificación excepcional no reabre ni altera medidas automáticamente. Restricción social impide solo nuevos mensajes y solicitudes salientes; entrantes, respuesta, bloqueo y comercio según reglas, solicitudes previas conservadas. Suspensiones combinables, fechas efectivas, revocar sesiones previas, actividad legítima continúa, no confiscar; historial propio mediante GET /auth/sanctions, login restringido sin presencia ni juego, nuevo login al recuperar acceso. Cambio de nombre requerido conserva sesión pero invalida conexiones; nombre diferente normalizado y válido, cumplimiento atómico, solo lectura admite flujo correctivo. Suspensión prevalece. Warning informativa y retirada auditada; revocar sesiones por seguridad no sanciona. Ranking excluye durante suspensión/corrección de nombre, no warning/social; retorno siguiente ciclo. Avisos individuales oficiales mediante notificación, no chat ni envío masivo; global una fila con vigencia, sin no-leído. Mantenimiento conserva sesiones válidas pero no conexiones anteriores, readonly cancela negociaciones pendientes. [Sistema](technical/admin-api/08-maintenance-system-audit.md). Seguridad, legalidad, retención y concurrencia pendientes; sin implementación.
