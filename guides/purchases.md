# Guía de uso de los skills de Compras

Escribe `$nombre-del-skill` y comparte los documentos o datos del pedido. La firma que sigue es una referencia de parámetros, no un comando.

## Actualizar factura de Bridal Fabrics

`update-bridal-fabrics-invoice(operacion, fuentes, referencia_opcional, correcciones_opcionales)`

- **Pasa:** qué necesitas hacer (**crear una copia local**, **corregir** o **revisar sin editar**) y las fuentes del pedido: PDF, captura o datos confirmados. Para una corrección o revisión, identifica la copia local por archivo o número de orden.
- **Si das los datos manualmente:** incluye número de factura, fecha de emisión, partidas con piezas o rollos, yardas e importes, y lo que se pagó. Para una copia nueva, aporta también los datos del cliente si no están en los documentos. No hace falta adjuntar una factura anterior: el skill trae su propia plantilla.
- **Opcional:** indica correcciones puntuales, cómo tratar el envío o qué partidas deben marcarse como muestras. Si las fuentes no coinciden, el skill señala la diferencia antes de editar; no ajusta una cifra solo para cuadrar el total.
- **Devuelve:** una copia local MHTML, una vista previa HTML y el total conciliado. Si solo pides revisar, devuelve el desglose y las discrepancias sin modificar archivos. No altera la factura original del proveedor.

> $update-bridal-fabrics-invoice Crea la copia local de la factura de este pedido con el número y la fecha del PDF y las partidas de la captura. Si no coinciden las cantidades o los importes, señala la diferencia antes de editar. Entrégame el MHTML y la vista previa HTML.

> $update-bridal-fabrics-invoice Revisa esta copia y coteja subtotal, envío, total, pagado y saldo contra el PDF. No edites los archivos.

[Instrucciones del skill](../skills/purchases/update-bridal-fabrics-invoice/SKILL.md)
