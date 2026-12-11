---
name: aplicar-plan-produccion
description: Aplica y verifica un plan de producción ya definido en el tablero Vestidos de Monday o en la hoja de Google Sheets indicada. Úsalo para sincronizar cambios autorizados de fechas, horas o estado, sin recalcular el plan.
---

# Aplicar plan de producción

## 1. Confirma el alcance

Recibe el plan vigente, el destino, los ítems y campos autorizados, y los valores usados al preparar el plan. Una orden directa de aplicar cambios concretos autoriza ese alcance; una propuesta por sí sola no lo autoriza. Si falta el plan, pide uno o remite a [Calcular plan de producción](../calcular-plan-produccion/SKILL.md). No pidas cupo ni recalcules.

Relee el destino y coteja identidades y valores vigentes contra el plan. Si cambiaron datos de los que depende una propuesta, separa los ítems afectados para revisión antes de escribir. En Monday, los cambios de fecha u hora o el retiro de fecha en pedidos **Programada** requieren la revisión específica descrita en la referencia, incluso con autorización general.

## 2. Escribe solo lo que corresponde

- **Monday:** sigue [Aplicar el plan en Monday](references/monday.md) para coincidencias, revisión, zona horaria, escrituras y verificación. Respeta las posiciones ya calculadas; escribir solo horas conserva la fecha local.
- **Google Sheets:** en la hoja indicada, escribe fechas reales en **Fin de prod** y ordena filas completas por esa columna si ese era el orden de la hoja. Conserva encabezado, formatos y demás campos. Si ya existe **Días de margen**, comprueba cada fórmula, también en filas nuevas. Si se pide agregarla, colócala donde indique el usuario o después de **Fecha de boda**; usa la diferencia en días calendario entre entrega solicitada y fin de producción y devuelve vacío cuando falte alguna fecha.

## 3. Verifica

Relee todo el alcance. Coteja por ID o por la coincidencia única ya corroborada. Comprueba los campos escritos, el orden y los valores que debían conservarse, incluyendo las fórmulas afectadas en Sheets. En Monday, verifica que el orden ascendente de **Fin de prod** respete las horas dentro de cada fecha en el grupo correspondiente; esa verificación no modifica la vista.

**Cierre:** cada escritura autorizada quedó verificada o tiene una incidencia identificada por ítem. Reporta el recuento, las excepciones y el destino actualizado.
