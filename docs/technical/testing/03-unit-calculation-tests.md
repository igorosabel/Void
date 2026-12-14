# T13.3 — Pruebas unitarias, fórmulas y reglas de cálculo

**PROPUESTA PRESENTADA, pendiente de confirmación expresa.** Se guarda para no perder la conversación durante R01. No confundir con acuerdo aprobado ni cambiar fórmulas de negocio. [T13](../testing.md) · [Catálogo](../calculation-rules.md) · [R01](../../design-consolidation.md).

Catálogo histórico verificado: 119 IDs distintos, 16 familias: ECO18 COM14 ADM12 NAV10 INS9 UNI8 INV8 MIS8 SOC8 SHIP5 RES5 PRO4 MSG4 RT3 LOR2 NOT1. Etiquetas históricas A61, A/D34, D9, A/P7, D/E4, E3, P1; no estado vigente de cada regla (T05–06 y R01 resuelven precisiones). Mantener IDs; R01.9 actualizar filas con fuente vigente, no inventar números ni convertir estimaciones en requisitos. Matriz progresiva al implementar, no 119 pruebas ficticias terminadas. Una regla puede requerir unitarias, integración y concurrencia.

## Técnicas propuestas

- Domain y calculadores puros, servicios coordinan datos/permisos/locks/persistencia; test aislado sin arrancar MariaDB donde aplicable. PHPUnit data providers y Vitest it.each, casos nombrados. Ejemplos, fronteras, entradas inválidas, propiedades, diferenciales. Rechazar inválido, clamp solo si regla aprobada, fallo controlado ante invariante interna; no reparar silenciosamente datos corruptos.
- ECO-08 floor(precio × tasa/100), fijada al publicar. 1/49/50/1234/10000 cr al 2 % → 0/0/1/24/200 comisión; 10000 al 3 % hipotético →300. Abono+comisión=precio, 0<=C<=P, no global conservación si fuentes/sumideros autorizados. NAV-06 depósito sintético100: 0 y 9,999999 elegible, 10,000000 / 10,000001 /100 no. Cambio de comparación < a <= detectado por frontera. Casos históricos versiones A2 %, B3 % coexisten. No extrapolar valores sintéticos a catálogo.
- Propiedades condicionadas: distancia no negativa/simétrica en mismo instante, órbita relativa periódica dentro de tolerancia, transferencias ordinarias conservan, reservas/capacidad, casco/escudo no negativos, extracción no supera contrato, peso cero jamás elegido, atmósfera exacta100 %, progreso acotado, orden irrelevante no altera determinismo cuando contrato lo exige. Probar semilla y fallo reproducible, sin nueva librería inicialmente.

## Precisión y comparación

BIGINT signo máx9223372036854775807 vs JS seguro9007199254740991, probar 9007199254740993 sin conversión a number; cadenas JSON, BigInt interno si procede, no JSON.stringify BigInt sin conversión. DECIMAL exacta contractual tras normalización definida, enteros escalados/BCMath u otro método exacto según rango. 0.1+0.2 float no exacto, 6 decimales 100000+200000=300000. Overflow intermedio PHP (máximo BIGINT ×2 antes /100), resultado correcto floor184467440737095516. No imponer una única técnica sin analizar rango. Identidad, créditos, cantidades, fechas ms, RNG/semillas/hashes exactos. Geometría/trigonometría tolerancia justificada por algoritmo, absoluta/relativa `abs(a-b)<=max(eps_abs,eps_rel*max(abs(a),abs(b)))`, no epsilon global ni monetario. Fronteras procedurales exactas. Redondeos específicos y una sola vez: comisión/capacidad natural floor; temporal ceil ms; daño half-up6, iniciativa half-up9, huida ceil micro; gravedad4 según T05.8B. Verificar signos/empates, valores cercanos y desbordamientos. No cambio de contratos en ejemplos.

## Oráculos y versiones

Conservar referencias históricas T05 RNG 1080 vectores incluidos32 errores, 8000 sistemas; T06 turnos30 casos/1680 combinaciones, pérdidas/botín26 y simulaciones, temporal4096 reservas, 38 tiradas/48 HMAC; T07/T08 referencias de sincronización/presencia. Evidencia previa de diseño, no ejecutada contra juego. Comparar Python/PHP para autoritativo, PHP/TS solo cálculos compartidos legítimamente (órbitas, coordenadas, formatos); no trasladar RNG privado, economía ni resolución a Void Utils. JSON versionados con ruleId, caseId, input, expected, origen y carácter oficial/sintético; ejemplo ECO-08 salePrice "1234", rate "2.0000", commission "24", seller "1210". No alterar formato ni resultado histórico para que pase código. RNG exacto: misma semilla/scope/counter/version; rechazo módulo no divisible (0..9 mod3 sesgado; rechazar9); pruebas aceptación/rechazo/avance/agotamiento, estadística T13.8 no exigir frecuencias exactas finitas. Versiones históricas que interpretan datos persistentes deben seguir comprobándose.

## Organización y calidad de pruebas

Tests/Unit por dominio (Universe, Navigation, Economy, Inventory, Combat…), nombres candidatos. Comentar `Design rule: ECO-08` o describe `Orbital position — UNI-07`, código y comentarios en inglés. No clase por ID obligatoria. Matriz relaciona regla con prueba principal y complementaria (UNI-07 PHP/TS + render; NAV-06 umbral + temporal; ECO-08 redondeo + venta; INV-07 capacidad + locks; COM-03 daños + resolución; SOC-05 plazas + concurrencia; ADM-09 media + SQL). Aserciones específicas y esperados independientes; assertNotNull no verifica importe; assertSame(24,resultado) sí. Filosofía mutation testing: detectar <=, inversión, umbral erróneo, no instalar herramienta inicialmente; valorar T13.11. 16 UNIT candidatos, pendientes de aprobar. No nuevas fórmulas ni dependencias, no pruebas de producción ejecutadas.

**Actualización de contexto R01.1–3:** los catálogos y NAV-01/02/03/05/06/07, COM-01/04, ECO-15 ahora tienen acuerdos recuperados y reconstruidos; vincular al catálogo vigente tras R01.9. Referencia R01 se ha ejecutado como prueba matemática, independiente del registro T13 aún previsto.


## Consolidación R01.7–9 — v0.40.0 (14/12/2026)

R01 cerrado; [registro vigente](../calculation-rules-current.md) sustituye consulta dispersa del histórico, conserva 119 IDs. [Auditoría](../../consolidation/12-final-audit.md) y [referencia R01.7–9](../../consolidation/validation/r01-7-9/README.md). T13.3 aún propuesta; no confundir con 119 pruebas ejecutadas.
