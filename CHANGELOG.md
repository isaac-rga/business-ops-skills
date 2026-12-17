# Changelog

## Sin publicar

### Taller

- **Reunir pedidos para producción.** Un vínculo verificado a «N/A» en Inventario Encaje se reporta como material asignado porque el vestido no requiere encaje. Un vínculo confirmado vacío sigue indicando que no hay material asignado y uno que no se pudo leer queda sin verificar.
- **Calcular plan de producción.** Aplica un margen mínimo de siete días a las fechas nuevas o recalculadas de vestidos y accesorios. Los márgenes inferiores se marcan para aprobación. Los intercambios priorizan las opciones que cumplen el mínimo para ambos vestidos. Las fechas Programadas en viernes cerrados se conservan y se señalan para revisión.
- **Excel del plan de producción.** Muestra el Estado propuesto junto al vigente con su motivo, usando las reglas de Aplicar plan. Los intercambios se muestran en las filas afectadas como alternativas por aprobar, sin sustituir las fechas del plan base. Se conserva Material asignado y se omite la columna del vínculo a Inventario Encaje. La guía de salida se reorganizó por secciones.
- **Accesorios en el plan.** Los independientes buscan el primer viernes habilitado con cupo propio. Los vinculados comparten fecha con su vestido y su margen también se protege al adelantar muestras. Las posiciones de accesorios empiezan después del cupo de vestidos elegido para la corrida y terminan a las 23:00.
- **Prioridad de muestras.** Un vínculo verificado a «N/A» cuenta como material asignado. Una muestra que no puede adelantarse no impide evaluar las demás. Las pruebas cubren el margen mínimo, los intercambios y el último lugar disponible para accesorios sin mover fechas Programadas.
- **Aplicar plan de producción.** Vestidos en Monday es el único destino. Se verifican la fecha y la hora aprobadas antes de cambiar el estado. Los pedidos Pendientes elegibles pasan a Tentativa según la ventana de entrega y el margen, con un tope distinto para las muestras. Los Tentativos pasan a Programada cuando su fin está dentro de los próximos 30 días, el material está verificado y el margen cumple la regla o tiene una excepción aprobada. No se saltan estados en una misma corrida. Mover un pedido ya Programado sigue requiriendo aprobación específica.
- **Programar producción de vestidos.** El orquestador ya no pregunta por el destino: pasa el plan y el alcance autorizado al paso de aplicación en Monday. El Excel sigue siendo para revisión y aprobación.
