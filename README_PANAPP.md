# PanApp — ERP para Bakehouse y Co.

Sistema propuesto para integrar ventas, inventario, mermas y planificación de producción. Desarrollado con Django y MongoDB Atlas mediante PyMongo.

## Módulos
- **TPS:** registra ventas y descuenta ingredientes según recetas. Cada movimiento de inventario conserva el ID de la venta que lo originó.
- **MIS:** registra productos desperdiciados y calcula pérdida económica (cantidad × costo unitario) y unidades desperdiciadas. En el prototipo se consideran los registros consultados; para un reporte diario se debe aplicar filtro de fecha.
- **DSS:** compara alternativa conservadora (-20%), demanda estimada según promedio de siete días y alternativa alta (+20%). El factor de demanda permite variar el supuesto.

## Instalación
1. Python 3.10 o superior.
2. Crear entorno: `python -m venv .venv`.
3. Activar entorno e instalar: `pip install -r requirements.txt`.
4. Copiar `.env.example` a `.env` y completar URI y base de MongoDB Atlas.
5. Crear colecciones: `productos`, `insumos`, `recetas`, `ventas`, `movimientos_inventario`, `mermas`.
6. Ejecutar `python manage.py runserver` y abrir http://127.0.0.1:8000/.

## Datos mínimos de ejemplo
- Producto: `{codigo: 'PAN001', nombre: 'Pan tradicional', precio: 0.25, costo_unitario: 0.10, activo: true}`.
- Insumo: `{codigo: 'HAR001', nombre: 'Harina', unidad: 'kg', stock: 30, costo_unitario: 1.20}`.
- Receta: `{producto_codigo: 'PAN001', insumo_codigo: 'HAR001', cantidad: 0.05}`.

## Equipo y evidencias
David Hernández: ventas/TPS. Sebastián Boada: mermas/MIS. Nicolás Centeno: DSS, integración y documentación. Los aportes deben quedar comprobados con commits individuales.

Ver `docs/modelo_datos.md` y `docs/bpmn.md`.

**Estado:** scaffold inicial. Requiere cargar datos de prueba, configurar Atlas y ejecutar pruebas funcionales antes de la sustentación.