# Guía de uso de los skills de Taller

Escribe `$nombre-del-skill` y luego indica qué necesitas. Las firmas de abajo son una referencia de parámetros, no comandos: puedes dar los datos en lenguaje natural. Las fechas de los ejemplos son ilustrativas.

**Elige el punto de entrada:** usa **Verificar cupo** para un pedido potencial, **Programar producción** para preparar un plan desde Monday y **Aplicar plan** si ya tienes una propuesta aprobada. **Reunir** y **Calcular** también se pueden pedir por separado.

## Verificar cupo de producción

`verificar-cupo-produccion(entrega_solicitada, cupo_semanal)`

- **Pasa:** una fecha de entrega con año y el cupo semanal de vestidos. Evalúa un vestido; no necesita nombre, ID ni rango de entregas.
- **Opcional:** incluir esta semana, señalar cierres confirmados o pedir otro margen para una simulación. Por defecto usa siete días de margen y empieza el viernes de la semana siguiente.
- **Devuelve:** si cabe sin mover pedidos, no hay cupo directo o no se pudo verificar. Si se comprueba un reacomodo, lo muestra como propuesta. Lee la ocupación vigente en Monday por **Fin de prod**, no las fechas aún sin aplicar del Excel. No reserva cupo.

> $verificar-cupo-produccion ¿Cabe un vestido para el 7 de mayo de 2027 con seis vestidos por semana? Si no hay hueco, evalúa un reacomodo sin modificar Monday.

[Instrucciones del skill](../skills/workshop/verificar-cupo-produccion/SKILL.md) · [Entrada de ocupación](../skills/workshop/verificar-cupo-produccion/references/ocupacion.md)

## Programar producción de vestidos

`programar-produccion-vestidos(fecha_inicio, fecha_fin, cupo_semanal)`

**Flujo:** Reunir → Calcular → Aplicar. El último paso solo se ejecuta si autorizas escribir en Monday.

- **Pasa:** inicio y fin del rango de **Entrega solicitada** y cupo semanal de vestidos. El orquestador pasa el rango a Reunir y los pedidos elegibles a Calcular.
- **Opcional:** filtros adicionales, cierres, incluir esta semana o un orden de tiendas para muestras. El rango de entregas no fija el primer viernes de producción.
- **Devuelve:** la propuesta y sus excepciones, normalmente en Excel. Si solo pides una propuesta, termina ahí. Si ya tienes un plan aprobado y pides aplicarlo, no necesita un rango nuevo.

> $programar-produccion-vestidos Prepara el plan para entregas del 1 de marzo al 30 de abril de 2027, con seis vestidos por semana. Entrégame el Excel para revisión; no cambies Monday.

[Instrucciones del orquestador](../skills/workshop/programar-produccion-vestidos/SKILL.md)

## Reunir pedidos para producción

`reunir-pedidos-produccion(fecha_inicio, fecha_fin)`

- **Pasa:** ambas fechas del rango de **Entrega solicitada**, incluidas. Si falta alguna, el skill la pide antes de consultar Monday; no trae todo por defecto.
- **Opcional:** limitar a ciertos pedidos o excluir IDs concretos. No necesita cupo semanal.
- **Devuelve:** elegibles, exclusiones y pendientes, con un cotejo de cobertura por ID. Lee **Entrantes** y **En producción**; no asigna fechas ni escribe en el tablero.

> $reunir-pedidos-produccion Reúne los pedidos con entrega del 1 al 30 de abril de 2027. Devuélveme los elegibles y cualquier pendiente, sin calcular fechas.

[Instrucciones del skill](../skills/workshop/reunir-pedidos-produccion/SKILL.md)

## Calcular plan de producción

`calcular-plan-produccion(pedidos_elegibles, cupo_semanal, modo)`

- **Pasa:** el resultado de Reunir (o una lista verificada), el cupo semanal y si quieres calcular **fechas** o solo **horas**. Para fechas se verifica también quién ocupa cupo fuera del rango de entregas; para horas se necesita el fin vigente por pedido.
- **Opcional:** incluir esta semana, indicar el primer viernes, omitir cierres, pasar un orden de tiendas para muestras o indicar posiciones de hora que deban conservarse, según el modo.
- **Devuelve:** fechas y márgenes propuestos, cupo por viernes y alternativas por revisar; o posiciones dentro de las fechas vigentes si pediste solo horas. El Excel de fechas muestra también el estado propuesto para revisión. No escribe en Monday.

> $calcular-plan-produccion Usa los pedidos que acabas de reunir y un cupo de seis vestidos por semana. Calcula fechas y entrega la propuesta en Excel sin aplicar cambios.

[Instrucciones del skill](../skills/workshop/calcular-plan-produccion/SKILL.md) · [Formato técnico de entrada y salida](../skills/workshop/calcular-plan-produccion/references/entradas.md)

## Aplicar plan de producción

`aplicar-plan-produccion(plan_aprobado, alcance, campos_autorizados)`

- **Pasa:** el plan aprobado o un enlace inequívoco, los pedidos que se pueden actualizar y si autorizas el plan completo o solo fechas, horas o estado. El skill coteja en Monday los datos con los que se preparó la propuesta. No necesita cupo ni recalcula.
- **Aprobación específica:** mover un pedido ya **Programada** o aplicar una alternativa de intercambio requiere aprobación por separado. Si cambió algún dato del que depende la propuesta, la fila queda por revisar.
- **Devuelve:** qué se actualizó y verificó, qué ya coincidía y qué sigue pendiente. Solo este paso escribe en Monday dentro del flujo de Taller. Al aplicar el plan completo, verifica fecha y hora antes de escribir el estado aprobado; si pides solo fechas u horas, conserva el estado.

> $aplicar-plan-produccion Aplica únicamente las fechas y horas del Excel aprobado que acabo de adjuntar, para las filas que estaban Pendiente al revisar el plan. Conserva el estado y no apliques intercambios.

[Instrucciones del skill](../skills/workshop/aplicar-plan-produccion/SKILL.md) · [Reglas de aplicación y estados](../skills/workshop/aplicar-plan-produccion/references/monday.md#transiciones-de-estado)
