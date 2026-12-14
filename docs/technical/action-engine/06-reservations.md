# T06.6 — Reservas de recursos, inventario y créditos

**Aprobado · TDD v0.18.0.** Diseño, no DDL ni implementación. [T06](../action-engine.md) · [Inventario](../data-model/05-inventory.md) · [Economía](../data-model/06-economy.md) · [Operaciones](../data-model/07-operations.md).

## Contrato común

Seis tablas especializadas: `body_resource_reservations`, `inventory_item_reservations`, `inventory_capacity_reservations`, `credit_reservations`, `ship_fuel_reservations`, `base_slot_reservations`. Ciclo reservado (`reserved`) → `consumed` o `released`; terminales inmutables, nueva contratación crea otra reserva. Disponible = total físico − suma activa. Reservar/liberar no es movimiento ni emisión/gasto. Consumir y producir efectos en la misma transacción del dominio; rollback íntegro. Caducidad técnica, backoff y `requires_review` no liberan compromisos. Operación terminal sin reservas activas propias; no eliminar reservas por apariencia de abandono.

## Extracción

Bajo locks de personaje, yacimiento e inventario, fijar Q=min(rendimiento sorteado, disponible natural, capacidad libre). Recursos ocupan una unidad por unidad. Q=0 rechaza sin operación; Q>0 conserva duración completa. Reservar conjuntamente Q natural y Q espacio; al terminar descontar físicamente del yacimiento, incorporar a bodega, consumir ambas reservas, registrar movimiento/estadística/vestigio/misión, completar y liberar ocupación con Outbox. Cancelar libera las dos sin resultado parcial. No resorteo al reintentar. No revelar cantidad/intervalo mediante API/WS ni diferencias observables de disponibilidad; mostrar ocupación física e indicador no cuantificado durante extracción. Revisar inferencias y acciones compatibles en T07/T09 (no se afirma anonimato perfecto).

## Inventario

Ocupación O=Σ cantidad×espacio unitario + carga especial de misión; libre=max(0,C−O−R capacidad). Reservar mercancía no reduce O. Componentes instalados, combustible en depósito, créditos y custodia bazar no ocupan bodega. Tres inventarios: nave, hangar, base. Una entrada por mercancía/inventario; `entry_order` estable al aumentar o retirar parcialmente; vaciar elimina entrada sólo sin reservas activas; FK viva SET NULL una vez resueltas, referencia histórica conservada; reincorporar usa `next_entry_order`, no ordenar físicamente por UI. Salidas sólo de cantidades disponibles. No truncar cantidades negativas para ocultar incoherencias.

## Comercio directo

No ocupa acción principal; sólo si compatible con condiciones del dominio. Aceptación reserva bienes/créditos de quien acepta; modificación invalida ambas aceptaciones y libera ambas reservas. Liquidar sólo misma revisión de oferta; lock de ambos personajes, compromisos, inventarios y saldos. No reservar capacidad de recepción durante negociación. Validar ocupación neta O−entregada+recibida+reservas ajenas≤C, permite intercambios entre bodegas llenas si compatibles. Confirmar transferencias y cartografía juntas. Si deja de ser viable, invalidar aceptaciones y liberar reservas; conservar negociación abierta sólo si sigue legítima. Interrupción por combate cancela negociación con terceros atómicamente (T06.7A).

## Bazar

Publicar retira físicamente mercancía a custodia, no reserva de entrada. Venta genera recogida del comprador; cancelación/caducidad devuelve mediante recogida del vendedor. Cada puja activa retiene importe íntegro; modificar libera reserva anterior y crea nueva en mismo commit; incremento exige sólo diferencia, fallo conserva original. Compra directa reutiliza reserva propia de esa publicación: precio≤saldo disponible+reserva propia; cobro, comisión, ingreso vendedor, recogida y liberación demás pujas atómicos. No implica autorizar cambios de puja fuera de reglas funcionales.

Límite conjunto inicial 10: publicaciones activas+pujas activas+recogidas pendientes, protegido por lock de personaje. Publicación/puja nueva +1; modificar 0; ganar puja→recogida 0; compra directa sin puja +1, con puja 0; venta −1 vendedor; cancelar→devolución 0; perder/retirar puja −1; recogida parcial 0, completa −1. No tabla de plazas del bazar.

## Créditos y combustible

Derrota sólo afecta saldo disponible tras liberar compromisos interrumpidos legítimamente; pujas persistentes no se consumen. Vigilar colusión para blindar créditos (T11/equilibrio), sin cambiar regla. Viaje interno consume Veltrio al iniciar, interestelar Astralio al iniciar. Huida reserva Veltrio hasta éxito; cancelación/interrupción libera. Cada intento tiene reserva propia vinculada por `fuel_reservation_id`; unicidad activa por nave/combustible/operación/finalidad. Combustible en bodega entero; depósitos decimal seis posiciones, repostaje ordinario unidades enteras, emergencia admite fracciones. Aritmética exacta, controlar límites.

## Bases y cambios administrativos

Construcción reserva crédito, materiales y plaza simultáneamente. Límite inicial una base por personaje configurable; libre=max(0,límite−activas−reservadas). Ampliación no consume plaza; material sólo almacén propio; capacidad aumenta al terminar. Cancelar libera todos los compromisos. Reducción administrativa de capacidad conserva bienes y compromisos; no permite nuevas entradas incompatibles, sí retirar y completar entregas ya comprometidas (transformar R en O sin incrementar O+R). Cambio voluntario de módulo menor se rechaza si O+R excede nuevo límite. Reducción de depósitos con reserva exige validación previa, sin recortar; tratamiento exacto T06.9.

## Reset, integridad y pruebas

Reset 03 UTC fija restante a máximo y conserva reservas; finalizar antes del reset si vence antes, reset primero en empate (T06.8). Invariantes: 0≤reservado≤existencias/saldo/combustible; yacimiento restante≤máximo; no adquirir compromisos por encima del límite de espacio/plazas; excepción administrativa conserva excesos legítimos. Identidades: natural y plaza por operación, capacidad operación+inventario, mercancía origen tipado+entrada activa, crédito origen tipado+personaje activo, combustible nave+tipo+operación+finalidad activa. Validar índices condicionales, FK, overflow y concurrencia antes de DDL. Comprobar reservas huérfanas, duplicadas, operaciones terminales con reservas, pujas sin crédito, extracción sin pareja de reservas; diagnóstico no corrección automática. Servicios orientativos ResourceReservationService, InventoryReservationService, InventoryCapacityService, WalletService, FuelService, BaseSlotReservationService comparten TransactionContext y LockPlan.

Pruebas: dos extracciones últimas unidades, límite de carga, cancelación, venta comprometida rechazada, intercambio neto, modificación aceptación/puja y rollback, compra con puja, ganar con 10 plazas, derrota con créditos reservados, huida cancelada, construcción cancelada, reducción administrativa, reset, caída durante consumo, revisión conserva reserva. Pendientes: integración MariaDB, inferencias, capacidad de depósitos y rescate ordinario cuantitativo.


## Consolidación R01.4–6 — v0.39.0 (14/12/2026)

[R01.4](../../consolidation/04-economy-extraction.md) fija uniforme entera y floor una vez, mínimo potencial1 y límites finales. [R01.6](../../consolidation/06-engine-consistency.md) conserva seis reservas, atomicidad, precedencia y efectos permanentes, revalida emergencia/recuperación bajo locks. 128000 casos serializados comprobados en referencia aislada; no MariaDB concurrente.
