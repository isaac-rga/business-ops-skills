---
name: verificar-cupo-produccion
description: Verifica si hay cupo en Taller para la fecha de entrega de un posible pedido de vestido y si haría falta reacomodar el plan vigente. Úsalo antes de comprometer una entrega; no registra ni programa pedidos.
---

# Verificar cupo de producción

## Delimita la ventana

Recibe la **entrega solicitada** de un posible vestido y el **cupo semanal de vestidos** para la consulta. Por defecto evalúa un vestido. Si el usuario no indicó el cupo ni lo pasó el orquestador, pídelo. Confirma el año si la fecha es ambigua.

Lee las [Reglas de verificación de cupo](references/reglas-verificacion-cupo.md#confirmar-un-hueco-sin-mover-pedidos) para delimitar la ventana y comprobar la ocupación. El pedido potencial se representa localmente, sin crearlo en Monday.

**Listo cuando:** puedes nombrar la entrega, el cupo y la ventana de producción sin confundir la fecha de entrega con el arranque.

## Coteja la ocupación y busca lugar

Usa la lectura y el cotejo por ID de [Reunir pedidos producción](../reunir-pedidos-produccion/SKILL.md) mediante la integración de Monday. Prepara por separado la ocupación por **Fin de prod**, no por entrega solicitada. Sigue el [formato de entrada](references/ocupacion.md) y ejecuta `python3 scripts/verificar_cupo.py entrada.json` para buscar un hueco directo.

**Listo cuando:** cada viernes de la ventana tiene ocupación comprobada, o el resultado identifica qué impide confirmarla.

## Entrega el diagnóstico

Reporta **Cabe sin mover**, **Sin cupo directo** o **No verificable** según el resultado. Si no hay cupo directo y revisas una alternativa, aplica las [reglas de reacomodo](references/reglas-verificacion-cupo.md#evaluar-un-reacomodo-si-no-hay-hueco) antes de reportar **Requiere reacomodo**.

La consulta termina con el diagnóstico: no crea ni reserva pedidos, no aplica cambios en Monday y no promete la entrega.
