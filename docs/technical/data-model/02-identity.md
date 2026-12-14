# T03 — Parte 2/12: Cuentas, personajes y civilizaciones

**Estado:** aprobada · TDD 0.5.0 (T03 cerrado) · 10 de diciembre de 2026.

[Índice T03](../data-model.md) · [TDD](../../technical-design.md) · [Reglas de cálculo](../calculation-rules.md)

Fuentes funcionales: [GDD](../../void-universe-gdd.md), [economía](../../economy-trade.md), [social](../../social.md), [progresión](../../progression.md), [interfaz](../../interface-ux.md). Separación entre identidad privada, personaje, catálogos y preferencias. Se incorporan los campos de fecha omitidos en la propuesta inicial, tal como se aprobó al revisar OFW.

## Diccionario de datos

Los campos indicados son especificaciones de diseño, no DDL ejecutable. `PK` indica clave primaria. Las FK, unicidades y reglas específicas figuran junto a cada tabla; las restricciones transversales y pendientes se recogen en el índice T03. Salvo indicación NULL, los campos se proponen obligatorios; los defaults técnicos no explicitados quedan para migraciones.

### `accounts`

**Comentario SQL de tabla:** Cuentas de acceso de los usuarios de Void Universe.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador único de la cuenta |
| `email` | VARCHAR(254), NULL | — | Correo electrónico del usuario; NULL tras retirada definitiva |
| `email_normalized` | VARCHAR(254), NULL | — | Correo normalizado para identificación y unicidad; NULL tras retirada definitiva |
| `password_hash` | VARCHAR(255), NULL | — | Hash seguro de la contraseña; NULL tras retirada definitiva |
| `status` | VARCHAR(24), NOT NULL | — | Estado del ciclo de vida de la cuenta |
| `email_verified_at` | DATETIME(3), NULL | — | Fecha UTC de verificación del correo |
| `last_login_at` | DATETIME(3), NULL | — | Fecha UTC del último acceso satisfactorio |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |
| `deleted_at` | DATETIME(3), NULL | — | Fecha UTC de eliminación lógica, si procede |

**Restricciones y ciclo de vida:**

- UNIQUE(email_normalized); estados pending_verification, active, closed. Normalización, hash, cierre y anonimización en T11. El correo nunca es público. Suspensión derivada de player_sanctions vigente, no estado duplicado; revocación de sesiones.

### `account_sessions`

**Comentario SQL de tabla:** Sesiones de acceso independientes de las cuentas de jugadores.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador único de la sesión |
| `account_id` | INT UNSIGNED, NOT NULL | — | Cuenta propietaria de la sesión |
| `token_hash` | CHAR(64), NOT NULL | — | Hash del token de sesión, nunca el token original |
| `scope` | VARCHAR(24), NOT NULL | — | Ámbito autorizado de la sesión de cuenta, ordinario o restringido a consulta de sanciones |
| `user_agent` | VARCHAR(512), NULL | — | Información del navegador utilizado |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación |
| `last_used_at` | DATETIME(3), NOT NULL | — | Fecha UTC del último uso registrado |
| `expires_at` | DATETIME(3), NOT NULL | — | Caducidad UTC deslizante para sesión normal o absoluta para ámbito restringido |
| `revoked_at` | DATETIME(3), NULL | — | Fecha UTC de revocación |
| `revocation_reason` | VARCHAR(50), NULL | — | Código del motivo de revocación |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK accounts; UNIQUE(token_hash); índices account_id y expires_at. Sesiones independientes revocables; limitar escrituras last_used_at. Protocolo de tokens y caducidades T11. Sesión válida no equivale a presencia efectiva. Scope normal (inicial) o sanctions_only, CHECK cerrado, asignado por servidor. Restringida tras autenticación válida suspendida, solo session/sanctions/logout, no WS ni elevación automática. Login nuevo para recuperar ámbito normal; T11 credenciales y caducidad.

### `account_tokens`

**Comentario SQL de tabla:** Tokens temporales y de un solo uso para operaciones de seguridad de las cuentas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador único del token |
| `account_id` | INT UNSIGNED, NOT NULL | — | Cuenta destinataria |
| `type` | VARCHAR(32), NOT NULL | — | Finalidad del token |
| `token_hash` | CHAR(64), NOT NULL | — | Hash seguro del token generado |
| `target_email` | VARCHAR(254), NULL | — | Nuevo correo electrónico asociado a la solicitud de modificación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de generación |
| `expires_at` | DATETIME(3), NOT NULL | — | Fecha UTC de caducidad |
| `used_at` | DATETIME(3), NULL | — | Fecha UTC de utilización |
| `revoked_at` | DATETIME(3), NULL | — | Fecha UTC de invalidación anticipada |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK accounts. Tipos email_verification, password_reset, email_change_verification; caducables, de un solo uso, no tokens ordinarios de sesión. T04.5.1: target_email obligatorio para email_change_verification, NULL para otros tipos; vincular al token y cuenta, revalidar unicidad al confirmar; normalización y retención T11.

### `account_terms_acceptances`

**Comentario SQL de tabla:** Registro de aceptación expresa de versiones de los términos y condiciones por las cuentas de jugadores.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador único de la aceptación |
| `account_id` | INT UNSIGNED, NOT NULL | — | Cuenta que realiza la aceptación |
| `terms_version` | VARCHAR(32), NOT NULL | — | Identificador de la edición contractual aceptada |
| `language_code` | VARCHAR(16), NOT NULL | — | Idioma del documento presentado al aceptar |
| `content_sha256` | CHAR(64), NOT NULL | — | Huella SHA-256 de los bytes exactos del documento publicado |
| `accepted_at` | DATETIME(3), NOT NULL | — | Fecha UTC de aceptación determinada por el servidor |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

FK accounts.id; UNIQUE(account_id,terms_version), igualdad exacta de versión/hash, validar idioma/hash/manifiesto. Alta inmutable ordinaria, replay sin cambiar fecha, no almacenar IP/fingerprint. RESTRICT candidato; limpieza de pendientes y evidencia tras cierre según política legal, no cascada ciega. No atribuir aceptación provisional a quien recupera contraseña antes de verificar; mecanismo exacto de invalidación y reaceptación misma versión pendiente antes de cuentas reales. Ver [T15.4](../implementation/04-legal-terms.md). 8 columnas de diseño, sin DDL.

### `players`

**Comentario SQL de tabla:** Personajes persistentes que participan en el universo compartido.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador permanente del personaje |
| `account_id` | INT UNSIGNED, NOT NULL | — | Cuenta propietaria del personaje |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización elegida durante la creación, irreversible |
| `avatar_id` | INT UNSIGNED, NOT NULL | — | Avatar seleccionado de la propia civilización |
| `name` | VARCHAR(32), NOT NULL | — | Nombre público actual del personaje |
| `name_normalized` | VARCHAR(128), NOT NULL | — | Nombre normalizado para búsqueda y unicidad |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente del estado de identidad |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del personaje |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación |
| `deleted_at` | DATETIME(3), NULL | — | Fecha UTC de eliminación lógica, si procede |

**Restricciones y ciclo de vida:**

- UNIQUE(account_id), UNIQUE(name_normalized); nombre mínimo6 tras trim inicial/final, sin emojis, espacios interiores permitidos, máximo32 según tipo, unicidad case insensitive; T11 normalización Unicode/repertorio exacto y collation; FK accounts y races; FK compuesta (race_id,avatar_id) a race_avatars(race_id,id). Raza jugable e irreversible por servicio. Sin XP, nivel o atributos progresivos. Saldo, ubicación, nave activa y estadísticas en otros dominios.

### `player_name_history`

**Comentario SQL de tabla:** Historial de modificaciones del nombre público de los personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del cambio |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje que ha cambiado de nombre |
| `previous_name` | VARCHAR(32), NOT NULL | — | Nombre público anterior |
| `new_name` | VARCHAR(32), NOT NULL | — | Nuevo nombre público |
| `source` | VARCHAR(24), NOT NULL | — | Origen del cambio, jugador o administración |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC del cambio |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players. Histórico privado administrativo e inmutable; cambios administrativos auditados. Retención por decidir.

### `player_preferences`

**Comentario SQL de tabla:** Preferencias persistentes de configuración y privacidad de los personajes.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `player_id` | INT UNSIGNED, NOT NULL | PK | Personaje propietario |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma seleccionado |
| `reduced_motion` | BOOLEAN, NOT NULL | — | Reduce animaciones decorativas |
| `large_text` | BOOLEAN, NOT NULL | — | Activa textos de mayor tamaño |
| `show_toasts` | BOOLEAN, NOT NULL | — | Muestra avisos breves ordinarios |
| `ranking_enabled` | BOOLEAN, NOT NULL | — | Participación en clasificaciones públicas |
| `featured_achievement_id` | INT UNSIGNED, NULL | — | Logro desbloqueado elegido como reconocimiento público |
| `featured_mission_id` | BIGINT, NULL | — | Identificador de la misión seleccionada para seguimiento destacado |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de las preferencias del personaje |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players y languages. Defaults: castellano, reduced_motion=0, large_text=0, show_toasts=1, ranking_enabled=1. Menú compacto, zoom y disposición de paneles locales al dispositivo; idioma con caché local. T03.10: FK featured_achievement_id a achievement_definitions; comprobar concesión propia vigente en player_achievements, NULL por defecto y retirar reconocimiento al revocar. T04.5.7: featured_mission_id FK player_missions.id, NULL por defecto; solo misión propia pendiente de resolver (active/ready, incluye iniciación), limpiar al cerrar en misma transacción e incrementar revision. Validar propiedad; no cascada de historial. T04.5.1: revision inicial 1, aumentar atómicamente por modificación; PUT completo con revisión esperada, no permitir respuesta obsoleta. Registro habilitable por regla global; cambio de contraseña revoca todas las sesiones según T11.

### `languages`

**Comentario SQL de tabla:** Idiomas disponibles para la interfaz y los contenidos traducibles de Void Universe.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del idioma |
| `code` | VARCHAR(35), NOT NULL | — | Código de idioma compatible con BCP 47 |
| `name` | VARCHAR(80), NOT NULL | — | Nombre administrativo del idioma |
| `native_name` | VARCHAR(80), NOT NULL | — | Nombre del idioma en su propia lengua |
| `is_active` | BOOLEAN, NOT NULL | — | Indica si el idioma está disponible |
| `is_default` | BOOLEAN, NOT NULL | — | Indica si es el idioma predeterminado |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- Inicialmente es, Castellano, activo y predeterminado. Activar idioma solo con traducciones de UI y contenidos listas.

### `races`

**Comentario SQL de tabla:** Catálogo de civilizaciones jugables y no jugables del universo.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador único de la civilización |
| `code` | VARCHAR(40), NOT NULL | — | Código interno estable de la civilización |
| `name` | VARCHAR(80), NOT NULL | — | Nombre propio de la civilización |
| `is_playable` | BOOLEAN, NOT NULL | — | Indica si puede seleccionarse al crear personaje |
| `is_active` | BOOLEAN, NOT NULL | — | Indica si la civilización está habilitada |
| `emblem_path` | VARCHAR(255), NOT NULL | — | Ruta versionada del emblema oficial |
| `cover_path` | VARCHAR(255), NOT NULL | — | Ruta versionada de su ilustración representativa |
| `primary_color` | CHAR(7), NOT NULL | — | Color principal hexadecimal de identidad |
| `secondary_color` | CHAR(7), NOT NULL | — | Color secundario hexadecimal de identidad |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `revision` | BIGINT, NOT NULL | — | Revisión de los datos del catálogo |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- 7 registros: humans, nexari, varkhan, aqualis, elyth, kryon, nul. Nul no jugable; nombres propios no traducidos; colores según identidad aprobada, no los ilustrativos. Origen en race_homeworlds.

### `race_translations`

**Comentario SQL de tabla:** Descripciones y contenido narrativo traducible de las civilizaciones.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la traducción |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización descrita |
| `language_id` | INT UNSIGNED, NOT NULL | — | Idioma de la traducción |
| `short_description` | VARCHAR(500), NOT NULL | — | Presentación breve de la civilización |
| `description` | TEXT, NOT NULL | — | Descripción general |
| `history` | LONGTEXT, NOT NULL | — | Trasfondo narrativo público |
| `advantages_description` | TEXT, NULL | — | Explicación de sus ventajas jugables |
| `disadvantages_description` | TEXT, NULL | — | Explicación de sus desventajas jugables |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(race_id,language_id); FK races/languages. Inicialmente 7 traducciones es. Textos no son fórmulas; no revelar lore secreto.

### `race_avatars`

**Comentario SQL de tabla:** Avatares seleccionables asociados a las civilizaciones jugables.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador único del avatar |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización propietaria del avatar |
| `code` | VARCHAR(40), NOT NULL | — | Código estable del avatar dentro de la raza |
| `image_path` | VARCHAR(255), NOT NULL | — | Ruta versionada de la imagen WebP |
| `is_active` | BOOLEAN, NOT NULL | — | Indica si puede seleccionarse |
| `sort_order` | INT UNSIGNED, NOT NULL | — | Orden de presentación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(race_id,code), UNIQUE(race_id,id); FK races. 36 iniciales (6 por raza jugable). Avatar retirado puede conservarse, no volver a seleccionarse tras sustituirlo.

### `race_relations`

**Comentario SQL de tabla:** Relaciones diplomáticas estructurales entre civilizaciones jugables.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador de la relación |
| `source_race_id` | INT UNSIGNED, NOT NULL | — | Civilización de origen |
| `target_race_id` | INT UNSIGNED, NOT NULL | — | Civilización destinataria |
| `relation_type` | VARCHAR(24), NOT NULL | — | Relación propia, aliada, neutral o enemiga |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(source_race_id,target_race_id), ambas FK races. 36 filas dirigidas incluidas diagonales; simetría inicial. Nul fuera de la matriz ordinaria, hostilidad permanente por regla. Afinidades en parámetros de equilibrio, no duplicadas por fila.

### `race_modifiers`

**Comentario SQL de tabla:** Modificadores raciales utilizados en los cálculos de las mecánicas del juego.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | INT UNSIGNED, NOT NULL | PK | Identificador del modificador |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización a la que se aplica |
| `modifier_code` | VARCHAR(64), NOT NULL | — | Código del modificador reconocido por el motor |
| `value` | DECIMAL(12,6), NOT NULL | — | Valor exacto del modificador |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(race_id,modifier_code); FK races. Códigos reconocidos por código, unidad, neutral, rango y fórmula definidos; VoidAdmin modifica valores válidos, no inventa códigos. No mezclar fabricante con raza del personaje.

### `player_reputations`

**Comentario SQL de tabla:** Reputación personal de los personajes ante las civilizaciones jugables.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del registro |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje propietario de la reputación |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización ante la que se mantiene |
| `reputation` | SMALLINT, NOT NULL | — | Reputación personal entre −100 y +100 |
| `revision` | BIGINT, NOT NULL | — | Revisión creciente de la reputación |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC de creación del registro |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- UNIQUE(player_id,race_id), FK players/races; CHECK rango -100..100, inicial 0. Seis filas por personaje, solo razas jugables. Relación efectiva calculada, no persistida.

### `player_reputation_history`

**Comentario SQL de tabla:** Historial de modificaciones de reputación personal y sus causas.

| Campo | Tipo MariaDB | Clave | Comentario SQL |
|---|---|---|---|
| `id` | BIGINT, NOT NULL | PK | Identificador del movimiento de reputación |
| `player_id` | INT UNSIGNED, NOT NULL | — | Personaje afectado |
| `race_id` | INT UNSIGNED, NOT NULL | — | Civilización afectada |
| `previous_value` | SMALLINT, NOT NULL | — | Reputación anterior |
| `requested_delta` | SMALLINT, NOT NULL | — | Variación solicitada por las reglas |
| `applied_delta` | SMALLINT, NOT NULL | — | Variación realmente aplicada tras los límites |
| `new_value` | SMALLINT, NOT NULL | — | Reputación resultante |
| `reason` | VARCHAR(50), NOT NULL | — | Código del motivo del cambio |
| `operation_id` | BIGINT, NULL | — | Operación asociada, cuando exista |
| `created_at` | DATETIME(3), NOT NULL | — | Fecha UTC del movimiento |
| `updated_at` | DATETIME(3), NOT NULL | — | Fecha UTC de última modificación del registro |

**Restricciones y ciclo de vida:**

- FK players, races, operations. Cambio e histórico en la misma transacción; no movimientos cero salvo justificación de límites antiabuso. Inmutable.

## Reglas y decisiones del dominio

### Identidad y creación

- Cuenta independiente del personaje; registro y verificación previa; un personaje por cuenta, raza irreversible, avatar de su raza modificable. Nombre de 6–32 caracteres tras trim exterior, letras Unicode y números, espacios interiores, guion y guion bajo; no emoji, HTML ni invisibles. NFC, trim, normalizar espacios, comparación sin mayúsculas pero con acentos; validar con PHP y collation/clave normalizada coherentes. Cambio gratuito en cualquier momento, reutilización de nombre libre, historia administrativa. La expresión regular de la maqueta no es la implementación final.
- Idioma sincronizado entre dispositivos, preferencias de privacidad y avisos persistentes; distribución visual/zoom/menú local. Rankings activos inicialmente, opción de exclusión. Ningún correo ni histórico de nombres público.
- Alta transaccional e idempotente: cuenta verificada, selección válida, personaje, preferencias, seis reputaciones 0, saldo inicial 5.000 cr mediante movimiento, nave multipropósito de su raza con 10 componentes I y depósitos llenos, hangar nivel 1 (1 plaza, 200 unidades, vacío), ubicación natal y conocimiento natal. Sin base, recursos ni XP. No conceder dotación dos veces.

### Diplomacia

Aliadas: Humanos–Nexari, Varkhan–Aqualis, Elyth–Kryon. Enemigas: Humanos–Aqualis, Nexari–Elyth, Varkhan–Kryon. Resto neutral; propia y aliada +20, neutral 0, enemiga −20. Nul hostil a todas; sin reputación. E = limitar reputación + afinidad a [-100,100]. Hostil ≤−60; desfavorable −59..−21; neutral −20..20; favorable 21..59; aliado ≥60. Mostrar denominación, no números. Comercio bloqueado en hostilidad salvo excepciones de GDD. Ejemplo agresión humano a Aqualis: −10 Aqualis, −5 Varkhan, +5 Humanos, sujeto a límites antiabuso; defensa no penaliza. Modificadores ya documentados: humanos comercial +0,05, Varkhan −0,05; ataque Varkhan ×1,10 y Aqualis ×0,90; Nexari reparación ×1,10; Kryon escudo y blindaje ×1,10. Códigos de ejemplo trade_bonus, attack_multiplier, repair_cost_multiplier, shield_multiplier, armor_multiplier, no catálogo definitivo. Recuperar equilibrio exacto bloque 16.

### Pendientes

T11: normalización definitiva, protocolo de sesiones/credenciales, privacidad y retención. Códigos, collation, defaults e índices finales en migraciones. Integridad de avatar/raza y catálogo. No crear migraciones todavía.

## Inventario de tablas

**15 tablas tras T15.4**: `accounts`, `account_sessions`, `account_tokens`, `account_terms_acceptances`, `players`, `player_name_history`, `player_preferences`, `languages`, `races`, `race_translations`, `race_avatars`, `race_relations`, `race_modifiers`, `player_reputations`, `player_reputation_history`.

## Precisión técnica T07.1–5 (v0.20.0)

[T07.3](../realtime/03-authentication.md): sesión HTTP distinta de ticket WS/proof por instancia. Scope normal y sesión válida para prepare, sanctions_only nunca WS. Revocar sesión afecta sólo sus conexiones, cambio/reset password todas; conservar sesiones válidas en mantenimiento, renovar conexiones. Criptografía/caducidad sesión T11.

## Precisión T11.2–3 (v0.31.0)

[Identidad](../security/02-identity-passwords.md): Argon2id 64 MiB/3/1, contraseña NFC, correo IDNA y clave ASCII minúsculas, nombres NFC y case folding con acentos distintos, mínimo 6 grafemas/máximo 32 puntos de código. Colación binaria explícita para clave normalizada, validar física/ICU. [Tokens](../security/03-account-lifecycle.md): SHA-256 de 32 bytes aleatorios, Base64URL de 43 chars, unicidad token_hash por tabla, uno vigente por cuenta/finalidad bajo lock, plazos y target_email existentes. Verificación token+password. No nuevas columnas ni tablas; DDL y retención pendientes. Sesión HTTP T11.4.

## Sesiones HTTP — T11.4 (v0.32.0)

[Política aprobada](../security/04-http-sessions.md). Scope normal: expires_at=last_used_at+7d, actualizar conjuntamente bajo condición vigente y máximo una vez60s, sin absoluto. sanctions_only: expires_at absoluto1h, inactividad15min calculada. created_at inmutable, hash credencial32 bytes, cookie HttpOnly separada. Refresh solo reemite cookie30d, sin modificar vigencia/ID/token, no scope restringido. No columnas nuevas.

## T11.11 — cierre y minimización (v0.34.0)
accounts: active/pending_verification exigen email/email_normalized/password_hash no nulos, closed los tres NULL; UNIQUE admite varios NULL; no revivir closed ni autenticar por referencia. deleted_at cierre UTC; retirar email_verified_at/last_login_at si innecesarios según política. Eliminar pending_verification a 30d desde creación bajo lock si sin personaje ni conservación justificada. players: deleted_at, nombre/normalizado reservado no reutilizable como nombre activo (ej. Personaje retirado #48, etiqueta localizada en proyección), mantener ID, raza y FK históricas. Liberar correo y nombre anteriores, sin lista permanente automática. Nunca cascada destructiva de libro/descubrimientos/compromisos. Conservar IDs como datos potencialmente personales. Resolutores autorizados acceden a referencias retiradas sin reactivarlas; prueba ORM T13. [Privacidad](../security/11-privacy-retention.md).


## Consolidación R01.1–3 y T13 — v0.38.0

[R01.1](../../consolidation/01-ships-races.md) y [catálogo racial](../../catalogs/race-modifiers.json): 12 códigos reconocidos, 16 filas no neutras. `trade_bonus` fracción aditiva neutral0, demás multiplicadores neutral1. Códigos desconocidos inválidos. Sin nueva columna. Rangos y transiciones administrativas a cerrar por fórmula R01.4/6.

## Precisión vigente v0.50.0 — T15.4–6 (14/12/2026)

Nueva tabla de ocho columnas arriba. `accounts.status` no cambia, no scope nuevo, aceptación requerida derivada por versión vigente; `sanctions_only` conserva tres rutas. [T15.4](../implementation/04-legal-terms.md) prevalece en registro, reset provisional, retención y acceso; pruebas pendientes.
