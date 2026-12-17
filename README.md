# Guardiola Business Ops

![Robotina en bata de modista coordina tres flujos: conciliar facturas de compras, procesar pedidos mayoristas y proponer fechas de producción para el taller](assets/readme-cover.webp)

[Guías de uso](#guías-de-uso) · [Compras](#compras) · [Ventas mayoristas](#ventas-mayoristas) · [Taller](#taller) · [Requisitos](#requisitos)

Skills de IA para las operaciones de Guardiola Bridal. Usa un orquestador para coordinar el flujo completo o pide un skill específico si solo necesitas una etapa.

## Guías de uso

Cada guía explica cómo llamar los skills, qué parámetros pasarles y qué resultado esperar, con ejemplos listos para copiar.

- [Taller: verificar cupo y programar producción](guides/workshop.md)
- [Compras: actualizar o revisar facturas de Bridal Fabrics](guides/purchases.md)

## Compras

[Actualizar factura de Bridal Fabrics](skills/purchases/update-bridal-fabrics-invoice/SKILL.md) concilia los datos del pedido y genera una copia local MHTML y una vista previa HTML con la plantilla incluida. También permite revisar importes sin editar la factura.

## Ventas mayoristas

[Procesar una orden wholesale](skills/wholesale/procesar-orden-wholesale/SKILL.md) coordina el pedido desde la verificación hasta el borrador de confirmación. Pide autorización para avanzar entre etapas y deja el borrador en Gmail sin enviar.

[Verificar](skills/wholesale/verificar-orden-wholesale/SKILL.md) → [Facturar](skills/wholesale/facturar-orden-wholesale/SKILL.md) → [Registrar en Monday](skills/wholesale/registrar-orden-wholesale-monday/SKILL.md) → [Preparar borrador](skills/wholesale/preparar-borrador-wholesale/SKILL.md)

## Taller

[Verificar cupo de producción](skills/workshop/verificar-cupo-produccion/SKILL.md) comprueba si un pedido potencial cabe en el calendario vigente, sin reservar ni mover pedidos en Monday.

[Programar producción de vestidos](skills/workshop/programar-produccion-vestidos/SKILL.md) prepara un Excel con fechas y horas propuestas, márgenes y estados vigentes y propuestos. Solo con autorización aplica el plan en Monday y verifica las fechas, horas y transiciones de estado.

[Reunir pedidos](skills/workshop/reunir-pedidos-produccion/SKILL.md) → [Calcular el plan](skills/workshop/calcular-plan-produccion/SKILL.md) → [Aplicar el plan aprobado](skills/workshop/aplicar-plan-produccion/SKILL.md)

## Requisitos

Conecta solo las integraciones que use el flujo que vas a ejecutar:

- **Monday:** acceso de lectura a los tableros necesarios y permiso de escritura únicamente para las operaciones autorizadas.
- **Gmail:** acceso a la cuenta correspondiente para leer hilos y guardar borradores.
- **Google Drive y Docs:** acceso a las plantillas y documentos necesarios para consultarlos, editarlos o exportarlos.

**Herramientas locales:** Python 3 para ejecutar los scripts de planificación y cupo, un lector de `.xlsx` para revisar propuestas y un navegador para abrir las vistas previas HTML. No se requiere Google Sheets.

## Uso y mantenimiento

`skills/` contiene los procedimientos, plantillas y scripts. `guides/` contiene las guías de consulta. En la instalación local, `~/.agents/skills/Guardiola Business Ops` apunta a `skills/`; conserva esta carpeta completa al instalar en otro equipo.

[Historial de cambios](CHANGELOG.md) · [Reglas de programación del taller](skills/workshop/calcular-plan-produccion/references/reglas-programacion-taller.md) · [Pendientes técnicos del cálculo](skills/workshop/calcular-plan-produccion/DEUDA-TECNICA.md)
