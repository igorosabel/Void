# Void Universe — Technical Design Document (TDD)

**Versión técnica:** 0.1.0 · 9 de diciembre de 2026  
**Estado:** T01 aprobado (1/15 bloques); T02 pendiente de iniciar.  
**Alcance:** diseño técnico de v1, no implementación.

[Índice documental](README.md) · [Continuidad](continuity.md) · [GDD](void-universe-gdd.md) · [Cierre funcional del bloque 16](block-16-continuity.md)

## 1. Propósito y fuentes de verdad

El GDD define las reglas y experiencia del juego. El TDD define cómo se implementan. La documentación técnica no modifica reglas de juego ni valores de equilibrio aprobados. Ante discrepancias, detener la decisión afectada, contrastar las fuentes y solicitar confirmación del usuario. Mantener el historial funcional independiente del técnico.

El diseño funcional de v1 está aprobado (15/15 bloques incluidos; el bloque 09 queda fuera). La consolidación funcional v0.33.0 sigue siendo parcial: los textos completos de las partes 1–3 y las tablas exactas de las partes 4–5 del bloque 16 no se han recuperado. Consultar [administración y equilibrio](administration-balance.md) y [continuidad del bloque 16](block-16-continuity.md). No inventar esos parámetros ni dar por completada la consolidación. La revisión editorial de vestigios y la fase gráfica C del equipo no bélico son tareas independientes.

## 2. Premisa de desarrollo y publicación

- Hasta la publicación de v1, el juego es de desarrollo privado: principalmente el autor, y como mucho algún amigo o colaborador. No se presupone una base de jugadores pública ni se dimensiona infraestructura para ella.
- Priorizar sencillez, integridad de datos, reproducibilidad y consumo mínimo en reposo. Ajustar los recursos a las necesidades reales del desarrollo, sin invertir anticipadamente en capacidad masiva.
- Una vez completa v1, el usuario la publicará y monitorizará la carga real para decidir si ajustar intervalos, consultas, procesos o infraestructura.
- Antes de publicar, comprobar seguridad, concurrencia, recuperación, funcionamiento de las mecánicas y una capacidad inicial razonable en un entorno controlado. Las pruebas masivas y la ampliación de infraestructura no son requisitos automáticos; se harán cuando estén justificadas. En particular, los intervalos largos de desarrollo se ajustarán para respetar la cadencia de combate de tres segundos al validar el comportamiento definitivo.
- El diseño técnico se acuerda por bloques; después se documentan fases e hitos y se inicia la implementación. El usuario realiza los commits, pruebas en su infraestructura y publicaciones; el asistente prepara cambios y revisa resultados. No se ha iniciado código en T01.

## 3. Mapa de aplicaciones

| Aplicación | Repositorio | Dominio | Responsabilidad |
|---|---|---|---|
| Void | [igorosabel/Void](https://github.com/igorosabel/Void) | `https://void.osumi.es` | Juego Angular, PWA, documentación general |
| ApiVoid | [igorosabel/ApiVoid](https://github.com/igorosabel/ApiVoid) | `https://apivoid.osumi.es` | Monolito modular PHP/OFW; API, lógica de juego, workers, WebSocket, tasks |
| VoidAdmin | [igorosabel/VoidAdmin](https://github.com/igorosabel/VoidAdmin) | `https://voidadmin.osumi.es` | Administración Angular independiente |

VoidAdmin está creado, vacío y con certificado SSL configurado según el usuario. Cada aplicación tendrá despliegue independiente; inicialmente compartirán el servidor Debian/Plesk existente. Una base MariaDB por entorno, sin separación del universo por regiones. Frontends estáticos, sin SSR ni Node permanente para servirlos.

## 4. Decisiones transversales de T01

- Backend único y autoritativo, organizado en dominios, servicios y motores de cálculo. Componentes HTTP ligeros. Reutilizar mecanismos nativos de OFW, ORM y SQL especializado cuando esté justificado.
- Comenzar con OFW 9.12.1 como base acordada y migrar a OFW 10 tras su publicación y validación. Objetivo de compatibilidad sin cambios en la lógica de negocio; no dar por garantizada la compatibilidad hasta probarla.
- REST para consultas y operaciones; WSS para eventos y presencia. Ambos son necesarios para considerar conectado al jugador. No hay modo de juego degradado solo REST.
- Plugin WebSocket independiente `osumionline/plugin-websocket`, evolución prevista 1.1.0. Adaptador propio de ApiVoid para futura sustitución por el soporte nativo de OFW. Desarrollo externo en paralelo, sin bloquear el diseño del juego.
- Transactional Outbox en MariaDB, no Redis inicialmente. Presencia efectiva compartida y caducable; canales autorizados por el servidor; resincronización REST y eventos versionados.
- Un Game Worker permanente independiente del servidor WebSocket, más tasks periódicas. Estado persistente, planificación por fechas, procesamiento bajo demanda donde sea válido, atomicidad, idempotencia y recuperación.
- Intervalos iniciales de desarrollo: Game Worker 5 s; consumidor Outbox 5 s. Configuración separada por proceso y entorno, ambos modificables según necesidades. Un worker y un consumidor iniciales. Lotes iniciales de hasta 100 como punto de partida configurable, no benchmark.
- Reloj común UTC, aleatoriedad controlable y motores reproducibles para tests. Parámetros de equilibrio versionados en base de datos, configuración técnica por entorno. Operaciones iniciadas conservan los parámetros relevantes de inicio según GDD.
- Código inglés, documentación general castellano, PHPDoc completo, tipado estricto, tests desde el primer hito. Evitar abstracciones y dependencias sin necesidad.
- Medir antes de escalar; conservar posibilidades de varios workers, procesos especializados, distribución entre WebSockets o servidor dedicado sin implementarlos de inicio.

Detalle normativo de T01: [technical/architecture.md](technical/architecture.md).

## 5. Bloques técnicos

| Bloque | Contenido | Estado |
|---|---|---|
| T01 | [Arquitectura general y separación de aplicaciones](technical/architecture.md) | Aprobado, cinco partes |
| T02 | Tecnologías, versiones y dependencias | Siguiente |
| T03 | Modelo de datos y persistencia | Pendiente |
| T04 | Arquitectura del backend y API | Pendiente |
| T05 | Motor del universo y generación procedural | Pendiente |
| T06 | Motor de acciones, tiempo y concurrencia | Pendiente |
| T07 | Comunicación en tiempo real | Pendiente |
| T08 | Arquitectura del frontend | Pendiente |
| T09 | Componentes gráficos y sistema de interfaz | Pendiente |
| T10 | Aplicación de administración | Pendiente |
| T11 | Autenticación y seguridad | Pendiente |
| T12 | Rendimiento, caché y escalabilidad | Pendiente |
| T13 | Tests y simulaciones | Pendiente |
| T14 | Infraestructura, despliegue y monitorización | Pendiente |
| T15 | Plan de implementación, fases e hitos | Pendiente |

El progreso por bloques (1/15, 6,7 %) no representa esfuerzo de programación ni avance de v1. La división de los bloques restantes se podrá ajustar de común acuerdo.

## 6. Próximo punto de reanudación

T02. Concretar versiones base y política de actualización, PHP/OFW/Composer, MariaDB y dependencias del backend, Angular/TypeScript/Node y librerías de juego y administración, herramientas de pruebas, automatización y convenciones. Verificar versiones y compatibilidad real al decidirlas; no presuponer versiones exactas ni imponer librerías aún no aprobadas. El plugin se trata en su conversación independiente; comprobar release, pruebas y compatibilidad cuando el usuario comunique su publicación.

## 7. Historial técnico

| Versión | Fecha | Cambios |
|---|---|---|
| 0.1.0 | 2026-12-09 | T01 aprobado en cinco partes. Tres repositorios, monolito modular, REST+WSS con conectividad conjunta, migración OFW 9→10, plugin WebSocket, Outbox MariaDB, Game Worker, intervalos iniciales de 5 s, arquitectura mínima hasta v1 y crecimiento por mediciones. Inicio del TDD; sin cambios en reglas de juego. |
