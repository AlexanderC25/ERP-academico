from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('productos/', views.productos, name='productos'),
    path('productos/crear/', views.crear_producto, name='crear_producto'),
    path('productos/editar/<str:codigo>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<str:codigo>/', views.eliminar_producto, name='eliminar_producto'),
    path('ventas/', views.ventas, name='ventas'),
    path('inventario/', views.inventario, name='inventario'),
    path('recetas/', views.recetas, name='recetas'),
    path('recetas/eliminar/<str:producto_codigo>/<str:insumo_codigo>/', views.eliminar_receta, name='eliminar_receta'),
    path('mermas/', views.mermas, name='mermas'),
    path('decisiones/', views.decisiones, name='decisiones'),
]
