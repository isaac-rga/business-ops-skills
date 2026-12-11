---
name: facturar-orden-wholesale
description: Prepara o retoma la Commercial Invoice y su PDF para una orden wholesale de Guardiola Bridal.
---

# Preparar la Commercial Invoice

Parte de los datos confirmados de la orden. Busca primero su factura en Drive. Si ya existe, actualiza esa copia y conserva su número; asigna un consecutivo y copia la plantilla únicamente para una factura nueva.

1. Consulta la última orden en el tablero de la tienda en Monday y verifica que el siguiente consecutivo esté libre. Respeta el formato `GUB-ABTX-###-NLASTNAME`. `GUB` identifica Guardiola Bridal, `ABTX` es un ejemplo de código de tienda (Anna Be TX), `###` es el consecutivo de esa tienda con tres dígitos y `NLASTNAME` es la inicial del nombre de la novia seguida de su primer apellido. Si el tablero y la tienda no coinciden con claridad, resuelve la identificación antes de asignar el número.
2. Crea una copia de la [plantilla Commercial Invoice](https://docs.google.com/document/d/1cCtgvhr7IplkPJHgiEL80cqjYnk3GlmGgMGhB27L29w/edit). Usa el número completo como nombre de la copia y en **INVOICE Nr**. Escribe únicamente la fecha de entrega verificada en **DELIVERY**, sin etiquetas ni notas. Si la fuente solo confirma el despacho, deja la entrega pendiente hasta aclararla. Registra la dirección de la tienda en **INVOICE TO**.
3. Llena la tabla y calcula los importes según [el estándar de la factura](../referencias/condiciones.md#llenar-y-calcular-la-factura). Si falta un precio, deja **UNIT PRICE** y **VALUE** en blanco. En el reporte de facturación identifica el producto o servicio sin cotizar y los recargos o totales que dependen de ese precio. Deja también en blanco los importes dependientes.
4. Exporta la versión revisada a PDF y abre el archivo exportado. Comprueba que **DELIVERY** contiene solo la fecha de entrega confirmada, si la hay, y revisa cada celda **PRODUCT** contra la regla de líneas del estándar. Si aparece una nota de envío, un PO o un nombre de novia en el campo equivocado, corrige la copia editable, vuelve a exportar y repite la revisión. En el reporte incluye el número de orden, el enlace a la factura, sus importes verificados y los pendientes de este paso, si los hay.

**Cierre.** La copia y el PDF corresponden a la misma orden. La fecha, la dirección, las líneas y los importes coinciden con los datos verificados, y el reporte queda sin pendientes de facturación.
