# Reglas de programación del Taller

Estas reglas explican cómo se proponen las fechas de fin de producción y qué decisiones quedan en manos del Taller. La entrega solicitada es el compromiso con el cliente; el plan propone cuándo terminar la producción, no cuándo entregar.

## 01. Elegir el primer viernes

Por defecto, las nuevas fechas empiezan el viernes de la semana siguiente, según el calendario de Monterrey. En cada corrida se puede pedir que se incluya el viernes de la semana actual, siempre que no haya pasado. Se saltan los cierres confirmados.

**Ejemplo:** Si calculas el miércoles 9 de diciembre de 2026, la primera opción es el viernes 18. Si indicas que se incluya la semana actual, puede empezar el viernes 11.

## 02. Conservar las fechas Programadas

La primera propuesta conserva la fecha y la hora de los vestidos Programados y cuenta su lugar en el cupo. Si un viernes está lleno, se busca el siguiente con espacio. Si ya hay más vestidos que lugares, se señala el exceso, sin moverlos ni agregar más en la primera propuesta.

Si una fecha Programada vigente cae en un viernes cerrado, conserva el compromiso y señálalo por ID para revisión, incluidas las reservas fuera del rango. El cierre sigue sin admitir nuevas asignaciones.

**Ejemplo:** Si caben seis vestidos y ya hay siete Programados para el viernes, el reporte muestra un vestido por encima del cupo y no agrega un octavo.

## 03. Recalcular las fechas Tentativas y conservar las pasadas

Una fecha Tentativa futura no aparta un lugar: el vestido vuelve a competir por cupo. Si cambia, se muestran la fecha anterior, la propuesta y la diferencia en el margen. Si la fecha ya pasó y el vestido sigue sin entregarse, se conserva y se señala para revisión; no se le asigna un lugar nuevo ni se da por terminado.

**Ejemplo:** En una corrida que incluye el viernes 11, un vestido Tentativo para ese día puede pasar al 18 si ya no cabe. Si su fecha de producción fue el 4 y ya pasó, se queda con el 4 y aparece en las excepciones.

## 04. Contar el cupo fuera del rango de entregas

El rango de entrega solicitada decide a qué pedidos se les propone fecha. Un vestido Programado ocupa su lugar en producción aunque su entrega esté fuera del rango. Si no se puede verificar qué lugares están ocupados, no se presume que estén libres.

**Ejemplo:** Al planear entregas hasta mayo, un vestido que se entrega en junio y ya está Programado para un viernes de mayo cuenta para el cupo de ese viernes. No se le propone otra fecha en esa corrida.

## 05. Priorizar por entrega, encaje y tienda

Entre los vestidos que se pueden producir:

1. Va primero el que tenga la entrega solicitada más cercana.
2. Si empatan, va primero el que tenga encaje asignado.
3. Si siguen empatados, va primero **Love & Lace**, después las demás tiendas y al final **Guardiola**. Si todavía empatan, se conserva el desempate habitual por identificador u orden de origen.

La tienda sale de **Retailer** en Monday. Si no se puede clasificar, se señala y no se toma como otra tienda. El vínculo a **Inventario Encaje** distingue entre encaje asignado, sin asignación y sin verificar. Si se confirma que la falta de encaje impide producir, se señala el bloqueo y el riesgo de entrega, sin asignar fecha ni ocupar un lugar.

**Ejemplo:** Con la misma entrega y encaje asignado, Love & Lace va antes que otra tienda y Guardiola. Pero un Guardiola con una entrega anterior conserva la prioridad si se puede producir.

## 06. Proteger el margen de entrega

Toda nueva asignación o reprogramación de un vestido o accesorio debe dejar al menos **7 días calendario** entre el fin de producción y la entrega solicitada. El mínimo aplica aunque no se estén priorizando muestras.

Si no hay una opción que cumpla el mínimo, marca la propuesta **Por revisar**. Distingue un margen de cero días o de 1 a 6 días de un margen negativo, que indica atraso. Cualquier excepción requiere aprobación del Taller antes de aplicarse en Monday; considera si la entrega es para tienda o para Guardiola. Una fecha vigente con margen corto se señala para revisión, sin moverla automáticamente.

**Ejemplo:** Si un vestido se entrega el martes 15, terminar el viernes 11 deja cuatro días de margen. Terminar el viernes 18 implica tres días de atraso. Terminar el propio martes 15 deja un margen de cero.

## 07. Distinguir los intercambios del plan base

Si un vestido queda por debajo del margen mínimo en la primera propuesta y hay un viernes anterior lleno, se puede sugerir un intercambio con un vestido Programado del alcance. Busca primero que ambos cumplan la [regla 06](#06-proteger-el-margen-de-entrega). Si el urgente quedaría tarde y ninguna opción deja el mínimo a ambos, puede mostrarse un intercambio como excepción si mejora su margen sin dejar tarde al otro y conserva el cupo. Los vestidos fuera del rango que solo cuentan como reserva no se ofrecen para intercambio.

**Ejemplo:** Si el viernes 11 está incluido y lleno, Love & Lace podría pasar del 18 al 11 para una entrega del 15. Un Guardiola ya Programado para el 11 podría pasar al 18 si se entrega el 22: ambos quedarían con cuatro días de margen. El plan base conserva a Guardiola el 11 y propone el 18 para Love & Lace. En el Excel, ambos movimientos aparecen como una misma alternativa junto a sus pedidos, sin sustituir las fechas del plan base. El intercambio requiere aprobación explícita como excepción.

## 08. Separar el cupo de accesorios

Los accesorios que son un pedido por separado no consumen el cupo de vestidos. Su cupo se calcula cada vez a partir del cupo de vestidos elegido para esa corrida.

Si el Taller pide fechar un accesorio por su entrega solicitada en vez de emparejarlo con un vestido, busca el primer viernes habilitado con cupo de accesorios, independientemente de la fila de vestidos. Si esa fecha no cumple el [margen mínimo de la regla 06](#06-proteger-el-margen-de-entrega), señala la propuesta para revisión; no tomes el día de entrega como objetivo.

Un accesorio vinculado comparte el **Fin propuesto** de su vestido, calculado después de priorizar las muestras. Dentro de la fila de accesorios tiene posición propia: primero el accesorio del vestido que va antes ese viernes. No deduzcas el vínculo por el nombre. Si no se puede verificar, no hay cupo o el viernes no admite nuevas asignaciones, deja el accesorio **Por revisar** y señala el conjunto sin mover el vestido. Si el accesorio ya está Programada para otra fecha, conserva el compromiso y muestra el conflicto. No ofrezcas como intercambio un vestido que tenga accesorios vinculados sin evaluar el movimiento del conjunto.

Las posiciones van de **01:00 a 23:00**, con una pieza por hora. Se reservan las primeras posiciones para el cupo de vestidos elegido, aunque no se llenen todas. Los accesorios pueden ocupar todas las posiciones desde la siguiente hora hasta las **23:00**. Si se agota el espacio, deja los excedentes sin hora y por revisar; no los pases al día siguiente.

**Ejemplo:** Con cupo de 6 vestidos, los accesorios tienen 17 lugares (07:00 a 23:00). Con cupo de 8 vestidos, tienen 15 (09:00 a 23:00). Con cupo de 23 vestidos, no queda ningún lugar para accesorios.

## 09. Adelantar muestras con encaje

Cuando el Taller indique un orden de tiendas, las muestras de vestido con encaje asignado pueden pasar al frente entre los pedidos nuevos o con fecha Tentativa. Usa el orden indicado y coloca al final las tiendas con fecha de prioridad pendiente, en el orden dado. Respeta las fechas Programadas, las fechas pasadas, los cierres y el cupo separado de accesorios.

Adelanta cada muestra al primer lugar en que todos los pedidos que pasarían a una fecha posterior cumplan el [margen mínimo de la regla 06](#06-proteger-el-margen-de-entrega). Si el movimiento incumple ese margen, prueba otro lugar. Si ninguno cumple, la muestra conserva su posición. Evalúa las demás muestras aunque alguna no se pueda adelantar: una muestra ya evaluada conserva su posición, pero no impide usar un lugar anterior que no la desplace. Reordenar dentro del mismo viernes sí está permitido porque no reduce el margen. Compara la propuesta con el cálculo sin esta prioridad.

Si un pedido ya tiene margen corto o atraso en el plan base, conserva la alerta indicada en la regla 06 y no permitas que la prioridad de muestras lo empeore.

**Ejemplo:** Si adelantar una muestra de ARHA mueve a un vestido del 18 de diciembre al 8 de enero y su entrega es el 11 de enero, su margen baja de 24 a 3 días. Ese movimiento no se permite: el vestido conserva el 18 de diciembre y la muestra busca otro lugar.

---

**Para revisar una regla:** indica su número y el resultado que esperas en el ejemplo. Cambiar este texto no cambia el cálculo por sí solo: una regla nueva se incorpora al cálculo y se verifica antes de usarla. El cupo semanal y la opción de incluir la semana actual se eligen en cada corrida. La propuesta no modifica Monday.
