from django.urls import path
from . import views
urlpatterns = [path('', views.dashboard, name='dashboard'), path('ventas/', views.ventas, name='ventas'), path('inventario/', views.inventario, name='inventario'), path('mermas/', views.mermas, name='mermas'), path('decisiones/', views.decisiones, name='decisiones')]
