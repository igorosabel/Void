# T05.6C — Generación de atmósferas

Aprobado 11/12/2026 · TDD v0.14.0. [T05](../universe-generation.md). Perfiles iniciales de juego; no simulación química o meteorológica, ni riesgos ambientales. Diez gases del catálogo de recursos (hydrogen, nitrogen, oxygen, methane, helium, argon, neon, xenon, etherion, nihilium). Sin segundo catálogo atmosférico en v1: Sol tendrá composiciones adaptadas (p.ej. no CO₂). Presente no implica extraíble; gas ausente nunca extraíble. Composición visible tras visita personal, reservas y selección de recursos solo al explorar personalmente. No revelar esterilidad o contadores anticipadamente.

## Perfiles

| Categoría | Atmósfera % | Componentes | Gases extraíbles nominales | Gas principal (pesos %) | Concentración principal % (varios gases) |
|---|---:|---:|---:|---|---:|
| Terrestre | 100 | 2–6 | 2–4 | N₂ 90, O₂ 10 | 55–85 |
| Desértico | 70 | 1–4 | 0–2 | N₂ 60, Ar 30, CH₄ 10 | 65–95 |
| Helado | 55 | 1–5 | 0–3 | CH₄ 45, N₂ 40, H₂ 15 | 55–90 |
| Oceánico | 100 | 2–6 | 2–5 | N₂ 80, O₂ 20 | 55–85 |
| Volcánico | 100 | 2–5 | 1–3 | N₂ 40, H₂ 30, Ar 30 | 55–80 |
| Rocoso | 20 | 1–3 | 0–1 | Ar 50, N₂ 30, He 20 | 65–95 |
| Selvático | 100 | 2–6 | 2–5 | N₂ 75, O₂ 25 | 55–85 |
| Pantanoso | 100 | 2–6 | 2–5 | N₂ 50, CH₄ 40, O₂ 10 | 55–80 |
| Tóxico | 100 | 2–7 | 2–5 | CH₄ 60, N₂ 25, H₂ 15 | 55–85 |
| Radiactivo | 65 | 1–6 | 0–3 | Ar 40, He 35, N₂ 25 | 55–90 |
| Gigante gaseoso | 100 | 5–9 | 4–8 | H₂ 90, He 10 | 70–95 |
| Gigante helado | 100 | 3–8 | 2–6 | H₂ 60, CH₄ 30, He 10 | 60–90 |

Mismas probabilidades para planetas y lunas de igual categoría. Natales explícitos. Categorías con mínimo gaseoso positivo siempre tienen atmósfera (estéril no genera recursos). Sin atmósfera presión 0, sin filas de composición ni recursos gaseosos, toxicidad NULL. Sólidos con atmósfera presión uniforme en intervalo de T05.6A, precisión seis decimales; gigantes exactamente 1 atm de referencia. No afecta rendimiento.

## Matriz de secundarios

| Cuerpo | Hidrógeno | Nitrógeno | Oxígeno | Metano | Helio | Argón | Neón | Xenón | Eterión | Nihilium |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Terrestre | 1 | 4 | 4 | 2 | 1 | 2 | 1 | 1 | 1 | 1 |
| Desértico | 1 | 4 | 1 | 2 | 1 | 4 | 2 | 1 | 1 | 1 |
| Helado | 2 | 4 | 1 | 4 | 2 | 2 | 1 | 1 | 2 | 2 |
| Oceánico | 1 | 4 | 4 | 2 | 1 | 2 | 1 | 1 | 1 | 1 |
| Volcánico | 4 | 4 | 1 | 2 | 2 | 4 | 1 | 2 | 1 | 2 |
| Rocoso | 1 | 2 | 1 | 1 | 2 | 4 | 2 | 1 | 1 | 1 |
| Selvático | 1 | 4 | 4 | 2 | 1 | 2 | 1 | 1 | 1 | 1 |
| Pantanoso | 1 | 4 | 2 | 4 | 1 | 2 | 1 | 1 | 1 | 2 |
| Tóxico | 2 | 2 | 1 | 4 | 1 | 2 | 2 | 2 | 2 | 4 |
| Radiactivo | 2 | 2 | 1 | 2 | 4 | 4 | 2 | 2 | 2 | 4 |
| Gigante gaseoso | 4 | 2 | 1 | 4 | 4 | 2 | 1 | 1 | 1 | 2 |
| Gigante helado | 4 | 2 | 1 | 4 | 2 | 2 | 1 | 1 | 2 | 2 |

Nihilium excluido fuera de Nul. Eterión y Nihilium nunca predominantes en generación inicial; ambos secundarios, no garantiza extracción. Matriz independiente de extracción (p.ej. oxígeno rocoso presente pero no extraíble). [CSV](atmosphere-compatibilities.csv). Pesos 1/2/4 relativos, selección sin reemplazo excluyendo principal.

## Concentraciones

Principal único: 100%. Si varios, sortear en su intervalo; mínimo >50 garantiza predominio. Trabajar en 1000000 unidades enteras (1 unidad=0,0001 puntos porcentuales); mínimo por componente 100 unidades (0,01%). Para secundarios, factor H₂/N₂/O₂/CH₄/He 10, Ar 4, Ne/Xe/Eterión/Nihilium 1. Sorteo entero uniforme 1–100 × factor, peso positivo. Reservar mínimo de cada secundario, repartir restante según pesos mediante división entera, distribuir residuos a mayores restos; desempate por código interno canónico (no idioma). Suma exacta 1000000, almacenar DECIMAL(7,4). No concentración cero. La rareza/abundancia de extracción no depende directamente de concentración. Sin límite individual adicional. Precisión exacta de sorteo del principal con RNG por cerrar.

Ejemplo: N₂ 70%, O₂ 24%, Ar 5%, CH₄ 1% (ilustrativo). Para pesos secundarios 60,32,10 y principal 70%, se reservan 300 unidades, se distribuyen 299700; mayores restos corrigen el sobrante. No confundir estos pesos ilustrativos con factores fijos por gas.

## Algoritmo acotado

1. Sortear existencia. Si no, no composición ni recursos gaseosos.
2. Sortear cantidad nominal G de gases extraíbles en intervalo del perfil (aun si estéril, para que atmósfera sea independiente de esterilidad; no materializar recursos estériles).
3. Sortear C uniforme entre max(Cmin,G) y Cmax; validar límites con catálogo compatible territorialmente.
4. Seleccionar predominante según pesos y preservando viabilidad. Seleccionar secundarios ponderados uno a uno sin reemplazo; cada candidato debe permitir completar C y al menos G candidatos extraíbles con los huecos restantes. Formalización: si tras incluir candidato hay e extraíbles, h huecos y a extraíbles disponibles, exigir e+min(h,a)≥G y suficientes candidatos totales para h. Aplicar también al principal; no reroll completo. Configuración inicial permite todos los principales definidos en los casos válidos.
5. Calcular concentraciones y presión, validar.
6. Si no estéril, sortear G gases entre presentes extraíbles con matriz T05.6B y rareza primero; generar abundancia/capacidad. Si estéril, no yacimientos. No inferir extracción a partir de composición.

Ámbitos candidatos: atmosphere.exists, atmosphere.component_count, atmosphere.primary_gas, atmosphere.secondary_gases, atmosphere.primary_concentration, atmosphere.secondary_concentrations, atmosphere.pressure, resources.gas_count, resources.gas_selection. Por identificador lógico de cuerpo, contrato RNG exacto pendiente. No resorteo por visitas, reset ni cambio de idioma. Cambios versionados sin retroactividad.

## Persistencia / interfaz

body_atmospheric_components (id, body_id, resource_id, concentration_pct DECIMAL(7,4), created_at, updated_at), UNIQUE(body_id,resource_id). FK a recurso gas. pressure_atm DECIMAL(12,6) de celestial_bodies; sin campo is_extractable, se deriva de body_resources. Validación agregada suma 100%, restricciones de territorio, no duplicados y presencia de extraíbles, aplicación atómica. Configuración dentro del snapshot histórico, no tabla nueva. UI ficha: presión, gas dominante, proporciones; dos decimales opcionales con mayores restos si se desea total visual 100%. No enviar información de recursos no explorados. Diseño visual definitivo T09.

Natales: 92 cuerpos manuales; Tierra ejemplo ilustrativo NO definitivo: N₂ 78,0800%, O₂ 20,9500%, Ar 0,9300%, Ne 0,0300%, He 0,0100%, presión 1 atm. Revisar T05.6E.

## Verificación y límites

Las comprobaciones reproducibles del paquete se resumen en [validación matemática](checkpoint-validation.md). No equivalen a pruebas del motor, distribución estadística o equilibrio. Sin cambios de tablas, columnas o endpoints.

## Precisión técnica T05.6D–E (v0.15.0)

[JSON natales](homeworlds/README.md): 61 atmósferas explícitas, composición exacta y gases extraíbles presentes. El ejemplo de Tierra se confirma como asignación manual. No cambiar perfiles procedurales.
