# Guardiola Business Ops

Skills de IA para las operaciones de Guardiola Bridal: conciliar facturas de proveedores, procesar pedidos mayoristas y planear la producción del taller. Cada skill tiene un resultado concreto; los orquestadores conectan varias etapas cuando necesitas el flujo completo.

## ¿Por dónde empiezo?

| Área | Skill de entrada | Qué obtienes |
| --- | --- | --- |
| Compras | [Actualizar factura de Bridal Fabrics](skills/purchases/update-bridal-fabrics-invoice/SKILL.md) | Una factura actualizada a partir del pedido, con totales conciliados y vista previa HTML. Incluye su propia plantilla. |
| Ventas mayoristas | [Procesar orden wholesale](skills/wholesale/procesar-orden-wholesale/SKILL.md) | Una orden verificada, facturada y registrada en Monday, con un borrador de confirmación en Gmail que queda sin enviar. |
| Taller | [Programar producción de vestidos](skills/workshop/programar-produccion-vestidos/SKILL.md) | Una propuesta de fechas y horas para revisar en Excel. El plan solo se aplica en Monday con autorización. |

## Una etapa o el flujo completo

**Wholesale:** [Verificar el pedido](skills/wholesale/verificar-orden-wholesale/SKILL.md) → [Preparar la factura](skills/wholesale/facturar-orden-wholesale/SKILL.md) → [Registrar en Monday](skills/wholesale/registrar-orden-wholesale-monday/SKILL.md) → [Preparar el borrador](skills/wholesale/preparar-borrador-wholesale/SKILL.md). El orquestador pide autorización antes de avanzar a la siguiente etapa.

**Taller:** [Reunir pedidos](skills/workshop/reunir-pedidos-produccion/SKILL.md) → [Calcular el plan](skills/workshop/calcular-plan-produccion/SKILL.md) → [Aplicar el plan aprobado](skills/workshop/aplicar-plan-produccion/SKILL.md). El cálculo no modifica Monday; la última etapa verifica las fechas y horas antes de marcar los pedidos como «Programada».

Si solo necesitas una etapa, pide ese skill por nombre. Por ejemplo: «Usa `calcular-plan-produccion` con estos pedidos y un cupo de seis vestidos por semana. Solo quiero revisar la propuesta».

## Uso y mantenimiento

En la instalación local, `~/.agents/skills/Guardiola Business Ops` apunta a la carpeta `skills/` de este repositorio. Si lo instalas en otro equipo, conserva `skills/` completa: las plantillas, scripts y referencias se enlazan entre sí. Las etapas que trabajan en Monday o Gmail necesitan acceso a la integración correspondiente.

[Historial de cambios](CHANGELOG.md) · [Reglas de programación del taller](skills/workshop/calcular-plan-produccion/references/reglas-programacion-taller.md) · [Pendientes técnicos del cálculo](skills/workshop/calcular-plan-produccion/DEUDA-TECNICA.md)
