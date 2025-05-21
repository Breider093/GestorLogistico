from django.urls import path
from .views import *

urlpatterns = [
    path('listar/', listar_productos, name='listar_productos'),
    path('crear/', crear_producto, name='crear_producto'),
    path('productos-vinculados/', productos_vinculados, name='productos_vinculados'),
    path('vincular/', vincular_producto, name='vincular_producto'),
    path('buscar/', listar_productos, name='buscar_producto'),
    path('editar/<str:codigo>/', editar_producto ,name='editar_producto')
]