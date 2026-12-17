# Entradas y salidas del cálculo

`scripts/plan.py` lee un archivo JSON y escribe JSON en la salida estándar. Usa fechas calendario ISO (`AAAA-MM-DD`) y horas de Monterrey. Conserva los datos originales y las referencias necesarios para cotejar cada resultado.

Cada ítem requiere `key` único, `due` con la entrega solicitada y `kind` con `vestido` o `accesorio`. `key` puede ser el ID de Monday o, si aún no existe, una clave estable con el nombre verificado. Conserva las filas en su orden de origen. Si hay ID numérico de Monday, añade `item_id` como texto para el desempate del cálculo de fechas.

## Fechas

```json
{
  "as_of": "2027-01-06",
  "include_current_week": false,
  "skip_fridays": [],
  "dress_capacity": 6,
  "reserved_dresses": [
    {"key": "104", "finish": "2027-01-15"}
  ],
  "items": [
    {"key": "101", "item_id": "101", "due": "2027-02-05", "kind": "vestido",
     "retailer": "Love & Lace", "lace_assigned": true},
    {"key": "Mangas de muestra", "due": "2027-02-12", "kind": "accesorio"}
  ]
}
```

`dress_capacity` es obligatorio en ambos modos y contiene el cupo elegido para esta ejecución. En fechas, `as_of` es hoy en Monterrey. `include_current_week` es un booleano opcional y por defecto es `false`: el cálculo comienza el viernes de la semana siguiente (semanas de lunes a domingo). Si es `true`, admite el viernes de la semana actual si aún no pasó. `first_friday` permite posponer ese inicio a un viernes posterior; `skip_fridays` contiene los viernes de cierres confirmados.

**Entrada.** Pasa en `items` solo los pedidos del alcance de entrega, con `finish`, `date_status` y `current_time` vigentes cuando existan. Usa `Programada` y `Tentativa` según Status de fecha; no deduzcas el estado por la mera presencia de una fecha. Los vestidos ya programados, fuera de `items` pero que ocupan un viernes, van en `reserved_dresses` con su clave y fecha, sin duplicar los IDs de `items`. Este conjunto es obligatorio y debe estar verificado: confirma que Reunir o la entrada del usuario cubra también el cupo fuera del rango de entregas. No rellenes con una lista vacía si falta esa verificación.

Para un vestido, usa `retailer` con la etiqueta de Retailer o `null` si falta; y `lace_assigned` con `true`, `false` o `null` según Reunir. Conserva `lace_refs` con los campos `id` y `name` del vínculo: el cálculo reconoce «N/A» con ID como material asignado aunque una lectura anterior lo haya marcado sin verificar. Pasa `lace_blocked: true` solo para un bloqueo confirmado. Si falta o no se puede interpretar el fin futuro de un vestido Programado, acláralo antes de calcular el cupo. Si falta la hora, el cálculo informa la inconsistencia.

Para un accesorio vinculado, pasa `dress_key` con la `key` del vestido del mismo plan, a partir de un vínculo confirmado por ID. Si es vinculado pero el vínculo no se pudo verificar, pasa `dress_key: null`; omite el campo para un accesorio independiente. Los conflictos se devuelven en `issues`; un accesorio sin fecha viable queda con `finish: null` y el vestido conserva su fecha.

Si el usuario solicita priorizar muestras, pasa `sample_priority` como lista ordenada de etiquetas verificadas de Retailer en Monday y conserva `model` con las etiquetas originales de Vestido, incluida `SAMPLE`. Sin esa lista el cálculo no añade prioridad por muestras. `sample_priority_review` devuelve el rango de prioridad y la fecha y margen antes y después para cada muestra elegible.

**Salida.** `assignments` contiene la fecha y hora vigentes, la fecha base (o ninguna si está bloqueado), ambos márgenes, el retailer, la alerta y el motivo. `issues` lista las excepciones y `groups` detalla el cupo por viernes. `swap_options` compara la fecha y el margen de ambos vestidos antes y después de cada alternativa, sin modificar `assignments`. Consulta las [Reglas de programación del Taller](reglas-programacion-taller.md) para interpretar prioridades, alertas e intercambios.

`requires_margin_approval: true` identifica una asignación nueva o recalculada que no llega al [margen mínimo](reglas-programacion-taller.md#06-proteger-el-margen-de-entrega). La fecha se muestra para revisión, pero requiere aprobación específica antes de aplicar. En una fecha conservada, `margin_alert` sigue señalando el riesgo sin proponer un movimiento. Los intercambios siempre requieren revisión, incluso si cumplen el margen.

## Horas

```json
{
  "dress_capacity": 6,
  "items": [
    {"key": "101", "due": "2027-02-05", "kind": "vestido", "finish": "2027-01-08"},
    {"key": "102", "due": "2027-02-12", "kind": "vestido", "finish": "2027-01-08", "position": 1}
  ]
}
```

Cada fila requiere `finish` vigente. `position` es opcional y reserva una hora local en el grupo, por ejemplo `1` para las 01:00. El script valida que la posición corresponda a un lugar real de su tipo y que sea única dentro de esa fecha. La salida `assignments` contiene `key`, `finish` y `local_time`. Los vestidos reservan las primeras `dress_capacity` posiciones; las restantes, desde `dress_capacity + 1` hasta 23 inclusive, se asignan a accesorios, uno por posición.

Incluye en el mismo día el accesorio y su vestido con la misma `dress_key` confirmada que en el plan de fechas. Pasa las posiciones protegidas o expresamente aprobadas; deja que el planificador ordene los demás accesorios vinculados por la posición de su vestido. El máximo es `23`. Si se agotan las posiciones, se devuelve `local_time: null` y una incidencia por revisar; una posición explícita mayor que 23 también queda sin hora.
