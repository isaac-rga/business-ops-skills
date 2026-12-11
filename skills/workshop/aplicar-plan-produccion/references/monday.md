# Aplicar el plan en Monday

## Identificar el alcance

Usa la integración de Monday para leer y escribir en el tablero [Vestidos](https://guardiola-bridal-team.monday.com/boards/3321584727). Si falta acceso al tablero mediante la integración, detén la aplicación e indica qué acceso falta. Obtén sus columnas en vivo con `get_board_info`. Resuelve **Fin de prod**, **Status de fecha**, **Entrega solicitada** y **Estado general** según sus títulos. Usa `get_board_items_page` para leer los ítems y sus grupos. Incluye solamente las fechas y los ítems del plan que se confirmaron.

Cruza **ID de elemento** primero. Cuando falte ID, exige una coincidencia única de nombre y corrobora la entrega solicitada. Para una variación de nombre, corrobora también modelo y retailer. Las filas sin coincidencia única quedan pendientes de identificación. Conserva el enlace, los valores actuales y el cambio esperado por ítem.

## Programada y revisión de movimientos

**Programada** significa que **Fin de prod** ya tiene fecha y hora verificadas en Monday. La hora representa la posición de producción dentro del día, en horario de Monterrey. Si el estado ya dice Programada pero falta fecha u hora, muestra la inconsistencia para revisión.

Para mover ítems ya **Programada**, presenta una tabla con el ítem, fecha y hora actuales, fecha y hora propuestas, motivo y margen de entrega resultante. Los cambios de hora y los retiros de fecha también cuentan como movimientos. Aplica solo los movimientos aprobados específicamente. Antes de escribir, relee los datos usados para la propuesta. Si cambiaron y afectan el resultado, deja los ítems afectados pendientes de revisión; este paso no recalcula el plan.

## Preparar el cambio mínimo

- **Aplicar el plan.** Copia **Fin propuesto** y **Hora propuesta** tal como se aprobaron. En el plan completo, la autorización de aplicarlo incluye marcar como **Programada** cada fila elegible del alcance, salvo que el usuario limite los campos. Deja pendientes las filas sin fecha u hora propuesta verificable y las que el plan marca como históricas, bloqueadas o pendientes. Las alternativas de intercambio solo entran si se aprobaron por separado.
- **Solo fechas o solo horas.** Escribe el valor aprobado y conserva el otro componente local y el estado. Para cambiar solo horas, comprueba que la fecha vigente coincide con el plan y usa sus posiciones aprobadas sin reordenar por entrega solicitada ni por la posición visual de las filas. Si falta una posición aprobada, deja el ítem pendiente. Retira una fecha únicamente cuando el borrado y cualquier cambio de estado estén autorizados explícitamente.
- **Solo estado.** Escribe solo **Status de fecha** en el alcance aprobado. Para marcar **Programada**, comprueba primero que **Fin de prod** ya tiene fecha y hora verificadas.

## Escribir y comprobar

Para la columna de fecha, Monday acepta `{"date":"YYYY-MM-DD"}` y `{"date":"YYYY-MM-DD","time":"HH:MM:SS"}`. La hora enviada es UTC. Para ordenar por horas locales, convierte con `America/Monterrey` usando la fecha de cada ítem y conserva el día local. Para conservar una hora existente, lee el valor UTC original con `DateValue.value`. Verifica fecha y hora locales con `DateValue.date` y `DateValue.time` o con la lectura que devuelva ambas en Monday. Usa `null` para retirar una fecha cuando esté incluido en el alcance. [Referencia de la columna de fecha](https://developer.monday.com/api-reference/reference/date)

Usa `update_items` con los lotes admitidos por el conector. Al aplicar el plan, escribe primero **Fin de prod** si difiere y vuelve a leerlo por ID. Solo si la fecha y la hora locales coinciden con las aprobadas, marca **Programada** si hace falta. Si ya coincidían ambos valores, puedes verificar y marcar el estado sin reescribir **Fin de prod**. Si falla la comprobación, deja el estado intacto y reporta la fila como pendiente.

Para el primer grupo con horas, comprueba que los valores y el orden ascendente coincidan antes de continuar. Al terminar, relee todo el alcance y verifica también el estado final de cada fila. Ante un fallo parcial, vuelve a leer los afectados y reintenta una vez solo las diferencias recuperables que sigan autorizadas. Reporta las pendientes, con sus enlaces cuando estén disponibles. Comprueba el orden por lectura; cambia la vista únicamente si el usuario también lo solicita.
