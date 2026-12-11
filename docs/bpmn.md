# Proceso integrado de PanApp (BPMN textual)

1. **Vendedor:** inicia venta y selecciona producto y cantidad.
   
3. **Django:** valida producto activo, cantidad positiva y existencia de receta.
   
5. **Django:** consulta existencias de todos los insumos requeridos.
   
7. **Compuerta exclusiva: ¿hay stock suficiente?**
   - **No:** cancela la operación y muestra el insumo faltante; no registra venta.
   - **Sí:** registra venta, descuenta ingredientes y registra movimientos vinculados al ID de venta.
     
8. **Administrador:** al cierre registra productos no vendidos como mermas.
   
10. **Django:** calcula costo de merma e indicadores MIS.
    
12. **Administrador:** consulta ventas históricas, compara escenarios DSS y decide producción del día siguiente.

Incluye responsables, decisión, excepción y efecto entre ventas e inventario.
