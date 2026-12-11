# Deuda técnica de Taller

## Pendiente — Buscar fechas para accesorios independientes

Para un accesorio confirmado como independiente, el planificador todavía empieza a buscar fecha desde el viernes alcanzado por la fila de vestidos. Esto puede dejar huecos de accesorios sin usar y generar atrasos evitables.

**Criterio de resolución:** un accesorio independiente usa el primer viernes habilitado con cupo de accesorios, aunque la fila de vestidos ya haya avanzado. Se mantienen los cierres, las fechas Programadas y las asignaciones de vestidos.

## Pendiente — Entregar a Calcular el vínculo entre accesorio y vestido

Calcular ya acepta `dress_key`, pero Reunir todavía no entrega ese vínculo. No se ha definido qué dato de Monday permitirá comprobarlo.

**Criterio de resolución:** acordar la fuente y pasar el ID confirmado del vestido como `dress_key`. Si sabemos que el accesorio va con un vestido pero no podemos confirmar cuál, pasar `dress_key: null` para revisión. Omitir el campo solo si el accesorio es independiente; no inferir el vínculo por el nombre.

## Pendiente — Regla 04: entregar reservas fuera del rango

El planificador cuenta las reservas que recibe en `reserved_dresses`, pero Reunir pedidos no define su entrega como parte del traspaso a Calcular.

**Criterio de resolución:** entregar por separado los vestidos Programados que ocupan cupo aunque su entrega quede fuera del rango, por ID y fecha de fin, sin duplicarlos en `items`. Una lista vacía debe indicar que se verificó que no hay reservas; si no se pudo verificar el cupo, reportarlo como pendiente.
