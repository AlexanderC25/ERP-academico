# PanApp — ERP para Bakehouse y Co.

Proyecto final ERP para la propuesta **PanApp**, sistema integral de gestión de inventario, control de procesos y soporte a decisiones para una red de panaderías.

## Tecnologías
- Python y Django para la aplicación web.
- MongoDB Atlas para datos operativos mediante PyMongo.
- HTML y CSS para la interfaz.

## Alcance
- **TPS:** registro de ventas y descuento automático de ingredientes según recetas.
- **MIS:** registro de mermas e indicadores de pérdida económica y unidades desperdiciadas.
- **DSS:** comparación de escenarios de producción a partir del promedio de ventas de los últimos siete días.

## Inicio rápido
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
# Copiar .env.example a .env y configurar MONGODB_URI
python manage.py runserver
```

Abrir http://127.0.0.1:8000/. Cargar productos, insumos y recetas en MongoDB Atlas antes de registrar ventas.

## Documentación
- Alcance ampliado: `README_PANAPP.md`
- Modelo de datos: `docs/modelo_datos.md`
- Proceso: `docs/bpmn.md`

## Equipo
David Hernández · Sebastián Boada · Nicolás Centeno

La rama `panapp-django` contiene la estructura inicial de Django. Pendiente: configurar Atlas, cargar datos de prueba y validar el flujo completo.