---
name: calcular-plan-produccion
description: Calcula una propuesta de fechas de fin de producción u horas de orden para vestidos y accesorios a partir de pedidos elegibles. No lee ni escribe en el tablero o la hoja.
---

# Calcular plan de producción

Para revisar la política de fechas con el Taller, usa [Reglas de programación del Taller](references/reglas-programacion-taller.md). Para ejecutar el cálculo, usa el formato de entrada y salida.

## Prepara la entrada

- Recibe la lista elegible con su orden de origen y los valores vigentes por ítem. Si no hay una lista, solicita los datos o remite a [Reunir pedidos para producción](../reunir-pedidos-produccion/SKILL.md). Pregunta «¿Cuántos vestidos por semana quieres programar?» si el cupo no se indicó en esta ejecución. Pásalo como `dress_capacity` en ambos modos.
- **Fechas:** pasa la fecha de hoy en Monterrey. Las nuevas asignaciones arrancan el viernes de la semana siguiente por defecto. Si el usuario pide contemplar la semana actual, pasa `include_current_week: true`; nunca propongas una fecha pasada. Antes de calcular, reúne las fechas Programadas que ocupan cupo aunque estén fuera del rango de entrega. Si la lectura no permite verificar esa ocupación, pide a Reunir o al usuario que la complete; una lista vacía solo significa que se confirmó que no hay reservas adicionales.
- **Horas:** exige la fecha de fin vigente de cada ítem, conserva el desempate por orden de origen y pasa al cálculo las posiciones expresas del usuario. La hora es un orden dentro del día en Monterrey, no la hora de inicio de una jornada.

## Calcula y entrega

Lee [Entradas y salidas](references/entradas.md). Desde la carpeta del skill, ejecuta `python3 scripts/plan.py fechas entrada.json` para la corrida base y los intercambios opcionales, o `python3 scripts/plan.py horas entrada.json` para ordenar dentro de fechas vigentes.

Presenta el plan por ítem y conserva las referencias y valores vigentes necesarios para cotejarlo. En fechas, muestra cupo por viernes, excepciones y alertas de margen. La corrida base conserva las horas; muestra los intercambios junto a los pedidos afectados, como alternativas sin aprobar, sin cambiar sus valores base. No combines intercambios sin volver a comprobar que no se pisan. En horas, conserva el margen de entrega de la fecha vigente. Si el planificador rechaza la entrada, informa la causa sin sustituir el cupo ni inventar fechas.

**Propuesta de fechas para revisión:** entrega un [Excel de una sola hoja](references/salida-excel.md), salvo que el usuario pida otro formato. Conserva el resultado del planificador para cotejar la propuesta; el Excel no aplica cambios.

**Cierre:** hay un resultado por cada ítem elegible o una incidencia concreta que explica por qué no se pudo calcular. La propuesta no aplica cambios.
