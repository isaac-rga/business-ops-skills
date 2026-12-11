---
name: registrar-orden-wholesale-monday
description: Registra una orden wholesale de Guardiola Bridal y sus productos en Monday a partir de la factura revisada.
---

# Registrar la orden y sus productos en Monday

Parte de la factura preparada para la tienda. Busca la orden por número de factura y revisa sus productos vinculados. Completa los registros existentes y crea únicamente los que falten.

1. Crea la orden en el grupo **Incoming** del tablero de la tienda. Usa exactamente el nombre de la factura y confirma que ese consecutivo siga disponible. Completa estas columnas.

   | Columna | Valor |
   |---|---|
   | **Invoice** | PDF de la factura |
   | **Order Status** | **Pendiente** |
   | **Deposit Amount**, **Final Amount**, **Total** | **DEPOSIT**, **FINAL** y **TOTAL VALUE** de la factura, respectivamente |
   | **Delivery Date** | Fecha de entrega de la factura |
   | **Wedding Date** | Fecha de boda proporcionada en el correo |

2. Crea un registro por producto de la orden en **Entrantes** del tablero **Vestidos**. Toma como base el nombre de la novia tal como aparece en el correo o en la orden de compra de la tienda. Si la tienda no proporcionó el nombre de la novia, usa la referencia que compartió para esa orden. Si faltan ambos datos, pide la referencia antes de crear los ítems. Para un vestido, usa únicamente esa base como nombre del ítem. Para un accesorio, usa el formato «base – nombre del accesorio». Omite las tallas del nombre en ambos casos.

   - Vestido: `Xenia Cadenas`
   - Accesorio: `Xenia Cadenas – Mangas Joan`

   Asigna la tienda en **Retailer**. En la columna **Vestido**, selecciona el modelo del vestido. Si el vestido pertenece a una orden de muestras, selecciona ambos valores en esa columna: el modelo y **SAMPLE**. Para un accesorio, selecciona **Accesorio**. Vincula cada registro a la orden mediante **Link to Vestido**. Las líneas de servicios y recargos se quedan en la factura.

**Cierre.** Verifica en Monday el grupo, el nombre, el PDF, el estado, los importes y las fechas. Comprueba que cada producto tenga un registro en **Entrantes** con el nombre cotejado contra el correo o la orden de compra, los campos correctos y el vínculo a la orden.
