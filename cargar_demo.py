import os
from datetime import datetime, timezone
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()
from panaderia.mongo import get_database, mongo_mode

def main():
    if mongo_mode() != 'local':
        raise SystemExit('La carga demo solo esta permitida en modo local.')
    db = get_database()
    if any(db[n].find_one() for n in ('insumos','productos','recetas','ventas','mermas','movimientos_inventario')):
        print('La base contiene datos. No se modificara nada.')
        return
    now = datetime.now(timezone.utc)
    for code, name, unit, stock, cost in [
        ('INS-001','Harina','kg',60,1.2),('INS-002','Azúcar','kg',30,1.1),
        ('INS-003','Huevos','unidad',200,.15),('INS-004','Mantequilla','kg',15,4.5),
        ('INS-005','Levadura','kg',5,6)]:
        db.insumos.update_one({'codigo':code},{'$setOnInsert':dict(nombre=name,unidad=unit,stock=stock,costo_unitario=cost,fecha_creacion=now)},upsert=True)
    db.productos.update_one({'codigo':'PAN-001'},{'$setOnInsert':dict(nombre='Pan de mantequilla',categoria='Pan',descripcion='Producto de demostración',precio=.5,costo_unitario=.25,activo=True,fecha_creacion=now)},upsert=True)
    for code, qty in [('INS-001',.1),('INS-002',.02),('INS-004',.03),('INS-005',.005)]:
        db.recetas.update_one({'producto_codigo':'PAN-001','insumo_codigo':code},{'$setOnInsert':{'cantidad':qty}},upsert=True)
    print('Datos de demostracion cargados. Registra una venta desde PanApp.')

if __name__ == '__main__':
    main()
