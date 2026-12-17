# Aplicar el plan en Monday

## Identificar el alcance

Usa la integración de Monday para leer y escribir en el tablero [Vestidos](https://guardiola-bridal-team.monday.com/boards/3321584727). Si falta acceso al tablero mediante la integración, detén la aplicación e indica qué acceso falta. Obtén sus columnas en vivo con `get_board_info`. Resuelve **Fin de prod**, **Status de fecha**, **Entrega solicitada** y **Estado general** según sus títulos. Usa `get_board_items_page` para leer los ítems y sus grupos. Incluye solamente las fechas y los ítems del plan que se confirmaron.

Cruza **ID de elemento** primero. Cuando falte ID, exige una coincidencia única de nombre y corrobora la entrega solicitada. Para una variación de nombre, corrobora también modelo y retailer. Las filas sin coincidencia única quedan pendientes de identificación. Conserva el enlace, los valores actuales y el cambio esperado por ítem.

## Programada y revisión de movimientos

**Programada** significa que **Fin de prod** ya tiene fecha y hora verificadas en Monday. La hora representa la posición de producción dentro del día, en horario de Monterrey. Si el estado ya dice Programada pero falta fecha u hora, muestra la inconsistencia para revisión.

Para mover ítems ya **Programada**, presenta una tabla con el ítem, fecha y hora actuales, fecha y hora propuestas, motivo y margen de entrega resultante. Los cambios de hora y los retiros de fecha también cuentan como movimientos. Aplica solo los movimientos aprobados específicamente. Antes de escribir, relee los datos usados para la propuesta. Si cambiaron y afectan el resultado, deja los ítems afectados pendientes de revisión; este paso no recalcula el plan.

## Preparar el cambio mínimo

- **Aplicar el plan.** Copia **Fin propuesto** y **Hora propuesta** tal como se aprobaron, sujeto a las [transiciones de estado](#transiciones-de-estado). Deja pendientes de revisión las filas sin fecha u hora propuesta verificable y las que el plan marca como históricas, bloqueadas o pendientes. Las alternativas de intercambio solo entran si se aprobaron por separado.
- **Solo fechas o solo horas.** Escribe el valor aprobado y conserva el otro componente local y el estado. Para cambiar solo horas, comprueba que la fecha vigente coincide con el plan y usa sus posiciones aprobadas sin reordenar por entrega solicitada ni por la posición visual de las filas. Si falta una posición aprobada, deja el ítem pendiente. Retira una fecha únicamente cuando el borrado y cualquier cambio de estado estén autorizados explícitamente.
- **Solo estado.** Escribe solo **Status de fecha** en el alcance aprobado. Para marcar **Programada**, comprueba primero que **Fin de prod** ya tiene fecha y hora verificadas.

### Transiciones de estado

Usa la fecha de referencia de la revisión en Monterrey y el **Status de fecha** vigente al inicio. Los límites incluyen ambos extremos. El **margen propuesto** es la entrega solicitada menos el fin propuesto, en días calendario. Aplica como máximo una transición por pedido en cada corrida.

| Estado vigente | Estado propuesto al aplicar el plan completo |
|---|---|
| **Pendiente** | Pasa a **Tentativa** si la **Entrega solicitada** cae entre hoy y 20 semanas desde hoy, y el **Margen propuesto** es de 7 a 30 días. Las **muestras** no tienen el tope de 30 días, pero requieren al menos 7 días de margen y material asignado verificado. Si no cumple, conserva **Pendiente** sin escribir la fecha ni la hora propuestas. |
| **Tentativa** | Pasa a **Programada** si **Fin propuesto** cae entre hoy y 30 días desde hoy, tiene material asignado verificado y el margen es de al menos 7 días (salvo excepción de margen aprobada). Si no cumple, conserva **Tentativa** e indica el motivo. No requiere una confirmación adicional del Taller. |
| **Programada** | Conserva el estado. Cambiar su fecha u hora sigue requiriendo aprobación específica. |

Verifica el material con el vínculo a **Inventario Encaje** según [Reunir pedidos para producción](../../reunir-pedidos-produccion/SKILL.md#1-lee-el-bloque). Una referencia válida a «N/A» cuenta como material asignado; un vínculo vacío o no verificado no cuenta. No infieras material asignado para un pedido sin evidencia.

Antes de escribir, coteja el estado vigente, las fechas y el material que sustentan el **Estado propuesto**. Si la comprobación ya no coincide con la propuesta aprobada, deja la fila **Por revisar**, sin sustituir el estado por otro. Si el estado vigente no se puede verificar, no lo cambies.

## Escribir y comprobar

Para la columna de fecha, Monday acepta `{"date":"YYYY-MM-DD"}` y `{"date":"YYYY-MM-DD","time":"HH:MM:SS"}`. La hora enviada es UTC. Para ordenar por horas locales, convierte con `America/Monterrey` usando la fecha de cada ítem y conserva el día local. Para conservar una hora existente, lee el valor UTC original con `DateValue.value`. Verifica fecha y hora locales con `DateValue.date` y `DateValue.time` o con la lectura que devuelva ambas en Monday. Usa `null` para retirar una fecha cuando esté incluido en el alcance. [Referencia de la columna de fecha](https://developer.monday.com/api-reference/reference/date)

Usa `update_items` con los lotes admitidos por el conector. Al aplicar el plan, escribe primero **Fin de prod** si difiere y vuelve a leerlo por ID. Solo si la fecha y la hora locales coinciden con las aprobadas, escribe el **Estado propuesto** autorizado si difiere del vigente. Si ya coincidían ambos valores, puedes verificar y escribir el estado sin reescribir **Fin de prod**. Si falla la comprobación, deja el estado intacto y reporta la fila como pendiente.

Para el primer grupo con horas, comprueba que los valores y el orden ascendente coincidan antes de continuar. Al terminar, relee todo el alcance y verifica también el estado final de cada fila. Ante un fallo parcial, vuelve a leer los afectados y reintenta una vez solo las diferencias recuperables que sigan autorizadas. Reporta las pendientes, con sus enlaces cuando estén disponibles. Comprueba el orden por lectura; cambia la vista únicamente si el usuario también lo solicita.
