from datetime import datetime, timedelta, timezone
import re
from django.shortcuts import render, redirect
from django.contrib import messages
from pymongo.errors import PyMongoError
from .mongo import get_database, mongo_status


def dashboard(request):
    ok, status = mongo_status()
    context = {'mongo_ok': ok, 'mongo_status': status, 'ventas_hoy': [], 'productos': 0, 'insumos': 0}
    if ok:
        db = get_database()
        context['ventas_hoy'] = list(db.ventas.find().sort('fecha', -1).limit(5))
        context['productos'] = db.productos.count_documents({'activo': {'$ne': False}})
        context['insumos'] = db.insumos.count_documents({})
    return render(request, 'panaderia/dashboard.html', context)


def productos(request):
    db = get_database()
    busqueda = request.GET.get('q', '').strip()
    filtro = {'activo': {'$ne': False}}
    if busqueda:
        patron = re.escape(busqueda)
        filtro['$or'] = [
            {'codigo': {'$regex': patron, '$options': 'i'}},
            {'nombre': {'$regex': patron, '$options': 'i'}},
            {'categoria': {'$regex': patron, '$options': 'i'}},
        ]
    registros = list(db.productos.find(filtro).sort('nombre', 1))
    return render(request, 'panaderia/productos.html', {
        'productos': registros,
        'busqueda': busqueda,
    })


def crear_producto(request):
    if request.method != 'POST':
        return redirect('productos')
    db = get_database()
    try:
        codigo = request.POST.get('codigo', '').strip().upper()
        nombre = request.POST.get('nombre', '').strip()
        categoria = request.POST.get('categoria', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        precio = float(request.POST.get('precio', ''))
        costo_unitario = float(request.POST.get('costo_unitario') or 0)

        if not codigo or not nombre or not categoria:
            raise ValueError('Completa el código, nombre y categoría.')
        if precio < 0 or costo_unitario < 0:
            raise ValueError('El precio y el costo no pueden ser negativos.')
        if db.productos.find_one({'codigo': codigo}):
            raise ValueError('Ya existe un producto con ese código.')

        db.productos.insert_one({
            'codigo': codigo,
            'nombre': nombre,
            'categoria': categoria,
            'descripcion': descripcion,
            'precio': round(precio, 2),
            'costo_unitario': round(costo_unitario, 2),
            'activo': True,
            'fecha_creacion': datetime.now(timezone.utc),
        })
        messages.success(request, f'Producto "{nombre}" registrado correctamente.')
    except (ValueError, TypeError):
        messages.error(request, 'Revisa los datos: el precio y el costo deben ser números válidos.')
    except PyMongoError:
        messages.error(request, 'No se pudo guardar el producto. Revisa la conexión con MongoDB.')
    return redirect('productos')


def editar_producto(request, codigo):
    db = get_database()
    producto = db.productos.find_one({'codigo': codigo})
    if not producto:
        messages.error(request, 'No se encontró el producto solicitado.')
        return redirect('productos')

    if request.method == 'POST':
        try:
            nombre = request.POST.get('nombre', '').strip()
            categoria = request.POST.get('categoria', '').strip()
            descripcion = request.POST.get('descripcion', '').strip()
            precio = float(request.POST.get('precio', ''))
            costo_unitario = float(request.POST.get('costo_unitario') or 0)
            if not nombre or not categoria:
                raise ValueError('Completa el nombre y la categoría.')
            if precio < 0 or costo_unitario < 0:
                raise ValueError('El precio y el costo no pueden ser negativos.')

            db.productos.update_one(
                {'codigo': codigo},
                {'$set': {
                    'nombre': nombre,
                    'categoria': categoria,
                    'descripcion': descripcion,
                    'precio': round(precio, 2),
                    'costo_unitario': round(costo_unitario, 2),
                    'fecha_actualizacion': datetime.now(timezone.utc),
                }}
            )
            messages.success(request, f'Producto "{nombre}" actualizado correctamente.')
            return redirect('productos')
        except (ValueError, TypeError):
            messages.error(request, 'Revisa los datos: el precio y el costo deben ser números válidos.')
        except PyMongoError:
            messages.error(request, 'No se pudo actualizar el producto. Revisa MongoDB.')
    return render(request, 'panaderia/editar_producto.html', {'producto': producto})


def eliminar_producto(request, codigo):
    if request.method == 'POST':
        try:
            resultado = get_database().productos.update_one(
                {'codigo': codigo},
                {'$set': {'activo': False, 'fecha_actualizacion': datetime.now(timezone.utc)}}
            )
            if resultado.matched_count:
                messages.success(request, 'Producto desactivado. Se conserva su historial de ventas.')
            else:
                messages.error(request, 'No se encontró el producto.')
        except PyMongoError:
            messages.error(request, 'No se pudo desactivar el producto. Revisa MongoDB.')
    return redirect('productos')


def ventas(request):
    db = get_database()
    productos = list(db.productos.find({'activo': True}).sort('nombre', 1))
    if request.method == 'POST':
        try:
            codigo = request.POST.get('producto', '').strip()
            cantidad = int(request.POST.get('cantidad', '0'))
            producto = db.productos.find_one({'codigo': codigo, 'activo': True})
            if not producto or cantidad <= 0:
                raise ValueError('Selecciona un producto válido y una cantidad mayor que cero.')
            receta = list(db.recetas.find({'producto_codigo': codigo}))
            if not receta:
                raise ValueError('El producto no tiene receta registrada.')
            consumos = []
            for item in receta:
                necesario = float(item['cantidad']) * cantidad
                insumo = db.insumos.find_one({'codigo': item['insumo_codigo']})
                if not insumo or float(insumo['stock']) < necesario:
                    raise ValueError('Stock insuficiente: ' + item['insumo_codigo'] + '. Venta cancelada.')
                consumos.append((insumo, necesario))
            ahora = datetime.now(timezone.utc)
            total = round(float(producto['precio']) * cantidad, 2)
            venta = {
                'producto_codigo': codigo, 'producto': producto['nombre'],
                'cantidad': cantidad, 'precio_unitario': float(producto['precio']),
                'total': total, 'fecha': ahora,
            }
            venta_id = db.ventas.insert_one(venta).inserted_id
            for insumo, necesario in consumos:
                db.insumos.update_one({'_id': insumo['_id']}, {'$inc': {'stock': -necesario}})
                db.movimientos_inventario.insert_one({
                    'venta_id': venta_id, 'insumo_codigo': insumo['codigo'],
                    'cantidad': necesario, 'tipo': 'consumo_venta', 'fecha': ahora,
                })
            messages.success(request, f'Venta registrada. Total: $ {total:.2f}. Inventario actualizado.')
            return redirect('ventas')
        except (ValueError, KeyError) as exc:
            messages.error(request, str(exc))
        except PyMongoError:
            messages.error(request, 'No se pudo guardar la venta. Verifica MongoDB.')
    return render(request, 'panaderia/ventas.html', {
        'productos': productos,
        'historial': list(db.ventas.find().sort('fecha', -1).limit(20)),
    })


def inventario(request):
    return render(request, 'panaderia/inventario.html', {
        'insumos': list(get_database().insumos.find().sort('nombre', 1))
    })


def mermas(request):
    db = get_database()
    if request.method == 'POST':
        try:
            codigo = request.POST.get('producto', '').strip()
            cantidad = int(request.POST.get('cantidad', '0'))
            producto = db.productos.find_one({'codigo': codigo})
            if not producto or cantidad <= 0:
                raise ValueError('Selecciona un producto y una cantidad válida.')
            costo = float(producto.get('costo_unitario', 0))
            db.mermas.insert_one({
                'producto_codigo': codigo, 'producto': producto['nombre'],
                'cantidad': cantidad, 'costo_unitario': costo,
                'costo_total': round(costo * cantidad, 2),
                'motivo': request.POST.get('motivo', 'No vendido'),
                'fecha': datetime.now(timezone.utc),
            })
            messages.success(request, 'Merma registrada correctamente.')
            return redirect('mermas')
        except (ValueError, KeyError) as exc:
            messages.error(request, str(exc))
    registros = list(db.mermas.find().sort('fecha', -1).limit(100))
    return render(request, 'panaderia/mermas.html', {
        'productos': list(db.productos.find({'activo': True})),
        'registros': registros,
        'total_perdida': sum(float(x.get('costo_total', 0)) for x in registros),
        'unidades': sum(int(x.get('cantidad', 0)) for x in registros),
    })


def decisiones(request):
    db = get_database()
    factor = 1.0
    if request.method == 'POST':
        try:
            factor = max(0.5, min(1.5, float(request.POST.get('factor', '1'))))
        except ValueError:
            factor = 1.0
    desde = datetime.now(timezone.utc) - timedelta(days=7)
    totales = {}
    for venta in db.ventas.find({'fecha': {'$gte': desde}}):
        codigo = venta['producto_codigo']
        totales[codigo] = totales.get(codigo, 0) + int(venta['cantidad'])
    nombres = {p['codigo']: p['nombre'] for p in db.productos.find({'activo': True})}
    comparacion = []
    for codigo, total in totales.items():
        promedio = total / 7
        base = round(promedio)
        comparacion.append({
            'producto': nombres.get(codigo, codigo),
            'promedio': round(promedio, 2),
            'conservador': round(base * 0.8),
            'estimado': max(0, round(promedio * factor)),
            'alto': round(base * 1.2),
        })
    return render(request, 'panaderia/decisiones.html', {
        'comparacion': comparacion, 'factor': factor,
    })
