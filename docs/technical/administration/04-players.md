# T10.4 — Gestión de jugadores

**Estado:** aprobado; consolidado en TDD v0.28.0. [T10](../administration.md) · [30 endpoints T04.6.2](../admin-api/02-accounts-players-assets.md) · [T09.8](../interface/08-game-components.md). Inspección administrativa; no nuevos contratos ni operaciones.

## 1. Cuentas y personajes

Dos listados dentro de Jugadores, relacionados por identificadores; cuenta sin personaje válida. Cuentas: ID, correo exacto normalizado (búsqueda sensible auditada), estado, verificación, hasPlayer, fechas; listado correo enmascarado, completo sólo ficha protegida. Estados pending_verification/active/closed, restricciones derivadas de sanciones, no estado nuevo. Ficha: identidad, fechas, sesiones válidas, restricciones, personaje nullable y enlace a ficha. Sesiones de cuenta no equivalen a presencia jugable; consulta no renueva, no revoca ni autentica. Sin hashes, credenciales, tokens ni editor genérico. Intervenciones por contratos específicos de moderación/seguridad.

Personajes: ID exacto o coincidencia parcial normalizada desde 3 caracteres, cuenta, raza, connected, systemId/bodyId (última posición confirmada; distinguir tránsito), tipo de operación, sanción y fechas. Página inicial 30, máximo100, orden permitido y total servidor. Mantener contexto al volver de ficha; filtros no sensibles en ruta si procede, correo exacto y otros datos privados no en URL. No descargar población completa ni filtrar sólo página creyendo que es universo completo. Nombre público según regla 6–32 tras trim, espacios interiores, sin emojis. La búsqueda de 3 caracteres no cambia longitud de nombre.

## 2. Ficha y navegación

Cabecera persistente: avatar, nombre, ID, civilización, presencia, restricciones, última ubicación confirmada y operación principal; cuenta, nave activa y resúmenes autorizados. Ocho secciones, cargadas bajo demanda, sin 30 peticiones simultáneas. Escritorio pestañas/menú secundario, móvil selector/navegación compacta; conservar selección al redimensionar. Consulta de detalle no bloquea cambios del juego ni crea snapshot global durante navegación.

| Sección | Información |
|---|---|
| Resumen | Patrimonio, ubicación, progreso y estado general |
| Naves y equipamiento | Naves activas/almacenadas/vendidas, prestaciones, diez componentes, combustible, hangar |
| Economía e inventarios | Cartera, movimientos, bodegas, hangar, bases, reservas y custodia |
| Ubicación y exploración | Ubicación/tránsito, mapa personal, exploraciones y procedencia |
| Reputación | Afinidad, personal, efectiva y denominación, historial |
| Misiones y progresión | Misiones, estadísticas, logros, colecciones, vestigios |
| Actividad y operaciones | Históricos disponibles, operaciones propias y como participante |
| Identidad y conexiones | Cuenta, historial nombre, presencia, conexiones y sesiones |

## 3. Patrimonio y economía

Naves owned/sold/all y estados derivados active/stored/sold. Vendidas conservan identidad/histórico pero no patrimonio ni plazas. Ficha: modelo, fabricante, clase, prestaciones base/efectivas, modificadores, diez tipos de equipo, casco/escudo, depósitos/reservas, configuración combate, inventario, revisión y versión. No presentar prestaciones recalculadas hoy como snapshot histórico; consultar snapshot de combate cuando proceda. Historial combustible anterior/delta/posterior, distinguir reserva de consumo; extracción no consume combustible. No botones para editar casco/equipo/depósito.

Hangar: capacidad incluye activa, almacén y ampliaciones; bases activas/desmanteladas, obras y plazas comprometidas. Inventarios por propietario físico (bodega, hangar, base), filtro cerrados; custodia bazar separada. No inventario general de personaje. Mercancías fungibles agrupadas por bien, carga de misión separada. Mostrar ocupación física, parte física reservada, capacidad futura comprometida, disponible y origen de reservas. No sumar dos veces mercancía reservada que ya ocupa espacio. Ejemplo ilustrativo capacidad300, ocupación186 (156 no reservada +30 reservada), futura48, libre66. Si sobrecapacidad por rebalanceo, mostrar situación conservando bienes/compromisos y distinguir corrupción. Administración autorizada ve extracción sorteada, reserva natural y de bodega exactas antes de resolver; nunca trasladar estos DTO a Void. Historial movimientos por bien/operación/fechas/dirección, origen/destino y motivo.

Cartera: balance, reservedCredits, availableCredits, revisión, observedAt y reservas con origen. Diagnóstico saldo−reservas puede ser negativo (ej. 5000−8000=−3000), mostrar anomalía, no clamp ni reparación automática. Historial de crédito: anterior, delta, posterior, operación, tipo, referencias/correlación; navegar a detalle global por contrato T04.6.6. Originales inmutables, corrección compensatoria en T10.9. BIGINT/DECIMAL exactos como strings, no convertir indiscriminadamente a number; fechas UTC y formatos locales. Históricos cursor/limit y desempate estable según contrato.

## 4. Cartografía, reputación y progresión

Ubicación: origen confirmado, tránsito/presencia local diferenciados, destino real o nodo aún no materializado, fechas/operación, ruta guardada no viaje. Mapa personal y comparativa con mapa universal T10.5, capas separadas y simbología detectado/cartografiado/visitado; distinguir conocimiento inicial concedido y personal, reservas y materializados, conexiones conocidas. No inferir conocimiento de una conexión por conocer ambos extremos; no mezclar proyecciones ni compartir datos globales con cliente jugador. Consulta no descubre ni materializa. Exploraciones con autoría, fechas/procedencia y enlaces a ficha admin.

Reputación de seis razas: afinidad, personal, efectiva (clamp −100..100 del motor), denominación, revisión; números privados sólo admin. Historial con anterior, solicitado, aplicado, posterior y referencias de causa/corrección. Sin setter.

Misiones ordinarias/iniciación/especiales, incluidas ofertas ya generadas, filtros y condiciones contractuales, objetivos, contribuciones, premios, plazos, carga; no generar oferta, reevaluar ni conceder por lectura. Estadísticas persistidas y anomalías, no recálculo global. Colecciones por modelos/recursos/componentes históricos, logros con condiciones/fecha/evidencia/retroactividad/revocación válida, vestigios con extracción y fecha. No modificar conjuntos históricos de logros al ampliar catálogo. Ocho misiones de iniciación, 42 logros originales, 50 vestigios y catálogos de diseño no límites de UI ni recuentos desplegados. No experiencia ni niveles de personaje.

## 5. Actividad e intervenciones

Cronología con filtros y referencias únicamente de proyecciones conservadas/autorizadas; no segundo registro universal ni recuperación ficticia de datos borrados. Operaciones propias y como participante (incl. defensor PvP), estado persistido vs temporal derivado, intentos/incidencia. Vencimiento no es finalización. Leer una operación vencida jamás ejecuta su resolutor, ni detiene worker. Mostrar observadoAt por sección. Enlaces contextuales a correcciones, moderación, comunicaciones oficiales, auditoría: preseleccionar IDs/referencias, no ejecutar mutación ni saltar controles. Revalidación server antes de acción, no asumir que datos de distintas pestañas sean simultáneos.

## 6. Privacidad, actualización, implementación

Listados/panel registro técnico ordinario; búsquedas por correo exacto y consultas individuales protegidas (patrimonio, identidad, históricos) auditoría automática actor/entidad/sección/momento, no copiar contenido ni pedir motivo redactado por pestaña. Si falla auditoría exigida, no devolver datos; evidencias sólo flujo moderación protegido. Sin explorador general de mensajes privados, suplantación ni secretos. Carga al entrar, refresco manual y revalidación antes de intervención; no polling permanente de todas las fichas. Mantener datos autorizados marcados stale sólo mientras sesión/permiso válido, limpiar al salir/revocar, cancelar respuestas obsoletas. 

Estructura candidata `features/players/{pages,components,services,state}`: páginas account-list/detail, player-list/detail, player-ship-detail, player-inventory-detail, player-mission-detail; componentes por las ocho secciones (player-header, wallet, credit-movements, ships, hangar, bases, inventories, location, map, explorations, reputations, missions, statistics, achievements, collections, lore, activity, operations, identity, connections); `admin-player-query.service.ts`, `admin-player-navigation.service.ts`, `admin-player-detail.state.ts`, `admin-player-list.state.ts`. Cliente REST generado, no DTO alternativos, UI genérica Void UI, dominio específico VoidAdmin.

## 7. Validación prevista

Cuenta sin personaje, cerrada/restringida; presencia parcial y desconectado con operación activa; asociación padre/ID; naves vendidas/almacén cerrado; exceso por rebalanceo y reservas ocultas sólo admin; movimientos exactos, saldo anómalo; mapa sin efectos, no inferir conocimiento; logros históricos; operación vencida sin resolver; auditoría fallida; pérdida de sesión y cambio concurrente antes de intervención. Bocetos sintéticos, no implementación ni pruebas reales; 30 GET existentes más enlaces a otros contratos. Sin cambios de esquema, API o reglas.
