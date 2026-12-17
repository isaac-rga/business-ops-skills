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

2. Busca primero los registros de cada producto de la orden en todo el tablero **Vestidos**, incluidos sus vínculos a la orden. La autorización de este paso se limita a esta lista cerrada:

   - Crear en **Entrantes** únicamente el registro de producto que falte, con el nombre indicado a continuación.
   - Completar o corregir, solo si hace falta, **Retailer**, **Vestido** (incluido **SAMPLE** cuando aplique) y **Link to Vestido**, tanto en registros nuevos como existentes.

   Conserva lo que ya esté correcto. No dupliques, renombres ni muevas fichas existentes, aunque estén en otro grupo. Si no puedes determinar si una ficha corresponde al producto de la orden, pide aclaración antes de crear o modificar registros.

   Para nombrar un registro nuevo, toma como base el nombre de la novia tal como aparece en el correo o en la orden de compra de la tienda. Si la tienda no proporcionó el nombre de la novia, usa la referencia que compartió para esa orden. Si faltan ambos datos, pide la referencia antes de crear los ítems. Para un vestido, usa únicamente esa base como nombre del ítem. Para un accesorio, usa el formato «base – nombre del accesorio». Omite las tallas del nombre en ambos casos.

   - Vestido: `Xenia Cadenas`
   - Accesorio: `Xenia Cadenas – Mangas Joan`

   Asigna la tienda en **Retailer**. En la columna **Vestido**, selecciona el modelo del vestido. Si el vestido pertenece a una orden de muestras, selecciona ambos valores en esa columna: el modelo y **SAMPLE**. Para un accesorio, selecciona **Accesorio**. Vincula cada registro a la orden mediante **Link to Vestido**. Las líneas de servicios y recargos se quedan en la factura.

   Sin autorización aparte, no publiques ni edites actualizaciones o respuestas, no adjuntes archivos al producto, no programes producción ni modifiques otros campos o estados. Los importes y el PDF de la factura de venta conservan el destino del paso 1: el registro de la orden en el tablero de la tienda.

   Si se autoriza por separado una actualización o respuesta en el producto, incluye únicamente especificaciones para el taller. Excluye todos los datos comerciales: precios e importes con o sin símbolo de moneda (también expresados en USD), descuentos, cargos y saldos. No copies la factura ni el correo completo. Revisa el texto antes de guardarlo y vuelve a leer lo guardado para comprobar que solo contenga especificaciones para el taller. Esa autorización no amplía las demás operaciones permitidas.

**Cierre.** Verifica en Monday, solo mediante lectura y sin modificar datos, el grupo, el nombre, el PDF, el estado, los importes y las fechas de la orden. Comprueba que cada producto tenga un único registro identificado, que los nuevos estén en **Entrantes** con el nombre cotejado contra el correo o la orden de compra, y que todos tengan **Retailer**, **Vestido** y **Link to Vestido** correctos. Conserva el grupo y el nombre de las fichas existentes. Informa cualquier discrepancia pendiente; la verificación no autoriza correcciones adicionales.
