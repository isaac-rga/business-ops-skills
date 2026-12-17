# Reglas de verificación de cupo

Esta consulta estima si un vestido potencial cabe en el plan vigente. No crea ni reserva pedidos, no modifica Monday ni confirma la entrega.

## Confirmar un hueco sin mover pedidos

| Regla | Qué comprobar |
|---|---|
| **01. Delimitar la ventana** | Aplica el [arranque y los cierres del Taller](../../calcular-plan-produccion/references/reglas-programacion-taller.md#01-elegir-el-primer-viernes): empieza el viernes de la semana siguiente, salvo que se pida incluir el de esta semana y no haya pasado. La ventana termina en la entrega solicitada menos el [margen de la regla 06](../../calcular-plan-produccion/references/reglas-programacion-taller.md#06-proteger-el-margen-de-entrega): siete días calendario por defecto. Si se pide otro margen para simular, indícalo; no autoriza una excepción a la regla del Taller. |
| **02. Contar la ocupación vigente** | Cuenta vestidos **Programados y Tentativos** por **Fin de prod**, aunque su entrega esté fuera del rango o no se pueda leer. Los accesorios con fila propia no consumen cupo de vestidos. |
| **03. Verificar la lectura** | Si falta cotejar la ocupación, un compromiso Programado no tiene fecha verificable, o hay posiciones duplicadas o fuera del cupo, devuelve **No verificable**. Indica qué falta o qué está en conflicto; no deduzcas un lugar libre. |
| **04. Proponer un hueco** | Elige el **último viernes habilitado con cupo** y su primera posición libre. Reporta fecha tentativa, posición, margen y ocupación previa. Si el material no está verificado, aclara que el hueco de calendario no confirma que el vestido esté listo para producirse. |

**Ejemplo:** Para una entrega el sábado 20 de marzo de 2027, el viernes 12 deja ocho días de margen y el 19 deja solo uno. Busca cupo el 12 o antes; si el 12 está lleno, revisa los viernes anteriores dentro de la ventana.

## Evaluar un reacomodo si no hay hueco

| Regla | Qué comprobar |
|---|---|
| **05. Explicar por qué no cabe** | Si la ocupación está verificada pero no hay hueco, reporta **Sin cupo directo**. Indica qué viernes están llenos o qué arranque o cierre deja la ventana sin opciones. Distingue un reacomodo no evaluado de uno descartado. |
| **06. Limitar los movimientos** | Si no hay hueco directo, evalúa primero ajustes puntuales entre pedidos **Tentativos**. Si ninguno de los ajustes evaluados es viable, puedes simular mover **un pedido Programado** como alternativa. Compara la simulación con el plan vigente sin cambiar las fechas ni las horas de ningún pedido en Monday. |
| **07. Verificar la alternativa** | Antes de reportar **Requiere reacomodo**, verifica el cupo y las posiciones de origen y destino, aunque el destino quede fuera de la ventana del pedido nuevo. Confirma que el pedido nuevo, los desplazados y sus accesorios vinculados conserven el [margen mínimo de siete días](../../calcular-plan-produccion/references/reglas-programacion-taller.md#06-proteger-el-margen-de-entrega). Si falta verificar un dato, no presentes la alternativa como viable. Muestra las fechas, horas y márgenes antes y después, y marca el movimiento del Programado **Por aprobar**. Si no encuentras una alternativa viable, indica qué evaluaste. Un cupo adicional o un margen corto son excepciones para decidir, no disponibilidad confirmada. |

El script solo verifica el hueco directo. La evaluación de reacomodos se hace aparte y no aplica cambios.
