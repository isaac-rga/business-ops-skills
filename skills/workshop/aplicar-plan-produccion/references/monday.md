# Aplicar el plan en Monday

## Identificar el alcance

El tablero de Guardiola Bridal es [Vestidos](https://guardiola-bridal-team.monday.com/boards/3321584727). Obtén sus columnas en vivo con `get_board_info`. Resuelve **Fin de prod**, **Status de fecha**, **Entrega solicitada** y **Estado general** según sus títulos. Usa `get_board_items_page` para leer los ítems y sus grupos. Si el usuario pidió horas para bloques que abarcan varias versiones de la hoja, combina los bloques vigentes por ID, con precedencia para la versión más reciente de cada bloque. Incluye solamente las fechas y los ítems del plan que se confirmaron.

Cruza **ID de elemento** primero. Cuando falte ID, exige una coincidencia única de nombre y corrobora la entrega solicitada. Para una variación de nombre, corrobora también modelo y retailer. Las filas sin coincidencia única quedan pendientes de identificación. Conserva el enlace, los valores actuales y el cambio esperado por ítem.

## Programada y revisión de movimientos

**Programada** significa que **Fin de prod** ya tiene fecha y hora guardadas en Monday. La hora representa la posición de producción dentro del día, en horario de Monterrey. Cuando el alcance incluya marcar ese estado, verifica primero que ambos valores se guardaron correctamente y luego marca **Programada**. Si el estado ya dice Programada pero falta fecha u hora, muestra la inconsistencia para revisión.

Al recalcular, incluye los movimientos propuestos de ítems Programada en una tabla con el ítem, fecha y hora actuales, fecha y hora propuestas, motivo y margen de entrega resultante. Los cambios de hora y los retiros de fecha también cuentan como movimientos. Espera la revisión del usuario antes de aplicar esos movimientos. Si la propuesta ya está aprobada en esta ejecución, aplica únicamente los movimientos aprobados. Antes de escribir, relee los datos usados para la propuesta. Si cambiaron y afectan el resultado, actualiza la propuesta de los ítems afectados y solicita su revisión.

## Preparar el cambio mínimo

- **Fechas.** Escribe solo las fechas que difieran. Al mover un día, conserva cualquier hora que ya exista en Monday. Mantén **Status de fecha** salvo que el usuario también pida reflejarlo o el alcance aprobado incluya el estado. En una sincronización aprobada de fecha y estado, una fila `Pendiente` con fecha vacía puede indicar retirar una fecha anterior. Distingue esa instrucción de una celda vacía por falta de datos. Si el borrado es ambiguo, sincroniza las filas inequívocas y separa las que requieren decisión.
- **Horas.** Agrupa únicamente los ítems del plan que ya tienen fecha en Monday. Antes de asignar, confirma que el día vigente coincide con el plan. Usa la entrega solicitada para ordenar dentro del día y conserva el orden de la hoja cuando las entregas empatan. Una posición indicada por el usuario prevalece. Este cambio sustituye la hora anterior de los ítems incluidos y conserva su fecha y estados. Deja fuera los pendientes sin fecha, los entregados fuera del plan y los ítems de otros grupos de producción que no pertenezcan al plan, incluso si comparten el mismo viernes.
- **Estado solamente.** Resuelve la etiqueta en el tablero. Por ejemplo, para marcar `Programada` en un año, filtra **Fin de prod** en el alcance aprobado y escribe solo **Status de fecha**.

## Escribir y comprobar

Para la columna de fecha, Monday acepta `{"date":"YYYY-MM-DD"}` y `{"date":"YYYY-MM-DD","time":"HH:MM:SS"}`. La hora enviada es UTC. Para ordenar por horas locales, convierte con `America/Monterrey` usando la fecha de cada ítem y conserva el día local. Para conservar una hora existente, lee el valor UTC original con `DateValue.value`. Verifica fecha y hora locales con `DateValue.date` y `DateValue.time` o con la lectura que devuelva ambas en Monday. Usa `null` para retirar una fecha cuando esté incluido en el alcance. [Referencia de la columna de fecha](https://developer.monday.com/api-reference/reference/date)

Usa `update_items` con los lotes admitidos por el conector. Para el primer grupo con horas, verifica en Monday que el valor y el orden ascendente coincidan antes de continuar. Relee todo el alcance al terminar. Ante un fallo parcial, vuelve a leer los afectados y reintenta solo las diferencias confirmadas que sean recuperables. Reporta las pendientes, con sus enlaces cuando estén disponibles. La verificación del orden mediante lectura no modifica la configuración de la vista. Cambia la vista únicamente si el usuario también lo solicita.
