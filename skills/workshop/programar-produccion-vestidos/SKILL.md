---
name: programar-produccion-vestidos
description: Orquesta la programación de producción de Vestidos de Guardiola Bridal, desde reunir los pedidos hasta presentar y, si se autoriza, aplicar el plan.
---

# Programar producción de Vestidos

1. **Delimita la ejecución.** Identifica el objetivo (fechas, horas o sincronización) y si el usuario quiere una propuesta o aplicar cambios. Identifica el destino solo si se va a escribir. Si ya existe un plan aprobado y el usuario pide aplicarlo, pasa al paso 4 sin pedir un rango nuevo. Para reunir pedidos, pide las fechas de inicio y fin de **Entrega solicitada** si no se indicaron ya. Valida el rango antes de pasar a Reunir.
2. **Reúne.** Abre [Reunir pedidos para producción](../reunir-pedidos-produccion/SKILL.md). Pásale `fecha_inicio` y `fecha_fin` como contexto de esta ejecución y cualquier límite adicional indicado. Para recalcular fechas, pasa por separado el arranque de producción según [el criterio del cálculo](../calcular-plan-produccion/SKILL.md#prepara-la-entrada); no uses el inicio del rango de entrega como arranque de producción. Retén los elegibles, el estado vigente, las exclusiones y los pendientes de la selección.
3. **Calcula.** Abre [Calcular plan de producción](../calcular-plan-produccion/SKILL.md) con los elegibles y el alcance. Usa el cupo semanal indicado para esta ejecución o deja que el skill de cálculo lo pregunte. Presenta la propuesta y las excepciones. Si solo pidieron una propuesta, termina aquí.
4. **Aplica.** Para una solicitud de aplicación, abre [Aplicar plan de producción](../aplicar-plan-produccion/SKILL.md) con el plan, el destino y el alcance autorizado. Si se acordó revisar primero, espera la aprobación. El skill de aplicación conserva la revisión específica para mover pedidos ya programados, aun si se autorizó aplicar el plan en general.

**Cierre:** comunica el plan propuesto o el resultado verificado de la aplicación, con exclusiones y pendientes. Para una sola etapa, usa directamente su skill.
