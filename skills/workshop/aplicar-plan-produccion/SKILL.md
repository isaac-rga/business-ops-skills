---
name: aplicar-plan-produccion
description: Aplica y verifica en el tablero Vestidos de Monday los cambios autorizados de un plan de producción, sin recalcularlo.
---

# Aplicar plan de producción

## 1. Confirma el alcance

Recibe el plan vigente, los ítems y campos autorizados, y los valores usados al preparar el plan. El Excel puede servir para revisar y aprobar el plan; el único destino de escritura es Vestidos en Monday. Una orden directa de aplicar cambios concretos autoriza ese alcance; una propuesta por sí sola no lo autoriza. Si falta el plan, pide uno o remite a [Calcular plan de producción](../calcular-plan-produccion/SKILL.md). No pidas cupo ni recalcules.

Sigue [Aplicar el plan en Monday](references/monday.md) para cotejar identidades y valores vigentes contra el plan. Si cambiaron datos de los que depende una propuesta, separa los ítems afectados para revisión antes de escribir. Los cambios de fecha u hora o el retiro de fecha en pedidos **Programada** requieren la revisión específica descrita en la referencia, incluso con autorización general.

## 2. Escribe solo lo que corresponde

Copia los valores aprobados según la referencia de Monday. Al aplicar el plan completo, sigue las [transiciones de estado](references/monday.md#transiciones-de-estado) y verifica fecha y hora antes de escribir el estado aprobado. Para cambios parciales, respeta los campos autorizados.

## 3. Verifica

Relee todo el alcance en Monday. Coteja por ID o por la coincidencia única ya corroborada. Comprueba los campos escritos y los valores que debían conservarse. Verifica que el orden ascendente de **Fin de prod** respete las horas dentro de cada fecha en el grupo correspondiente; esa verificación no modifica la vista.

**Cierre:** clasifica cada ítem del alcance como actualizado y verificado, sin cambios porque ya coincidía, o pendiente con motivo. Reporta los recuentos y el destino.
