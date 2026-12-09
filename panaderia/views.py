from datetime import datetime, timedelta, timezone
import re
import math
from django.shortcuts import render, redirect
from django.contrib import messages
from pymongo.errors import PyMongoError
from .mongo import get_database, mongo_status
from .permisos import acceso


def numero_valido(valor, campo):
    try:
        numero = float(valor)
    except (ValueError, TypeError):
        raise ValueError(f'Ingresa un valor numérico válido para {campo}') from None
    if not math.isfinite(numero):
        raise ValueError(f'Ingresa un valor finito para {campo}')
    return numero

def cantidad_entera_positiva(valor):
    try:
        cantidad = int(valor)
    except (ValueError, TypeError):
        raise ValueError('Ingresa una cantidad entera mayor que cero.') from None

    if cantidad <= 0:
        raise ValueError('Ingresa una cantidad entera mayor que cero.')

    return cantidad

@acceso()
def dashboard(request):
    ok, status = mongo_status()
    context = {'mongo_ok': ok, 'mongo_status': status, 'ventas_hoy': [], 'productos': 0, 'insumos': 0}
    if ok:
        try:
            db = get_database()
            context.update(
                ventas_hoy=list(db.ventas.find({} if request.user.is_superuser else {'vendedor': request.user.username}).sort('fecha', -1).limit(5)),
                productos=db.productos.count_documents({'activo': {'$ne': False}}),
                insumos=db.insumos.count_documents({}),
            )
        except PyMongoError:
            context['mongo_ok'] = False
            context['mongo_status'] = 'No se pudieron cargar los datos del panel. Revisa la conexión con MongoDB.'
    return render(request, 'panaderia/dashboard.html', context)


@acceso(solo_lectura=True)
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


@acceso(administrador=True)
def crear_producto(request):
    if request.method != 'POST':
        return redirect('productos')
    db = get_database()
    try:
        codigo = request.POST.get('codigo', '').strip().upper()
        nombre = request.POST.get('nombre', '').strip()
        categoria = request.POST.get('categoria', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        precio = numero_valido(request.POST.get('precio', ''), 'precio')
        costo_unitario = numero_valido(request.POST.get('costo_unitario') or 0, 'costo')

        if not codigo or not nombre or not categoria:
            raise ValueError('Completa el código, nombre y categoría.')
        if '/' in codigo:
            raise ValueError('El código del producto no puede contener barras (/).')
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
    except ValueError as exc:
        messages.error(request, str(exc))
    except PyMongoError:
        messages.error(request, 'No se pudo guardar el producto. Revisa la conexión con MongoDB.')
    return redirect('productos')


@acceso(administrador=True)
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
            precio = numero_valido(request.POST.get('precio', ''), 'precio')
            costo_unitario = numero_valido(request.POST.get('costo_unitario') or 0, 'costo')
            if not nombre or not categoria:
                raise ValueError('Completa el nombre y la categoría.')
            if precio < 0 or costo_unitario < 0:
                raise ValueError('El precio y el costo no pueden ser negativos.')

            resultado = db.productos.update_one(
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
            if resultado.matched_count == 0:
                messages.error(request, 'El producto ya no está disponible para actualizar.')
                return redirect('productos')
            messages.success(request, f'Producto "{nombre}" actualizado correctamente.')
            return redirect('productos')
        except ValueError as exc:
            messages.error(request, str(exc))
        except PyMongoError:
            messages.error(request, 'No se pudo actualizar el producto. Revisa MongoDB.')
    return render(request, 'panaderia/editar_producto.html', {'producto': producto})


@acceso(administrador=True)
def eliminar_producto(request, codigo):
    if request.method == 'POST':
        try:
            resultado = get_database().productos.update_one(
                {'codigo': codigo},
                {'$set': {'activo': False, 'fecha_actualizacion': datetime.now(timezone.utc)}}
            )
            if resultado.matched_count:
                messages.success(request, 'Producto desactivado - Se conserva su historial de ventas.')
            else:
                messages.error(request, 'No se encontró el producto.')
        except PyMongoError:
            messages.error(request, 'No se pudo desactivar el producto. Revisa MongoDB.')
    return redirect('productos')


@acceso()
def ventas(request):
    db = get_database()
    productos = list(db.productos.find({'activo': True}).sort('nombre', 1))
    if request.method == 'POST':
        try:
            codigo = request.POST.get('producto', '').strip()
            cantidad = cantidad_entera_positiva(request.POST.get('cantidad', ''))
            producto = db.productos.find_one({'codigo': codigo, 'activo': True})
            if not producto:
                raise ValueError('Selecciona un producto válido.')
            receta = list(db.recetas.find({'producto_codigo': codigo}))
            if not receta:
                raise ValueError('El producto no tiene receta registrada.')
            consumos = []
            for item in receta:
                cantidad_por_unidad = numero_valido(item['cantidad'], 'la cantidad del ingrediente')
                if cantidad_por_unidad <= 0:
                    raise ValueError('La receta tiene un ingrediente con una cantidad menor o igual a cero.')
                necesario = cantidad_por_unidad * cantidad
                insumo = db.insumos.find_one({'codigo': item['insumo_codigo']})
                if not insumo or numero_valido(insumo.get('stock'), 'la existencia del insumo') < necesario:
                    raise ValueError('Stock insuficiente: ' + item['insumo_codigo'] + '. Venta cancelada.')
                consumos.append((insumo, necesario))
            ahora = datetime.now(timezone.utc)
            precio_unitario = numero_valido(producto.get('precio'), 'el precio del producto')
            if precio_unitario < 0:
                raise ValueError('El precio del producto no puede ser negativo.')
            total = round(precio_unitario * cantidad, 2)
            venta = {
                'producto_codigo': codigo, 'producto': producto['nombre'],
                'cantidad': cantidad, 'precio_unitario': precio_unitario,
                'total': total, 'fecha': ahora, 'vendedor': request.user.username,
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
        'historial': list(db.ventas.find({} if request.user.is_superuser else {'vendedor': request.user.username}).sort('fecha', -1).limit(20)),
    })


@acceso(solo_lectura=True)
def inventario(request):
    db = get_database()
    if request.method == 'POST':
        accion = request.POST.get('accion', 'crear')
        try:
            if accion not in ('crear', 'editar'):
                raise ValueError('La acción de inventario no es válida.')

            codigo = request.POST.get('codigo', '').strip().upper()
            nombre = request.POST.get('nombre', '').strip()
            unidad = request.POST.get('unidad', '').strip()
            stock = numero_valido(request.POST.get('stock', '0'), 'stock')
            costo = numero_valido(request.POST.get('costo_unitario', '0'), 'costo')
            if not codigo or not nombre or not unidad:
                raise ValueError('Completa código, nombre y unidad.')
            if stock < 0 or costo < 0:
                raise ValueError('La existencia y el costo no pueden ser negativos.')
            if accion == 'editar':
                resultado = db.insumos.update_one(
                    {'codigo': codigo},
                    {'$set': {'nombre': nombre, 'unidad': unidad, 'stock': stock, 'costo_unitario': round(costo, 4)}}
                )
                if resultado.matched_count == 0:
                    raise ValueError('No se encontró el insumo que intentas actualizar.')
                messages.success(request, f'Insumo "{nombre}" actualizado.')
            else:
                if '/' in codigo:
                    raise ValueError('El código del insumo no puede contener barras (/).')
                if db.insumos.find_one({'codigo': codigo}):
                    raise ValueError('Ya existe un insumo con ese código.')
                db.insumos.insert_one({
                    'codigo': codigo, 'nombre': nombre, 'unidad': unidad,
                    'stock': stock, 'costo_unitario': round(costo, 4),
                    'fecha_creacion': datetime.now(timezone.utc),
                })
                messages.success(request, f'Insumo "{nombre}" registrado correctamente.')
        except ValueError as exc:
            messages.error(request, str(exc))
        except PyMongoError:
            messages.error(request, 'No se pudo guardar el insumo. Verifica MongoDB.')
        return redirect('inventario')
    return render(request, 'panaderia/inventario.html', {
        'insumos': list(db.insumos.find().sort('nombre', 1))
    })


@acceso(administrador=True)
def recetas(request):
    db = get_database()
    if request.method == 'POST':
        try:
            producto_codigo = request.POST.get('producto_codigo', '').strip()
            insumo_codigo = request.POST.get('insumo_codigo', '').strip()
            cantidad = numero_valido(request.POST.get('cantidad', '0'), 'cantidad')
            producto = db.productos.find_one({'codigo': producto_codigo, 'activo': True})
            insumo = db.insumos.find_one({'codigo': insumo_codigo})
            if not producto or not insumo:
                raise ValueError('Selecciona un producto y un insumo válidos.')
            if cantidad <= 0:
                raise ValueError('La cantidad debe ser mayor que cero.')
            resultado = db.recetas.update_one(
                {'producto_codigo': producto_codigo, 'insumo_codigo': insumo_codigo},
                {'$set': {'cantidad': cantidad}},
                upsert=True
            )
            if resultado.upserted_id is not None:
                messages.success(request, f'Ingrediente agregado a la receta de "{producto["nombre"]}".')
            elif resultado.modified_count:
                messages.success(request, f'Cantidad actualizada en la receta de "{producto["nombre"]}".')
            else:
                messages.info(request, 'El ingrediente ya tenía esa cantidad en la receta.')
        except ValueError as exc:
            messages.error(request, str(exc))
        except PyMongoError:
            messages.error(request, 'No se pudo guardar la receta. Verifica MongoDB.')
        return redirect('recetas')

    recetas_guardadas = list(db.recetas.find().sort('producto_codigo', 1))
    codigos_productos = {receta.get('producto_codigo') for receta in recetas_guardadas}
    codigos_insumos = {receta.get('insumo_codigo') for receta in recetas_guardadas}

    productos_por_codigo = {
        producto['codigo']: producto
        for producto in db.productos.find({'codigo': {'$in': list(codigos_productos)}})
        if 'codigo' in producto
    }
    insumos_por_codigo = {
        insumo['codigo']: insumo
        for insumo in db.insumos.find({'codigo': {'$in': list(codigos_insumos)}})
        if 'codigo' in insumo
    }

    registros = []
    for receta in recetas_guardadas:
        producto = productos_por_codigo.get(receta.get('producto_codigo'), {})
        insumo = insumos_por_codigo.get(receta.get('insumo_codigo'), {})
        registros.append({
            **receta,
            'producto_nombre': producto.get('nombre', receta.get('producto_codigo', '')),
            'insumo_nombre': insumo.get('nombre', receta.get('insumo_codigo', '')),
            'unidad': insumo.get('unidad', ''),
        })
    return render(request, 'panaderia/recetas.html', {
        'productos': list(db.productos.find({'activo': True}).sort('nombre', 1)),
        'insumos': list(db.insumos.find().sort('nombre', 1)),
        'recetas': registros,
    })


@acceso(administrador=True)
def eliminar_receta(request, producto_codigo, insumo_codigo):
    if request.method == 'POST':
        try:
            resultado = get_database().recetas.delete_one({
                'producto_codigo': producto_codigo,
                'insumo_codigo': insumo_codigo,
            })
            if resultado.deleted_count:
                messages.success(request, 'Ingrediente eliminado de la receta.')
            else:
                messages.error(request, 'No se encontró ese ingrediente en la receta.')
        except PyMongoError:
            messages.error(request, 'No se pudo modificar la receta. Verifica MongoDB.')
    return redirect('recetas')


@acceso()
def mermas(request):
    db = get_database()
    if request.method == 'POST':
        try:
            codigo = request.POST.get('producto', '').strip()
            cantidad = cantidad_entera_positiva(request.POST.get('cantidad', ''))
            producto = db.productos.find_one({'codigo': codigo, 'activo': True})
            if not producto:
                raise ValueError('Selecciona un producto válido.')
            costo = numero_valido(producto.get('costo_unitario', 0), 'el costo unitario del producto')
            if costo < 0:
                raise ValueError('El costo unitario del producto no puede ser negativo.')
            db.mermas.insert_one({
                'producto_codigo': codigo, 'producto': producto['nombre'],
                'cantidad': cantidad, 'costo_unitario': costo,
                'costo_total': round(costo * cantidad, 2),
                'motivo': request.POST.get('motivo', '').strip() or 'No vendido',
                'fecha': datetime.now(timezone.utc),
            })
            messages.success(request, 'Merma registrada correctamente.')
            return redirect('mermas')
        except (ValueError, KeyError) as exc:
            messages.error(request, str(exc))
    registros = list(db.mermas.find().sort('fecha', -1).limit(100)) if request.user.is_superuser else []
    return render(request, 'panaderia/mermas.html', {
        'productos': list(db.productos.find({'activo': True})),
        'registros': registros,
        'total_perdida': sum(float(x.get('costo_total', 0)) for x in registros),
        'unidades': sum(int(x.get('cantidad', 0)) for x in registros),
    })


@acceso(administrador=True)
def decisiones(request):
    db = get_database()
    factor = 1.0
    if request.method == 'POST':
        try:
            factor = max(0.5, min(1.5, numero_valido(request.POST.get('factor', '1'), 'el factor de demanda')))
        except ValueError:
            factor = 1.0
            messages.error(request, 'El factor de demanda debe ser un número válido. Se usó 1 como valor predeterminado.')
    desde = datetime.now(timezone.utc) - timedelta(days=7)
    totales = {}
    for venta in db.ventas.find({'fecha': {'$gte': desde}}):
        codigo = venta['producto_codigo']
        totales[codigo] = totales.get(codigo, 0) + int(venta['cantidad'])
    nombres = {p['codigo']: p['nombre'] for p in db.productos.find({'activo': True})}
    comparacion = []
    for codigo, total in totales.items():
        promedio = total / 7
        base = promedio * factor
        comparacion.append({
            'producto': nombres.get(codigo, codigo),
            'promedio': round(promedio, 2),
            'conservador': round(base * 0.8),
            'estimado': max(0, round(base)),
            'alto': round(base * 1.2),
        })
    comparacion.sort(key=lambda fila: (-fila['promedio'], fila['producto'].casefold()))
    return render(request, 'panaderia/decisiones.html', {
        'comparacion': comparacion, 'factor': factor,
    })
