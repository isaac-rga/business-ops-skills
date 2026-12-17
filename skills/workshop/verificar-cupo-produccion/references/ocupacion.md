# Entrada de ocupación

El script recibe un archivo JSON con la ocupación ya cotejada. Usa fechas en formato `AAAA-MM-DD` y horas locales de Monterrey. Para decidir qué ocupación incluir y cómo interpretar el resultado, consulta las [Reglas de verificación de cupo](reglas-verificacion-cupo.md).

```json
{
  "as_of": "2026-12-17",
  "due": "2027-03-20",
  "dress_capacity": 6,
  "skip_fridays": ["2026-12-25", "2027-01-01"],
  "coverage_complete": true,
  "occupied": [
    {"key": "pedido-verificado", "finish": "2027-03-12", "position": 1}
  ]
}
```

- `as_of` y `due`: fecha de consulta y entrega solicitada, respectivamente.
- `dress_capacity`: cupo semanal de vestidos, como entero entre 1 y 23.
- `skip_fridays`: lista de viernes con cierre verificado; usa `[]` si no hay cierres.
- `coverage_complete`: booleano. Usa `false` si la lectura está incompleta o falta clasificar algún ocupante.
- `occupied`: lista de vestidos que ocupan lugares según la regla 02. Cada fila lleva `key` con el ID como texto, `finish` con la fecha vigente y `position` con la hora local de **Fin de prod** como entero (por ejemplo, `5` para 05:00). Con `coverage_complete: true`, una lista vacía confirma que no hay ocupantes en la ventana. La lista del ejemplo es ficticia y abreviada.
- `margin_days`: entero no negativo opcional; por defecto `7`. `include_current_week`: booleano opcional; por defecto `false`.
