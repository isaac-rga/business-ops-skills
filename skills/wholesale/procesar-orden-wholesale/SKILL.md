---
name: procesar-orden-wholesale
description: Coordina el procesamiento de una orden wholesale de Guardiola Bridal cuando Isaac inicia o retoma el flujo por etapas.
---

# Procesar una orden wholesale

Aplica las [reglas de autorización y reanudación](references/etapas.md). Para una orden nueva, comienza por la verificación. Para una orden en curso, identifica la etapa pendiente y su autorización. Abre únicamente el skill correspondiente a esa etapa. Al recibir su resultado, comprueba su criterio de cierre y que los datos y documentos correspondan a la misma orden. Aplica la pausa de autorización antes de abrir el siguiente skill. Si el resultado es parcial, conserva los pendientes según las reglas de reanudación. Termina al verificar el borrador guardado sin enviar.

1. [Verificar la orden](../verificar-orden-wholesale/SKILL.md)
2. [Preparar la Commercial Invoice](../facturar-orden-wholesale/SKILL.md)
3. [Registrar la orden y sus productos en Monday](../registrar-orden-wholesale-monday/SKILL.md)
4. [Guardar el borrador de confirmación](../preparar-borrador-wholesale/SKILL.md)
