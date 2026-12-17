# Excel para revisar el plan de fechas

Entrega un archivo .xlsx con una sola hoja, **Plan de producción**. Es una vista del resultado del planificador, no un cálculo alterno. Indica el rango de entregas, el cupo de vestidos, si se incluyó la semana actual y si la corrida usa datos ficticios.

Ordena las secciones de arriba hacia abajo:

1. **Plan base.** Una fila por pedido. Incluye identificador o nombre, tienda, entrega solicitada, **Fin vigente**, **Hora vigente** en una columna aparte junto a la fecha, fin del plan base, ambos márgenes cuando existan y motivo o alerta. Para accesorios, indícalo en la fila. Distingue una fecha conservada de una nueva propuesta, un bloqueo de una fecha vacía y un margen cero de un margen faltante. Integra las excepciones junto al pedido correspondiente.
2. **Cupo por viernes.** Muestra vestidos ocupados, cuántos de ellos son reservas fuera del rango, lugares libres, sobrecupo y accesorios en su cupo separado. Deriva las reservas de la entrada verificada: forman parte de los ocupados, no se suman otra vez.
3. **Intercambios para revisar.** Solo si hay alternativas. Para cada una, identifica los dos vestidos y muestra sus fechas y márgenes antes y después. Distingue la fecha base de la alternativa y señala si algún margen queda en cero. Muestra cada alternativa por separado; no la incorpores al plan base.

Si se pidió prioridad de muestras, muestra qué muestras tienen encaje, qué fechas se adelantaron y qué pedidos se desplazaron respecto al cálculo sin prioridad. Conserva el ID de Monday y el nombre para comparar ambos resultados.

Presenta `margen_corto_por_revisar` como **Por revisar: margen menor de 7 días** junto al vestido o accesorio. Conserva el margen numérico y distingue esta alerta de margen cero y de atraso. Si `requires_margin_approval` es `true`, señala **Requiere aprobación del Taller antes de aplicar**, tanto en el plan base como en los intercambios.

Presenta `programada_en_viernes_cerrado` como **Por revisar: fecha Programada en viernes cerrado** junto al pedido. Si es una reserva fuera del rango, identifícala por ID y fecha en la observación de cupo, sin agregarla al plan base.

Para **Hora vigente**, usa `current_time` del resultado o la hora vigente del registro original cotejado por ID, también en los pendientes si se muestran. Guárdala como valor de hora de Excel con formato `hh:mm` en hora local de Monterrey. Si no hay una hora verificable, deja la celda vacía. La hora indica el orden dentro de **Fin vigente**, no una hora de inicio real ni el orden en una fecha propuesta.

Muestra **Hora propuesta** en una columna aparte junto a **Fin propuesto**. Usa el orden de asignación del plan de fechas para asignar posiciones a los vestidos dentro de cada viernes. Para accesorios vinculados, pasa `dress_key` al cálculo de horas y respeta las posiciones protegidas; no asignes sus posiciones copiando el orden de filas del Excel. Si falta una fecha u hora propuesta por conflicto de vínculo o cupo, deja la celda vacía, indica el motivo y marca el conjunto **Por revisar** antes de aplicar. La hora propuesta no se aplica a Monday.

Ordena el plan base por **Fin propuesto** ascendente y, dentro de la misma fecha, por **Hora propuesta** ascendente. Deja los pedidos sin fin propuesto al final del plan y los que no tienen hora propuesta al final de su fecha. Conserva el orden de origen si las dos claves empatan. **Fin vigente** y **Hora vigente** se mantienen para comparar.

Comprueba que el archivo tenga una hoja, que cada pedido del resultado aparezca una vez en el plan base, que el orden siga la fecha y hora propuestas y que el cupo y las alternativas coincidan con lo calculado. Entrega el enlace al Excel. Si la entrada no permite verificar el cupo, informa qué falta en vez de presentar un plan completo.
