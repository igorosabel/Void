# Void Universe — T06.7B · Referencia matemática y temporal

Propuesta pendiente de aprobación. Python 3.10+; sólo biblioteca estándar. No es código de ApiVoid ni prueba de MariaDB.

## Reproducir

```bash
python3 combat_reference.py > reproduced.json
cmp results.json reproduced.json
```

## Reglas

- Tiempo entero ms. Turnos k=1..40 a inicio + 3000*k, alternancia fija. Se registra también el turno omitido por preparación de huida, sin ataque ni daño.
- Ataque, escudo y casco cuantizados a seis decimales (micropuntos enteros); factores y porcentaje de blindaje como racionales exactos. Blindaje como fracción 0..0.75. Absorción exacta min(S,A*fS), potencia restante max(0,A-absorción/fS); daño bruto de casco restante*fC*(1-B). Si restante>0 mínimo un punto, limitado por casco disponible. Cuantizar los daños finales al micropunto más próximo, mitad hacia arriba; limitar a estado existente; restar daños cuantizados para obtener estado persistente. No redondear resultados intermedios ni recalcular potencia restante desde absorción cuantizada. Si no queda potencia, daño de casco cero.
- Duración de huida ceil(clamp(20/v,10,40)*1000) ms. Coste referencia ceil(0.05*capacidad básica I*factor efectivo de consumo*10^6) microunidades. Factor de consumo y capacidad I definitivos pendientes del catálogo; el ejemplo usa valores sintéticos. No usa capacidad del depósito instalado.
- Para un mismo instante: turno programado (incluida omisión), derrota inmediata, huidas que vencen (ambas si mismo instante), límite 120s; sólo si sigue activo, evaluar automatismos. Una intención manual nueva en ese instante se atiende después de acontecimientos programados. Si huida propia termina coincidiendo con turno propio, ese turno se omite. Una preparación iniciada o cancelada no añade ataques ni desplaza calendario. Cancelación manual inhibe automatismos el resto del combate, no nuevas huidas manuales. Si falta combustible no se crea intento ni se omite turno. Evaluar auto al inicio y tras acontecimientos no terminales; reevaluar tras cambios de disponibilidad permitidos, si existen.
- Preparación compromete coste, consumo sólo al éxito. Si final por derrota/huida ajena, interrumpir otras preparaciones; al límite, cancelar incompletas sin consumo. Nul nunca huye. No movimiento espacial.
- Los ejemplos de naves, combustible e iniciativa no fijan estadísticas de los 36 modelos. Iniciativa suministrada como parámetro; no se ha implementado RNG. No hay persistencia, reservas reales, autenticación, eventos WS, pérdidas económicas, protecciones, rescate, presencia ni transacciones concurrentes. Resultados de pruebas de referencia, no certificación del motor real.

## Resultados

`results.json` contiene 30 comprobaciones específicas y 1680 combinaciones numéricas de daño. Se compara también procesamiento puntual y recuperación de turnos atrasados. No constituye prueba de rendimiento ni de equilibrio de PvP/PvE.
