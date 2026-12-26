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

2. Busca cada producto en todo el tablero **Vestidos**. Lista cerrada de operaciones:

   - Crear solo fichas faltantes en **Entrantes**, con el nombre indicado abajo.
   - Completar o corregir solo **Retailer**, **Vestido** y **Link to Vestido** cuando haga falta.
   - Registrar en **Actualizaciones** las referencias visuales que la tienda compartió para ese producto, con una breve descripción y las imágenes correspondientes adjuntas a la actualización.

   Conserva datos correctos, nombres y grupos existentes; no dupliques fichas. Ante coincidencias dudosas, pide aclaración antes de escribir.

   Para nombrar un registro nuevo, toma como base el nombre de la novia tal como aparece en el correo o en la orden de compra de la tienda. Si la tienda no proporcionó el nombre de la novia, usa la referencia que compartió para esa orden. Si faltan ambos datos, pide la referencia antes de crear los ítems. Para un vestido, usa únicamente esa base como nombre del ítem. Para un accesorio, usa el formato «base – nombre del accesorio». Omite las tallas del nombre en ambos casos.

   - Vestido: `Xenia Cadenas`
   - Accesorio: `Xenia Cadenas – Mangas Joan`

   Asigna la tienda en **Retailer**. En la columna **Vestido**, selecciona el modelo del vestido. Si el vestido pertenece a una orden de muestras, selecciona ambos valores en esa columna: el modelo y **SAMPLE**. Para un accesorio, selecciona **Accesorio**. Vincula cada registro a la orden mediante **Link to Vestido**. Las líneas de servicios y recargos se quedan en la factura.

   Para las referencias visuales, revisa el correo, la orden de compra y sus adjuntos (por ejemplo, fotos de la novia con el vestido o referencias de modificaciones). Asocia cada imagen al producto correcto y describe únicamente lo que la tienda indicó, distinguiendo una referencia visual de una modificación confirmada. Comprueba las actualizaciones existentes para no duplicarlas. Si no puedes identificar el producto, interpretar la referencia con certeza o adjuntar la imagen, informa la discrepancia y pide aclaración; no inventes ni des por completada esa referencia. Verifica que las imágenes queden adjuntas a la actualización correcta.

   Requieren autorización aparte: publicar o editar otras actualizaciones o respuestas, adjuntar otros archivos al producto, programar producción y modificar otros campos o estados. Los importes y el PDF permanecen en la orden de la tienda (paso 1).

   Toda actualización o respuesta, incluidas las referencias visuales, solo contiene especificaciones para el taller, sin datos comerciales: precios e importes con o sin símbolo (incluidos USD), descuentos, cargos o saldos. Revisa antes de guardar y comprueba después leyendo lo guardado.

**Cierre.** Verifica solo mediante lectura el grupo, nombre, PDF, estado, importes y fechas de la orden; un registro por producto con los tres campos correctos; y el grupo **Entrantes** y el nombre cotejado con el correo o PO para las fichas nuevas; y las referencias visuales aplicables, con la descripción y las imágenes adjuntas correctas, sin datos comerciales. Informa discrepancias sin modificar datos.
