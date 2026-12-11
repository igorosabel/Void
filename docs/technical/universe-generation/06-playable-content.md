# T05.6 — Recursos naturales, instalaciones y NPC

Aprobado 11/12/2026 · TDD v0.14.0. [T05](../universe-generation.md). Los valores previamente aprobados del GDD permanecen vigentes. Complementos A (físico/orbital), B (compatibilidades), C (atmósferas). D (abundancia/distribución) y E (natales) pendientes.

## Orden y selección

Estructura física, atmósferas coordinadas con cantidad nominal de gases, recursos de todos los cuerpos, instalaciones, NPC, catálogos comerciales, validación y persistencia atómica. No generar misiones personales ni instancias de naves comerciales en materialización. RNG por ámbitos independientes y posiciones lógicas; orden estable por códigos no por IDs autoincrementales. Motores tipados y puros sin DB. Validación integral previa a escritura.

25 recursos naturales, 15 minerales/10 gases, rarezas fijas. Veltrio/Astralio no extraíbles. Umbracita/Nihilium exclusivos Nul, no garantizados ni dependientes de dificultad. No minerales en gigantes, no recursos en estrellas, gases extraíbles presentes en atmósfera. Selección de cantidad uniforme entera inclusiva, dentro de perfiles aprobados (salvo excepción estéril o candidatos insuficientes). Lunas usan su categoría sólida.

| Cuerpo | Minerales | Gases |
|---|---:|---:|
| Terrestre | 3–6 | 2–4 |
| Desértico | 2–5 | 0–2 |
| Helado | 1–4 | 0–3 |
| Oceánico | 1–3 | 2–5 |
| Volcánico | 3–6 | 1–3 |
| Rocoso | 2–5 | 0–1 |
| Selvático | 2–4 | 2–5 |
| Pantanoso | 1–3 | 2–5 |
| Tóxico | 1–4 | 2–5 |
| Radiactivo | 2–5 | 0–3 |
| Gigante gaseoso | 0 | 4–8 |
| Gigante helado | 0 | 2–6 |

Dos sorteos por recurso: rareza con pesos 45/30/15/8/2 normalizados sobre grupos no vacíos; dentro de rareza, candidato por peso de compatibilidad. Quitar seleccionado, volver a normalizar. Sin reemplazo, sin duplicados ni bucles; si se agotan candidatos, terminar con los disponibles, no inventar. Para atmósferas válidas T05.6C garantiza candidatos suficientes. P(r)=P(rareza)×w_r/Σ pesos del grupo; ejemplo volcánico raro cobalto/litio/plata 4/1/2, cobalto primer sorteo 0,15×4/7. No interpretar probabilidad de primer sorteo como frecuencia final. Afiliación jugable no altera recursos. Exclusividad Nul sí. Matrices T05.6B y C independientes.

## Abundancia, tamaño, capacidad y reset

| Rareza | Reserva base | Peso rareza |
|---|---:|---:|
| Común | 10000 | 45 |
| Poco común | 5000 | 30 |
| Raro | 2000 | 15 |
| Muy raro | 500 | 8 |
| Excepcional | 100 | 2 |

Abundancia individual independiente de rareza/concentración: muy escasa 0,25; escasa 0,50; normal 1; abundante 1,50; muy abundante 2. Tamaño según radio T05.6A: <2500 pequeño 0,75; 2500–10000 mediano 1; >10000 grande 1,50. Reserva máxima = floor(base×abundancia×tamaño), aritmética exacta, un único redondeo al final. Raro muy abundante grande 6000. Capacidad fija; remaining_quantity inicial=max_quantity; last_reset_date=ciclo diario efectivo de generación; revision=1; ninguna reserva activa inicial. Reset 03:00 UTC restaura reserva y respeta compromisos (orden causal T06), no resortea recursos ni abundancia. Estéril: ningún yacimiento, atmósfera posible, exploración/premio e instalaciones permitidas. Sorteo independiente y previo; porcentaje/ponderaciones abundancia pendientes T05.6D.

## Instalaciones

Candidatos sólidos: ordinario/otros natales 10%, santuario 15%, natal propio seis servicios garantizados, gigantes/Nul 0%. Barajar con Fisher-Yates determinista partiendo de orden lógico canónico. Sorteo positivo cantidad 1–5 pesos 60/25/10/4/1; tipo comercio/abastecimiento/taller/misiones/astillero pesos 30/25/20/15/10, normalizados entre elegibles. Procedural máximo cinco públicas y un ejemplar de cada tipo por sistema; limitar por plazas y tipos, no forzar. Natal seis garantizadas + hasta tres adicionales fuera del planeta natal sin segundo comercio ni bazar, no repetir tipo dentro del cuerpo. Sistemas sin instalaciones válidos. P(sin instalaciones)=(1−p)^n en n sólidos elegibles con sorteos independientes antes de límites.

Arquitectura de raza afiliada en natal/ordinario, santuario uniforme entre seis, independiente de raza NPC y afiliación neutral. Usar imágenes ya aprobadas. Identidad, tipo, afiliación, arquitectura y catálogos permanentes. Instalaciones privadas fuera del generador.

## NPC

Responsable: mercader, vendedor de naves, ingeniero, proveedor, agente de misiones según tipo; informador adicional 50% centros procedurales y garantizado en planetas natales. Bazar sin NPC, Nul ninguno. 36 identidades/retratos natales manuales exclusivos, 72 retratos reutilizables procedurales. Raza NPC afiliada o uniforme entre seis en santuario, independiente de arquitectura. Profesión por instalación, retrato procedural de raza, nombre desde pool cultural, personalidad uniforme (amable/profesional/reservada/curiosa/orgullosa/desconfiada), plantillas narrativas compatibles. Evitar repetir retrato dentro de sistema si alternativas, permitir reutilización si agotadas. Nombre no único; ID estable. No volver a sortear por visita/reset/idioma. Personalidad sin efectos económicos, no IA conversacional. Catálogos de nombres/biografías/diálogos pendientes de preparación de contenidos. Misiones personales no generadas aquí: cinco por jugador/centro/ciclo en primera consulta, persistir y no reroll; solo entidades existentes, nunca generar sistema por encargo. Ciclo 03:00 UTC y concurrencia T06.

## Catálogos comerciales

Base persistente y stock actual inicial igual a base. Reset 03:00 UTC restaura base, no resortea identidad, precios ni catálogo. Coeficientes no dependen del jugador; precio efectivo aplica reglas diplomáticas/raciales al operar. Aritmética monetaria exacta; coeficientes iniciales sorteados en punto fijo de cuatro decimales (precisión de columnas existentes preservada).

Mercado: 1–8 recursos distintos, excluir exclusivos Nul de base pero permitir compra NPC de los 25. Rareza primero, luego recurso dentro de rareza ponderado por disponibilidad local (×4 propio cuerpo; ×2 otro cuerpo del sistema; ×1 fuera, excluyentes). Coeficientes para TODOS los recursos, incluso no habituales: propio 0,50–1,20; otro 0,70–1,60; fuera 1,00–2,00. Stocks base por rareza común 1000–4000, poco común 500–2000, raro 200–800, muy raro 50–200, excepcional 10–40; referencias 2000/1000/400/100/20 y multiplicador 0,50–2,00. Distribución fina/cuantización T05.6D. No aplicar compatibilidad geológica al catálogo de compra/venta.

Abastecimiento: ambos combustibles, coeficientes independientes 0,50–2,00; Veltrio 5 cr/u stock natal 10000, procedural 5000–20000; Astralio 20 cr/u natal 5000, procedural 2500–10000. No mezclar abastecimiento ordinario con recuperación de emergencia.

| Taller | Peso | Productos distintos | Stock por producto |
|---|---:|---:|---:|
| I | 50 | 3–8 | 2–5 |
| II | 25 | 5–12 | 2–4 |
| III | 15 | 8–16 | 1–3 |
| IV | 8 | 10–20 | 1–2 |
| V | 2 | 12–25 | 1–2 |

Componentes hasta categoría máxima, pesos I–V 40/25/18/12/5; seleccionar primero un producto de categoría máxima para garantía, después completar sin reemplazo normalizando elegibles. Natal taller I todos los productos I, cinco unidades cada uno. Coeficientes 0,80–1,20 según GDD; no cambiar límites de reventa/instalación/reparación.

Astillero: 1–6 modelos distintos, 1–3 unidades cada uno; ordinario grupo fabricante local 70% otros 30%, después fabricante entre disponibles, clase equiprobable entre elegibles, modelo compatible sin reemplazo; redistribuir al agotar grupos. Santuario seis fabricantes equiprobables. Natal seis modelos propios garantizados. No Nul adquiribles. Guardar stock por modelo, instanciar nave con componentes/depósitos al comprar. Coeficientes según GDD 0,80–1,20.

## Natales y equilibrio

Semillas JSON explícitas para 92 cuerpos, recursos/abundancias/atmósferas, instalaciones garantizadas y adicionales, 36 NPC, catálogos y coeficientes. Revisar conjunto para oportunidades iniciales equivalentes, no idénticas. Sin recursos Nul. Misma reposición finita que resto. No afirmar equilibrio ni recuperación con 500 créditos hasta validar rutas, motores, depósitos y consumo; T05.6E/T05.8. Las reglas funcionales de adicionales se aplican al diseño manual, sin resorteo al iniciar.

## Arquitectura y persistencia

AtmosphereGenerator, BodyResourceGenerator, ResourceCompatibilityResolver, ResourceCapacityCalculator, InstallationGenerator, NpcGenerator, MarketCatalogGenerator, SupplyCatalogGenerator, WorkshopCatalogGenerator, ShipyardCatalogGenerator, SystemContentValidator. Tipados, puros, snapshot completo de catálogos históricos, orden lógico, servicio posterior materializa. No nuevas tablas/columnas/endpoints. Mantener separación entre generación y simulación temporal T06. No DDL ni seeds ejecutados.

## Precisión técnica T05.6D–E (v0.15.0)

Complementos [D](06d-abundance-distribution.md) y [E](06e-homeworlds.md) resuelven los parámetros de abundancia, esterilidad, sorteos comerciales y contenido natal pendientes. 48 NPC en total, 36 exclusivos +12 adicionales manuales. Validación estática sin simulación.

## Precisión técnica T05.7–8 (v0.16.0)

[T05.7](07-materialization.md) y [T05.8](08-validation.md) consolidan materialización, simulación y equilibrio. Máximo cinco instalaciones procedurales por sistema, selección sin duplicados de tipo, cuerpos sólidos sorteados antes del límite según referencia aprobada. Catálogo definitivo de componentes y nombres/biografías NPC pendientes; fixtures sintéticas no son catálogo. Mantener natales explícitos.
