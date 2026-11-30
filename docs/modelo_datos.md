# Modelo de datos MongoDB

Colecciones y campos principales:

- **productos**: codigo, nombre, precio, costo_unitario, activo.
- **insumos**: codigo, nombre, unidad, stock, costo_unitario.
- **recetas**: producto_codigo, insumo_codigo, cantidad por unidad de producto.
- **ventas**: _id, producto_codigo, producto, cantidad, precio_unitario, total, fecha.
- **movimientos_inventario**: _id, venta_id, insumo_codigo, cantidad, tipo, fecha.
- **mermas**: producto_codigo, producto, cantidad, costo_unitario, costo_total, motivo, fecha.

**Trazabilidad:** el identificador de la venta se guarda en cada movimiento de inventario. El código de producto conecta ventas, recetas y mermas; DSS agrupa ventas históricas por código de producto.