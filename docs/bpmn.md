# Proceso integrado de PanApp (BPMN textual)

1. **Cajero:** inicia venta y selecciona producto y cantidad.
2. **Django:** valida producto activo, cantidad positiva y existencia de receta.
3. **Django:** consulta existencias de todos los insumos requeridos.
4. **Compuerta exclusiva: ¿hay stock suficiente?**
   - **No:** cancela la operación y muestra el insumo faltante; no registra venta.
   - **Sí:** registra venta, descuenta ingredientes y registra movimientos vinculados al ID de venta.
5. **Administrador:** al cierre registra productos no vendidos como mermas.
6. **Django:** calcula costo de merma e indicadores MIS.
7. **Administrador:** consulta ventas históricas, compara escenarios DSS y decide producción del día siguiente.

Incluye responsables, decisión, excepción y efecto entre ventas e inventario.