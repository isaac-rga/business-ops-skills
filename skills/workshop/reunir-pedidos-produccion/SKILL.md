---
name: reunir-pedidos-produccion
description: Reúne y valida, mediante la integración de Monday, los pedidos de Entrantes y En producción del tablero Vestidos para preparar o auditar el plan del Taller de Guardiola Bridal, sin asignar fechas.
---

# Reunir pedidos para producción

## 1. Lee el bloque

Recibe `fecha_inicio` y `fecha_fin` del orquestador como fechas calendario para filtrar **Entrega solicitada**. Si ejecutas este skill por separado, usa las fechas que indicó el usuario o pide las que falten. Valida que ambas sean fechas reales, normalízalas a AAAA-MM-DD y comprueba que inicio sea menor o igual que fin. Ante un rango faltante, inválido o ambiguo, detente antes de leer Monday y pide aclaración. Ambos extremos son inclusivos; el rango no se aplica a **Fin de prod**.

Usa exclusivamente el conector de Monday para leer el tablero Vestidos (ID `3321584727`). Si la integración no está disponible o no tiene acceso al tablero, detén la recopilación e indica qué acceso falta. No abras la interfaz web ni uses una exportación como sustituto.

Consulta los grupos y los nombres de columna vigentes con `get_board_info`; después usa `get_board_items_page` y su cursor para recorrer todas las páginas del alcance. Incluye únicamente los grupos **Entrantes** y **En producción**, no etiquetas de una columna de estado. Si el usuario señala un bloque más estrecho, aplica también ese límite. Pide únicamente estas seis columnas:

- **Vestido:** conserva el modelo o etiqueta registrada.
- **Fin de prod:** conserva la fecha y hora vigentes, si existen.
- **Entrega solicitada:** usa la fecha de la columna espejo. Repeticiones del mismo día cuentan como una sola fecha; si no hay una fecha válida única, deja el ítem pendiente en vez de sustituirla por otra.
- **Status de fecha:** conserva el valor de esta columna, sin confundirlo con el grupo.
- **Retailer:** es la columna Retail del tablero Vestidos. Conserva la etiqueta que devuelve Monday; si está vacía o no se pudo leer, indícalo sin inferir la tienda a partir del nombre del pedido.
- **link to Inventario Encaje:** conserva las referencias vinculadas que devuelve el campo, sin consultar el tablero de inventario. Para un vestido, una referencia válida indica material asignado, incluida una referencia con ID a «N/A» (no requiere encaje). Un vínculo confirmado vacío indica que no hay material asignado; si no se pudo leer o verificar, la asignación queda sin verificar. Este dato no prueba por sí solo que el vestido esté bloqueado.

Usa el grupo solo para seleccionar filas, no como columna de salida. Conserva el ID y el campo nativo `name` del ítem de Monday. Ese nombre se presenta como **Nombre de la novia**: cópialo tal como viene, sin sustituirlo por el modelo de Vestido ni pedir una columna adicional. Registra la fuente, el alcance y el momento de la lectura. Si la consulta queda incompleta, indícalo.

## 2. Determina quién entra

- Dentro de esos dos grupos, excluye los ítems con **Entrega solicitada** verificable anterior a `fecha_inicio` o posterior a `fecha_fin`; anota «fuera del rango de entrega». Separa también los compromisos excluidos por el usuario, los ítems ya confirmados como entregados y las fechas anteriores al arranque de producción cuando ese límite aparte esté definido. No leas **Estado general** para inferir exclusiones.
- Cuenta las muestras de vestido y los vestidos con accesorios incluidos como `vestido`. Clasifica los accesorios que tienen su propia fila como `accesorio`. Si el nombre y **Vestido** no bastan para distinguirlos, deja el ítem pendiente de confirmación.
- Usa el ID como clave estable cuando exista. Para un ítem nuevo sin ID, corrobora nombre y entrega solicitada antes de darlo por identificado. Conserva el orden de origen. Separa los duplicados o coincidencias ambiguas y los ítems sin entrega o clasificación verificable; indica qué se necesita para resolverlos. Si **Status de fecha** dice Programada pero falta fecha u hora, señala la inconsistencia; no la corrijas en la fuente.

## 3. Verifica la cobertura por ID

Haz una segunda lectura independiente por el conector de Monday, sin el filtro de grupos ni el del bloque, para enumerar todos los ítems no archivados de **Vestidos**. Recorre todas las páginas y usa solo el ID y el grupo para el cruce inicial, sin pedir columnas de negocio. Distingue el archivado de un ítem en Monday del grupo llamado **Archivados**: pertenecer a ese grupo no prueba que el ítem esté archivado.

Compara en ambos sentidos los IDs de la segunda lectura y los de la primera clasificación. Conserva una sola clasificación por ID:

- **Incluido:** cumple las reglas y figura una vez en la lista de elegibles.
- **Excluido:** está fuera de los grupos, del rango de entrega o del bloque autorizado, o tiene una exclusión confirmada. Anota el motivo.
- **Pendiente:** pertenece a un grupo elegible y no hay una exclusión confirmada, pero falta un dato para decidir, incluida una fecha de entrega que no se pudo verificar. Anota cuál.

Para un ID dentro del alcance que falte en la primera lectura, o para una discrepancia entre lecturas, vuelve a consultar ese ítem por ID. Pide las columnas de la sección 1 que hagan falta para decidir. Si confirmas que era elegible y se omitió, incorpóralo, anota que se recuperó una omisión y vuelve a cotejar ambos conjuntos. Si un ítem cambió de grupo o se archivó entre lecturas, clasifícalo según el estado confirmado, no como omisión. Si no se puede comprobar el cambio o la pertenencia, déjalo **no verificado**.

**Cobertura completa:** ambas lecturas terminaron, cada ID del universo de control tiene una única clasificación explicada y no quedan omisiones, duplicados ni diferencias por verificar. Un pendiente con motivo conocido no equivale a un ID sin verificar. Si falta una página, el conector no permite verificar el universo no archivado o persiste alguna diferencia, marca la entrega como **parcial**.

## 4. Entrega el inventario

Encabeza el resultado con el rango de entrega solicitado. Entrega por ítem las columnas de la sección 1, con el ID y `name` del ítem, incluidos los pendientes. Para el planificador, devuelve los elegibles en `items` con `key`, `name`, `due` en formato AAAA-MM-DD, `kind` y, si existe, `item_id` numérico de Monday como texto. Conserva el nombre al cotejar por clave con la propuesta para que el Excel muestre **Nombre de la novia** junto al ID. Si el nombre no se puede verificar, señálalo sin inventarlo. En cada vestido elegible, incluye `retailer` con la etiqueta de Retailer (o `null` si no hay una etiqueta verificable) y `lace_assigned` con `true`, `false` o `null` según el vínculo a Inventario Encaje. Señala los datos que no se pudieron verificar. Si se prepara la entrada para ordenar por horas, incluye `finish` con la fecha vigente y separa los ítems que no la tienen. Esa entrada se deriva de la lectura, no añade columnas al tablero. Reporta si la cobertura es completa o parcial; incluye el total de IDs cotejados, los incluidos, excluidos y pendientes, las omisiones recuperadas y los IDs no verificados. Explica las excepciones y agrupa por motivo las exclusiones del mismo tipo.

**Cierre:** la entrega incluye el resultado del cotejo y los elegibles tienen claves únicas y campos suficientes para el cálculo solicitado. No pases una entrega parcial al cálculo como si fuera completa. La entrega es de solo lectura: no pide cupo, no asigna fechas ni horas y no escribe en el tablero.
