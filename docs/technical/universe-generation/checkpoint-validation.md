# Validación matemática del checkpoint v0.14.0

Comprobaciones reproducidas al preparar este paquete (Python, no ApiVoid):

- 180 pesos minerales, 120 pesos gaseosos y 120 atmosféricos; dimensiones, valores y ausencia de minerales en gigantes comprobados.
- 12 categorías × 2 contextos territoriales: candidatos minerales/gaseosos suficientes para máximos nominales antes de atmósfera.
- 968 casos de categoría, territorio, cantidad nominal extraíble, componentes y gas predominante: todos viables. 109096 estados parciales viables enumerados: cada uno con al menos una continuación válida. Se comprueba viabilidad combinatoria, no distribución probabilística.
- 10000 repartos secundarios con semilla de prueba 1406, 1–8 secundarios y principal entre 55–95%: suma exacta 1000000, mínimos y predominancia correctos. No es RNG final.
- Cota de órbita exterior con máxima estrella y diez planetas, sin redondeo: 34.223984 UA <40 UA. La política exacta de cuantización y redondeo queda pendiente.

La comprobación actual no reproduce necesariamente el contador de casos citado en la conversación original; se registra el recuento obtenido por este método. No se afirman pruebas de producción, distribución de frecuencias, garantía topológica, estabilidad astrofísica ni equilibrio de combustible. Pendientes: contrato RNG exacto, precisión lunar y cuantización orbital, configuración T05.6D/E, T05.7 y simulaciones T05.8; lagunas de recuperación v0.13.0 intactas.
